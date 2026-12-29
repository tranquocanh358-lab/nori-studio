# Gõ tên, Bé Dê giơ bảng

Khách gõ tên và câu chúc, thấy ngay Bé Dê giơ bảng có tên đó. Đề và tiêu chí đạt: `marketing/phoi-hop/codex.md`, mục C1.

## Mở trang

Ở gốc kho, chạy `python3 -m http.server 7610 --bind 127.0.0.1`, mở
[trang thử](http://127.0.0.1:7610/ten/). Trang tĩnh, không cần cài thư viện để chạy.
Chỉ dùng tên mẫu khi chụp ảnh hoặc làm bằng chứng kiểm thử.

## So với phim

Khung 390, câu “Năm nay bớt báo!”. Mỗi ảnh ghép đặt bản Python bên trái, bản
Chromium bên phải, mỗi bên 1080 × 1920.

[An](kiem/so-sanh/so-1.webp) · [Bảo Bảo](kiem/so-sanh/so-2.webp) ·
[Nguyễn Hoàng Phương Uyên](kiem/so-sanh/so-3.webp) · [Sếp Tuấn](kiem/so-sanh/so-4.webp)

`bang.js` dùng Canvas 2D trên mọi máy. Trang tính trước tọa độ từ lưới, chỉ
ghép lại vùng bảng mỗi lần nhập. Hai nền trùng màu ở vật che nên giữ lại
điểm ảnh gốc. Khung này ít chuyển động, lấy lưới ở giữa thời gian phơi sáng.
Bóng và gờ chữ tính trên khung đã bẻ, nên mép chữ có thể lệch nhẹ so với phim.

Phông Dela Gothic One lấy nguyên hai tập Latin và tiếng Việt từ
`@fontsource/dela-gothic-one@6.0.1`, [giấy phép OFL](phong/LICENSE).

## Chạy lại phép kiểm

Giữ máy chủ tĩnh ở trên. Máy kiểm cần FFmpeg, Python và các gói sau trong môi trường riêng.

```sh
python3 -m pip install numpy pillow opencv-python-headless fonttools brotli playwright
python3 -m playwright install chromium webkit
python3 -B ten/kiem/thu.py ../ket-qua-ten
```

Lệnh cuối lấy hai khung gốc bằng FFmpeg, ghép hai tập phông cho Pillow rồi gọi
`Bang.khung` trong `ghep-ten.py`. Đo thời gian từ sự kiện nhập đến khi vẽ xong
canvas và sai số màu trung bình trên vùng bảng 832 × 696 trước khi lưu ảnh.
Thư mục kết quả chứa ảnh cặp, ảnh trang ở ba cỡ màn hình và ảnh mẫu tải về.

Phép kiểm chặn mọi yêu cầu ngoài trang thử, kể cả Messenger. Chromium kiểm tra
bộ nhớ tạm thật trong trình duyệt chạy thử. WebKit mô phỏng quyền chép.
Cả hai mô phỏng chia sẻ tệp. Trên iPhone thật cần kiểm thêm bàn phím tiếng Việt,
bảng chia sẻ của iOS và chuyển sang ứng dụng Messenger qua HTTPS.

Chỉ khi cần tách lại nền và lưới, chạy `python3 ten/kiem/nen.py`.
Hai phim và các tệp trong `kiem/` không tham gia lần tải trang.
