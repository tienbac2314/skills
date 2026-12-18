---
name: anydoc
description: Convert documents (Word doc/docx, PowerPoint ppt/pptx, Excel xls/xlsx/csv, OpenDocument odt/ods/odp, RTF, EPUB, and PDF) into clean GitHub-Flavored Markdown. Use when reading, inspecting, parsing, extracting, or summarizing office documents, slides, spreadsheets, or PDFs.
---

# Anydoc Document Conversion

`anydoc` converts office documents directly into GitHub-Flavored Markdown (GFM) with high fidelity and speed (Rust-backed).

## Capabilities & Formats
- **Word**: `.docx`, `.doc`
- **PowerPoint**: `.pptx`, `.ppt`
- **Excel / Tabular**: `.xlsx`, `.xls`, `.csv`
- **OpenDocument**: `.odt`, `.ods`, `.odp`
- **E-Book & Rich Text**: `.epub`, `.rtf`
- **PDF**: `.pdf` (text-based native parsing; scanned/image-only PDFs support hosted OCR fallback)

## Usage

### 1. CLI (Recommended for fast file conversion)
Command `anydoc` is available on the system PATH.

```bash
# Print markdown directly to stdout
anydoc document.docx

# Save markdown to file
anydoc report.pdf -o output.md

# Extract embedded images and assets to directory
anydoc presentation.pptx -o slides.md --assets ./assets

# Convert scanned PDF using Firecrawl hosted OCR
anydoc scanned.pdf -o scanned.md --ocr hosted
```

### 2. Python API
Package `firecrawl-anydoc` is installed and imported as `anydoc`.

```python
import anydoc

# Convert file directly to markdown string
markdown = anydoc.to_markdown("path/to/document.docx")

# Convert with OCR fallback for scanned PDFs
markdown = anydoc.to_markdown("path/to/scanned.pdf", ocr="hosted")

# Convert in-memory bytes
with open("sheet.xlsx", "rb") as f:
    data = f.read()
markdown = anydoc.to_markdown_bytes(data)

# Document model & asset extraction
doc = anydoc.to_document(data, format="xlsx")
for asset in doc.assets:
    # asset.media_type, asset.id, asset.bytes
    pass
```

### OCR Configuration
- Native documents parse locally without external network calls.
- Scanned PDF pages raise `NeedsOcrError`.
- For scanned PDFs, pass `--ocr hosted` (CLI) or `ocr="hosted"` (Python).
- Keyless hosted OCR works out of the box via Firecrawl Parse. Set `FIRECRAWL_API_KEY` for higher rate limits.
