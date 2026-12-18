---
name: office-docs
description: Use when creating, editing, formatting, auditing, or visually verifying Office documents (.docx, .xlsx, .pptx, .pdf, .csv), including spreadsheets with formulas or charts, formatted Word documents, slide decks, or PDF generation and layout review.
---

# Office Docs

Cross-agent toolkit for reading, authoring, auditing, recalculating, and visually verifying `.docx`, `.xlsx`, `.pptx`, `.pdf`, and `.csv` files without polluting global Python environments.

## Tool Matrix

| Task | Tool | Notes |
| :--- | :--- | :--- |
| Fast text / structure read | `anydoc <file>` (or `import anydoc`) | Outputs clean GFM Markdown |
| Inspect formulas, XML, styles | `uv run --with <pkg> python ...` | Zero global env install needed |
| Create / edit `.xlsx` `.docx` `.pptx` `.pdf` | Python via `uv run` | Use `openpyxl`, `python-docx`, `python-pptx`, `reportlab`, `pypdf` |
| Formula recalc + PDF/PNG render | `uv run ./scripts/office_render.py` | Uses Windows MS Office COM or LibreOffice + `pypdfium2` |
| Structural & link QA | `uv run ./scripts/office_verify.py` | Checks ZIP, Excel errors, uncached formulas, links, forbidden tokens |

Load the format guide before writing code:
- Spreadsheets (`.xlsx`, `.csv`): [references/excel.md](./references/excel.md)
- Word documents (`.docx`): [references/word.md](./references/word.md)
- PDF files (`.pdf`): [references/pdf.md](./references/pdf.md)
- Presentations (`.pptx`): [references/slides.md](./references/slides.md)

## Workflow

1. **Inspect & Load Reference:** For existing files, read content first (`anydoc` or targeted Python script) to map sheets, styles, and formulas. Read the matching file in `./references/`.
2. **Build / Edit via `uv run`:** Keep scripts ephemeral or modular. Always pass **absolute paths** when calling Windows COM helpers.
3. **Recalculate & Verify Structure:**
   - For `.xlsx` containing formulas, recalculate cached values:
     ```bash
     uv run ./scripts/office_render.py "<abs_input.xlsx>" --out "<temp_dir>" --recalc
     ```
   - Run structural verification (must exit `0` with `0` errors):
     ```bash
     uv run ./scripts/office_verify.py "<abs_file>"
     ```
4. **Visual Review & Cleanup:**
   - Render pages to PNG with [scripts/office_render.py](./scripts/office_render.py) and inspect the PNG images (`read_file`) to catch text clipping, overlaps, `#REF!`/`###` truncation, or awkward page breaks.
   - Delete temporary scratch/render folders before finishing unless the user asked to keep previews.

## Critical Guardrails

- **Never hardcode derived Excel values:** Write real Excel formulas (`=SUM(...)`, `=IFERROR(...)`) and run `--recalc` so both formulas and cached values exist.
- **Never assume `soffice`/`pdftoppm` exist on Windows:** Always call [scripts/office_render.py](./scripts/office_render.py); it auto-selects MS Office COM (`Excel`/`Word`/`PowerPoint`) on Windows and `soffice` on Linux/macOS, then rasterizes with `pypdfium2`.
- **Never clear Excel hyperlinks with `cell.value = None` alone:** Explicitly set `cell.hyperlink = None` too, or stale clickable targets persist.
- **Readable typography by default:** Body text `>= 11pt` (`10-11pt` monospace for code), `zoomScale = 100` on Excel sheets, and Unicode/Vietnamese-safe fonts (`Calibri`, `Segoe UI`, `Arial`, `DejaVu Sans`).
- **Verify zero orphan Office processes:** Ensure `EXCEL.EXE`, `WINWORD.EXE`, `POWERPNT.EXE` exit cleanly (`office_render.py` handles COM teardown in `finally`).
