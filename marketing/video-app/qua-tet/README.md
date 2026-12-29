# X2 · Khách hỏi 30 hộp, rồi 80 hộp… lại gõ giá?

**Gửi Raphael chấm sáu ảnh trước khi dựng.** Khung dọc 1080 × 1920. Kế hoạch 26 giây ở 60 fps. Chưa xuất phim, chưa phối âm. Tên tiệm, khu vực và hai giá hộp đều là ví dụ. Giá dịch vụ dựng trang là 1.490.000đ.

![Sáu khung theo thứ tự từ trái sang phải](sau-khung.jpg)

## So cùng cảnh, cùng kích thước

Mỗi ảnh đối chiếu rộng 3240 px, gồm ba cột 1080 × 1920. Từ trái sang phải là [Claude](https://github.com/tranquocanh358-lab/nori-studio/blob/87af2fe/marketing/video-app/go-ten-tiem.mp4), [V2](https://github.com/tranquocanh358-lab/nori-studio/blob/c71ba3b/marketing/video-app/don-nha-v2/go-ten-tiem-v2.mp4) và X2. Hai cột đầu trích trực tiếp từ MP4 đã kiểm SHA-256. Chọn thời điểm theo nội dung cảnh vì ba bản có độ dài khác nhau.

| PNG gốc X2 | Giây X2 | Giây Claude và V2 | Mốc đối chiếu |
|---|---:|---:|---|
| [01 · Hộp mở](khung/01-0078.png) | 1,300 | 1,0 | [Mở phim](so-sanh/01.jpg) · Claude giới thiệu bốn bước. V2 hỏi chuyện gõ lại giá. X2 đưa hai số lượng khách hay hỏi vào cùng hình hộp quà. |
| [02 · Khu vực](khung/02-0394.png) | 6,567 | 9,1 | [Gõ khu vực](so-sanh/02.jpg) · Mốc Claude cắt mép phải ô, nút và biển. X2 giữ được cả ba như hướng sửa ở V2. |
| [03 · Hai giá và ảnh mới](khung/03-0685.png) | 11,417 | 14,8 | [Hai ô giá](so-sanh/03.jpg) · X2 cho xem cả số lượng, đơn giá và ảnh vừa thay trong cùng bước. |
| [04 · Mứt quất](khung/04-0810.png) | 13,500 | 15,8 | [Đi sâu vào cảnh](so-sanh/04.jpg) · Claude tiến gần ngôi nhà, V2 giữ toàn cảnh. X2 lấy nét vào mứt, để hạt điều mờ ở tiền cảnh. |
| [05 · Trang của tiệm](khung/05-1158.png) | 19,300 | 22,6 | [Xem kết quả](so-sanh/05.jpg) · Hai giá kèm số lượng và đơn vị trên trang thật. Nút hỏi đặt hộp thuộc trang ví dụ. |
| [06 · Giá dựng trang](khung/06-1440.png) | 24,000 | 28,5 | [Lời mời nhắn](so-sanh/06.jpg) · Khác với thẻ V2, nút và phí đã được đưa lên gần giữa để chừa chỗ cho giao diện Reels. |

**Hai điểm hơn mốc Claude** là người xem có thể nhận ra ngay ngành hàng và việc phải gõ lại giá ở ảnh 01, và đọc trọn tên tiệm cùng khu vực mà vẫn thấy nút tiếp tục ở ảnh 02.

**Chỗ yếu nhất còn lại** là sự liền mạch giữa ảnh 03 và 04. Ảnh nhìn từ trên xuống dùng tài sản X1. Cảnh cận được dựng lại bằng hình khối Blender theo cùng khay, nên từng miếng mứt có thể xê dịch khi đổi góc. Sau khi duyệt, cần kiểm đường viền khay, vị trí quả và độ nét lúc vào và ra. Chưa thể chấm chuyển động hay cảm giác nghe từ ảnh tĩnh.

## Timeline dự kiến

Tính từ khung 0. Mỗi khoảng dưới đây tính cả hai khung ghi ở hai đầu. [Các mốc bấm và từng ký tự](kiem.json) dùng chung đồng hồ với [máy và con trỏ](../src/qua-tet/canh.js). Dự kiến hòa hình 8 khung khi đổi bước theo hướng dẫn của Claude.

| Giây | Khung | Máy, ánh sáng và thao tác |
|---|---|---|
| 0–3 | 0–179 | Hộp đỏ vàng trên nền đỏ sẫm. Câu hỏi 30 hộp, 80 hộp xuất hiện ngay. Từ khung 135 máy tiến về ô tên. |
| 3–4,633 | 180–277 | Bấm ô tên ở 180. Gõ “Gánh Chạp” từ 191 đến 249. Lùi nhẹ cho thấy tên trên biển. |
| 4,633–6,817 | 278–408 | Bấm sang khu vực ở 278. Gõ “Quận 7” từ 311 đến 351. Máy nghiêng sang bên kia, giữ trọn nút và ảnh hộp. |
| 6,817–11,2 | 409–671 | Bấm tiếp ở 409. Tiến gần hai ô. Gõ 520000 từ 436 đến 471 cho 30–49 hộp. Bấm ô hai ở 520, gõ 490000 từ 536 đến 571 cho 50–99 hộp. Lùi về khay, nền bắt đầu sáng. |
| 11,2–12,333 | 672–739 | Bấm “Đổi ảnh hộp” ở 672, chọn ảnh dọc. X1 tự cắt giữa. Từ 710 đến 762 tăng độ phóng từ 1,82 lên 4,6 lần, tâm máy nằm trên khay. |
| 12,333–15 | 740–899 | Chuyển vào khay 3D từ trên cao ở 740, lướt qua nắp trà ở 776, mứt quất ở 810, hạt điều ở 840. Nguồn sáng bên trái tăng từ 1.650 lên 8.450 rồi hạ về 6.700. Trở lại góc cao ở 865, lùi về trang từ 852 đến 898. |
| 15–17,25 | 900–1034 | Bấm tiếp ở 900. Chọn Hồng ở 938, Vàng ở 982. Máy lùi để thấy màu mới trên trang, nền chuyển sang nắng ấm. |
| 17,25–22 | 1035–1319 | Bấm “Xem trang của bạn” ở 1035. Giữ hai mức 520.000đ/hộp và 490.000đ/hộp. Cuộn 287 px từ 1170 đến 1218, lùi về hộp quà từ 1250 đến 1312. |
| 22–26 | 1320–1559 | Giữ thẻ đủ 240 khung. Dựng trang 1.490.000đ, phác màn đầu miễn phí, ưng mới cọc, 2 vòng sửa. Phí nền tảng và tên miền nếu cần trả trực tiếp cho hãng. Con trỏ lướt đến nút duy nhất “Nhắn QUÀ TẾT”, bấm minh họa ở 1440. |

## Bằng chứng kiểm tại máy

- [Ảnh trình duyệt X1](thao-tac.jpg) ghi lại lúc nhập tên, nhập đủ hai giá, chọn Hồng và chọn Vàng. Đây là bốn trạng thái giao diện ở 390 × 844. Phông Be Vietnam Pro và Phudu lấy tại chỗ. Ẩn thanh công cụ chủ tiệm, hoạt ảnh mặc định và dấu nháy khi chụp. Không sửa trang X1.
- Chromium chạy [trang X1](../../trang-mau/qua-tet/thu/index.html) từ tệp cục bộ. Bấm trúng 9/9 vị trí trên trang, nhập đúng ô, không có lỗi trang. Đã đọc lại tên, khu vực, cả hai giá và màu Vàng từ kết quả. Không bấm đặt hàng hay gửi tin.
- Ảnh mở dùng [hộp có nắp](../../trang-mau/qua-tet/hop-mo.jpg). Tạo ảnh thử dọc 1600 × 2000 bằng cách nối nền trên dưới [ảnh sáu món](../../trang-mau/qua-tet/sau-mon.jpg). Chọn tệp qua bộ chọn của trình duyệt. X1 cắt thành 1200 × 1080, đủ sáu món. Sai khác tuyệt đối trung bình vùng ảnh gốc sau thu nhỏ và nén là 4,82 trên 255.
- Đã sửa phần chữ sát mép hộp ở ảnh 01, hạ dòng ví dụ ở ảnh 03 và tách tiêu đề khỏi cửa sổ ở ảnh 05. Ảnh 06 có nút ở x 119–885, y 1146–1288. Đầu trỏ ở (789, 1184). Phần chữ và nút chừa 156 px bên phải và 478 px phía dưới. Đã kiểm tọa độ trên ảnh, chưa kiểm trực tiếp trong ứng dụng Reels.
- [Hiệu ứng tự tổng hợp](../src/qua-tet/tieng.py) gồm 27 tiếng phím và 10 tiếng bấm, tính cả cú bấm minh họa trên thẻ. Tần số 48 kHz, mỗi khung 800 mẫu. Khoảng ngắn nhất 4.800 mẫu, tiếng phím dài 2.784 mẫu, tiếng bấm dài 4.080 mẫu. Không chồng mốc. Chưa xuất WAV, chưa nghe liền mạch, chưa đo âm lượng phim.
- [Kết quả máy kiểm](kiem.json) gồm tọa độ, trạng thái cuối, sai khác ảnh, SHA-256 của sáu PNG và 37 mốc tiếng. Chờ Raphael chấm QC100 cho phần khung.

## Chạy lại riêng phần duyệt ảnh

Cần Node với Playwright và Chromium, Python với Pillow, NumPy và SciPy, Blender 4.3, FFmpeg và Git có hai commit tham chiếu. Chạy từ gốc kho. Dùng lại thư mục tạm để tận dụng ảnh X1 theo mã băm và các ảnh trích từ phim. Khi sửa mô hình cần tạo lại riêng ảnh khay.

```bash
set -e
cd marketing/video-app/src/qua-tet
D=$(mktemp -d)
out="$D/duyet"
node canh.js > "$D/events.json"
node ui.js "$D"
blender -b -t 2 -P khay.py -- "$D/khay.png" 100 16
node khung.js "$D" "$out/khung"
python3 -B tieng.py "$D/events.json"
python3 -B kiem.py "$D" "$out"
```

Bộ dựng dùng phép chiếu, đường lướt và cách tính cuộn của [sân khấu Claude](../src/huong-dan/san.js). [Khay Blender](../src/qua-tet/khay.py) chỉ xuất khung 810. [Bộ chụp](../src/qua-tet/khung.js) chỉ xuất sáu ảnh đã chọn.
