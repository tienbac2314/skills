# Excel (`.xlsx` / `.csv`) Reference

Run scripts with:
```bash
uv run --with openpyxl --with pandas --with xlsxwriter python script.py
```

## Library Selection
- **`openpyxl` (Default for `.xlsx`):** Create or edit `.xlsx`, preserve existing styles/formulas/charts, set column widths, row heights, freeze panes, print setup, and hyperlinks.
- **`pandas`:** Data cleaning, CSV/TSV aggregation, pivots, multi-table transforms -> write back to `.xlsx` or format via `openpyxl`.
- **`xlsxwriter`:** High-speed write-only generation of huge brand-new workbooks (cannot read/modify existing `.xlsx`).

## Formulas & Recalculation (Critical)
- Write live Excel formulas (`=SUM(B2:B10)`, `=COUNTA(...)`, `=IFERROR(VLOOKUP(...), "")`) instead of hardcoded totals.
- **`openpyxl` does NOT evaluate formulas** — new or edited formulas have cached value `None` until Excel or LibreOffice calculates them.
- Always recalculate before delivery so viewers (QuickLook, `data_only=True` readers, `anydoc`) see computed values:
  ```bash
  uv run ../scripts/office_render.py "C:\abs\path\workbook.xlsx" --out "C:\abs\path\preview" --recalc
  ```
- **NEVER** load with `load_workbook(..., data_only=True)` and `.save()` back to the same file — `data_only=True` strips all formulas and replaces them with cached values! Use `data_only=False` (default) when editing, and `data_only=True` only in read-only inspection scripts.

## Readability & Layout Standards
- **Default view:** `ws.sheet_view.zoomScale = 100` on every sheet (prevents cramped 80% zoom).
- **Fonts:** Body `Calibri` or `Arial` `11pt–12pt`; headers bold `11pt–13pt`; monospace blocks/JSON/cURL `Consolas 10.5pt–11pt`. Never shrink below `10pt` unless footnotes (`9pt` min).
- **Text wrapping & spacing:**
  - Set `Alignment(wrap_text=True, vertical="top")` on descriptive cells.
  - Set explicit column widths with buffer (`width = min(max_line_len + 4, 65)`).
  - Calculate row height from wrapped line count (`lines * 15 + 8` pt) so multi-line text never clips when exported to PDF/printed.
- **Hide unused placeholder columns:** If optional sub-columns (e.g., `Sub Param`) are empty across a sheet, hide them (`ws.column_dimensions[col].hidden = True`).
- **Freeze & print setup:**
  - `ws.freeze_panes = "A2"` (or below header table).
  - `ws.page_setup.fitToWidth = 1`, `ws.page_setup.fitToHeight = 0`, `ws.sheet_properties.pageSetUpPr.fitToPage = True`, landscape if >6 columns.
- **Number formats:** Currency `#,##0`, decimals `#,##0.00`, percent `0.0%`, dates `yyyy-mm-dd`. Zero-error guard: wrap divisions in `IFERROR(..., 0)`.

## Hyperlink Pitfall
In `openpyxl`, `cell.value = None` leaves the underlying `Hyperlink` object attached! Always clear both:
```python
cell.value = None
cell.hyperlink = None
```
When linking to a sheet name containing spaces or special characters (e.g., `Overview Tab`), quote the sheet name:
```python
from openpyxl.worksheet.hyperlink import Hyperlink
cell.hyperlink = Hyperlink(ref=cell.coordinate, location="'Overview Tab'!A1")
```

## Verification Checklist
1. `uv run ../scripts/office_render.py "<abs.xlsx>" --out "<tmp>" --recalc`
2. `uv run ../scripts/office_verify.py "<abs.xlsx>"` -> must show `0` formula errors (`#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, `#N/A`), `0` uncached formulas, `0` broken hyperlinks.
3. Inspect rendered PNG pages via `read_file` for `###` overflow, clipped Vietnamese diacritics, or overlapping charts.
