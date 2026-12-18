# anydoc Setup & Installation Guide

This guide explains how to install `firecrawl-anydoc` (`anydoc`) for users and agent environments.

The companion agent instructions are in [`SKILL.md`](SKILL.md) (runtime CLI & Python usage stays lean in `SKILL.md`, while this README documents prerequisites and installation).

---

## 1. Prerequisites

- **Python**: 3.10 or higher.
- **pip** or **uv** (`uv tool install` / `uv pip install`).

---

## 2. Installation Options

### Option A: `pip` (CLI + Python API)

Installs both the `anydoc` CLI command on `PATH` and the `anydoc` Python module:

```bash
pip install firecrawl-anydoc
```

### Option B: `uv` (Isolated CLI Tool)

```bash
# Install `anydoc` CLI globally without polluting system Python
uv tool install firecrawl-anydoc

# Or install into a project environment for Python API usage
uv pip install firecrawl-anydoc
```

### Verify Installation

```bash
anydoc --help
python -c "import anydoc; print(anydoc.__name__)"
```

---

## 3. Optional OCR Configuration

- Native Office documents (`.docx`, `.doc`, `.pptx`, `.ppt`, `.xlsx`, `.xls`, `.csv`, `.odt`, `.ods`, `.odp`, `.rtf`, `.epub`) and text-based PDFs parse **100% locally** without network calls.
- Scanned/image-only PDFs support Firecrawl hosted OCR (`--ocr hosted` / `ocr="hosted"`). Keyless usage works out of the box; set `FIRECRAWL_API_KEY` for higher rate limits:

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
