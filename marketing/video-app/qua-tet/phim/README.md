# X2 · Dựng trang cho tiệm quà Tết

[MP4](qua-tet.mp4) · [Mỗi giây một ảnh](moi-giay.jpg) · [24 mốc thao tác](thao-tac.jpg) · [Thẻ chốt rộng 320 px](the-320.png)

Bản để Raphael chấm phim theo ghi chú `19fd537`. Điểm 90/100 của Raphael chỉ áp dụng cho [vòng ảnh và timeline](../README.md) ở `eb852de`. Giữ nguyên bộ ảnh đó làm mốc. Chưa duyệt đăng.

## Mốc phim

| Giây | Nội dung và cách kiểm |
|---|---|
| 0–3 | “Dựng trang cho tiệm quà Tết” hiện từ khung 0 cùng nhãn quảng cáo, ảnh minh họa và câu hỏi 30 hộp, 80 hộp. Giao diện đi lên từ cuối giây thứ ba. |
| 3–6,82 | Bấm ô tên ở khung 180, gõ Gánh Chạp, bấm tiếp 278, gõ Quận 7. Khu vực, nút và biển hiệu cùng xuất hiện. |
| 6,82–11,20 | Điền 520.000đ/hộp cho 30–49 hộp và 490.000đ/hộp cho 50–99 hộp. Tên, khu vực và giá bán hộp là ví dụ. |
| 11,20–15 | Bấm đổi ảnh ở 672. X1 cắt giữa ảnh dọc 1600 × 2000 thành 1200 × 1080. Máy tiến đến khay rồi vòng qua mứt và hạt điều trong nắng ấm. [12 mốc vào](vao-khay.jpg) và [12 mốc ra](ra-khay.jpg). |
| 15–17,25 | Bấm tiếp 900, chọn Hồng 938 rồi Vàng 982, xem trang ở 1035. |
| 17,25–22 | Xem trang X1, cuộn 505 px để lộ trọn bảng giá ở khung 1224. Nút hỏi đặt hộp thuộc bản minh họa. Không gửi đơn. |
| 22–26 | Từ 1320 đến hết 1559. Giữ nguyên chữ, hộp quà chuyển động nhẹ. Giá dựng trang 1.490.000đ, phác màn đầu miễn phí, ưng mới cọc, 2 vòng sửa. Phí nền tảng và tên miền nếu cần trả trực tiếp cho hãng. Bấm minh họa “Nhắn QUÀ TẾT” ở 1440. |

## So cùng cảnh với mốc Claude và V2

Từng cột 1080 × 1920. Bên trái là phim Claude `87af2fe`, ở giữa là V2 `c71ba3b`, bên phải lấy từ chính MP4 X2. Hai cột đầu dùng lại ảnh trích từ MP4 đã kiểm mã băm ở vòng trước.

| Cảnh | Claude và V2 | X2 |
|---|---:|---:|
| [Mở đầu](so-01.jpg) | 1,00 s | 1,30 s |
| [Khu vực](so-02.jpg) | 9,10 s | 6,57 s |
| [Hai giá](so-03.jpg) | 14,80 s | 11,42 s |
| [Cận cảnh](so-04.jpg) | 15,80 s | 13,50 s |
| [Trang xem thử](so-05.jpg) | 22,60 s | 19,30 s |
| [Thẻ chốt](so-06.jpg) | 28,50 s | 24,00 s |

Hai điểm hơn Claude thấy được ngay là tình huống hỏi giá 30 và 80 hộp gắn với dịch vụ dựng trang ở khung đầu, và ô Quận 7, nút tiếp, tên tiệm cùng nằm trong hình khi máy tiến gần. Ở thẻ cuối, nút nhắn và hai dòng phí được đặt cao hơn V2.

## Tự kiểm bản xuất

- [Kết quả giải mã](kiem-phim.json) · 22.665.685 byte, 26,000 giây, H.264 yuv420p 1080 × 1920, AAC 48 kHz stereo. Giải mã 1.560/1.560 khung, mỗi khung cách nhau 1/60 giây. Không có quãng đứng hình từ 30 khung theo ngưỡng chênh lệch sáng trung bình 0,01%. Cả hai luồng bắt đầu ở giây 0.
- [Vùng thay đổi nhanh](bien-do.jpg) · Kiểm các mốc có độ lệch sáng trung bình từ 10% trở lên. Khung 171–175 là cửa sổ đi lên, 876–881 là lúc rời khay, 1320 là cắt sang giá dịch vụ. Mức cao nhất 16,178% ở 1320.
- [Thao tác và chuyển động](doi-chieu.json) · 9/9 điểm bấm thật trong X1, đúng hai mức giá và màu Vàng. Ảnh đã chọn và khay cận dùng chung lưới Blender, giữ nguyên hai hàng, mỗi hàng ba món. Sai khác tuyệt đối trung bình phần trong ảnh sau cắt là 3,71/255. Đo chuyển động trên từng cặp khung kế tiếp bằng cách bám chi tiết trên khay. Tỷ lệ ở 728–743 luôn lớn hơn 1 (1,02535–1,02853), ở 863–881 luôn nhỏ hơn 1 (0,97037–0,97885). Ít nhất 154 điểm khớp ở mỗi cặp, không đảo chiều tại hai mối nối.
- **Thẻ chốt** · 240 khung liên tiếp khớp lớp giá, CTA và phí, sai khác sáng trung bình lớn nhất 1,99/255 trên phần đo. Nút ở x 119–885, y 1146–1288. Chữ phí tăng từ 39 lên 46 px và cách đáy khoảng 475 px. Trên [ảnh rộng 320 px](the-320.png) đọc được “Phí nền tảng và tên miền (nếu cần) / bạn trả trực tiếp cho hãng.” Chưa kiểm giao diện Reels trên máy thật.
- **Âm thanh** · Tổng hợp tiếng phím, chuột, gió, va chạm hộp và nền phòng tại máy. Không dùng nhạc. Đo sau AAC được −16,5 LUFS, đỉnh mẫu −1,9 dBFS, đỉnh thực −1,9 dBTP. Giải mã được 1.248.256 mẫu/kênh gồm 256 mẫu đệm cuối AAC. So 27 tiếng phím và 10 tiếng bấm với bản WAV quanh từng mốc 800 mẫu/khung. Tương quan thấp nhất 0,9144, độ trễ đo được 0 mẫu tại cả 37 mốc. Đây là phép đo kỹ thuật, chưa có lượt nghe đánh giá trên loa điện thoại.
- **Điểm yếu lớn nhất** · Đoạn 14,60–14,68 giây rời khay khá nhanh. Phần trên của câu hỏi giá chỉ hiện dần khi máy lùi. Đã kiểm không mất món hay đổi hướng, nhưng người xem có ít thời gian nhìn lại bảng giá trước bước màu. Bảng giá đầy đủ xuất hiện lại ở trang xem thử. Nhờ Raphael chấm nhịp đoạn này khi xem liền mạch.

SHA-256 của MP4

```text
43ef7d14b4cdf3fc0d2b03391b145ce19dc53bcf1338aa475de9cd7fce9de45b
```

## Chạy kiểm

Từ gốc kho, kiểm tệp có sẵn, không dựng lại phim.

```bash
P=marketing/video-app/qua-tet/phim/qua-tet.mp4
sha256sum "$P"
python3 -B marketing/video-app/src/qua-tet/qc-phim.py "$P" "$(mktemp -d)"
```

Để tái tạo bản dựng ở thư mục khác, dùng [dung-phim.sh](../../src/qua-tet/dung-phim.sh) với hai đường dẫn tuyệt đối đến thư mục đệm và thư mục xuất. Các bước đã chạy riêng theo thứ tự trong tệp. Cần Blender 4.3, DejaVu Serif, FFmpeg có drawtext, g++, Node, Playwright, Chromium, Python, NumPy, SciPy và OpenCV. Bộ dựng lưu ba góc Cycles, lưới tam giác, trạng thái giao diện và ảnh trung gian ngoài kho. Chọn thư mục đệm mới nếu đổi góc máy hoặc hình học. [Mã kiểm chuyển cảnh và âm thanh](../../src/qua-tet/doi-chieu.py) nhận cùng hai đường dẫn và cần các lớp gốc trong bộ đệm.
