---
name: video-quang-cao
description: Làm video quảng cáo dọc kiểu ra mắt app (giao diện 3D, máy quay lao vào chi tiết, nhòe chuyển động, con trỏ phát sáng, con số đập theo nhịp nhạc) cho sản phẩm affiliate hoặc dịch vụ của Nori. Dùng khi được yêu cầu làm video, clip, reel, quảng cáo sản phẩm, hoặc làm thêm bản mới của video LadiPage.
---

# Video quảng cáo kiểu ra mắt app

Mẫu chạy được: `marketing/affiliate-ladipage/src/`. Bắt đầu từ bản sao của thư mục đó, đừng viết lại từ đầu.

## Trình tự

1. **Lấy dữ kiện thật.** Đọc trang giá và chính sách affiliate của hãng, ghi ngày đọc. Không có nguồn thì không đưa số lên hình.
2. **Chọn một nỗi bực cụ thể** của người xem để mở đầu. Ví dụ "47 tin nhắn", không phải "giải pháp toàn diện".
3. **Viết 7 cảnh theo nhịp nhạc** (bảng dưới).
4. **Xem ảnh tĩnh từng nhịp** trước khi render: `VAR=<bản> node render.js <thư mục> --beats 0.5,4,6.8,...`, ghép lại rồi nhìn bằng mắt.
5. **Render:** `sh build.sh <bản> <nhạc.mp3> <thư mục tạm>`, khoảng 3 phút trên máy 4 nhân.
6. **Kiểm tra bản cuối:** 2 khung mỗi giây thành một tấm, soi các khung chuyển cảnh, đo âm lượng (đích -14 đến -15 LUFS, đỉnh dưới -1).

## Nhịp cảnh đã chạy tốt (130 nhịp/phút, 64 nhịp, 29,5 giây)

| Nhịp | Cảnh | Kỹ thuật |
|---|---|---|
| 0–8 | Nỗi bực dồn lên | Máy quay gần rồi lùi, số đếm tăng, lao vào con số, tràn màu đỏ |
| 8–14 | Lời hứa, một câu | Khối 3D bung ra đúng lúc nhạc nổ, danh sách lăn |
| 14–20 | Một thao tác | Máy quay bám theo chữ đang gõ, lao vào nút bấm |
| 20–34 | Sản phẩm tự ráp | Mỗi khối rơi đúng một nhịp, con trỏ có tên và màu riêng, kết bằng khách dùng được |
| 34–44 | Tường nhiều món | Ô 3D gợn sóng, tối dần chừa một ô, nhạc lặng |
| 44–48 | Con số lớn nhất | Tràn màu nhấn, rơi đúng lúc nhạc nổ lại |
| 48–64 | Giá, rồi tên và lời gọi | Số giá đập xuống, tên đứng yên ít nhất 3 giây |

## Quy tắc

- Mỗi cảnh một chuyển động chính. Chữ quan trọng hiện xong phải đứng yên ít nhất 1 giây.
- Vào cảnh nhanh rồi hãm, không chuyển động đều. Đập cả màn hình tối đa 3 lần mỗi video.
- Nhòe chuyển động lấy từ khung phụ (`FAST` và `sub` trong `stage.html`), không dùng bộ lọc blur để giả.
- Thời gian luôn tính từ `t`. Không dùng `Date.now()` hay `Math.random()`.
- Đổi nhạc thì đo lại nhịp và điểm nổ, rồi sửa `BEAT` ở `stage.html`, `render.js` và `B`, `START` ở `audio.py`.
- Chữ nằm giữa y = 230 và y = 1560, tránh vùng nút của Reels và TikTok.

## Bắt buộc với video affiliate

- Nhãn "Quảng cáo, có hoa hồng" hiện từ khung đầu tới cảnh kết, cảnh kết ghi rõ ai nhận hoa hồng.
- Giao diện tự vẽ thì ghi "Giao diện minh họa". Không chép logo, không làm như video chính thức của hãng.
- Không bịa đánh giá, số khách hay doanh thu.
- Nhạc phải có giấy phép dùng thương mại. Không đưa file nhạc vào repo.
