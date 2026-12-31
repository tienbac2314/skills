# Full Setup Guide (New Machine)

Detailed setup reference for [`AGENTS.md`](../AGENTS.md), [`WRITING.md`](../WRITING.md), the 10 custom skills, companion external skills, CLI tools, and MCP configuration.

## 1. Bootstrap Script Options

### Windows (`setup.ps1`)
```powershell
.\setup.ps1 -DryRun -VaultPath "<path-to-obsidian-vault>" -WithExternal
.\setup.ps1 -VaultPath "<path-to-obsidian-vault>" -WithExternal
```
- `-VaultPath <path>`: Sets persistent User env var `OBSIDIAN_VAULT_PATH`.
- `-WithExternal`: Installs companion external skills via `npx skills add -g -y`.
- `-IncludeOpenCode` / `-IncludeClaude`: Force-copies rules even if those directories do not exist yet.
- `-DryRun`: Prints every action without modifying files or environment variables.

### macOS / Linux (`setup.sh`)
```bash
chmod +x setup.sh
./setup.sh --dry-run --vault-path "<path-to-obsidian-vault>" --with-external
./setup.sh --vault-path "<path-to-obsidian-vault>" --with-external
```
- `--vault-path <path>`: Appends `export OBSIDIAN_VAULT_PATH="..."` to `~/.zshrc` or `~/.bashrc` if missing.
- `--with-external`: Installs companion external skills via `npx skills add -g -y`.
- `--dry-run`: Previews actions without modifying files.

### Manual Installation
```bash
TARGET=~/.agents/skills   # or ~/.gemini/config/skills for AGY
cp AGENTS.md WRITING.md ~/.codex/            # or ~/.gemini/config/
cp -r anydoc distilling-session enterprise-review-docs enterprise-write-docs \
      larp-worklog mermaid-cli office-docs review-docs windows-mcp write-docs "$TARGET/"
```

## 2. Global Rules & Client Paths

[`AGENTS.md`](../AGENTS.md) covers 9 sections: Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution, Caveman Mode, Vietnamese Conventional Commits, Runtime Tools (`CodeGraph` + `RTK`), Obsidian Learning & Worklog (`$OBSIDIAN_VAULT_PATH`), and Structured Reader Output ([`WRITING.md`](../WRITING.md)).

| Client | Global Rules Path | Skills Discovery Path |
| :--- | :--- | :--- |
| **Antigravity (AGY)** | `~/.gemini/config/AGENTS.md` | `~/.gemini/config/skills/` |
| **Codex** | `~/.codex/AGENTS.md` | `~/.agents/skills/` (universal) |
| **OpenCode** | `~/.config/opencode/AGENTS.md` | `~/.agents/skills/` |
| **Claude Code** | `~/.claude/CLAUDE.md` | `~/.agents/skills/` |

## 3. Companion External Skills & Agent Plugins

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

## 4. CLI Tools & MCP Setup

| Tool | Used By | Install / Verify |
| :--- | :--- | :--- |
| **`uv`** | `office-docs`, `windows-mcp` | `irm https://astral.sh/uv/install.ps1 \| iex` (Windows) or `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| **Node.js / `npx`** | `skills`, `mermaid-cli`, `anydoc` | Node.js `>= 22.13` (`npx --version`) |
| **GitHub CLI (`gh`)** | PRs, releases, API checks | `winget install GitHub.cli` / `brew install gh` (`gh auth login`) |
| **`rtk`** | `AGENTS.md` §7 shell token reduction | Ensure `rtk` is on user `PATH` |
| **`codegraph`** | `AGENTS.md` §7 code discovery | Ensure `codegraph` CLI is on `PATH` |
| **`mmdc`** | `mermaid-cli` | `npm install -g @mermaid-js/mermaid-cli` (see [`mermaid-cli/README.md`](../mermaid-cli/README.md)) |
| **`firecrawl-anydoc`** | `anydoc`, `office-docs` | `pip install firecrawl-anydoc` (see [`anydoc/README.md`](../anydoc/README.md)) |
| **`windows-mcp`** | `windows-mcp` (Windows only) | `uv tool install --force --python 3.14 windows-mcp && windows-mcp install --force` (see [`windows-mcp/README.md`](../windows-mcp/README.md)) |

Minimal portable `~/.gemini/config/mcp_config.json` (add `windows-mcp` from [`windows-mcp/README.md`](../windows-mcp/README.md) if live GUI automation is needed):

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

## 5. Activating Skills & Enterprise Templates

- `distilling-session` — Distill solved obstacles, vibefixes, or research into Obsidian notes (`$OBSIDIAN_VAULT_PATH`).
- `/write-docs` — Developer guides, API docs, architecture specs, and concise incident reports.
- `/review-docs <path>` — Audit docs against source code and Vietnamese style rules.
- `/enterprise-write-docs` — Enterprise BA/architecture specs (BRD/URD/SRS/HLD/CSDL/Runbook/Acceptance).
- `/enterprise-review-docs <path>` — Enterprise governance checklist and NFR audit.
- `office-docs` — Create, edit, recalculate, or visually verify `.xlsx`, `.docx`, `.pptx`, `.pdf`, `.csv`.
- `anydoc` — Convert Office/PDF documents to Markdown.
- `mermaid-cli` — Export Mermaid diagrams to SVG/PNG/PDF.
- `larp-worklog` — Draft Jira tasks, worklogs, and standup bullets.
- `windows-mcp` — Automate Windows desktop UI or configure `Windows-MCP`.

**Enterprise Templates (`enterprise-write-docs/templates/`):**
[`urd-srs`](../enterprise-write-docs/templates/urd-srs-template.md) · [`hld`](../enterprise-write-docs/templates/hld-template.md) · [`lld-api`](../enterprise-write-docs/templates/lld-api-template.md) · [`csdl-db`](../enterprise-write-docs/templates/csdl-db-template.md) · [`runbook-ops`](../enterprise-write-docs/templates/runbook-ops-template.md) · [`testcase-matrix`](../enterprise-write-docs/templates/testcase-matrix-template.md) · [`bien-ban-nghiem-thu`](../enterprise-write-docs/templates/bien-ban-nghiem-thu-template.md)
