# Note Templates — Distilling Session

## Contents
- [Frontmatter cho note tạo mới](#frontmatter-cho-note-tạo-mới)
- [Template 1 — Xử lý sự cố / Debug (Tech primary)](#template-1--xử-lý-sự-cố--debug-tech-primary)
- [Template 2 — Kiến thức & Nghiên cứu (Tech hoặc ngoài Tech)](#template-2--kiến-thức--nghiên-cứu-tech-hoặc-ngoài-tech)
- [Template 3 — Quy trình / Hướng dẫn thao tác](#template-3--quy-trình--hướng-dẫn-thao-tác)
- [Template 4 — Daily Worklog & Cross-link](#template-4--daily-worklog--cross-link)
- [Ví dụ mẫu rút gọn (Template 1)](#ví-dụ-mẫu-rút-gọn-template-1)

## Frontmatter cho note tạo mới

Only include when creating a brand-new topic note (preserve existing frontmatter when merging):

```yaml
---
tags:
  - <work|personal>
  - <topic-tag>
created: YYYY-MM-DD HH:mm
---
# <Tên chủ đề>
```

Do not add empty `- [ ] ` lines so task queries stay clean.

## Template 1 — Xử lý sự cố / Debug (Tech primary)

Focus on Section 1 first, then lead directly into Section 2, and close with Section 3:

```markdown
## YYYY-MM-DD: <Tiêu đề sự cố ngắn gọn>

### 1. Vấn đề & Cách xử lý
- **Bối cảnh & Hiện tượng:** <môi trường + thông báo lỗi / hành vi sai chính xác>
- **Nguyên nhân gốc rễ:** <chuỗi nhân quả dẫn đến lỗi>
- **Giải pháp & Kiểm chứng:** <fix tối thiểu + lệnh verify và kết quả kỳ vọng>

### 2. Bản chất cơ chế
- **Cơ chế hoạt động:** <giải thích nguyên lý hệ thống/công cụ đằng sau nguyên nhân ở mục 1>
- **Cách tự nhận diện lần sau:** <dấu hiệu, lệnh kiểm tra, tư duy khoanh vùng không cần AI>

### 3. Hướng đã loại trừ & Lưu ý
- **Các hướng đã thử nhưng không phù hợp:** <giả thuyết sai / cách vá tạm bị bỏ và lý do>
- **Đánh đổi & Điểm cần lưu ý:** <trade-offs, ngoại lệ / edge cases>
```

## Template 2 — Kiến thức & Nghiên cứu (Tech hoặc ngoài Tech)

```markdown
## YYYY-MM-DD: <Chủ đề / Câu hỏi nghiên cứu>

### 1. Bối cảnh & Câu hỏi chính
- **Lý do tìm hiểu:** <bài toán thực tế hoặc câu hỏi mở đầu>
- **Kết luận nhanh:** <1–2 câu tóm tắt câu trả lời cốt lõi>

### 2. Nguyên lý & Khung kiến thức cốt lõi
- <giải thích bản chất bằng lời dễ hiểu, sơ đồ hoặc bảng đối chiếu nếu giúp rõ ý, ví dụ cụ thể>

### 3. So sánh phương án & Lưu ý áp dụng
- **Đánh đổi giữa các lựa chọn:** <khi nào nên chọn phương án A vs B>
- **Điểm cần lưu ý / Sai lầm dễ gặp:** <điều kiện áp dụng thực tế, bẫy thường gặp>
```

## Template 3 — Quy trình / Hướng dẫn thao tác

```markdown
## YYYY-MM-DD: <Tên quy trình / thao tác>

### 1. Mục đích & Khi nào dùng
- **Áp dụng khi:** <tình huống sử dụng + điều kiện tiên quyết>

### 2. Các bước thực hiện & Kiểm chứng
1. <Bước 1 — lệnh / thao tác cụ thể>
2. <Bước 2 — ...>
- **Kiểm chứng hoàn tất:** <dấu hiệu hoặc lệnh xác nhận thành công>

### 3. Lỗi thường gặp & Lưu ý
- <những chỗ hay làm sai, điểm cần backup / cẩn thận trước khi chạy>
```

## Template 4 — Daily Worklog & Cross-link

Bullet appended under `# Daily Notes` in `01 Daily/YYYY-MM-DD.md`:

```markdown
- <Tóm tắt 1 dòng việc/bài học> — [[<Topic Note>#YYYY-MM-DD: <Tiêu đề>|<Nhãn ngắn>]]
```

Cross-link bullet appended to a secondary topic note when a session spans two topics:

```markdown
- [[<Primary Note>#YYYY-MM-DD: <Tiêu đề>|YYYY-MM-DD: <Tóm tắt ngắn>]]
```

## Ví dụ mẫu rút gọn (Template 1)

```markdown
## 2026-12-31: Nginx `proxy_pass` dư/thiếu dấu `/` làm sai upstream URI

### 1. Vấn đề & Cách xử lý
- **Bối cảnh & Hiện tượng:** Gọi qua Nginx tới `/api/users` trả HTTP `404`, trong khi gọi thẳng upstream port trả `200`.
- **Nguyên nhân gốc rễ:** Trong `location /api/`, dùng `proxy_pass http://backend/;` (có `/` cuối) khiến Nginx cắt prefix `/api/` và chỉ gửi `/users` sang upstream.
- **Giải pháp & Kiểm chứng:** Bỏ trailing `/` thành `proxy_pass http://backend;` để giữ nguyên URI `/api/users`. Verify bằng `nginx -t && nginx -s reload && curl -i http://localhost/api/users`.

### 2. Bản chất cơ chế
- **Cơ chế hoạt động:** `ngx_http_proxy_module` tách tham số `proxy_pass` thành `host[:port]` và `optional_uri`. Không có `optional_uri` thì pass-through nguyên URI gốc; chỉ cần có `/` cuối thì Nginx thay phần `location` prefix đã khớp bằng `optional_uri`.
- **Cách tự nhận diện lần sau:** Proxy trả `404` còn upstream trực tiếp trả `200` thì kiểm tra cặp `location`/`proxy_pass` qua `nginx -T` và soi URI thực tế ở access log phía upstream.

### 3. Hướng đã loại trừ & Lưu ý
- **Các hướng đã thử nhưng không phù hợp:** Dùng `rewrite ^/api/(.*)$ /$1 break;` để ép đường dẫn làm config rối và dễ va chạm URL encoding.
- **Đánh đổi & Điểm cần lưu ý:** Với `location` dùng regex (`~`/`~*`), `proxy_pass` không được kèm URI path (kể cả trailing `/`).
```
