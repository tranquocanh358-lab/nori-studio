# Bé Dê chúc Tết gọi đúng tên

Clip dọc 10 giây, 1080×1920, 60 khung/giây. Mỗi đơn chỉ ghép chữ, không dựng lại 3D.

## Làm một đơn (đứng trong `marketing/video-3d/src`)
1. Máy mới: `bash may-phu.sh`.
2. Bản xem thử gửi khách: `python3 ghep-ten.py --ten "Bảo Bảo" --cau "năm nay bớt báo" --mau`
3. Khách chốt: chạy lại, bỏ `--mau`.
4. Phim nằm ở `goi-ten/ra/`. Thư mục này **không bao giờ đẩy lên kho** vì có tên khách, và kho công khai.

- Tên 1 tới 24 ký tự, câu tối đa 28 ký tự. In được chữ tiếng Việt, số và `! " % + , - . / : ? “ ”`. Emoji thì không.
- Báo `KHÔNG GHÉP`: sai độ dài hoặc có ký tự lạ, nhắn khách sửa.
- Báo `CẦN NGƯỜI DUYỆT`: có từ trong danh sách nhạy cảm, số điện thoại hoặc đường dẫn. Người đọc lại, thấy ổn mới thêm `--da-duyet`. Danh sách chỉ bắt được từ cơ bản, nên đơn nào cũng phải đọc bằng mắt trước khi gửi.

## Trong thư mục
| File | Là gì |
|---|---|
| `nen-do.mp4` | nền bảng đỏ trống, có sẵn nhạc |
| `nen-vang.mp4` | cùng cảnh nhưng cả bảng dát vàng, từ lúc bảng bắt đầu bung, cắt phần dưới |
| `du-lieu.npz` | lưới: mỗi điểm trên màn hình nằm ở đâu trên bảng, từng khung |
| `nen.json` | số khung, khung bắt đầu của nền vàng |
| `mau-dang.mp4` | bản mẫu sạch để đăng mời khách, tên giả |

Không có file mặt nạ riêng: chỗ tay, tai, giấy vụn che trước bảng thì hai nền giống hệt nhau, nên chữ tự nằm sau.

## Dựng lại nền (chỉ khi đổi cảnh)
`sh goi.sh goi-ten <thư mục node_modules>`, rồi `VAR=goi-ten node dung.js <sự kiện> --e`, rồi `VAR=goi-ten TAB=4 node dung.js <khung> 0 600`, rồi `python3 nhac-goi-ten.py <sự kiện>/su-kien.json a.wav && sh am.sh a.wav b.wav`, cuối cùng `python3 dong-goi-ten.py <sự kiện> <khung> b.wav`.
