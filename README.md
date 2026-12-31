# Agent Setup & Skills

Full new-machine setup for AI coding agents — compatible with **Antigravity (AGY)**, **Codex**, **OpenCode**, and **Claude Code**.

Includes global agent rules ([`AGENTS.md`](AGENTS.md), [`WRITING.md`](WRITING.md)), **10 custom skills**, companion external skills, CLI/MCP tool checklist, and one-shot bootstrap scripts ([`setup.ps1`](setup.ps1) / [`setup.sh`](setup.sh)).

---

## 1. Quick Start (New Machine Bootstrap)

### Automated Setup (Recommended)

```powershell
# Windows (PowerShell)
git clone https://github.com/tienbac2314/skills.git
cd skills
.\setup.ps1 -DryRun -VaultPath "<path-to-obsidian-vault>" -WithExternal   # preview
.\setup.ps1 -VaultPath "<path-to-obsidian-vault>" -WithExternal           # apply
```

```bash
# macOS / Linux
git clone https://github.com/tienbac2314/skills.git
cd skills
chmod +x setup.sh
./setup.sh --dry-run --vault-path "<path-to-obsidian-vault>" --with-external
./setup.sh --vault-path "<path-to-obsidian-vault>" --with-external
```

What the bootstrap script configures:
- Copies `AGENTS.md` and `WRITING.md` to `~/.gemini/config/` (AGY), `~/.codex/` (Codex), and `~/.config/opencode/` / `~/.claude/` when present.
- Copies all 10 custom skills to `~/.agents/skills/` and links them into `~/.gemini/config/skills/` (Windows junctions / Unix symlinks).
- Sets `OBSIDIAN_VAULT_PATH` (persistent User env var on Windows; shell rc export on macOS/Linux).
- With `-WithExternal` / `--with-external`, installs the companion external skills via `npx skills add`.

### Manual Setup (Compact)

```bash
TARGET=~/.agents/skills   # or ~/.gemini/config/skills for AGY
cp AGENTS.md WRITING.md ~/.codex/            # or ~/.gemini/config/
cp -r anydoc distilling-session enterprise-review-docs enterprise-write-docs \
      larp-worklog mermaid-cli office-docs review-docs windows-mcp write-docs "$TARGET/"
```

---

## 2. Global Agent Configuration (`AGENTS.md` & `WRITING.md`)

[`AGENTS.md`](AGENTS.md) defines 9 core sections enforced across clients:
1. **Think Before Coding** — State assumptions, surface tradeoffs, avoid unnecessary subagents.
2. **Simplicity First** — Minimum code required, zero speculation.
3. **Surgical Changes** — Touch only requested targets, preserve unrelated code.
4. **Goal-Driven Execution** — Verifiable goals, narrowest meaningful checks.
5. **Caveman Mode** — Concise replies without filler (auto-clarity for safety/irreversible steps).
6. **Vietnamese Conventional Commits** — Short imperative subject + abstract body in natural Vietnamese.
7. **Runtime Tools** — `CodeGraph` for code discovery (when `.codegraph/` exists) and `RTK` prefix for supported shell commands.
8. **Obsidian Learning & Worklog** — Uses `$OBSIDIAN_VAULT_PATH`; gentle 1-line offer after non-trivial sessions; never writes silently.
9. **Structured Reader Output** — Points to [`WRITING.md`](WRITING.md) for API audits, checklists, comparison tables, and TSV blocks.

| Client | Global Rules Path | Skills Discovery Path |
| :--- | :--- | :--- |
| **Antigravity (AGY)** | `~/.gemini/config/AGENTS.md` | `~/.gemini/config/skills/` |
| **Codex** | `~/.codex/AGENTS.md` | `~/.agents/skills/` (universal) |
| **OpenCode** | `~/.config/opencode/AGENTS.md` | `~/.agents/skills/` |
| **Claude Code** | `~/.claude/CLAUDE.md` | `~/.agents/skills/` |

---

## 3. Custom Skills Catalog (10 Skills)

| Category | Skill | Purpose | Guide / Key Files |
| :--- | :--- | :--- | :--- |
| **Knowledge & Worklog** | [`distilling-session`](distilling-session/SKILL.md) | Distill solved problems, debugging, research, or workflows into durable Obsidian notes (Karpathy Wiki merge-first, natural Vietnamese prose + English tech terms, `$OBSIDIAN_VAULT_PATH`). | [`README`](distilling-session/README.md), [`writing-guide`](distilling-session/references/writing-guide.md), [`note-templates`](distilling-session/templates/note-templates.md) |
| **Knowledge & Worklog** | [`larp-worklog`](larp-worklog/SKILL.md) | Turn brief dev notes, diffs, or chat snippets into structured Jira tasks, acceptance criteria, worklogs, and standups. | [`SKILL.md`](larp-worklog/SKILL.md) |
| **Docs (Standard)** | [`write-docs`](write-docs/SKILL.md) | Author BRD, SRS, PRD, HLD, LLD, API specs, ADRs, and concise 4-section incident/optimization reports in natural Vietnamese. | [`SKILL.md`](write-docs/SKILL.md) |
| **Docs (Standard)** | [`review-docs`](review-docs/SKILL.md) | Audit developer docs against source code (`file:line`), natural Vietnamese voice, glossary hygiene, and metric precision. | [`SKILL.md`](review-docs/SKILL.md) |
| **Docs (Enterprise)** | [`enterprise-write-docs`](enterprise-write-docs/SKILL.md) | Author formal enterprise banking/telecom specs (4-in-1 PTTKHT, 12-field UC Cards, 5D Business Rules, Data Scope RBAC, CSDL). | [`templates/`](enterprise-write-docs/templates/) |
| **Docs (Enterprise)** | [`enterprise-review-docs`](enterprise-review-docs/SKILL.md) | Strict compliance audit scorecard (out of 40) covering URD, SRS, HLD, LLD, CSDL, runbooks, and test matrices. | [`SKILL.md`](enterprise-review-docs/SKILL.md) |
| **Office & Diagrams** | [`office-docs`](office-docs/SKILL.md) | Create, edit, recalculate formulas, audit, and visually verify `.xlsx`, `.docx`, `.pptx`, `.pdf`, and `.csv` via `uv run`. | [`README`](office-docs/README.md), `office_render.py`, `office_verify.py` |
| **Office & Diagrams** | [`anydoc`](anydoc/SKILL.md) | Convert Office documents and PDFs into clean GitHub-Flavored Markdown (`firecrawl-anydoc`). | [`README`](anydoc/README.md) |
| **Office & Diagrams** | [`mermaid-cli`](mermaid-cli/SKILL.md) | Compile Mermaid diagrams to SVG/PNG/PDF via `mmdc` with Python direct SVG fallback and layout optimization guides. | [`README`](mermaid-cli/README.md), [`references/`](mermaid-cli/references/) |
| **Desktop Automation** | [`windows-mcp`](windows-mcp/SKILL.md) | Automate Windows 10/11 desktop GUI, UI Automation trees, screenshots, and `Windows-MCP` (`v0.9+`) setup/troubleshooting. | [`README`](windows-mcp/README.md) |

**Enterprise Templates (`enterprise-write-docs/templates/`):**
[`urd-srs`](enterprise-write-docs/templates/urd-srs-template.md) · [`hld`](enterprise-write-docs/templates/hld-template.md) · [`lld-api`](enterprise-write-docs/templates/lld-api-template.md) · [`csdl-db`](enterprise-write-docs/templates/csdl-db-template.md) · [`runbook-ops`](enterprise-write-docs/templates/runbook-ops-template.md) · [`testcase-matrix`](enterprise-write-docs/templates/testcase-matrix-template.md) · [`bien-ban-nghiem-thu`](enterprise-write-docs/templates/bien-ban-nghiem-thu-template.md)

---

## 4. Companion External Skills & Agent Plugins

Install externally maintained skills globally with `npx skills add`:

```bash
npx --yes skills add obsidianmd/obsidian-skills@obsidian-markdown -g -y
npx --yes skills add vercel-labs/skills@find-skills -g -y
npx --yes skills add mattpocock/skills@grill-me -g -y
npx --yes skills add mattpocock/skills@grill-with-docs -g -y
npx --yes skills add mattpocock/skills@handoff -g -y
```

Recommended plugins (enable in your agent's plugin manager / marketplace):
- **`superpowers`** — TDD, systematic debugging, brainstorming, planning, and `writing-skills`.
- **`ponytail`** — Anti-over-engineering review, debt ledger, and audit helpers.
- **`chrome-devtools`** — Browser debugging and DOM inspection.
- **`modern-web-guidance`** — Up-to-date web platform guidance.

---

## 5. CLI Tools & MCP Setup (New Machine Checklist)

| Tool | Used By | Install / Verify |
| :--- | :--- | :--- |
| **`uv`** | `office-docs`, `windows-mcp` | `irm https://astral.sh/uv/install.ps1 \| iex` (Windows) or `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| **Node.js / `npx`** | `skills`, `mermaid-cli`, `anydoc` | Node.js `>= 22.13` (`npx --version`) |
| **GitHub CLI (`gh`)** | PRs, releases, API checks | `winget install GitHub.cli` / `brew install gh` (`gh auth login`) |
| **`rtk`** | `AGENTS.md` §7 shell token reduction | Ensure `rtk` is on user `PATH` |
| **`codegraph`** | `AGENTS.md` §7 code discovery | Ensure `codegraph` CLI is on `PATH` |
| **`mmdc`** | `mermaid-cli` | `npm install -g @mermaid-js/mermaid-cli` (see [`mermaid-cli/README.md`](mermaid-cli/README.md)) |
| **`firecrawl-anydoc`** | `anydoc`, `office-docs` | `pip install firecrawl-anydoc` (see [`anydoc/README.md`](anydoc/README.md)) |
| **`windows-mcp`** | `windows-mcp` (Windows only) | `uv tool install --force --python 3.14 windows-mcp && windows-mcp install --force` (see [`windows-mcp/README.md`](windows-mcp/README.md)) |

Minimal portable `~/.gemini/config/mcp_config.json` (add `windows-mcp` from [`windows-mcp/README.md`](windows-mcp/README.md) if live GUI automation is needed):

```json
{
  "mcpServers": {
    "codegraph": {
      "command": "codegraph",
      "args": ["serve", "--mcp"]
    }
  }
}
```

---

## 6. Activating Skills in Chat

- `distilling-session` — Distill solved obstacles, vibefixes, or research into Obsidian notes (`$OBSIDIAN_VAULT_PATH`).
- `/write-docs` — Generate developer guides, API docs, architecture specs, or concise incident reports.
- `/review-docs <path>` — Audit documentation against source code and Vietnamese style rules.
- `/enterprise-write-docs` — Generate enterprise BA/architecture specs (BRD/URD/SRS/HLD/CSDL/Runbook/Acceptance).
- `/enterprise-review-docs <path>` — Audit enterprise specs against governance checklists and NFRs.
- `office-docs` — Create, edit, recalculate, or visually verify `.xlsx`, `.docx`, `.pptx`, `.pdf`, `.csv`.
- `anydoc` — Convert Office/PDF documents to Markdown.
- `mermaid-cli` — Export Mermaid diagrams to SVG/PNG/PDF.
- `larp-worklog` — Draft Jira tasks, worklogs, and standup bullets.
- `windows-mcp` — Automate Windows desktop UI or configure `Windows-MCP`.
