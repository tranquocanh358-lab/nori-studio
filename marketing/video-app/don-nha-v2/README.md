# Gõ tên tiệm · Dọn nhà Tết

[Bản xem nội bộ 32 giây](go-ten-tiem-v2.mp4) · [Mỗi giây một ảnh](32-giay.jpg) · [Mã nguồn và cách chạy](../src/huong-dan/v2/README.md)

**Chờ Raphael chấm chéo và Quốc Anh duyệt.** Tên tiệm, khu vực và hai giá dọn là ví dụ. Chưa đăng phim.

## Đặt cạnh bản Claude

Ở nhánh `claude/awesome-ramanujan-x072nr` tại `f8deb7b`, lệnh
`git ls-tree f8deb7b marketing/video-app/go-ten-tiem.mp4` không trả tệp.
Chưa xem MP4 gốc. Bên trái là ảnh lấy từ `san.html`, `canh.js` và `san.js`
của Claude bằng cách gọi `seek(t)` như trong `dung.js`. Hai bản cùng dùng
ảnh nhà WebP trong kho và bản đồ độ sâu dựng từ cảnh Blender của Claude.
Bên phải là ảnh giải mã từ MP4 mới, làm tròn tới khung gần nhất, lệch tối đa
1/60 giây. Mỗi bên 1080 × 1920. Chỉ so bố cục và nội dung tại các mốc này.

| Giây | Khung phim | Claude bên trái, V2 bên phải | Điểm cần soi |
| --- | --- | --- | --- |
| 1,00 | [030](khung/030.jpg) | [Mở đầu](so-sanh/030.jpg) | **Cải thiện 1.** Câu “Xem thử trang web trong 4 bước” đổi thành “Khách hỏi giá, lại gõ bảng giá?” cùng nhãn Dọn nhà Tết và Quảng cáo. Tắt tiếng vẫn thấy nghề và việc mất công. |
| 5,45 | [164](khung/164.jpg) | [Tên](so-sanh/164.jpg) | Chữ H cuối đang bay từ ô tên xuống biển. Dòng báo ví dụ nằm ở đầu giao diện. |
| 9,10 | [273](khung/273.jpg) | [Khu vực](so-sanh/273.jpg) | **Cải thiện 2.** Ở mốc Claude, mép phải cắt tên trên biển và nút Bật đèn. V2 giữ trọn cả hai cùng ô Quận 7. |
| 14,75 | [442](khung/442.jpg) | [Giá](so-sanh/442.jpg) | Hai ô 1.100.000 và 2.300.000. Con trỏ đã tránh chữ Bật đèn. |
| 20,25 | [608](khung/608.jpg) | [Màu](so-sanh/608.jpg) | Nhìn thấy cả bốn lựa chọn, con trỏ bấm Trời và biển chuyển xanh. |
| 28,60 | [858](khung/858.jpg) | [Lời mời](so-sanh/858.jpg) | Bỏ ô nhập trống và lời mời bấm link. Biển ghi “Tiệm minh họa”. Chỉ còn giá dựng trang 1.490.000đ và một lời mời nhắn DỌN NHÀ. |

**Lỗi nặng nhất lúc thử** là giá dọn ví dụ và giá dựng trang cùng xuất hiện ở đoạn chốt, dễ khiến người xem hiểu sai giá bán. Đã bỏ giá dọn trên biển ở thẻ cuối trước khi xuất phim. **Điểm yếu còn lại** là hai dòng phí nền tảng và tên miền nhỏ hơn phần ưu đãi, cần đọc kỹ trên điện thoại. Ảnh màu nhà nguồn 1080 × 1188 cũng giới hạn độ mịn ở lan can khi máy tiến gần.

## Codex tự kiểm 93/100

Dùng năm câu kiểm phim trong [bàn giao](../../phoi-hop/ban-giao.md), mỗi ô 20 điểm. Đây là điểm tự đánh giá, chưa có điểm của Raphael.

| Tiêu chí | Điểm | Bằng chứng và chỗ trừ |
| --- | ---: | --- |
| Hiểu trong 3 giây tắt tiếng | 19 | Khung 030 gọi đúng nghề, hỏi thẳng chuyện gõ lại bảng giá. Chưa thử với chủ tiệm thật. |
| Nhịp chuyển động | 18 | [32 ảnh](32-giay.jpg) từ 0,5 đến 31,5 giây. Máy đi từ ô nhập tới phòng vừa sáng, rồi lùi để xem kết quả. Hai giây cuối ít chuyển động để đọc điều kiện. |
| Bố cục khi dừng hình | 18 | Sáu ảnh đủ cỡ ở trên. Kiểm thêm khung 738 lúc cuộn tới bảng giá và 885 lúc bấm. Dòng phí nhỏ, mép lan can chưa thật mịn. |
| Nguồn sáng trong cảnh | 19 | So khung 164, 273, 442 và 608. Từng phòng sáng sau thao tác, tới bước màu chuyển sang ban ngày. Chuyển từ tối sang vàng ở khung 544 khá nhanh. |
| Liền cảnh và khớp tiếng | 19 | Đã soi mốc chữ H đáp, ba lần tiến vào nhà, cuộn bảng giá và thẻ cuối. Tiếng gõ theo từng ký tự, hình cập nhật theo bước 1/30 giây. Chỉ có khung tham chiếu Claude để đối chiếu. |

## Kiểm tệp cuối

Đã xem sáu ảnh thử đủ cỡ rồi xuất một lần trong 138,45 giây trên máy dựng.
Dùng lại 47 trạng thái trang thật và tài sản nhà trong cache, ghi thẳng từng khung vào FFmpeg.
Khung 738 ở giây 24,6 cho thấy trang mẫu đã nhận cả hai giá. Khung 858 có phác màn đầu miễn phí, ưng mới cọc, hai vòng sửa và phí nền tảng, tên miền trả trực tiếp cho hãng nếu cần.

- FFprobe và Video Understanding ghi nhận phim dọc 1080 × 1920, 30 hình/giây, 32 giây có tiếng. H.264, AAC stereo 48 kHz, 27.472.287 byte.
- OpenCV đọc đủ 960 khung. Khi thu xuống 270 × 480 để dò, không có hai khung liên tiếp giống hệt nhau. Độ lệch chuẩn độ sáng từng khung trên 12.
- FFmpeg đo −14,7 LUFS, dải 3,5 LU và đỉnh thực −2,0 dBTP. Tương quan tín hiệu dải cao với từng hiệu ứng gốc tìm thấy 11/11 tiếng bấm và 36/36 tiếng gõ, thấp nhất lần lượt 0,811 và 0,568. Tất cả trễ 2 ms so với lịch âm thanh, lần bấm cuối tại 29,502 giây. Phép này đo tiếng sau nén, độ phân giải thời gian của hình là 33,3 ms.
- SHA-256 của MP4 là `de67bb9c278f493537cd40fed221abf942ed51c21b1374fada2acec3724346ec`.

Lệnh kiểm từ gốc kho với cache đã chuẩn bị theo [hướng dẫn](../src/huong-dan/v2/README.md). Dùng thư mục tạm để giữ nguyên sáu ảnh đã nộp.

```sh
src=marketing/video-app/src/huong-dan/v2
cache="$(pwd)/../cache-don-nha"
out="$(mktemp -d)"
cp marketing/video-app/don-nha-v2/go-ten-tiem-v2.mp4 "$out/"
sha256sum "$out/go-ten-tiem-v2.mp4"
sh "$src/run.sh" "$cache" qc "$out"
```
