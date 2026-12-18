# office-docs Setup & Installation Guide

This guide explains the prerequisites and environment setup for the `office-docs` cross-agent toolkit.

The companion agent instructions are in [`SKILL.md`](SKILL.md) (kept lean with format-specific guides in [`references/`](references/) and helper scripts in [`scripts/`](scripts/)).

---

## 1. Prerequisites

### Required: `uv` (Python Script & Dependency Runner)

All authoring, recalculation, rendering, and QA commands run via `uv run` with PEP 723 inline dependencies — **no manual `pip install` or global Python pollution is required**.

```powershell
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify installation:
```bash
uv --version
```

> `uv` automatically fetches per-script libraries on demand (`openpyxl`, `python-docx`, `python-pptx`, `reportlab`, `pypdf`, `pypdfium2`, `pillow`, `pandas`, `xlsxwriter`, `pdfplumber`).

---

### Required for Formula Recalculation & Visual Rendering (`scripts/office_render.py`)

`scripts/office_render.py` exports `.xlsx`/`.docx`/`.pptx` to PDF (and recalculates Excel formulas with `--recalc`), then rasterizes PDF pages to PNG via `pypdfium2`:

- **Windows:** Uses **Microsoft Office** (Excel / Word / PowerPoint COM automation) automatically if installed, or falls back to **LibreOffice** (`soffice`).
- **Linux / macOS:** Requires **LibreOffice** (`soffice`) on `PATH`:
  ```bash
  # Ubuntu / Debian
  sudo apt-get update && sudo apt-get install -y libreoffice

  # macOS (Homebrew)
  brew install --cask libreoffice
  ```

---

### Recommended Companion Tool: `anydoc`

Used for fast Markdown inspection of existing Office/PDF files before editing:

```bash
pip install firecrawl-anydoc
```

See [`../anydoc/README.md`](../anydoc/README.md) for full `anydoc` setup details.

---

## 2. Skill Contents

- [`SKILL.md`](SKILL.md) — Lean core workflow, tool matrix, and critical guardrails.
- **Format References:**
  - [`references/excel.md`](references/excel.md) — `openpyxl` / `pandas` / `xlsxwriter`, formulas, `--recalc`, hyperlink hygiene.
  - [`references/word.md`](references/word.md) — `python-docx`, page setup, Unicode/Vietnamese fonts, tables, headings.
  - [`references/pdf.md`](references/pdf.md) — `reportlab`, `pypdf`, `pdfplumber`, Unicode TrueType font registration.
  - [`references/slides.md`](references/slides.md) — `python-pptx`, 16:9 canvas layout, notes, charts.
- **Automation Scripts (PEP 723, run via `uv run`):**
  - [`scripts/office_render.py`](scripts/office_render.py) — Excel `--recalc` + Office/PDF to PNG visual render.
  - [`scripts/office_verify.py`](scripts/office_verify.py) — OOXML ZIP integrity, Excel formula errors (`#REF!`, `#DIV/0!`, etc.), uncached formulas, hyperlinks, and placeholder token QA.

---

## 3. Usage with AI Agents

```bash
# Antigravity (AGY)
cp -r office-docs ~/.gemini/config/skills/

# Universal Agents (Codex / Claude Code / OpenCode)
cp -r office-docs ~/.agents/skills/
```
