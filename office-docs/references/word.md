# Word (`.docx`) Reference

Run scripts with:
```bash
uv run --with python-docx python script.py
```

## Reading & Auditing Existing `.docx`
- Fast Markdown overview: `anydoc document.docx`
- Inspect paragraphs, tables, headers/footers, and run styles programmatically:
  - Always traverse `doc.paragraphs`, `doc.tables` (recursively into `cell.tables`), `section.header`, `section.footer`, and `section.first_page_header/footer`.
  - Check tracked changes / XML if raw `<w:ins>` / `<w:del>` matter (`doc.element.xml`).

## Creating Clean `.docx` Documents
- **Margins & Page Setup:** Set explicit margins (e.g., `0.75–1.0 in` all sides on A4 `210x297mm` or Letter).
- **Unicode / Vietnamese Fonts:** Default `Calibri` or `Segoe UI` or `Arial` or `Times New Roman`. Set `w:rFonts` (`ascii`, `hAnsi`, `cs`) on `Normal` and `Heading 1..3` styles so diacritics never fall back to a mismatched font.
- **Headings & Pagination:**
  - Set `paragraph_format.keep_with_next = True` on all headings so no heading is orphaned at the bottom of a page.
  - Set `paragraph_format.space_before` / `space_after` consistently instead of inserting blank empty paragraphs.
- **Styled Tables:**
  - Set explicit column widths on both `table.columns[i].width` and `cell.width`.
  - Repeat header rows across page breaks (`w:tblHeader` on header `<w:trPr>`).
  - Prevent table rows from splitting mid-row across pages (`w:cantSplit` on every `<w:trPr>`).
  - Apply cell padding (`w:tcMar`) and subtle borders (`#D0D7DE`) + header fill shading (`#1F4E79` with white bold text).
- **Page Numbers & Headers:** Put document title/version in header and `"Page X of Y"` XML fields in footer when generating formal specs.

## In-Place Editing Guardrails
- Text inside Word paragraphs is often split across multiple `run` elements (`bold`, `color`, `code`). Replacing `paragraph.text = ...` **destroys all inline formatting**!
- Instead, when patching placeholders or tokens in-place:
  1. First try matching inside individual `run.text` (preserves exact formatting).
  2. Only if the target string spans multiple runs, consolidate into the first affected run (keeping its formatting) and blank out the remainder slice across subsequent runs — never wipe unrelated runs.
- Remember to patch inside **all containers**: `doc.paragraphs`, nested `table -> row -> cell -> paragraphs`, and `section.header` / `section.footer`.

## Visual Verification
```bash
uv run ../scripts/office_render.py "C:\abs\path\document.docx" --out "C:\abs\path\preview"
uv run ../scripts/office_verify.py "C:\abs\path\document.docx"
```
Inspect rendered PNGs via `read_file` to verify:
- Headings stay with following content.
- Tables do not overflow margins or clip text.
- Vietnamese accents render cleanly with uniform font weight.
