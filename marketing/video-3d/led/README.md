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

## Tự hỏi như khách trước khi chào (chủ kênh nhắc 01/01/2027)
Câu hỏi: "Mình là khách, mình có trả 490.000đ cho cái này không?" Chưa trả lời được "có" thì sửa hàng trước, chào sau.

Chấm ngày 01/01 (Claude tự chấm, **chưa có khách thật nào xác nhận**):
- **Có thể mua:** công ty nhỏ, trẻ, cần gấp, không có người thiết kế.
- **Chưa mua:** công ty nghiêm túc (Bé Dê đeo kính, áo GOAT chiếm một góc), nơi tổ chức sự kiện có người làm hình sẵn, sân khấu có màn LED không phải tỉ lệ 16:9.
- **Cần sửa trước khi chào:** (1) bản không có Bé Dê, sang hơn; (2) bản cho màn LED dài ngang; (3) thêm một màn "Vinh danh" cùng bộ, để khách thấy mua một bộ chứ không phải một nền.

## Hàng chờ (chủ kênh duyệt 01/01/2027, 21:15)
1. Chào thêm nhóm **cho thuê màn LED, âm thanh ánh sáng** bằng chính mẫu tất niên 490.000đ. Tin vẫn gom cho chủ kênh duyệt trước khi gửi.
2. **Mẫu nền LED đám cưới**, ghép tên cô dâu chú rể, tên giả. Chỉ làm mẫu cho chủ kênh xem, **chưa bán, chưa đặt giá**. Làm sau khi tập 2 và mẫu tất niên xong.
   **02/01 07:50: có ảnh đích** `src/du-an/led-cuoi.js` (`VAR=led-cuoi PHU=48 node dung-led.js <thư mục> --s 2`), vườn đêm xanh ngọc, cổng trăng hoa hồng, tên giả. Chưa diễn hoạt, chờ chủ kênh xem. Phông Great Vibes (giấy phép mở OFL): chữ A hoa dễ đọc nhầm thành U, tên có chữ A phải soi kỹ hoặc đổi phông. Hoa nhiều cánh phải tăng `shadow.normalBias`, không thì nổi sọc.
3. Nền tân niên, khai trương: để sát Tết (06/02/2027).

**Bản sang đã xong (01/01/2027, 21:26):** `nen-sang.mp4`, 360 khung. Ghép màn chính và "Vinh danh" mỗi màn khoảng 60 giây, file khoảng 20 MB. Nén phải có `-tune grain` (máy ghép tự thêm), không thì hạt nhiễu rơi rụng làm mối nối nhích. Trượt ở `kiem-led.py` thì so với ảnh gốc chưa nén trước, đừng nới ngưỡng cho đậu.

## Bảng mẫu cho khách chọn (chủ kênh chốt 01/01: nhiều lựa chọn, thêm bản Gen Z cợt nhả)
- **Sang, bình mai**: bán được, lệnh ở trên. `TILE=2:1` cho màn 6x3 mét, `TILE=4:3` cho màn 4x3 mét: đã dựng trọn phim 02/01 bằng `--kieu sang --ti-le 2:1|4:3`, cả hai ĐẠT `kiem-led.py`, mất 1 đến 1,5 phút. Bốn mẫu kia vẫn chỉ 16:9, khách màn khác cỡ thì mời bình mai.
- **Bé Dê tung lì xì**: bán được, chỉ 16:9.
- **Gen Z 1 Sàn nhảy aura, 2 Deadline để sang năm, 3 Lì xì bỏ trốn** (`src/du-an/led-genz.js`, `VAR=led-gz1|2|3`): MỚI LÀ ẢNH ĐÍCH, chờ chủ kênh duyệt, chưa diễn hoạt, **chưa được chào khách**.
- Khi diễn hoạt: tên khách ghép sau bằng `ghep-led.py` (cần kiểu chữ khối tròn vui, màu theo mẫu), không dựng lại 3D cho từng đơn.
- **Bài học 01/01 (bản ảnh đầu bị chủ kênh chê):** mỗi mẫu phải có bối cảnh và bố cục riêng, không dùng chung nền tia quạt; luôn có đủ logo, tên, dòng "Tất niên · Xuân Đinh Mùi"; không vật gì được che chữ; chữ có chuyển màu, vệt bóng, viền dày; mỗi mẫu ít nhất 3 trò đùa đọc được từ xa; mặt phẳng tự tạo phải gọi `computeVertexNormals`, thiếu là đen và lóa trắng cả hình.
- **Đơn mẫu Gen Z** (cả 3 mẫu đạt 02/01): trong `src/`, `python3 ghep-genz.py --mau-so 1 --ten "CÔNG TY CỔ PHẦN|SAO MAI" --logo <logo> --mau --ra <ngoài kho>/xem-thu.mp4`, xong `python3 kiem-led.py <file>`. Bỏ `--mau` là bản sạch. Dấu `|` tách dòng nhỏ và tên lớn.
- Nền sạch `led/nen-genz-N.mp4` **không nằm trong kho** (kho công khai). Mất thì dựng lại: `sh goi.sh led-gzN <thư mục có node_modules>`, `LOP=1 VAR=led-gzN TAB=4 PHU=12 node dung-led.js <thư mục> 0 360`, khoảng 20 phút.

## Đoạn mở đầu và nhạc (chủ kênh yêu cầu 02/01)
- Mở đầu 7,2 giây, dùng chung cho mọi mẫu: 2027 bay vào đá văng 2026, rồi cầm dây kéo từ từ tấm chào mừng vào. Cảnh ở `src/du-an/led-mo.js`, khách mới **không phải dựng lại**, chỉ ghép.
- Đoạn mở đã dựng nằm ở `led/mo-dau-2027.mp4` (hàng bán nên không đưa lên kho công khai; mất thì dựng lại: `VAR=led-mo TAB=4 PHU=20 node dung-led.js <thư mục> 0 216`).
- Ghép: trong `src/`, `python3 ghep-mo.py --mo ../led/mo-dau-2027.mp4 --lap <bản ghep-genz đã có tên> --vong 4 --nhac <nhạc> --ra <ngoài kho>/day-du.mp4`. `--vong 0` chỉ ra đoạn mở.
- Nhạc: `python3 nhac-tet.py mo.wav` (có đoạn mở) và `--lap lap.wav` (48 giây, nối vòng). Chủ kênh muốn **hăng say, tươi vui, nhảy Tết**: kick dồn, bass nhún, đàn tranh, sáo, trống lân, pháo, hô "Hê!", **giai điệu tự soạn**, 120 nhịp/phút khớp nhân vật nhảy. Không dùng bài Tết có sẵn khi chưa mua quyền.
- Giao khách 3 file: đoạn mở chạy một lần, phim lặp, bản đầy đủ có nhạc.
- **Chủ kênh duyệt 02/01: đoạn mở và nhạc nhảy Tết dùng cho cả 3 mẫu Gen Z.** Bản xem thử gửi khách: thêm `--mau` và lấy phim lặp bản `--mau`, để đoạn mở cũng có dấu chìm.
- **02/01: sửa chữ hai dòng của 3 mẫu Gen Z.** Trước đây dòng nhỏ đè lên dấu của dòng to ("CỦA", "BẠN"). Giờ `keo()` trong `led-genz.js` đo đúng đỉnh chữ kể cả dấu rồi mới đặt dòng nhỏ. Máy mới phải chạy `sh goi.sh led-gz1|2|3` lại, file `goi-*` cũ còn lỗi. Đơn thật: tên có dấu hỏi, ngã, mũ ở dòng to thì nhìn ảnh `--anh 4` trước khi ghép trọn.
