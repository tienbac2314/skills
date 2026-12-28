# Agent Skills (`skills`)

Agent skills for authoring, auditing, and iteratively refining technical documentation across software projects.

Compatible with **Antigravity (AGY)**, **Codex**, **Claude Code**, **OpenCode**, and agentic coding workflows supporting `SKILL.md` and `AGENTS.md` specifications.

Includes global agent rules and Vietnamese commit style conventions in [`AGENTS.md`](AGENTS.md).

---

## Two Distinct Documentation Tracks

The repository provides two specialized, cleanly differentiated documentation tracks plus utility skills:

```
┌────────────────────────────────────────┐   ┌────────────────────────────────────────┐
│     Track 1: Standard & Technical      │   │     Track 2: Enterprise 4-in-1 Gov     │
│    `write-docs`  &  `review-docs`      │   │`enterprise-write-docs` & `*-review`    │
├────────────────────────────────────────┤   ├────────────────────────────────────────┤
│ • Audience: Devs, Tech Leads, BA, PM   │   │ • Audience: Executives, POs, UAT       │
│ • Focus: BRD, SRS, PRD, HLD, LLD,      │   │ • Focus: 4-in-1 Unified Spec (PTTKHT), │
│   API contracts, ADRs, Incident/Opt    │   │   12-field UC Cards, 5D Business Rules,│
│   reports, Vietnamese terminology      │   │   Data Scope RBAC, Field Encryption,   │
│ • Principles: Natural Vietnamese,      │   │   Runbooks, Legal Acceptance Minutes   │
│   byte-exact symbols, 1-3 paras,       │   │ • Principles: Formal sign-off, RTM,    │
│   progressive disclosure, zero AI fluff│   │   audit columns, non-negotiable checks │
└────────────────────────────────────────┘   └────────────────────────────────────────┘
```

---

## Skills Catalog

| Skill | Track | Primary Purpose | Key Artifacts |
| :--- | :--- | :--- | :--- |
| [`write-docs`](write-docs/SKILL.md) | **Standard & Technical** | Universal authoring guide for software projects: Business Analysis, Architecture specs, and concise incident/optimization reports. | Natural Vietnamese terminology rules, 4-section concise reports (`Vấn đề / Giải pháp / Phương pháp / Kết luận`), BRD, SRS, PRD, HLD, LLD, API specs, ADRs. |
| [`review-docs`](review-docs/SKILL.md) | **Standard & Technical** | Dual-lens evaluation loop auditing style/voice, technical accuracy against source code, and Vietnamese report rigor. | Code alignment (`file:line`), natural Vietnamese checks, compact glossary validation, RSS vs heap distinction, triage decision gate. |
| [`enterprise-write-docs`](enterprise-write-docs/SKILL.md) | **Enterprise BA & Gov** | Author high-governance specifications for enterprise banking, telecommunications, and mission-critical systems. | 4-in-1 Unified Spec (PTTKHT), 12-field Use Case Cards, 5D Business Rules (BR-xxx), Data Scope RBAC, Field encryption, CSDL tables. |
| [`enterprise-review-docs`](enterprise-review-docs/SKILL.md) | **Enterprise BA & Gov** | Strict compliance audit enforcing enterprise governance, quantified NFRs, CSDL audit columns, and operational runbook dependency order. | Scorecard out of 40, audit checklists for URD, SRS, HLD, LLD, CSDL, HDVH, and Test Matrices. |
| [`mermaid-cli`](mermaid-cli/SKILL.md) | **Diagram Compilation** | Generate, compile, or export Mermaid diagrams to SVG, PNG, or PDF static assets, or process markdown blocks via CLI. | [`mmdc`](mermaid-cli/README.md) CLI wrapper, direct Python SVG fallback, layout optimization references. |
| [`anydoc`](anydoc/SKILL.md) | **Document Parsing** | Convert Office documents (`.docx`, `.pptx`, `.xlsx`, `.csv`, `.odt`/`.ods`/`.odp`, `.rtf`, `.epub`) and PDFs to clean GitHub-Flavored Markdown. | [`firecrawl-anydoc`](anydoc/README.md) CLI & Python API, asset extraction, optional hosted OCR. |
| [`office-docs`](office-docs/SKILL.md) | **Office Authoring & QA** | Create, edit, format, recalculate formulas, audit, and visually verify `.docx`, `.xlsx`, `.pptx`, `.pdf`, and `.csv` files. | [`uv`-based](office-docs/README.md) zero-install workflow, format references, `office_render.py`, `office_verify.py`. |
| [`larp-worklog`](larp-worklog/SKILL.md) | **Worklog & Jira** | Craft structured Jira tasks, subtasks, acceptance criteria, daily worklogs, and standup summaries from minimal dev crumbs. | Interview protocol, technical impact synthesis, Jira ticket & timesheet templates. |
| [`windows-mcp`](windows-mcp/SKILL.md) | **Windows Desktop Automation** | Automate Windows 10/11 desktop GUI, UI Automation trees, screenshots, and native apps via `Windows-MCP` (`v0.9+`). | [`windows-mcp`](windows-mcp/README.md) setup & upgrade guide (Python 3.14+, `uv`, Session 1 service), 21-tool map, troubleshooting. |

---

## Track 1: Standard & Technical Documentation (`write-docs` / `review-docs`)

High-clarity technical and business analysis documentation standards:
- **Natural Vietnamese Terminology**: Use natural Vietnamese equivalents (`dữ liệu kiểm thử`, `dữ liệu còn tồn`, `mức trước kiểm thử`, `kiểm tra luồng cơ bản`, `chạy đồng thời`), preserving byte-exact source identifiers and user-approved terms (`budget`, `duration`).
- **Compact Glossary & Metric Precision**: Unfamiliar abbreviations explained on first use; single compact glossary table with one term per row; RSS distinguished from Java heap with PID continuity and units.
- **Concise Incident & Optimization Reports**: Standardized 4-section structure (`Vấn đề`, `Giải pháp`, `Phương pháp kiểm thử`, `Kết luận`), separating historical measured runs from future configuration examples.
- **Progressive Disclosure**: High-level context first, standard path, then deep architectural details, edge cases, and recovery.
- **High-Density Scannability & Active Voice**: 1 to 3 sentences per paragraph, tables over prose, zero AI filler words.

---

## Track 2: Enterprise Templates (`enterprise-write-docs/templates/`)

Modular markdown blueprints ready for enterprise project execution:

- [`urd-srs-template.md`](enterprise-write-docs/templates/urd-srs-template.md): URD / SRS specification featuring the 12-field Use Case Card, 5-dimension Business Rules Catalog (`BR-SCP`, `BR-WF`, `BR-CALC`, `BR-SEC`, `BR-INT`), Data Scope RBAC model, and quantified NFRs.
- [`hld-template.md`](enterprise-write-docs/templates/hld-template.md): High-Level Design specifying multi-tier topology (Ingress, Microservices, Broker, Persistence), Active-Active / Active-Standby clustering, Data Scope RBAC Model, 7-Step Request Journey & 4 Maintenance Invariants, and Server/Service KPI tables.
- [`lld-api-template.md`](enterprise-write-docs/templates/lld-api-template.md): Low-Level Design and tabular API contracts (Request/Response headers, query/body params with M/O flags, validation, curl, success 200/201 and error 400/401/403/500 JSON schemas).
- [`csdl-db-template.md`](enterprise-write-docs/templates/csdl-db-template.md): Database design and data dictionary featuring 4-group Table Classification (Custom, Extended, Baseline, Eliminated), Field-Level Sensitive Data Encryption (AES-256-GCM + HMAC-SHA256 Blind Index), mandatory audit columns, and capacity scaling thresholds.
- [`runbook-ops-template.md`](enterprise-write-docs/templates/runbook-ops-template.md): Operations runbook with dependency-ordered startup/shutdown sequence, daily inspection checklist, and standardized troubleshooting matrix (`Symptom -> Root Cause -> Workaround -> Permanent Fix`).
- [`testcase-matrix-template.md`](enterprise-write-docs/templates/testcase-matrix-template.md): Test Traceability Matrix (RTM), multi-browser compatibility matrix (Edge, Chrome, Firefox), 3 execution rounds (L1/L2/L3), 7 enterprise testing levels, and non-negotiable passing invariants.
- [`bien-ban-nghiem-thu-template.md`](enterprise-write-docs/templates/bien-ban-nghiem-thu-template.md): Formal legally-binding System Acceptance & Pilot Operations Minutes (`BBKT & VHT`) with committee sign-off, quantitative execution statistics, defect tracking, and user survey evaluation.

---

## Utility Skills & Prerequisites

### Diagram Generation (`mermaid-cli`)
- [`mermaid-cli`](mermaid-cli/SKILL.md): Agent skill for converting Mermaid text diagrams and embedded markdown blocks into SVG, PNG, or PDF images using `mmdc` (plus direct Python SVG fallback in [`references/direct-svg-generation.md`](mermaid-cli/references/direct-svg-generation.md)).
- **Prerequisite**: Node.js >= 22.13 + `@mermaid-js/mermaid-cli` (global install or `npx`), plus optional Python 3 for direct SVG fallback.
  ```bash
  npm install -g @mermaid-js/mermaid-cli
  ```
  See [`mermaid-cli/README.md`](mermaid-cli/README.md) for full setup instructions (global install, zero-install `npx`, Linux library dependencies, and Puppeteer container sandbox flags).

### Fast Document-to-Markdown Conversion (`anydoc`)
- [`anydoc`](anydoc/SKILL.md): Fast Rust-backed conversion of Word, PowerPoint, Excel, OpenDocument, RTF, EPUB, and PDF files into GitHub-Flavored Markdown.
- **Prerequisite**: Python >= 3.10 + `firecrawl-anydoc`, **or** Node.js >= 20 (`npx -y @firecrawl/anydoc` zero-install). Optional `FIRECRAWL_API_KEY` for higher hosted OCR rate limits on scanned PDFs.
  ```bash
  pip install firecrawl-anydoc
  # or zero-install via Node:
  npx -y @firecrawl/anydoc report.docx
  ```
  See [`anydoc/README.md`](anydoc/README.md) for `pip`/`uv`/`npx` install options and OCR configuration.

### Office Authoring, Recalculation & Visual QA (`office-docs`)
- [`office-docs`](office-docs/SKILL.md): Cross-agent toolkit for authoring, editing, recalculating formulas, structural auditing, and PNG visual review of `.xlsx`, `.docx`, `.pptx`, `.pdf`, and `.csv`.
- **Prerequisites**:
  - **Required**: [`uv`](https://docs.astral.sh/uv/) (auto-installs PEP 723 Python libraries on demand: `openpyxl`, `python-docx`, `python-pptx`, `reportlab`, `pypdf`, `pypdfium2`, `pillow`, `pandas`, `xlsxwriter`, `pdfplumber`).
  - **For `--recalc` & PNG render (`scripts/office_render.py`)**: Microsoft Office (COM) on Windows, or LibreOffice (`soffice`) on Linux/macOS/Windows.
  - **Recommended**: `anydoc` (`firecrawl-anydoc`) for fast initial file inspection.
  See [`office-docs/README.md`](office-docs/README.md) for full setup instructions.

### Jira & Worklog Crafting (`larp-worklog`)
- [`larp-worklog`](larp-worklog/SKILL.md): Turn brief dev notes, diffs, or chat snippets into structured Jira tickets, acceptance criteria, worklog splits, and standup bullets.
- **Prerequisite**: None (pure prompt/workflow skill; optional browser automation tools if filling Jira UI directly).

### Windows Desktop Automation (`windows-mcp`)
- [`windows-mcp`](windows-mcp/SKILL.md): Operate Windows 10/11 desktop GUI, capture screenshots/UI trees, and install, upgrade, or troubleshoot `CursorTouch/Windows-MCP` (`v0.9+`).
- **Prerequisites**: Windows 10/11, [`uv`](https://docs.astral.sh/uv/), and Python 3.14+ (auto-fetched by `uv`).
  ```powershell
  uv tool install --force --python 3.14 windows-mcp
  windows-mcp install --force
  ```
  See [`windows-mcp/README.md`](windows-mcp/README.md) for AGY (`~/.gemini/config/mcp_config.json`), Gemini CLI, Claude Code, Codex, Claude Desktop, and security configuration.

---

## Installation & Usage

### 1. Antigravity (AGY) & Universal Agents
Install skills globally to `~/.gemini/config/skills/` (Antigravity) or `~/.agents/skills/` (Codex / Claude Code / OpenCode), and copy [`AGENTS.md`](AGENTS.md) to your agent global rules path (`~/.gemini/config/AGENTS.md`, `~/.codex/AGENTS.md`, `~/.config/opencode/AGENTS.md`, or `~/.claude/CLAUDE.md`):
```bash
TARGET=~/.gemini/config/skills  # or ~/.agents/skills

# Global agent rules
cp AGENTS.md ~/.gemini/config/AGENTS.md  # or ~/.codex/AGENTS.md, ~/.config/opencode/AGENTS.md

# Developer documentation skills
cp -r write-docs review-docs "$TARGET/"

# Enterprise BA & Architecture skills
cp -r enterprise-write-docs enterprise-review-docs "$TARGET/"

# Utility skills
cp -r mermaid-cli anydoc office-docs larp-worklog windows-mcp "$TARGET/"
```

### 2. Activating in Chat
- `/write-docs` - Generate developer guides, API references, architecture docs, or engineering deep-dives.
- `/review-docs <path>` - Audit developer documentation against repository source code.
- `/enterprise-write-docs` - Generate enterprise BA specs (BRD/URD/SRS/HLD/CSDL/Runbook/Acceptance).
- `/enterprise-review-docs <path>` - Audit enterprise specs against governance checklists and quantified NFRs.
- `mermaid-cli` - Triggered when exporting or rendering diagrams to files.
- `anydoc` - Triggered when converting Office/PDF documents to Markdown.
- `office-docs` - Triggered when creating, editing, recalculating, or visually auditing Office/PDF files.
- `larp-worklog` - Triggered when drafting Jira tasks, worklogs, or standups.
- `windows-mcp` - Triggered when automating Windows desktop UI or installing/configuring/troubleshooting Windows-MCP.
