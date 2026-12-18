# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "openpyxl>=3.1",
#   "python-docx>=1.1",
#   "python-pptx>=1.0",
#   "pypdf>=5.0",
# ]
# ///
"""Structural, formula, hyperlink, and forbidden-token QA for Office and PDF files."""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

EXCEL_ERRORS = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!"}
PLACEHOLDER_RE = re.compile(r"(\{\{[^}]+\}\}|\bTODO\b|\bTBD\b|\[INSERT[^\]]*\])", re.IGNORECASE)


def check_zip_integrity(path: Path, errors: list[str]) -> None:
    """Verify OOXML ZIP archive integrity."""
    try:
        with zipfile.ZipFile(path, "r") as zf:
            bad = zf.testzip()
            if bad is not None:
                errors.append(f"Corrupt ZIP entry: {bad}")
    except zipfile.BadZipFile as exc:
        errors.append(f"Invalid OOXML ZIP archive: {exc}")


def parse_internal_sheet(location: str) -> str | None:
    """Extract target sheet name from an Excel internal hyperlink location."""
    loc = location.strip()
    if loc.startswith("#"):
        loc = loc[1:].strip()
    if "!" not in loc:
        return None
    sheet_part = loc.split("!", 1)[0].strip()
    if sheet_part.startswith("'") and sheet_part.endswith("'") and len(sheet_part) >= 2:
        sheet_part = sheet_part[1:-1].replace("''", "'")
    return sheet_part


def _scan_forbidden(text: str, location: str, forbids: list[str], errors: list[str]) -> None:
    if not text or not forbids:
        return
    for token in forbids:
        if token in text:
            errors.append(f"Forbidden token '{token}' found in {location}")


def verify_xlsx(path: Path, forbids: list[str], min_font: float) -> dict:
    from openpyxl import load_workbook

    errors: list[str] = []
    warnings: list[str] = []
    check_zip_integrity(path, errors)

    wb_f = load_workbook(path, data_only=False)
    wb_v = load_workbook(path, data_only=True)
    sheet_names = set(wb_f.sheetnames)
    sheets_summary: list[dict] = []

    for name in wb_f.sheetnames:
        _scan_forbidden(name, f"sheet name '{name}'", forbids, errors)
        ws_f = wb_f[name]
        ws_v = wb_v[name]
        zoom = getattr(ws_f.sheet_view, "zoomScale", None) or 100
        if zoom != 100:
            warnings.append(f"Sheet '{name}' zoomScale={zoom} (recommended: 100)")

        formula_count = 0
        uncached_count = 0
        small_font_cells = 0

        for r_idx, row in enumerate(ws_f.iter_rows(), start=1):
            for c_idx, cell in enumerate(row, start=1):
                val_f = cell.value
                val_v = ws_v.cell(row=r_idx, column=c_idx).value
                coord = f"{name}!{cell.coordinate}"

                if isinstance(val_f, str):
                    _scan_forbidden(val_f, coord, forbids, errors)
                    if val_f.startswith("="):
                        formula_count += 1
                        if val_v is None:
                            uncached_count += 1
                        elif isinstance(val_v, str) and val_v.strip() in EXCEL_ERRORS:
                            errors.append(f"Excel formula error {val_v} at {coord} ({val_f})")
                    elif val_f.strip() in EXCEL_ERRORS:
                        errors.append(f"Excel error literal {val_f} at {coord}")

                if val_v is not None:
                    _scan_forbidden(str(val_v), f"{coord} (cached)", forbids, errors)

                if cell.font and cell.font.size is not None and val_f not in (None, ""):
                    if float(cell.font.size) < min_font:
                        small_font_cells += 1

                if cell.hyperlink:
                    loc = cell.hyperlink.location or ""
                    tgt = cell.hyperlink.target or ""
                    _scan_forbidden(loc or tgt, f"{coord} hyperlink", forbids, errors)
                    if loc:
                        target_sheet = parse_internal_sheet(loc)
                        if target_sheet and target_sheet not in sheet_names:
                            errors.append(f"Broken hyperlink at {coord}: sheet '{target_sheet}' does not exist (location={loc})")

        if uncached_count > 0:
            warnings.append(
                f"Sheet '{name}' has {uncached_count}/{formula_count} uncached formula(s); run office_render.py --recalc"
            )
        if small_font_cells > 0:
            warnings.append(f"Sheet '{name}' has {small_font_cells} non-empty cell(s) with font < {min_font}pt")

        sheets_summary.append({
            "sheet": name,
            "rows": ws_f.max_row,
            "cols": ws_f.max_column,
            "zoomScale": zoom,
            "formulas": formula_count,
            "uncached_formulas": uncached_count,
        })

    return {
        "file": str(path),
        "type": "xlsx",
        "active_sheet": wb_f.active.title if wb_f.active else None,
        "sheets": sheets_summary,
        "errors": errors,
        "warnings": warnings,
    }


def _iter_docx_table_paragraphs(table):
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                yield p
            for nested in cell.tables:
                yield from _iter_docx_table_paragraphs(nested)


def verify_docx(path: Path, forbids: list[str]) -> dict:
    from docx import Document

    errors: list[str] = []
    warnings: list[str] = []
    check_zip_integrity(path, errors)

    doc = Document(path)
    headings = 0
    placeholder_hits = 0

    def inspect_text(txt: str, loc: str) -> None:
        nonlocal placeholder_hits
        _scan_forbidden(txt, loc, forbids, errors)
        if PLACEHOLDER_RE.search(txt):
            placeholder_hits += 1

    for idx, p in enumerate(doc.paragraphs, start=1):
        style_name = p.style.name if p.style else ""
        if style_name.startswith("Heading"):
            headings += 1
        inspect_text(p.text, f"paragraph[{idx}]")

    for t_idx, table in enumerate(doc.tables, start=1):
        for p in _iter_docx_table_paragraphs(table):
            inspect_text(p.text, f"table[{t_idx}]")

    for s_idx, sec in enumerate(doc.sections, start=1):
        for part_name, hf in [
            ("header", sec.header),
            ("footer", sec.footer),
            ("first_page_header", sec.first_page_header),
            ("first_page_footer", sec.first_page_footer),
        ]:
            for p in hf.paragraphs:
                inspect_text(p.text, f"section[{s_idx}].{part_name}")
            for tbl in hf.tables:
                for p in _iter_docx_table_paragraphs(tbl):
                    inspect_text(p.text, f"section[{s_idx}].{part_name}.table")

    if placeholder_hits > 0:
        warnings.append(f"Found {placeholder_hits} unresolved placeholder pattern(s) ({{{{...}}}}, TODO, TBD, [INSERT)")

    return {
        "file": str(path),
        "type": "docx",
        "paragraphs": len(doc.paragraphs),
        "headings": headings,
        "tables": len(doc.tables),
        "inline_shapes": len(doc.inline_shapes),
        "errors": errors,
        "warnings": warnings,
    }


def verify_pptx(path: Path, forbids: list[str]) -> dict:
    from pptx import Presentation

    errors: list[str] = []
    warnings: list[str] = []
    check_zip_integrity(path, errors)

    prs = Presentation(path)
    empty_slides: list[int] = []
    for idx, slide in enumerate(prs.slides, start=1):
        slide_texts: list[str] = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                txt = shape.text_frame.text
                if txt.strip():
                    slide_texts.append(txt)
                _scan_forbidden(txt, f"slide[{idx}] shape", forbids, errors)
            if shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        txt = cell.text
                        if txt.strip():
                            slide_texts.append(txt)
                        _scan_forbidden(txt, f"slide[{idx}] table", forbids, errors)
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes = slide.notes_slide.notes_text_frame.text
            _scan_forbidden(notes, f"slide[{idx}] notes", forbids, errors)
        if not slide_texts:
            empty_slides.append(idx)

    if empty_slides:
        warnings.append(f"Slide(s) with no extracted text: {empty_slides}")

    return {
        "file": str(path),
        "type": "pptx",
        "slides": len(prs.slides),
        "width_inches": round(prs.slide_width.inches, 3),
        "height_inches": round(prs.slide_height.inches, 3),
        "errors": errors,
        "warnings": warnings,
    }


def verify_pdf(path: Path, forbids: list[str]) -> dict:
    from pypdf import PdfReader

    errors: list[str] = []
    warnings: list[str] = []
    reader = PdfReader(str(path))
    empty_pages: list[int] = []

    for idx, page in enumerate(reader.pages, start=1):
        txt = page.extract_text() or ""
        if not txt.strip():
            empty_pages.append(idx)
        _scan_forbidden(txt, f"page[{idx}]", forbids, errors)

    if empty_pages:
        warnings.append(f"PDF page(s) with empty text (possibly scanned/image-only): {empty_pages}")

    return {
        "file": str(path),
        "type": "pdf",
        "pages": len(reader.pages),
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify structural integrity of Office and PDF files.")
    parser.add_argument("input", help="Path to .xlsx, .docx, .pptx, or .pdf")
    parser.add_argument("--forbid", nargs="+", default=[], help="Tokens that must NOT appear in the document")
    parser.add_argument("--min-font", type=float, default=10.0, help="Warn on Excel cells smaller than this pt (default: 10.0)")
    args = parser.parse_args()

    path = Path(args.input).resolve()
    if not path.is_file():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        return 1

    ext = path.suffix.lower()
    if ext == ".xlsx":
        report = verify_xlsx(path, args.forbid, args.min_font)
    elif ext == ".docx":
        report = verify_docx(path, args.forbid)
    elif ext == ".pptx":
        report = verify_pptx(path, args.forbid)
    elif ext == ".pdf":
        report = verify_pdf(path, args.forbid)
    else:
        print(f"ERROR: Unsupported file extension: {ext}", file=sys.stderr)
        return 1

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
