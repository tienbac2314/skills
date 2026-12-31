# Note Templates — Distilling Session

## Contents
- [Frontmatter cho note tạo mới](#frontmatter-cho-note-tạo-mới)
- [Template 1 — Xử lý lỗi / Debug (Tech primary)](#template-1--xử-lý-lỗi--debug-tech-primary)
- [Template 2 — Kiến thức / Nghiên cứu (Tech hoặc ngoài Tech)](#template-2--kiến-thức--nghiên-cứu-tech-hoặc-ngoài-tech)
- [Template 3 — Hướng dẫn / Quy trình](#template-3--hướng-dẫn--quy-trình)
- [Template 4 — Daily Worklog & Cross-link](#template-4--daily-worklog--cross-link)
- [Ví dụ mẫu (Template 1)](#ví-dụ-mẫu-template-1)

## Frontmatter cho note tạo mới
Chỉ thêm khi tạo note chủ đề mới (khi merge thì giữ nguyên frontmatter cũ). Không để dòng `- [ ] ` trống.
```yaml
---
tags:
  - <work|personal>
  - <topic-tag>
created: YYYY-MM-DD HH:mm
---
# <Tên chủ đề>
```

## Template 1 — Xử lý lỗi / Debug (Tech primary)
Tập trung vào mục 1, dẫn thẳng sang mục 2, chốt gọn ở mục 3:
```markdown
## YYYY-MM-DD: <Tiêu đề lỗi ngắn gọn>

### 1. Vấn đề & Cách xử lý
- **Lỗi gặp phải:** <môi trường + thông báo lỗi / hành vi sai; hoặc dùng **Tình huống** nếu không phải bug>
- **Nguyên nhân:** <vì sao xảy ra lỗi>
- **Cách xử lý:** <fix tối thiểu + lệnh kiểm tra và kết quả>

### 2. Cơ chế hoạt động
- <cách hệ thống/công cụ xử lý đằng sau lỗi ở mục 1>
- **Cách kiểm tra lần sau:** <dấu hiệu, lệnh soi log/config nhanh>

### 3. Lưu ý
- **Cách đã thử nhưng bỏ:** <hướng sai / cách vá tạm và lý do bỏ>
- **Đánh đổi & Rủi ro:** <trade-offs, trường hợp ngoại lệ>
```

## Template 2 — Kiến thức / Nghiên cứu (Tech hoặc ngoài Tech)
```markdown
## YYYY-MM-DD: <Chủ đề / Câu hỏi>

### 1. Câu hỏi & Kết luận
- **Câu hỏi:** <bài toán thực tế hoặc điều cần tìm hiểu>
- **Kết luận:** <1–2 câu trả lời ngắn gọn>

### 2. Nguyên lý
- <giải thích dễ hiểu, dùng bảng/ví dụ nếu giúp rõ ý>

### 3. So sánh & Lưu ý
- **So sánh:** <khi nào chọn phương án A hay B>
- **Lưu ý:** <điều kiện áp dụng, chỗ dễ hiểu nhầm>
```

## Template 3 — Hướng dẫn / Quy trình
```markdown
## YYYY-MM-DD: <Tên thao tác / quy trình>

### 1. Khi nào dùng
- **Áp dụng khi:** <tình huống + điều kiện cần có trước khi làm>

### 2. Các bước
1. <Bước 1 — lệnh / thao tác cụ thể>
2. <Bước 2 — ...>
- **Kiểm tra:** <lệnh hoặc dấu hiệu xác nhận đã xong>

### 3. Lưu ý & Lỗi hay gặp
- <chỗ hay sai, điểm cần backup trước khi chạy>
```

## Template 4 — Daily Worklog & Cross-link
Dòng thêm dưới `# Daily Notes` trong `01 Daily/YYYY-MM-DD.md`:
```markdown
- <Tóm tắt 1 dòng việc/bài học> — [[<Topic Note>#YYYY-MM-DD: <Tiêu đề>|<Nhãn ngắn>]]
```
Cross-link ở note phụ khi phiên làm việc liên quan 2 chủ đề:
```markdown
- [[<Primary Note>#YYYY-MM-DD: <Tiêu đề>|YYYY-MM-DD: <Tóm tắt ngắn>]]
```

## Ví dụ mẫu (Template 1)
```markdown
## 2026-12-31: Nginx `proxy_pass` dư/thiếu dấu `/` làm sai upstream URI

### 1. Vấn đề & Cách xử lý
- **Lỗi gặp phải:** Gọi qua Nginx tới `/api/users` trả HTTP `404`, gọi thẳng upstream port trả `200`.
- **Nguyên nhân:** Trong `location /api/`, dùng `proxy_pass http://backend/;` (có `/` cuối) nên Nginx cắt prefix `/api/` và chỉ gửi `/users` sang upstream.
- **Cách xử lý:** Bỏ `/` cuối thành `proxy_pass http://backend;` để giữ nguyên `/api/users`. Kiểm tra bằng `nginx -t && nginx -s reload && curl -i http://localhost/api/users`.

### 2. Cơ chế hoạt động
- `ngx_http_proxy_module` tách tham số `proxy_pass` thành `host[:port]` và `optional_uri`. Không có `optional_uri` thì giữ nguyên URI gốc; chỉ cần có `/` cuối thì Nginx thay prefix đã khớp của `location` bằng `optional_uri`.
- **Cách kiểm tra lần sau:** Proxy trả `404` còn upstream trả `200` thì chạy `nginx -T` đối chiếu cặp `location`/`proxy_pass` và soi URI thực tế ở access log của upstream.

### 3. Lưu ý
- **Cách đã thử nhưng bỏ:** Dùng `rewrite ^/api/(.*)$ /$1 break;` làm config rối và dễ sai URL encoding.
- **Đánh đổi & Rủi ro:** Với `location` dùng regex (`~`/`~*`), `proxy_pass` không được kèm URI path (kể cả `/` cuối).
```
