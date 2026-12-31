# Agent Setup & Skills

Personal new-machine setup for AI coding agents (**Antigravity**, **Codex**, **OpenCode**, **Claude Code**): global rules, 10 custom skills, and one-shot bootstrap scripts.

## Quick Start

```powershell
# Windows (PowerShell)
git clone https://github.com/tienbac2314/skills.git && cd skills
.\setup.ps1 -VaultPath "<path-to-obsidian-vault>" -WithExternal
```

```bash
# macOS / Linux
git clone https://github.com/tienbac2314/skills.git && cd skills
chmod +x setup.sh && ./setup.sh --vault-path "<path-to-obsidian-vault>" --with-external
```

See [`docs/setup.md`](docs/setup.md) for dry-run flags, manual install, client config paths, external skills, plugins, CLI tools, and `mcp_config.json`.

## Skills

| Skill | Category | Purpose | Docs |
| :--- | :--- | :--- | :--- |
| [`distilling-session`](distilling-session/SKILL.md) | Knowledge | Distill solved problems/research into Obsidian (`$OBSIDIAN_VAULT_PATH`, Karpathy Wiki merge). | [`README`](distilling-session/README.md) |
| [`larp-worklog`](larp-worklog/SKILL.md) | Worklog | Draft Jira tasks, acceptance criteria, worklogs, and standups. | [`SKILL.md`](larp-worklog/SKILL.md) |
| [`write-docs`](write-docs/SKILL.md) | Docs | Write dev specs, API docs, ADRs, and concise incident reports. | [`SKILL.md`](write-docs/SKILL.md) |
| [`review-docs`](review-docs/SKILL.md) | Docs | Audit dev docs against source code and Vietnamese style rules. | [`SKILL.md`](review-docs/SKILL.md) |
| [`enterprise-write-docs`](enterprise-write-docs/SKILL.md) | Enterprise Docs | Author formal URD/SRS/HLD/LLD/CSDL/Runbook/Acceptance specs. | [`templates/`](enterprise-write-docs/templates/) |
| [`enterprise-review-docs`](enterprise-review-docs/SKILL.md) | Enterprise Docs | Compliance scorecard audit for enterprise BA & architecture specs. | [`SKILL.md`](enterprise-review-docs/SKILL.md) |
| [`office-docs`](office-docs/SKILL.md) | Office | Create, edit, recalc, audit, and visually verify `.xlsx`/`.docx`/`.pptx`/`.pdf`. | [`README`](office-docs/README.md) |
| [`anydoc`](anydoc/SKILL.md) | Parsing | Convert Office/PDF files to clean Markdown (`firecrawl-anydoc`). | [`README`](anydoc/README.md) |
| [`mermaid-cli`](mermaid-cli/SKILL.md) | Diagrams | Render Mermaid diagrams to SVG/PNG/PDF via `mmdc` or Python fallback. | [`README`](mermaid-cli/README.md) |
| [`windows-mcp`](windows-mcp/SKILL.md) | Automation | Automate Windows 10/11 GUI and manage `Windows-MCP` (`v0.9+`). | [`README`](windows-mcp/README.md) |

## Core Files

- [`AGENTS.md`](AGENTS.md) — Global coding, commit, Caveman Mode, runtime tool, and Obsidian rules.
- [`WRITING.md`](WRITING.md) — API audit, comparison table, and TSV output guide.
- [`setup.ps1`](setup.ps1) / [`setup.sh`](setup.sh) — Cross-platform bootstrap scripts.
- [`docs/setup.md`](docs/setup.md) — Detailed new-machine setup, external skills, CLI tools, and MCP guide.
