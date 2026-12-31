# Writing Guide — Distilling Session

## Contents
- [1. Resolve Vault Path (`OBSIDIAN_VAULT_PATH`)](#1-resolve-vault-path-obsidian_vault_path)
- [2. Chọn loại ghi chú](#2-chọn-loại-ghi-chú)
- [3. Văn phong tiếng Việt ngắn gọn](#3-văn-phong-tiếng-việt-ngắn-gọn)
- [4. Karpathy Wiki Merge Rules](#4-karpathy-wiki-merge-rules)
- [5. Verified Wikilinks & Disambiguation](#5-verified-wikilinks--disambiguation)
- [6. Daily Worklog Scaffolding & Safety](#6-daily-worklog-scaffolding--safety)

## 1. Resolve Vault Path (`OBSIDIAN_VAULT_PATH`)
- Read vault root from `OBSIDIAN_VAULT_PATH`:
  - PowerShell: `$env:OBSIDIAN_VAULT_PATH` (also check User scope `[Environment]::GetEnvironmentVariable("OBSIDIAN_VAULT_PATH", "User")` if current shell has not reloaded).
  - POSIX shell: `$OBSIDIAN_VAULT_PATH`.
- If `OBSIDIAN_VAULT_PATH` is unset or the directory does not exist: **STOP**, ask the user for the target vault path, and remind them how to set it:
  - Windows: `[Environment]::SetEnvironmentVariable("OBSIDIAN_VAULT_PATH", "<path-to-vault>", "User")`
  - macOS / Linux: `export OBSIDIAN_VAULT_PATH="<path-to-vault>"`
- Read `<vault>/99 System/AI Agent Guide.md` (if present) and inspect actual top-level domain folders dynamically (`02 Work & Tech/`, `03 Personal/`, etc.).

## 2. Chọn loại ghi chú
Match the session outcome to one template in [note-templates.md](../templates/note-templates.md):

| Loại phiên làm việc | Template | Phạm vi điển hình |
| --- | --- | --- |
| Debug, xử lý lỗi, vibefix | **Template 1 — Xử lý lỗi / Debug** | Infra, DevOps, backend/frontend (tech là chính) |
| Tìm hiểu, nghiên cứu, so sánh | **Template 2 — Kiến thức / Nghiên cứu** | Tech, sự nghiệp, tài chính, sức khỏe, chủ đề chung |
| Cài đặt, cấu hình, thao tác lặp lại | **Template 3 — Hướng dẫn / Quy trình** | Runbook kỹ thuật hoặc quy trình công việc / đời sống |

## 3. Văn phong tiếng Việt ngắn gọn
Viết tiếng Việt tự nhiên như doc/blog kỹ thuật Việt thật (Viblo, 200Lab, Tôi đi code dạo, GitHub TILs), giữ nguyên thuật ngữ tiếng Anh quen thuộc (command, flag, error string, identifier, `reverse proxy`, `race condition`, `connection pool`, `trade-off`).

| Nên dùng | Tránh |
| --- | --- |
| `Vấn đề & Cách xử lý` | `Obstacle & Fix` |
| `Lỗi gặp phải` / `Tình huống` | `Triệu chứng`, `Hiện tượng`, `Bối cảnh & Hiện tượng` |
| `Nguyên nhân` | Thêm `gốc rễ` khi không cần nhấn mạnh |
| `Cách xử lý` | `Giải pháp & Kiểm chứng` |
| `Cơ chế hoạt động` / `Nguyên lý` | `Bản chất cơ chế`, `Nguyên lý cốt lõi`, `Bản chất & Mental Model` |
| `Cách kiểm tra lần sau` | `Cách tự nhận diện lần sau`, `Nhận biết không cần AI` |
| `Cách đã thử nhưng bỏ` / `Lưu ý` | `Ngõ cụt`, `Hướng đã loại trừ`, `Điểm cần lưu ý` |
| `Nguyên lý` / `Kết luận` | `Khung kiến thức cốt lõi`, `Kết luận nhanh` |

Tránh nhồi từ thừa kiểu AI: `gốc rễ`, `cốt lõi`, `bản chất`, `triệt để`, `toàn diện`, `xương máu`, `chuyên sâu`. Giữ đoạn ngắn gọn, hạn chế cách dòng trống thừa giữa tiêu đề và danh sách.

## 4. Karpathy Wiki Merge Rules
- Scan existing `.md` filenames in the matching domain folder first (`02 Work & Tech/`, `03 Personal/`, or vault-defined folders).
- **Merge first:** If a topic note already exists for the system/subject, preserve frontmatter/content and append `## YYYY-MM-DD: <Tiêu đề ngắn>`.
- **Cross-cutting topics:** Merge the full entry into the primary note; add a 1-line cross-link inside the secondary note (`[[Primary Note#YYYY-MM-DD: <Tiêu đề>|<Nhãn ngắn>]]`).
- **Create only when needed:** Name new notes after durable topics (e.g. `Nginx.md`, `Personal Finance.md`), never `Debug - ...` or raw chat dumps. Omit blank `- [ ] ` placeholders.

## 5. Verified Wikilinks & Disambiguation
- Search actual `.md` paths inside the vault before adding ANY `[[...]]` link.
- Unique basename: `[[Note Name]]` or `[[Note Name#Heading|Label]]`.
- Duplicate basename across folders: full vault-relative path + alias (`[[Folder/Subfolder/Note Name|Label]]`).
- Never invent wikilinks to non-existent notes; never use relative markdown links `[text](./file.md)`.

## 6. Daily Worklog Scaffolding & Safety
- Append a 1-line summary + section wikilink under `# Daily Notes` in `01 Daily/YYYY-MM-DD.md`.
- If today's daily note does not exist yet, scaffold from `99 System/Templates/Daily Note.md`: replace every `<% tp.file.title %>` with `YYYY-MM-DD`, add `journal: personal daily`, `journal-date`, `journal-start-date`, `journal-end-date` frontmatter, leave `# New Tasks` empty.
- **Zero secrets / PII:** Unconditionally redact tokens, JWTs, passwords, API keys, client secrets, private keys, and internal credentials even if asked to keep them. Use placeholders (`<REDACTED_TOKEN>`, `$API_SECRET`) and env-var examples; warn if a secret appeared in chat or logs.
- **No silent writes:** When offering proactively or when the target note is ambiguous, show a 3-line preview and wait for confirmation before writing.
