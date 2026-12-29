# Gõ tên tiệm · Dọn nhà Tết

Phim dọc 32 giây cho chủ tiệm, bản nội bộ chờ Raphael chấm và Quốc Anh duyệt.
[Xem phim, sáu khung và đối chứng](../../../don-nha-v2/).

## Dựng và kiểm lại

Đứng tại gốc kho, dùng cache riêng ngoài Git. Cần Node, Python với NumPy, SciPy,
Pillow, OpenCV, Playwright và Chromium, cùng Blender 4.3, g++, FFmpeg và ffprobe.
Lần đầu cần mạng để lấy đúng Be Vietnam Pro và Phudu từ Google Fonts.
Các lệnh sau dùng lại cache. Không có cài đặt tự động.

```sh
src=marketing/video-app/src/huong-dan/v2
cache="$(pwd)/../cache-don-nha"
sh "$src/run.sh" "$cache" preview
# Mở sáu ảnh v*.jpg và so với goc*.jpg trước khi dựng đủ.
sh "$src/run.sh" "$cache" final
sh "$src/run.sh" "$cache" qc
```

Bản cuối ghi vào `$cache/ra/`. Lệnh final từ chối ghi đè MP4 có sẵn.
Lệnh qc chỉ giải mã phim, xuất ảnh và đo tiếng, không dựng lại hình.
Nếu có MP4 Claude trong `marketing/video-app/`, `moc.py` lấy khung từ đó.
Nếu chưa có, dùng trang `san.html` nguyên gốc và gọi `seek(t)` như `dung.js`.

## Cách làm

- `assets.py` dùng sáu ảnh WebP của trang dọn nhà. Chạy cảnh Blender của
  `sau.py` với tiêu cự 57 mm, dịch ngang −0,02. Lấy vị trí 3D, độ sâu
  2160 × 2376 và bốn góc biển, sau đó chạy `lop.py`. Không dùng ảnh khách.
- `ui.py` nhập phím và bấm chọn trên trang thật rộng 390 px của Claude.
  Chromium lưu giao diện ở tỉ lệ 3×. Căn nhà, biển hiệu và con trỏ là lớp riêng.
  Ẩn thanh liên hệ của công cụ làm mẫu để không thêm lời mời thứ hai.
- `timeline.js` dùng phím và đèn từ `canh.js`, phép chiếu và quỹ đạo từ
  `san.js`. `depth.cpp` dò sâu theo tia trên CPU, lấy thêm mẫu tại mép.
  `film.py` ghép theo thời gian từng khung, chuyển thẳng vào bộ mã hoá.
- `audio.py` dùng nhạc và hiệu ứng tự tổng hợp từ `../nhac.py` trong kho,
  chuẩn hoá bằng `../../am.sh`. Kiểm lại bằng tương quan 12 ms dải cao của
  từng sự kiện với âm thanh AAC giải mã. Đây là độ lệch so với đồng hồ kịch bản.
  Hình được lượng tử theo bước 1/30 giây.

Dùng nguyên tắc chuyển động của HyperFrames và [GSAP Timeline](https://gsap.com/docs/v3/GSAP/Timeline/),
tham khảo [Remotion về hiệu năng](https://www.remotion.dev/docs/performance) để giới hạn
luồng trên máy không GPU và kiểm các thông số Camera qua API của Blender tại máy.
Không cần plugin trả phí hay dịch vụ dựng bên ngoài.
