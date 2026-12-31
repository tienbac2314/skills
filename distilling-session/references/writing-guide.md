# Writing Guide — Distilling Session

## Contents
- [1. Resolve Vault Path (`OBSIDIAN_VAULT_PATH`)](#1-resolve-vault-path-obsidian_vault_path)
- [2. Chọn loại ghi chú](#2-chọn-loại-ghi-chú)
- [3. Văn phong tiếng Việt tự nhiên](#3-văn-phong-tiếng-việt-tự-nhiên)
- [4. Karpathy Wiki Merge Rules](#4-karpathy-wiki-merge-rules)
- [5. Verified Wikilinks & Disambiguation](#5-verified-wikilinks--disambiguation)
- [6. Daily Worklog Scaffolding & Safety](#6-daily-worklog-scaffolding--safety)

## 1. Resolve Vault Path (`OBSIDIAN_VAULT_PATH`)

- Read vault root from `OBSIDIAN_VAULT_PATH`:
  - PowerShell: `$env:OBSIDIAN_VAULT_PATH` (also check User scope `[Environment]::GetEnvironmentVariable("OBSIDIAN_VAULT_PATH", "User")` if current shell has not reloaded).
  - POSIX shell: `$OBSIDIAN_VAULT_PATH`.
- If `OBSIDIAN_VAULT_PATH` is unset or the directory does not exist: **STOP**, ask the user for the target vault path, and remind them how to configure it:
  - Windows: `[Environment]::SetEnvironmentVariable("OBSIDIAN_VAULT_PATH", "<path-to-vault>", "User")`
  - macOS / Linux: `export OBSIDIAN_VAULT_PATH="<path-to-vault>"`
- Read `<vault>/99 System/AI Agent Guide.md` (if present) and inspect actual top-level domain folders dynamically (`02 Work & Tech/`, `03 Personal/`, etc.) instead of assuming hardcoded subfolders.

## 2. Chọn loại ghi chú

Match the session outcome to one template in [note-templates.md](../templates/note-templates.md):

| Loại phiên làm việc | Template | Phạm vi điển hình |
| --- | --- | --- |
| Debug, xử lý sự cố, vibefix | **Template 1 — Xử lý sự cố / Debug** | Infra, DevOps, backend/frontend (tech là chính) |
| Tìm hiểu khái niệm, kiến trúc, nghiên cứu, so sánh | **Template 2 — Kiến thức & Nghiên cứu** | Tech, sự nghiệp, tài chính, sức khỏe, chủ đề tổng quát |
| Cài đặt, cấu hình, chuỗi thao tác lặp lại | **Template 3 — Quy trình / Hướng dẫn thao tác** | Runbook kỹ thuật hoặc quy trình công việc / đời sống |

## 3. Văn phong tiếng Việt tự nhiên

Write natural Vietnamese prose (similar to well-edited Vietnamese engineering blogs such as Viblo/Kipalog) and keep standard English technical terms, commands, flags, error strings, and identifiers in English or code spans (e.g. `reverse proxy`, `race condition`, `connection pool`, `trade-off`).

| Nên dùng | Tránh dịch máy / nửa vời |
| --- | --- |
| `Vấn đề & Cách xử lý` | `Obstacle & Fix` |
| `Bối cảnh & Hiện tượng` (hoặc `Hiện tượng` cho lỗi) | `Triệu chứng` (trừ ngữ cảnh y tế) |
| `Nguyên nhân gốc rễ` | `Root cause` viết cụt, thiếu chuỗi nhân quả |
| `Bản chất cơ chế` / `Nguyên lý cốt lõi` | `Bản chất & Mental Model` |
| `Hướng đã loại trừ & Lưu ý` / `Đánh đổi (Trade-offs)` | `Ngõ cụt & Trade-offs` |
| `Cách tự nhận diện lần sau` | `Nhận biết không cần AI` khô cứng |

## 4. Karpathy Wiki Merge Rules

- Scan existing `.md` filenames in the matching domain folder first (e.g. `02 Work & Tech/` for work/tech, `03 Personal/` for personal/non-tech, or whatever the vault's guide defines).
- **Merge first:** If a topic or concept note already exists for the system/subject, preserve all existing frontmatter and body content and append `## YYYY-MM-DD: <Tiêu đề ngắn>`.
- **Cross-cutting topics:** Merge the full entry into the primary topic note and append a 1-line cross-link inside the secondary topic note (`[[Primary Note#YYYY-MM-DD: <Tiêu đề>|<Nhãn ngắn>]]`).
- **Create only when needed:** Create a new note only when no existing topic note matches. Name it after the durable topic (e.g. `Nginx.md`, `Personal Finance.md`), never `Debug - ...` or raw chat dumps. Omit blank `- [ ] ` placeholders so task dashboards stay clean.

## 5. Verified Wikilinks & Disambiguation

- Search actual `.md` paths inside the vault before adding ANY `[[...]]` link.
- Unique basename -> `[[Note Name]]` or `[[Note Name#Heading|Label]]`.
- Duplicate basename across folders -> full vault-relative path + alias (`[[Folder/Subfolder/Note Name|Label]]`).
- Never invent wikilinks to non-existent notes; never use relative markdown links `[text](./file.md)`.

## 6. Daily Worklog Scaffolding & Safety

- Append a 1-line summary + section wikilink under `# Daily Notes` in `01 Daily/YYYY-MM-DD.md`.
- If today's daily note does not exist yet, scaffold it from `99 System/Templates/Daily Note.md`:
  - Replace every `<% tp.file.title %>` with `YYYY-MM-DD`.
  - Add `journal: personal daily`, `journal-date: YYYY-MM-DD`, `journal-start-date: YYYY-MM-DD`, `journal-end-date: YYYY-MM-DD` to frontmatter.
  - Leave `# New Tasks` empty (no blank `- [ ] `).
- **Zero secrets / PII:** Unconditionally redact tokens, JWTs, passwords, API keys, client secrets, private keys, and internal credentials even if the user explicitly asks to keep them. Use placeholders (`<REDACTED_TOKEN>`, `$API_SECRET`) and env-var examples. Warn the user if a secret appeared in chat or logs.
- **No silent writes:** When offering proactively or when the target note is ambiguous, present a 3-line preview (target merge/create, daily entry, verified wikilinks) and wait for confirmation before writing.
