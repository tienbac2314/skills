# PDF (`.pdf`) Reference

Run scripts with:
```bash
uv run --with reportlab --with pypdf --with pdfplumber python script.py
```

## Reading & Inspecting PDFs
- **Text-based PDFs:** Run `anydoc file.pdf` for quick GFM Markdown, or `pdfplumber` / `pypdf` for per-page text and coordinate table extraction.
- **Scanned / Layout-sensitive PDFs:** Text extraction alone misses tables, multi-column flow, and visual defects. Render pages to PNG first and inspect visually via `read_file`:
  ```bash
  uv run ../scripts/office_render.py "C:\abs\path\doc.pdf" --out "C:\abs\path\preview" --dpi 150
  ```
  *(If `anydoc` raises `NeedsOcrError`, either inspect the rendered PNGs directly with multimodal vision `read_file`, or run `anydoc doc.pdf --ocr hosted` if network OCR is permitted.)*

## Creating PDFs with `reportlab`
- **NEVER use built-in PDF fonts (`Helvetica`, `Times-Roman`, `Courier`) for Vietnamese or non-ASCII text** — they strip or render missing glyphs (tofu boxes)!
- Always register a TrueType Unicode font first:
  - Windows: `C:\Windows\Fonts\arial.ttf` (+ `arialbd.ttf`, `ariali.ttf`), `calibri.ttf`, or `consola.ttf`.
  - Linux: `/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf` (or `LiberationSans-Regular.ttf`).
  ```python
  from reportlab.pdfbase import pdfmetrics
  from reportlab.pdfbase.ttfonts import TTFont
  pdfmetrics.registerFont(TTFont("AppSans", r"C:\Windows\Fonts\arial.ttf"))
  pdfmetrics.registerFont(TTFont("AppSans-Bold", r"C:\Windows\Fonts\arialbd.ttf"))
  ```
- Use `SimpleDocTemplate` + Platypus flowables (`Paragraph`, `Table`, `Spacer`, `KeepTogether`, `PageBreak`) rather than raw `canvas.drawString` coordinates whenever flow/wrapping matters.
- Set `repeatRows=1` on multi-page `Table(...)` and escape `<`, `>`, `&` in text passed to `Paragraph(...)` (`xml.sax.saxutils.escape`).

## Merging / Splitting / Rotating (`pypdf`)
- Use `pypdf.PdfWriter` and `PdfReader` to merge PDFs, extract page ranges, rotate pages, or copy bookmarks cleanly without re-rasterizing vector text.

## Verification
```bash
uv run ../scripts/office_verify.py "C:\abs\path\doc.pdf"
uv run ../scripts/office_render.py "C:\abs\path\doc.pdf" --out "C:\abs\path\preview"
```
Inspect rendered PNGs via `read_file` to catch clipped table cells, overflowing paragraphs, or missing Unicode glyphs.
