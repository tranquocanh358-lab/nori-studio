# X1 · Thử trang hộp quà Tết

[Trang gõ tên](../thu/index.html) · [Công cụ nháp](../ban-nhap/dung.py) · [So màn mở](so-mo.png) · [So màn cuối](so-xong.png)

**Chờ Raphael chấm chéo.** Mốc Claude là `ladipage/thu/` tại `dd3035c`. Hai bên dùng Chromium 390 × 844, bên trái là Claude, bên phải là X1. Cùng nhập Gánh Chạp, Quận 7, 520.000đ, 490.000đ và chọn Trời. Các số dùng để thử theo mẫu quà Tết trong kho. Mốc trái là giao diện dọn nhà. Khi thử ngoại tuyến, hai độ đậm Be Vietnam Pro 500 và Phudu 600 của mốc trái dùng bản 600 và 700 cùng họ.

## Sửa lỗi đọc giá

Cả `900000 đồng` và `900 nghìn đồng` đều cho 900.000đ. Hàm `doc()` chỉ bỏ một đơn vị tiền ở cuối. Nhập [`9đ00k`](gia-sai.png) hoặc `1đ2tr` trả về `NaN`, hiện lời nhắc và giữ người dùng ở bước giá.

Khi chọn ảnh riêng, lời nhắc ở [320 px](qua-tet-320-anh.png) và [390 px](qua-tet-390-anh.png) giải thích hộp nằm lệch có thể mất góc. Nên chọn ảnh có hộp ở giữa. Lời nhắc biến mất khi quay về ảnh mẫu hoặc xem trang.

## Hai thay đổi nhìn thấy được

1. Ở [màn mở](so-mo.png), người thử thấy ngay giá dựng trang 1.490.000đ và nút đổi ảnh. Mốc trái hiện giá dựng ở bước cuối. Ở [màn 320 px](qua-tet-320-mo.png), cả giá và nút tiếp tục nằm trên màn đầu.
2. Thay được hình cố định bằng [ảnh dọc tự tạo](doc.png). [Ảnh sau cắt](qua-tet-390-anh.png) và [PNG tải về](qua-tet-390-tai.png) đều giữ hình vuông giữa ảnh, bỏ hai sọc xanh ở đầu và cuối. Trên PNG 1080 × 1920, dấu giữa đo được 250 × 250 px ở cả hai lần xuất. Bản nháp cũng tự xoay theo EXIF và bỏ siêu dữ liệu.

**Lỗi lớn nhất lúc thử** là biển tên bị bàn phím mô phỏng che 22 px ở 360 × 560. Đã thu gọn lời dẫn khi gõ, còn [11 px khoảng trống](360-phim.png). Đã đặt nền trắng rõ ràng và tăng tương phản nhãn ô. **Điểm yếu còn lại** là cắt theo tâm có thể mất món nằm sát mép, chưa có tay kéo thay đổi tâm cắt.

## Codex tự chấm 93/100

| Tiêu chí | Điểm | Bằng chứng |
|---|---:|---|
| Hiểu sản phẩm, giá, nút | 19 | [Màn cuối 320](qua-tet-320-xong.png) và [390](so-xong.png) tách giá mỗi hộp theo số lượng khỏi phí dựng. Chưa thử với chủ tiệm thực. |
| Bố cục | 19 | Tại 390 × 844, đỉnh ô và nút ở 209 và 273 px. Tại 320 × 640 là 142 và 206 px. Bốn bước giữ nguyên, đều cao 56 px. Kiểm bằng Chromium mô phỏng. |
| Hình | 17 | Cắt đúng tỉ lệ, không méo, có nút trở về ảnh mẫu. Còn giới hạn cắt tâm nêu trên. |
| Thao tác | 19 | Bấm cả ba nút lùi, bốn màu, xem, đặt thử, sửa, đổi và bỏ ảnh, chép, tải. [Chép tay](chep-tay.png) khi trình duyệt từ chối. Chưa thử Safari thật. |
| Nội dung và dữ liệu | 19 | Bỏ mục trống, không diễn giải HTML, không gửi ảnh. Bản nháp từ chối đầu ra trong kho. Tin chép chỉ chứa chữ, đường dẫn ảnh cho bản nháp phải khai riêng. |

## Dùng tại máy

Mở `thu/index.html` cùng thư mục phông và ảnh. Chọn JPG, PNG hoặc WebP tối đa 16 MB. “Chép tin” lấy chữ để dán vào tệp TXT cục bộ. “Lưu ảnh” xuất riêng PNG. Nút đặt trong bản xem thử chỉ giải thích chức năng. Ảnh hộp mặc định là bản WebP từ `qua-tet/hop-mo.jpg`. Các phông trong `thu/font` lấy từ Google Fonts, kèm giấy phép OFL.

Chạy ở `marketing/trang-mau/qua-tet`. Tệp vào và thư mục ra đặt ngoài kho. Cần Python 3.10 trở lên và Pillow. Tuỳ chọn `--chup` dùng Playwright và Chromium.

```sh
work=$(mktemp -d)
printf '%s\n' '{"ten":"Gánh Chạp","khu":"Quận 7","gia1":520000,"gia2":490000,"mau":"troi","mon":["Trà nhài","Hạt điều"]}' > "$work/mau.json"
python3 -B ban-nhap/dung.py "$work/mau.json" "$work/nhap" --chup
```

Có thể thay JSON bằng tệp TXT từ “Chép tin”. Để dùng ảnh riêng, thêm trường `"anh":"hop.jpg"` vào JSON và đặt ảnh cạnh JSON. Chỉ tên là bắt buộc. Không đưa đầu vào hoặc đầu ra riêng lên Git.

## Kiểm lại

Cần Playwright cho cả Node và Python. Trên máy này, Chromium chặn đường dẫn file khi tự động hóa. `kiem-chung.cjs` cho trình duyệt đọc tệp tại máy qua Playwright, giữ nguyên phép kiểm của `trang-mau/kiem.js`.

```sh
export CHROMIUM="$(command -v chromium)"
work=$(mktemp -d)
node thu/kiem.js "$work"
node thu/kiem-gia.js "$work"
python3 -B thu/kiem-mobile.py "$work/mobile"
python3 -B ban-nhap/kiem.py "$work/cli"
python3 -B ban-nhap/kiem-tin.py
node thu/kiem-chung.cjs thu "$work/chung"
node thu/kiem-chung.cjs "$work/cli/du" "$work/chung-nhap"
```

- Hai bộ gốc ở `ladipage/thu` và hai bản chuyển sang quà Tết đều báo 0 lỗi. Bốn cỡ 360 × 560, 390 × 664, 430 × 850 và 1280 × 800. Bản X1 có 20 ca đọc giá, 7 lần chặn giá sai, kiểm gõ dở, tên 22 ký tự, sửa và bỏ trống. Bản X1 kiểm thêm khoảng hở bàn phím cả ở 360 px.
- Kiểm cảm ứng 320 × 640 và 390 × 844 không tràn ngang. Không phát sinh yêu cầu gửi dữ liệu ra ngoài trong luồng X1. Đã kiểm nội dung clipboard và tải PNG thật. Bộ chung chạy ở 360, 390, 820 và 1280 px, không lỗi, nhắc nên dùng một form vì trang gõ tên dùng bốn form luân phiên.
- Bản nháp qua sáu ca ở 320, 360, 390, 820 và 1280 px. [Đủ mục](nhap-du.png), [thiếu mục](nhap-thieu.png), [22 chữ W](nhap-dai.png), [ký tự đặc biệt](nhap-ky-tu.png), [ảnh xoay dọc](nhap-doc.png) và [tin nhắn](nhap-tin.png). Đã bấm mở ảnh lớn và tính tiền, từ chối sáu đầu vào sai. Luồng chép tin thật sang bản nháp cho tổng 49 hộp là 25.480.000đ và 50 hộp là 24.500.000đ.
