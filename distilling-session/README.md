# distilling-session Setup & Installation Guide

This guide explains the prerequisites and installation steps for `distilling-session`, a cross-agent skill that turns solved problems, debugging sessions, research, and workflows (primarily tech/infra/DevOps/software, also general topics) into durable Obsidian learning notes.

The companion agent instructions are in [`SKILL.md`](SKILL.md), with style/vault rules in [`references/writing-guide.md`](references/writing-guide.md) and standardized note formats in [`templates/note-templates.md`](templates/note-templates.md).

---

## 1. Prerequisites

### Required: `OBSIDIAN_VAULT_PATH` Environment Variable

Set `OBSIDIAN_VAULT_PATH` to the root folder of your local Obsidian vault so the skill stays portable across machines without hardcoded paths:

```powershell
# Windows (PowerShell, persistent User scope)
[Environment]::SetEnvironmentVariable("OBSIDIAN_VAULT_PATH", "<path-to-vault>", "User")
```

```bash
# macOS / Linux (add to ~/.zshrc or ~/.bashrc)
export OBSIDIAN_VAULT_PATH="<path-to-vault>"
```

Restart your terminal/agent after setting the variable so new sessions inherit it.

### Recommended Companion Skill: `obsidian-markdown`

Used for Obsidian Flavored Markdown syntax (`[[wikilinks]]`, callouts, YAML properties):

```bash
npx skills add obsidianmd/obsidian-skills@obsidian-markdown -g -y
```

---

## 2. Skill Contents

- [`SKILL.md`](SKILL.md) — Lean core workflow, vault safety rules, anti-rationalization checks, and approval gate (no silent writes).
- [`references/writing-guide.md`](references/writing-guide.md) — `OBSIDIAN_VAULT_PATH` resolution, note-type picker, natural Vietnamese terminology guide, Karpathy Wiki merge rules, verified/disambiguated wikilinks, daily note scaffolding, and secret redaction.
- [`templates/note-templates.md`](templates/note-templates.md) — 3 standardized templates (`Xử lý sự cố / Debug`, `Kiến thức & Nghiên cứu`, `Quy trình / Hướng dẫn thao tác`), daily/cross-link snippets, and a concise worked example.

---

## 3. Usage with AI Agents

```bash
# Antigravity (AGY)
cp -r distilling-session ~/.gemini/config/skills/

# Universal Agents (Codex / Claude Code / OpenCode)
cp -r distilling-session ~/.agents/skills/
```

Pair with the `Obsidian Learning & Worklog` section in the repository root [`AGENTS.md`](../AGENTS.md) so agents gently offer to distill non-trivial sessions without writing to your vault silently.
