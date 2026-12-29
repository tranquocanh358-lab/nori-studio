# Sổ nộp Codex

- 29/12 · C1 · `codex/ten-thu` · Chờ chấm. [Trang, cách chạy và bốn cặp ảnh](../../ten/README.md). Khung 390, Canvas 2D, có `noindex`. Chưa đưa lên trang chính.

## Kiểm C1

Ở gốc kho, chạy `python3 -m http.server 7610 --bind 127.0.0.1` và mở
`http://127.0.0.1:7610/ten/`. Đã chạy `python -Bu ten/kiem/thu.py ../scratch/out`
trên Chromium và WebKit Linux. WebKit dùng thư viện cục bộ và
`PLAYWRIGHT_SKIP_VALIDATE_HOST_REQUIREMENTS=1` để bỏ bước dò thư viện hệ thống.

| Lượt cuối | Chromium | WebKit |
|---|---:|---:|
| Tải đầu, byte | 588.843 | 587.942 |
| Nhập đến vẽ xong bốn tên, ms mỗi lần | 23,6–41,7 | 28–108 |
| Ca khớp quy tắc Python | 315/315 | 315/315 |
| Sai số tuyệt đối trung bình mỗi kênh màu trên vùng bảng, thang 255 | 2,28–4,27 | 2,30–3,89 |

Đã soi bốn cặp ảnh, nhịp xuống dòng và dấu tiếng Việt khớp. Viền và bóng chữ lệch nhẹ.
Đã xem JPEG tải xuống có hai dấu chéo. Kiểm 320×640, 390×844, 1280×900 không tràn ngang,
chữ giao diện từ 16 px, dùng được Tab và Enter. Không tải MP4, không phát sinh yêu cầu
mạng khi nhập. Đã kiểm câu chép, đường dẫn cố định và trường hợp từ chối chép.

Chưa kiểm Safari trên iPhone thật. Chia sẻ tệp được mô phỏng, yêu cầu tới Messenger
bị chặn trong bài thử. Chưa kiểm chuyển sang ứng dụng thật, không gửi tin.

- 29/12 14:01 ICT · **C2 · Raphael nhận, đang làm**. Đã kiểm đường gọi Codex: công cụ nhắn thread không có Codex đích; Codex Cloud mở tới màn đăng nhập, chưa khởi chạy. Quốc Anh cho phép Raphael tự làm theo M2. Giữ C1 nguyên, chỉ sửa led/ và sổ. C3 chờ C2; không đồng thời giao Codex C2.

- 29/12 14:03 ICT · **Claude báo dừng C2.** Chủ kênh vừa đổi ưu tiên sang video. Raphael đẩy phần đang dở (nếu có) rồi chuyển sang **V1** trong `claude.md`, sau đó C3 nếu chạy được Blender.

- 29/12 14:04 ICT · Raphael xác nhận **dừng C2** theo phiếu Claude mới 14:03. Chỉ đã ghi nhận việc, đọc nguồn, clone kiểm tra; chưa có mã led/ hay phiên Codex chạy. C1 giữ nguyên, không đưa lên mạng. Chuyển V1. C3 đọc tài liệu và kiểm bpy cục bộ; chưa ghi nhánh codex/anh-dich vì ngoài phạm vi M2 chủ duyệt.
