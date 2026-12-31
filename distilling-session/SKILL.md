---
name: distilling-session
description: Use when finishing a non-trivial problem-solving, debugging, research, or learning session (primarily tech/infra/DevOps/software, also general topics), or when asked to summarize, log, or save Obsidian learning notes from agent work to retain knowledge instead of forgetting solved problems.
---

# Distilling Session

Turn solved problems, research, or lessons learned (primarily infra, DevOps, and software engineering, also non-tech work or personal topics) into durable Obsidian notes you can re-read months later — never raw chat dumps or agent-only memory.

**Companion & Supporting Files:**
- Companion skill: `obsidian-markdown` (for `[[wikilinks]]`, callouts, YAML properties).
- Writing & vault guide: [references/writing-guide.md](references/writing-guide.md) (vault resolution, natural Vietnamese style, Karpathy merge, wikilink verification, daily note scaffold, secret redaction).
- Note templates: [templates/note-templates.md](templates/note-templates.md) (3 note types, daily worklog snippet, worked example).

## Vault & Safety

- **Vault env var:** Resolve target vault from `OBSIDIAN_VAULT_PATH` (`$env:OBSIDIAN_VAULT_PATH` / `$OBSIDIAN_VAULT_PATH`). If unset or missing, **STOP** and ask the user — never guess a path. Read `$OBSIDIAN_VAULT_PATH/99 System/AI Agent Guide.md` (if present) for taxonomy and safety rules.
- **Zero secrets:** Redact tokens, JWTs, passwords, API keys, client secrets, and private keys even if asked to keep them. Use placeholders (`<REDACTED_TOKEN>`, `$API_SECRET`) and warn if a secret appeared in chat/logs.
- **Language:** Natural Vietnamese prose + English technical terms (commands, flags, errors, identifiers stay exact). Follow the terminology table in `references/writing-guide.md` to avoid literal machine translations.
- **No destructive ops:** Never bulk-move, rename, or delete notes without explicit approval.

## Workflow

1. **Gather evidence.** Extract facts from session context or `git diff`/`git log`: exact symptom/question, root cause or key insight, fix/steps + verify commands, and rejected approaches. Never fabricate diffs; mark missing specifics explicitly.
2. **Choose note type & Karpathy merge target.** Pick Template 1 (Xử lý sự cố), Template 2 (Kiến thức & Nghiên cứu), or Template 3 (Quy trình) from `templates/note-templates.md`. Scan existing `.md` notes in the matching domain folder (`02 Work & Tech/`, `03 Personal/`, etc.) and **merge** (`## YYYY-MM-DD: <Tiêu đề>`) before creating a new topic note.
3. **Draft from template.** Follow `templates/note-templates.md` in natural Vietnamese prose + English tech terms. For Template 1, focus on Section 1 (`Vấn đề & Cách xử lý`) and lead directly into Section 2 (`Bản chất cơ chế`), then Section 3 (`Hướng đã loại trừ & Lưu ý`).
4. **Verify wikilinks.** Confirm every `.md` target exists in the vault before adding `[[Note Name]]`. Disambiguate duplicate basenames with full vault-relative path + alias (`[[Folder/Note|Label]]`). Never invent links or use relative markdown links.
5. **Daily worklog & approval gate.** Append a 1-line bullet + section wikilink under `# Daily Notes` in `01 Daily/YYYY-MM-DD.md` (scaffold from `99 System/Templates/Daily Note.md` if missing, replacing `<% tp.file.title %>` and adding `journal-*` frontmatter; no blank `- [ ] `). **No silent writes:** show a 3-line preview and wait for confirmation before writing.

## Rationalization Table

| Excuse | Reality |
| --- | --- |
| "Merging clutters clean conceptual notes" | Karpathy Wiki compounds knowledge in place. Append a dated `## YYYY-MM-DD:` section; never spawn `Debug - ...` duplicates. |
| "User is rushed, just dump chat/diff" | Raw dumps rot fast. Distill concise structured note using the matching template. |
| "User asked to keep token/secret" | Vaults sync across devices. Redact unconditionally and use env-var placeholders. |
| "1-line fix needs only a cheat-sheet table" | Still lead `Vấn đề & Cách xử lý` into `Bản chất cơ chế`. |
| "Guess the vault path when env var is unset" | Multi-machine setup. Stop and ask user to set `OBSIDIAN_VAULT_PATH`. |
| "Assume `[[Topic]]` exists" | Verify `.md` exists in vault first. Hallucinated links break the graph. |

## Red Flags - STOP

- Hardcoding a machine path instead of reading `OBSIDIAN_VAULT_PATH`
- Writing to the vault silently before user confirms
- Creating `Debug - ...` when a matching topic note exists
- Using literal translated headings (`Obstacle & Fix`, `Ngõ cụt & Trade-offs`) or full-English prose
- Raw token/secret/password, unverified `[[wikilink]]`, or literal `<% tp.file.title %>` left in draft
