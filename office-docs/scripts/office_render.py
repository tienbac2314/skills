# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pypdfium2>=4.0",
#   "pillow>=10.0",
#   "openpyxl>=3.1",
#   "reportlab>=4.0",
# ]
# ///
"""Recalculate Office files (optional) and render PDF / Office documents to PNGs."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

import pypdfium2 as pdfium


EXCEL_EXTS = {".xlsx", ".xlsm", ".xls", ".csv"}
WORD_EXTS = {".docx", ".doc", ".rtf"}
PPT_EXTS = {".pptx", ".ppt"}


def parse_pages(spec: str | None, total_pages: int) -> list[int]:
    """Parse a 1-based page range spec like '1-3,5' into sorted valid page numbers."""
    if not spec:
        return list(range(1, total_pages + 1))
    pages: set[int] = set()
    for chunk in spec.split(","):
        part = chunk.strip()
        if not part:
            continue
        if "-" in part:
            start_s, end_s = part.split("-", 1)
            start = max(1, int(start_s.strip()))
            end = min(total_pages, int(end_s.strip()))
            if start <= end:
                pages.update(range(start, end + 1))
        else:
            p = int(part)
            if 1 <= p <= total_pages:
                pages.add(p)
    return sorted(pages)


def _run_windows_com(input_path: Path, pdf_path: Path, recalc: bool) -> str:
    """Export Office file to PDF using Windows MS Office COM.

    Returns:
        'ok' if PDF was exported cleanly,
        'no_printer' if Excel recalculated/saved (when requested) but could not export PDF due to missing printer,
        'unavailable' if the MS Office COM server is not installed.
    """
    ext = input_path.suffix.lower()
    if ext in EXCEL_EXTS:
        ps_script = r"""
$ErrorActionPreference = 'Stop'
$inPath = $env:OFFICE_INPUT
$outPdf = $env:OFFICE_PDF
$doRecalc = ($env:OFFICE_RECALC -eq '1')
$beforePids = @(Get-Process EXCEL -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Id)
$app = $null
$wb = $null
$status = "COM_OK"
try {
    try {
        $app = New-Object -ComObject Excel.Application
    } catch {
        Write-Output "COM_UNAVAILABLE"
        exit 0
    }
    $app.Visible = $false
    $app.DisplayAlerts = $false
    $app.AskToUpdateLinks = $false
    $readOnly = -not $doRecalc
    $wb = $app.Workbooks.Open($inPath, 0, $readOnly)
    if ($doRecalc) {
        $app.CalculateFullRebuild()
        $wb.Save()
    }
    try {
        $wb.ExportAsFixedFormat(0, $outPdf)
    } catch {
        $msg = $_.Exception.Message
        if ($msg -match 'printer|print') {
            $status = "COM_NO_PRINTER"
        } else {
            throw
        }
    }
    Write-Output $status
} finally {
    if ($wb -ne $null) {
        try { $wb.Close($false) } catch {}
        try { while ([System.Runtime.InteropServices.Marshal]::ReleaseComObject($wb) -gt 0) {} } catch {}
    }
    if ($app -ne $null) {
        try { $app.Quit() } catch {}
        try { while ([System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) -gt 0) {} } catch {}
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
    for ($i = 0; $i -lt 6; $i++) {
        $newProcs = @(Get-Process EXCEL -ErrorAction SilentlyContinue | Where-Object { $beforePids -notcontains $_.Id })
        if ($newProcs.Count -eq 0) { break }
        Start-Sleep -Milliseconds 300
    }
    Get-Process EXCEL -ErrorAction SilentlyContinue | Where-Object { $beforePids -notcontains $_.Id } | ForEach-Object {
        try { Stop-Process -Id $_.Id -Force -ErrorAction SilentlyContinue } catch {}
    }
}
exit 0
"""
    elif ext in WORD_EXTS:
        ps_script = r"""
$ErrorActionPreference = 'Stop'
$inPath = $env:OFFICE_INPUT
$outPdf = $env:OFFICE_PDF
$beforePids = @(Get-Process WINWORD -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Id)
$app = $null
$doc = $null
try {
    try {
        $app = New-Object -ComObject Word.Application
    } catch {
        Write-Output "COM_UNAVAILABLE"
        exit 0
    }
    $app.Visible = $false
    $app.DisplayAlerts = 0
    $doc = $app.Documents.Open($inPath, $false, $true)
    $doc.ExportAsFixedFormat($outPdf, 17)
    Write-Output "COM_OK"
} finally {
    if ($doc -ne $null) {
        try { $doc.Close([ref]$false) } catch {}
        try { while ([System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) -gt 0) {} } catch {}
    }
    if ($app -ne $null) {
        try { $app.Quit([ref]0) } catch {}
        try { while ([System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) -gt 0) {} } catch {}
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
    for ($i = 0; $i -lt 6; $i++) {
        $newProcs = @(Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object { $beforePids -notcontains $_.Id })
        if ($newProcs.Count -eq 0) { break }
        Start-Sleep -Milliseconds 300
    }
    Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object { $beforePids -notcontains $_.Id } | ForEach-Object {
        try { Stop-Process -Id $_.Id -Force -ErrorAction SilentlyContinue } catch {}
    }
}
exit 0
"""
    elif ext in PPT_EXTS:
        ps_script = r"""
$ErrorActionPreference = 'Stop'
$inPath = $env:OFFICE_INPUT
$outPdf = $env:OFFICE_PDF
$beforePids = @(Get-Process POWERPNT -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Id)
$app = $null
$pres = $null
try {
    try {
        $app = New-Object -ComObject PowerPoint.Application
    } catch {
        Write-Output "COM_UNAVAILABLE"
        exit 0
    }
    $app.DisplayAlerts = 0
    $pres = $app.Presentations.Open($inPath, -1, 0, 0)
    $pres.SaveAs($outPdf, 32)
    Write-Output "COM_OK"
} finally {
    if ($pres -ne $null) {
        try { $pres.Close() } catch {}
        try { while ([System.Runtime.InteropServices.Marshal]::ReleaseComObject($pres) -gt 0) {} } catch {}
    }
    if ($app -ne $null) {
        try { $app.Quit() } catch {}
        try { while ([System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) -gt 0) {} } catch {}
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
    for ($i = 0; $i -lt 6; $i++) {
        $newProcs = @(Get-Process POWERPNT -ErrorAction SilentlyContinue | Where-Object { $beforePids -notcontains $_.Id })
        if ($newProcs.Count -eq 0) { break }
        Start-Sleep -Milliseconds 300
    }
    Get-Process POWERPNT -ErrorAction SilentlyContinue | Where-Object { $beforePids -notcontains $_.Id } | ForEach-Object {
        try { Stop-Process -Id $_.Id -Force -ErrorAction SilentlyContinue } catch {}
    }
}
exit 0
"""
    else:
        raise ValueError(f"Unsupported extension for Office COM: {ext}")

    env = os.environ.copy()
    env["OFFICE_INPUT"] = str(input_path)
    env["OFFICE_PDF"] = str(pdf_path)
    env["OFFICE_RECALC"] = "1" if recalc else "0"

    proc = subprocess.run(
        ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_script],
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=180,
    )
    stdout = proc.stdout.strip()
    if "COM_UNAVAILABLE" in stdout:
        return "unavailable"
    if "COM_NO_PRINTER" in stdout:
        return "no_printer"
    if proc.returncode != 0 or "COM_OK" not in stdout or not pdf_path.exists():
        raise RuntimeError(
            f"Windows Office COM export failed (rc={proc.returncode}): {proc.stdout}\n{proc.stderr}"
        )
    return "ok"


def _run_libreoffice(input_path: Path, out_dir: Path, recalc: bool) -> Path | None:
    """Convert Office file to PDF using LibreOffice headless. Returns None if soffice not installed."""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None
    if recalc and input_path.suffix.lower() in {".xlsx", ".xlsm", ".xls"}:
        tmp_recalc = out_dir / f".recalc_{input_path.name}"
        subprocess.run(
            [soffice, "--headless", "--convert-to", input_path.suffix.lstrip("."), "--outdir", str(out_dir), str(input_path)],
            check=True,
            capture_output=True,
            text=True,
            timeout=180,
        )
        converted = out_dir / input_path.name
        if converted.exists() and converted.resolve() != input_path.resolve():
            shutil.move(str(converted), str(tmp_recalc))
            shutil.copy2(str(tmp_recalc), str(input_path))
            tmp_recalc.unlink(missing_ok=True)

    proc = subprocess.run(
        [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(out_dir), str(input_path)],
        capture_output=True,
        text=True,
        timeout=180,
    )
    pdf_path = out_dir / f"{input_path.stem}.pdf"
    if proc.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"LibreOffice conversion failed: {proc.stdout}\n{proc.stderr}")
    return pdf_path


def _register_unicode_fonts() -> tuple[str, str]:
    """Register Unicode-safe regular and bold TrueType fonts for ReportLab."""
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    candidates = [
        (r"C:\Windows\Fonts\calibri.ttf", r"C:\Windows\Fonts\calibrib.ttf"),
        (r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\arialbd.ttf"),
        (r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\segoeuib.ttf"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ]
    for reg_path, bold_path in candidates:
        if Path(reg_path).is_file():
            pdfmetrics.registerFont(TTFont("OfficeSans", reg_path))
            if Path(bold_path).is_file():
                pdfmetrics.registerFont(TTFont("OfficeSans-Bold", bold_path))
                return "OfficeSans", "OfficeSans-Bold"
            return "OfficeSans", "OfficeSans"
    return "Helvetica", "Helvetica-Bold"


def _normalize_hex_color(color_obj) -> str | None:
    """Convert an openpyxl Color object into '#RRGGBB' when a concrete RGB value exists."""
    if not color_obj or getattr(color_obj, "type", None) != "rgb":
        return None
    rgb = str(getattr(color_obj, "rgb", "") or "")
    if len(rgb) == 8:
        rgb = rgb[2:]
    if len(rgb) == 6 and all(ch in "0123456789abcdefABCDEF" for ch in rgb):
        return f"#{rgb}"
    return None


def _format_cell_value(cell) -> str:
    """Format an evaluated openpyxl cell value cleanly for visual preview."""
    val = cell.value
    if val is None:
        return ""
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        fmt = str(cell.number_format or "")
        if "%" in fmt:
            return f"{val:.1%}"
        if "#,##0" in fmt or float(val).is_integer():
            return f"{int(round(val)):,}" if float(val).is_integer() else f"{val:,.2f}"
    return str(val)


def _render_xlsx_fallback_pdf(input_path: Path, pdf_path: Path) -> None:
    """Render evaluated .xlsx sheets into a styled landscape A4 PDF via ReportLab."""
    from openpyxl import load_workbook
    from openpyxl.utils import get_column_letter
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    font_reg, font_bold = _register_unicode_fonts()
    wb = load_workbook(input_path, data_only=True)
    page_w, page_h = landscape(A4)
    margin = 24
    usable_w = page_w - 2 * margin

    title_style = ParagraphStyle("SheetTitle", fontName=font_bold, fontSize=13, leading=16, textColor=colors.HexColor("#1F4E79"))
    cell_reg_style = ParagraphStyle("CellReg", fontName=font_reg, fontSize=8.5, leading=11)
    cell_bold_style = ParagraphStyle("CellBold", fontName=font_bold, fontSize=8.5, leading=11)

    story = []
    visible_sheets = [ws for ws in wb.worksheets if ws.sheet_state == "visible"]
    for idx, ws in enumerate(visible_sheets):
        if idx > 0:
            story.append(PageBreak())
        story.append(Paragraph(escape(f"Sheet: {ws.title}"), title_style))
        story.append(Spacer(1, 8))

        max_r = ws.max_row or 1
        max_c = ws.max_column or 1
        visible_cols = [
            c for c in range(1, max_c + 1)
            if not ws.column_dimensions[get_column_letter(c)].hidden
        ]
        if not visible_cols:
            visible_cols = list(range(1, max_c + 1))

        col_map = {orig_c: new_c for new_c, orig_c in enumerate(visible_cols)}
        raw_widths = [
            float(ws.column_dimensions[get_column_letter(c)].width or 12.0)
            for c in visible_cols
        ]
        total_w = sum(raw_widths) or 1.0
        col_widths = [max(36.0, usable_w * (w / total_w)) for w in raw_widths]
        scale = usable_w / sum(col_widths)
        col_widths = [w * scale for w in col_widths]

        table_rows = []
        style_cmds = [
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]

        for r_idx in range(1, max_r + 1):
            row_cells = []
            for new_c, c_idx in enumerate(visible_cols):
                cell = ws.cell(row=r_idx, column=c_idx)
                text = _format_cell_value(cell)
                is_bold = bool(cell.font and cell.font.bold)
                fg_hex = _normalize_hex_color(cell.font.color if cell.font else None)
                bg_hex = (
                    _normalize_hex_color(cell.fill.fgColor)
                    if cell.fill and cell.fill.fill_type == "solid"
                    else None
                )
                p_style = ParagraphStyle(
                    f"C_{idx}_{r_idx}_{new_c}",
                    parent=cell_bold_style if is_bold else cell_reg_style,
                    textColor=colors.HexColor(fg_hex) if fg_hex else colors.black,
                )
                row_cells.append(Paragraph(escape(text).replace("\n", "<br/>"), p_style))
                if bg_hex and bg_hex.upper() != "#000000":
                    style_cmds.append(("BACKGROUND", (new_c, r_idx - 1), (new_c, r_idx - 1), colors.HexColor(bg_hex)))
            table_rows.append(row_cells)

        for rng in ws.merged_cells.ranges:
            if rng.min_col in col_map and rng.max_col in col_map:
                style_cmds.append((
                    "SPAN",
                    (col_map[rng.min_col], rng.min_row - 1),
                    (col_map[rng.max_col], rng.max_row - 1),
                ))

        tbl = Table(table_rows, colWidths=col_widths, repeatRows=1 if max_r > 1 else 0)
        tbl.setStyle(TableStyle(style_cmds))
        story.append(tbl)

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=landscape(A4),
        leftMargin=margin,
        rightMargin=margin,
        topMargin=margin,
        bottomMargin=margin,
    )
    doc.build(story)


def render_pdf_to_pngs(pdf_path: Path, out_dir: Path, stem: str, dpi: int, pages_spec: str | None) -> tuple[int, list[int], list[str]]:
    """Render selected pages of a PDF to PNG files via pypdfium2."""
    doc = pdfium.PdfDocument(str(pdf_path))
    try:
        total = len(doc)
        selected = parse_pages(pages_spec, total)
        scale = dpi / 72.0
        png_paths: list[str] = []
        for p in selected:
            page = doc[p - 1]
            bitmap = page.render(scale=scale)
            pil_img = bitmap.to_pil()
            out_png = out_dir / f"{stem}_page_{p:03d}.png"
            pil_img.save(out_png, format="PNG")
            png_paths.append(str(out_png))
        return total, selected, png_paths
    finally:
        doc.close()


def main() -> int:
    parser = argparse.ArgumentParser(description="Recalculate formulas and render Office/PDF files to PNG.")
    parser.add_argument("input", help="Path to .docx, .xlsx, .pptx, or .pdf")
    parser.add_argument("--out", help="Output directory (default: <input_dir>/render_preview)")
    parser.add_argument("--dpi", type=int, default=150, help="PNG render DPI (default: 150)")
    parser.add_argument("--pages", help="1-based page filter, e.g. '1-3,5'")
    parser.add_argument("--recalc", action="store_true", help="Recalculate Excel formulas and save cached values back")
    parser.add_argument("--keep-pdf", action=argparse.BooleanOptionalAction, default=True,
                        help="Keep exported PDF in --out (default: true)")
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    if not input_path.is_file():
        print(f"ERROR: Input file not found: {input_path}", file=sys.stderr)
        return 1

    out_dir = Path(args.out).resolve() if args.out else input_path.parent / "render_preview"
    out_dir.mkdir(parents=True, exist_ok=True)

    ext = input_path.suffix.lower()
    generated_pdf = False
    renderer = "direct-pdf"
    note = None

    if ext == ".pdf":
        pdf_path = input_path
    elif ext in EXCEL_EXTS | WORD_EXTS | PPT_EXTS:
        pdf_path = out_dir / f"{input_path.stem}.pdf"
        if pdf_path.exists():
            pdf_path.unlink()

        com_status = _run_windows_com(input_path, pdf_path, args.recalc) if sys.platform == "win32" else "unavailable"
        if com_status == "ok":
            renderer = "ms-office-com"
        else:
            lo_pdf = _run_libreoffice(input_path, out_dir, args.recalc and com_status == "unavailable")
            if lo_pdf is not None:
                pdf_path = lo_pdf
                renderer = "libreoffice"
            elif ext == ".xlsx":
                _render_xlsx_fallback_pdf(input_path, pdf_path)
                renderer = "openpyxl-reportlab-fallback"
                if com_status == "no_printer":
                    note = "Excel Print Spooler/printer unavailable for COM PDF export; used ReportLab preview of evaluated workbook."
            else:
                raise RuntimeError(
                    f"Cannot render {ext}: MS Office COM status={com_status} and LibreOffice (soffice) is not installed."
                )
        generated_pdf = True
    else:
        print(f"ERROR: Unsupported file type: {ext}", file=sys.stderr)
        return 1

    total_pages, rendered_pages, png_paths = render_pdf_to_pngs(
        pdf_path, out_dir, input_path.stem, args.dpi, args.pages
    )

    kept_pdf = str(pdf_path)
    if generated_pdf and not args.keep_pdf:
        pdf_path.unlink(missing_ok=True)
        kept_pdf = None

    summary: dict[str, object] = {
        "input": str(input_path),
        "renderer": renderer,
        "recalculated": bool(args.recalc and ext in EXCEL_EXTS),
        "pdf": kept_pdf,
        "page_count": total_pages,
        "rendered_pages": rendered_pages,
        "pngs": png_paths,
    }
    if note:
        summary["note"] = note
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
