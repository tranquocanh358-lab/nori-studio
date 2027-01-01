# Nền LED tất niên có Bé Dê

Phim nền ngang 1920×1080, 30 khung/giây, 12 giây, nối vòng, không tiếng. Nền dựng một lần, mỗi đơn chỉ ghép tên và logo.

| File | Là gì |
|---|---|
| `nen-tat-nien.mp4` | Nền sạch chưa có chữ |
| `mat-na-be-de.mp4` | Mặt nạ Bé Dê và lì xì bay, để tai và bao lì xì che đúng trước chữ |
| `mau-abc.mp4`, `mau-hoa-xuan.mp4` | Hai bản thử có dấu mẫu, tên giả |
| `logo-mau-abc.png` | Logo giả tự vẽ, dùng cho bản thử |

## Làm một đơn (đứng trong `marketing/video-3d/src`)
**Cách nhanh, một lệnh:** `bash don-led.sh "CÔNG TY ..." logo.png /thư-mục-ngoài-kho` ra bản xem thử, bản chính, ảnh và kết quả kiểm. Không có logo thì gõ `-`.

Từng bước:
```
python3 ghep-led.py --ten "CÔNG TY ..." --logo logo.png --mau --ra xem-thu.mp4   # gửi khách xem
python3 ghep-led.py --ten "CÔNG TY ..." --logo logo.png --ra ban-chinh.mp4       # bản giao
python3 kiem-led.py ban-chinh.mp4                                                # phải ra ĐẠT
```
- Xem nhanh một khung: thêm `--anh 1`. Đổi dòng dưới: `--dong "..."`. Tự ngắt dòng tên: gõ `|` giữa hai dòng.
- Logo tối màu tự được đặt trên tấm kem viền vàng; ép bằng `--nen-logo co` hoặc `khong`.
- File của khách và logo thật **không** để trong kho này, kho công khai.
- Đo thật 01/01/2027: cả đơn (xem thử, bản chính, kiểm, ảnh) hết **2 phút 40 giây** máy chạy, chưa tính lúc nhận tên, logo và chờ khách duyệt.
- Ghép một đơn mất chừng một phút trên máy 4 nhân, không cần card đồ họa.
- Cần máy có `ffmpeg` và `pip install numpy scipy pillow`.

## Dựng lại nền (chỉ khi đổi cảnh)
```
sh goi.sh led-tat-nien <thư mục có node_modules>
node dung-led.js <khung> 0 360 ; MN=1 node dung-led.js <khung mặt nạ> 0 360
```
Rồi nén như `nen-led.sh`.
