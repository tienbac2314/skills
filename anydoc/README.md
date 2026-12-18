# anydoc Setup & Installation Guide

This guide explains how to install [`firecrawl/anydoc`](https://github.com/firecrawl/anydoc) (`anydoc`) for users and agent environments.

The companion agent instructions are in [`SKILL.md`](SKILL.md) (runtime CLI & Python usage stays lean in `SKILL.md`, while this README documents prerequisites and installation).

---

## 1. Prerequisites

Choose either the **Python** or **Node.js** distribution (both ship the same fast Rust engine):

- **Python option:** Python 3.10+ (`pip` or `uv`).
- **Node.js option:** Node.js 20+ (`npx` zero-install or `npm`).

---

## 2. Installation Options

### Option A: Python (`pip` — CLI + Python API)

Installs both the `anydoc` CLI command on `PATH` and the `anydoc` Python module:

```bash
pip install firecrawl-anydoc
```

### Option B: Python via `uv` (Isolated CLI Tool)

```bash
# Install `anydoc` CLI globally without polluting system Python
uv tool install firecrawl-anydoc

# Or install into a project environment for Python API usage
uv pip install firecrawl-anydoc
```

### Option C: Node.js (`npx` Zero-Install or Global `npm`)

```bash
# Zero-install execution (downloads prebuilt binary on first run)
npx -y @firecrawl/anydoc report.docx

# Or install globally on PATH
npm install -g @firecrawl/anydoc
```

### Verify Installation

```bash
anydoc --help
python -c "import anydoc; print(anydoc.__name__)"   # if using Python package
```

---

## 3. Optional OCR Configuration

- Native Office documents (`.docx`, `.doc`, `.docm`, `.pptx`, `.ppt`, `.pptm`, `.pps`, `.pot`, `.ppsx`, `.ppsm`, `.xlsx`, `.xls`, `.xlsm`, `.xlsb`, `.csv`, `.odt`, `.ods`, `.odp`, `.rtf`, `.epub`) and text-based PDFs parse **100% locally** without network calls.
- Scanned/image-only PDFs exit with code `3` (CLI) or raise `NeedsOcrError` (Python). Rerun with `--ocr hosted` / `ocr="hosted"` to use Firecrawl Parse. Keyless usage works out of the box; set `FIRECRAWL_API_KEY` for higher rate limits:

```bash
export FIRECRAWL_API_KEY="fc-..."
```

---

## 4. Usage with AI Agents

Install the skill directory into your agent skills root:

```bash
# Antigravity (AGY)
cp -r anydoc ~/.gemini/config/skills/

# Universal Agents (Codex / Claude Code / OpenCode)
cp -r anydoc ~/.agents/skills/
```
