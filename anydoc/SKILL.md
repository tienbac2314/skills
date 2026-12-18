---
name: anydoc
description: Convert documents (Word doc/docx, PowerPoint ppt/pptx, Excel xls/xlsx/csv, OpenDocument odt/ods/odp, RTF, EPUB, and PDF) into clean GitHub-Flavored Markdown. Use when reading, inspecting, parsing, extracting, or summarizing office documents, slides, spreadsheets, or PDFs.
---

# Anydoc Document Conversion

`anydoc` converts office documents directly into GitHub-Flavored Markdown (GFM) with high fidelity and speed (Rust-backed).

## Capabilities & Formats
- **Word**: `.docx`, `.doc`, `.docm`
- **PowerPoint**: `.pptx`, `.ppt`, `.pptm`, `.pps`, `.pot`, `.ppsx`, `.ppsm`
- **Excel / Tabular**: `.xlsx`, `.xls`, `.xlsm`, `.xlsb`, `.csv`
- **OpenDocument**: `.odt`, `.ods`, `.odp`
- **E-Book & Rich Text**: `.epub`, `.rtf`
- **PDF**: `.pdf` (text-based native parsing; scanned/image-only PDFs support hosted OCR fallback)
- Format is detected from file bytes; pass `-f` / `--format` only for stdin or missing/wrong extensions.

## Usage

### 1. CLI (Recommended for fast file conversion)
Use `anydoc` from `PATH` (Python `firecrawl-anydoc` or npm `@firecrawl/anydoc`), or zero-install fallback `npx -y @firecrawl/anydoc` (Node 20+).

```bash
# Print markdown directly to stdout
anydoc document.docx

# Save large documents to a file and read selectively (avoid flooding context)
anydoc report.pdf -o output.md

# Read from stdin with explicit format
anydoc - --format csv < data.csv

# Extract embedded images/assets to directory (or skip extraction)
anydoc presentation.pptx -o slides.md --assets ./assets
anydoc presentation.pptx -o slides.md --no-extract-images

# Convert scanned PDF using Firecrawl hosted OCR
anydoc scanned.pdf -o scanned.md --ocr hosted
```

Exit codes: `0` success, `1` conversion error, `2` usage error, `3` PDF needs OCR.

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
- Scanned PDF pages exit with code `3` (CLI) or raise `NeedsOcrError` (Python).
- For scanned PDFs, pass `--ocr hosted` (CLI) or `ocr="hosted"` (Python).
- Keyless hosted OCR works out of the box via Firecrawl Parse. Set `FIRECRAWL_API_KEY` (or `--api-key` on npm CLI) for higher rate limits.
