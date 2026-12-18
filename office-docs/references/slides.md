# PowerPoint (`.pptx`) Reference

Run scripts with:
```bash
uv run --with python-pptx --with pillow python script.py
```

## Reading Existing Decks
- Fast outline: `anydoc deck.pptx`
- Programmatic audit: inspect `prs.slide_width`, `prs.slide_height`, shapes, tables, speaker notes (`slide.notes_slide.notes_text_frame.text`), and charts.

## Authoring Standards (`python-pptx`)
- **Canvas size:** Default to 16:9 widescreen:
  ```python
  from pptx import Presentation
  from pptx.util import Inches
  prs = Presentation()
  prs.slide_width = Inches(13.333)
  prs.slide_height = Inches(7.5)
  ```
- **Typography & Density:**
  - Slide title: `24–28pt` bold; section header: `16–18pt`; body text: `14–16pt` (never `<12pt` in body or `<10pt` in dense tables/captions).
  - Keep slides scannable: max 4–6 concise bullets per card/column; prefer 2-column cards, tables, or visual diagrams over walls of text.
- **Text Frame Hygiene:**
  - Always set `tf.word_wrap = True` and explicit margins (`margin_left`, `margin_right`, `margin_top`, `margin_bottom`).
  - Leave generous padding inside cards (`>= 0.2 in`) and bottom margin (`>= 0.4 in`) so text never overflows shape bounds.
- **Tables & Charts:**
  - Use explicit column widths summing cleanly to frame width, clear header shading, alternating row fills, and left/right cell alignment by type (numbers right, text left).
  - Never place shapes directly on top of another shape's text region without deliberate Z-order and padding.

## Visual Verification
```bash
uv run ../scripts/office_render.py "C:\abs\path\deck.pptx" --out "C:\abs\path\preview"
uv run ../scripts/office_verify.py "C:\abs\path\deck.pptx"
```
Inspect every rendered slide PNG via `read_file` to catch overlapping labels, overflowing text frames, clipped tables, or low-contrast colors.
