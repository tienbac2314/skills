# Trình bày kết quả rà soát

- Nêu kết luận trước. Dùng bảng khi có nhiều API, đầu việc hoặc tiêu chí cần đối chiếu.
- Mỗi dòng là một API hoặc một đầu việc. Mỗi cột là một tiêu chí. Với yêu cầu đánh dấu, dùng `✓` cho có, `✗` cho không và `?` cho chưa xác minh. Ghi chú ngắn, đặt ở cột cuối.
- Khi người dùng cần copy sang Excel hoặc Sheets, ưu tiên một khối TSV có tiêu đề cột và ký tự tab thật. Giữ đường dẫn API nguyên văn. Không nhúng link hoặc xuống dòng trong ô.
- Khi rà API, dùng cột riêng cho route có trong source, sử dụng thực tế, ký request, mã hóa request, ký response và mã hóa response khi liên quan. Bearer JWT, chữ ký payload và TLS là các lớp riêng.
- Chỉ kết luận API đang dùng hoặc không dùng khi có bằng chứng vận hành. Có handler trong source, có cấu hình gateway và có lượt gọi thực tế là ba kết quả khác nhau. Đặt nguồn và giới hạn kiểm chứng sau bảng.
