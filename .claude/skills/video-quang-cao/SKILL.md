---
name: video-quang-cao
description: Làm video quảng cáo dọc kiểu ra mắt app (giao diện 3D, máy quay lao vào chi tiết, nhòe chuyển động, con trỏ phát sáng, con số đập theo nhịp nhạc) cho sản phẩm affiliate hoặc dịch vụ của Nori. Dùng khi được yêu cầu làm video, clip, reel, quảng cáo sản phẩm, hoặc làm thêm bản mới của video LadiPage.
---

# Video quảng cáo kiểu ra mắt app

Video có người nói trước máy thì đọc `hoc-tu-video-nguoi-noi.md` trước. File đó cũng ghi cách tránh nhìn giống hàng AI làm sẵn.

**Mặc định từ 28/12/2026: hoạt hình 3D cợt nhả** ở `marketing/video-3d/src/`. Chép `du-an/tet-lay2.js` thành dự án mới rồi đổi câu chuyện, màu, đạo cụ. Đọc mục "Chuẩn hoạt hình 3D" bên dưới trước.

**Cần bản sang, có ảnh chụp màn hình app hoặc web thật** thì dùng `marketing/video-app/src/`: chép `du-an/tet.js` và `chup-tet.js` thành dự án mới, đổi ảnh, chữ, màu, rồi chạy `build.sh`. Xem nhanh từng giây trước khi render.

**Quảng cáo dịch vụ, trang web, công cụ (chủ kênh chọn 29/12/2026): hướng dẫn từng bước "ảo diệu"** ở `marketing/video-app/src/huong-dan/`. Trang thật chạy trong cửa sổ nổi, máy quay phóng vào phóng ra, con trỏ lướt, bấm có tiếng, mỗi bước một thay đổi nhìn thấy được. Đọc `LAM-TIEP.md` trong thư mục đó.

Mẫu chạy được: `marketing/affiliate-ladipage/src/`. Bắt đầu từ bản sao của thư mục đó, đừng viết lại từ đầu.

## Gu của chủ dự án: Gen Z, chọn đúng một kiểu cho mỗi video

Chủ dự án góp ý ngày 28/12/2026. Bản sạch sẽ, đều đều ở giữa thì coi như chưa đạt. Cùng ngày, chủ dự án **chốt kiểu cợt nhả** làm mặc định, và chê bản `tet-lay` chuyển động chưa mượt, trông củ chuối. Kiểu sang chỉ làm khi khách cần.

| | **Sang** (`du-an/tet-sang.js`) | **Cợt nhả** (`du-an/tet-lay.js`) |
|---|---|---|
| Hợp với | Homestay đẹp, spa, trang sức, khách trả giá cao | TikTok, quán ăn, app, khách trẻ |
| Màu | Một gam sẫm, sâu, đổi rất ít | Mỗi cảnh một màu chói, cắt thẳng |
| Chữ | Mảnh, có chân (Viaoda Libre), ít chữ | Dày, to (Dela Gothic One), nói như bạn bè |
| Chuyển động | Chậm, tan vào nhau, ánh sáng lướt trên viền máy | Rung, bật, rơi, nảy. Sản phẩm là nhân vật có mặt mũi |
| Nhạc | Piano vang, không trống | Lén lút, **im bặt đúng lúc gây cười**, rồi vào nhịp mạnh |
| Câu chuyện | Một ước muốn: "Tết này, chủ nhà cũng được nghỉ" | Một nỗi khổ ai cũng biết, phóng đại lên, rồi lật ngược |

- Cợt nhả là trêu **tình huống** hoặc tự trêu mình. Không trêu khách, ngoại hình, vùng miền hay người thật.
- Một video tối đa một từ lóng. Từ lóng cũ nhanh, nên để hình gây cười thay cho chữ.
- Không dùng nhạc, hình meme hay giọng của người khác. Tự vẽ, tự làm nhạc.

## Chuẩn hoạt hình 3D (`marketing/video-3d/src/`)

Bản `tet-lay` bị chê vì: 30 khung/giây, mặt nhảy qua lại giữa 2 hình, mỗi cảnh là một nền phẳng với chữ dán lên. Đừng lặp lại.

- **60 khung/giây, 9 đến 14 khung phụ mỗi khung.** Mỗi khung phụ lệch thời gian, điểm ảnh, ống kính và đèn, nên nhòe chuyển động, xóa phông và bóng mềm đều là thật.
- **Lò xo cho mọi thứ** (`kenh`): chỉ đặt đích, lò xo tự tạo chuyển động. Mắt, lông mày, tay, chân có độ cứng khác nhau nên tới nơi lệch nhau. Không đổi hình đột ngột, miệng cũng vẽ bằng thông số.
- **Lấy đà, bật, dẹp xuống khi chạm đất** ở mọi cú nhảy. Vật rơi trúng người thì người phải lún.
- **Vật lý thật** (rapier) cho thứ rơi, đổ, nổ. Tính sẵn một lần rồi phát lại.
- **Một cú máy liền.** Đổi cảnh bằng màu loang ra từ chỗ nhân vật chạm đất, không cắt.
- **Có lúc chậm, có lúc im.** Khoảng 1 giây im bặt trước cú nổ, rồi quay chậm.
- **Chữ là khối 3D** trong cảnh, không dán lên màn hình. Mỗi cảnh tối đa 4 từ.
- **Tiếng động lấy từ sự kiện của cảnh** (`dung.js --e` rồi `nhac.py`): mỗi tin rơi, mỗi cú chạm đều có tiếng đúng lúc.

Cách chạy: `goi.sh` đóng gói, `dung.js --s` xem từng khoảnh khắc, `NHO=1 dung.js <thư mục> 0 <số khung>` dựng nháp nhỏ để soi chuyển động, đạt rồi mới dựng đủ và ghép bằng `ghep.sh`.

## Trình tự

1. **Lấy dữ kiện thật.** Đọc trang giá và chính sách affiliate của hãng, ghi ngày đọc. Không có nguồn thì không đưa số lên hình. Đối chiếu từng tính năng và con số với **đúng cột của gói** được nhắc trong video: tổng của hãng thường lớn hơn phần gói 0đ có.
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

## Mỗi video mới phải lên một bậc

Chủ dự án yêu cầu: video sau phải xịn hơn video trước. Đổi chữ và màu trên khung cũ không tính là video mới.

1. **Trước khi dựng**, mở video gần nhất, ghi 2 điểm yếu nhất của nó. Video mới phải sửa cả 2.
2. **Thêm đúng 1 kỹ thuật chưa từng dùng** (cột "Mới" trong sổ), và đổi câu chuyện hoặc cách mở đầu. Thêm nhiều quá thì rối và không biết cái nào có tác dụng.
3. **Kỹ thuật phải phục vụ ý.** Bỏ nó đi mà người xem vẫn hiểu y như cũ thì chọn cái khác.
4. **So cạnh nhau** khung ở giây 0, 1, 3 và 4 khung đẹp nhất của bản mới với bản cũ. Không thấy hơn rõ thì chưa gửi.
5. **Sau 3 ngày đăng**, ghi tỷ lệ xem hết và thời gian xem trung bình vào sổ. Đẹp hơn mà người xem bỏ sớm hơn thì bậc đó coi như trượt.

| Bậc | Video | Mới | Điểm yếu còn lại | Xem hết |
|---|---|---|---|---|
| 1 | `reel-01` | Dựng bằng code, chữ động | Phẳng, không có chiều sâu | |
| 2 | `clip-01-them-2-ly` | Kể bằng số liệu, một ý duy nhất | Chuyển cảnh đơn giản, không có nhòe | |
| 3 | `ladipage-*` (5 bản) | Máy quay 3D, nhòe thật, cắt theo nhạc | Không có giọng đọc, không có cảnh thật, 5 bản chung một khung | |
| 4 | `clip-02-ba-viec-0d` (đang chờ cảnh quay) | Người thật nói, tách nền, chữ nằm sau đầu, màn hình thật làm bằng chứng | | |
| 5 | `video-app/tet`, `cafe-en`, `tet-sang`, `tet-lay` | Điện thoại 3D có ánh sáng và bóng thật (WebGL), giấy bay, nhạc tự tổng hợp khớp từng cú chạm | Không có giọng đọc, màn hình phẳng không phản chiếu vật bay | |
| 6 | `video-3d/tet-lay2` | Nhân vật 3D tay chân cao su, vật lý thật, một cú máy liền, 60 khung/giây, quay chậm | Không có giọng đọc, dựng lâu | |
| 7 | `video-app/go-ten-tiem` | Trang thật trong không gian 3D, chữ bay từ ô nhập lên biển hiệu, độ sâu thật, nhạc dày dần theo từng đèn | Căn nhà là ảnh có độ sâu nên không xoay quá 20 độ | |
| 8 | | Nhân vật nói được, miệng khớp lời | | |

## Bắt buộc với video affiliate

- Nhãn "Quảng cáo, có hoa hồng" hiện từ khung đầu tới cảnh kết, cảnh kết ghi rõ ai nhận hoa hồng.
- Giao diện tự vẽ thì ghi "Giao diện minh họa". Không chép logo, không làm như video chính thức của hãng.
- Không bịa đánh giá, số khách hay doanh thu.
- Nhạc phải có giấy phép dùng thương mại. Không đưa file nhạc vào repo.
