# Việc của Codex

Vai: **thợ code làm ra đường bán hàng**. Claude giao, chấm, xin chủ kênh duyệt rồi mới đưa lên mạng. Raphael canh khách, đăng bài. Xong việc nào ghi dòng nộp vào `codex-so.md` trên nhánh của bạn.

**Vì sao làm hai món này:** đã có hàng và có chỗ nhắn, nhưng 0 người hỏi. Giờ khách phải nhắn Trang rồi chờ mới biết clip của mình ra sao. Cho họ tự gõ tên và thấy ngay thì dễ hỏi hơn. Đây là giả thuyết, chưa có số chứng minh.

## C1 · Trang "Gõ tên, Bé Dê giơ bảng" (làm trước)
Nhánh `codex/ten-thu`, thư mục `ten/` ở gốc kho.

**Khách làm gì:** mở trên điện thoại, gõ tên và câu chúc, thấy ngay Bé Dê giơ bảng đỏ dát vàng có tên đó. Lưu ảnh có dấu mẫu gửi bạn bè, hoặc bấm "Đặt clip này, 49.000đ" để nhắn Trang Mùi Aura.

**Đồ có sẵn:** `marketing/video-3d/goi-ten/` (đọc README: `nen-do.mp4`, `nen-vang.mp4`, `du-lieu.npz`, `nen.json`) và `marketing/video-3d/src/ghep-ten.py` (cách vẽ chữ, luật kiểm chữ, cách ghép). Phông là Dela Gothic One, bản quyền mở OFL, file phông chưa có trên nhánh này: lấy từ gói `@fontsource/dela-gothic-one`, kèm file giấy phép.

**Cách làm gợi ý:** chọn một khung đứng đẹp nhất sau khi bảng bung hết. Xuất từ hai nền ra ảnh đỏ, ảnh vàng và lưới tọa độ của đúng khung đó. Trên trình duyệt vẽ chữ ra tấm phẳng, bẻ theo lưới, chỗ có mực thì lấy ảnh vàng, y như `ghep-ten.py`. Chạy bằng WebGL, máy không có thì dùng canvas thường.

**Phải đạt**
- Ảnh ghép trên web gần như trùng ảnh của `ghep-ten.py` cùng khung, cùng chữ. Tay, tai, giấy vụn vẫn che trước chữ. Nộp ảnh so cạnh nhau với 4 tên: "An", "Bảo Bảo", "Nguyễn Hoàng Phương Uyên", "Sếp Tuấn".
- Tên tối đa 24 ký tự, câu tối đa 28, đủ dấu tiếng Việt. Luật chặn và cảnh báo giống `kiem()`; bị cảnh báo thì nói nhẹ nhàng, không cho lưu ảnh.
- Gõ xong hình đổi trong 0,2 giây. Lần tải đầu dưới 1,2 MB, **không** tải các mp4 nền.
- Ảnh lưu về có dấu "BẢN XEM THỬ" và "Mùi Aura" chéo cả khung. Dùng nút chia sẻ của điện thoại nếu có, không thì tải xuống. Safari iPhone phải chạy.
- Tên khách gõ **không** gửi đi đâu, không lên địa chỉ trang, không lưu máy chủ. Ghi điều đó trên trang.
- Nút đặt: chép sẵn câu "Mình đặt clip Bé Dê: tên …, câu …" rồi mở `https://m.me/muiaura.stu`. Có chữ báo "đã chép, dán vào khung chat". Đừng giả định Messenger tự điền chữ.
- Giá đúng như đã duyệt: 1 tên 49.000đ, 5 tên 149.000đ, xem clip thử trước rồi mới trả tiền. Có dòng "dựng 3D bằng code, có AI hỗ trợ". Không thêm giảm giá, không đồng hồ đếm ngược.
- Hình là chính, chữ ít. Đỏ, vàng, tinh thần hip hop Tết của clip, không mẫu trang bán phần mềm. Kiểm ở 390×844 và 1280×900, không tràn ngang, chữ ≥ 16 px, dùng được bằng bàn phím.
- Đặt `noindex` cho tới khi được duyệt.

## C2 · Trang "Gõ tên công ty, thấy màn hình LED" (sau khi C1 đạt)
Nhánh `codex/led-thu`, thư mục `led/`. Cùng ý với C1, dùng `marketing/video-3d/led/` và `ghep-led.py`: gõ tên công ty, chọn logo từ máy (logo ở nguyên trên máy khách), thấy khung hình ngang có dấu mẫu, nút nhắn Trang. Giá 490.000đ một bản, xem thử trước rồi mới trả tiền.

## Chấm
Claude so ảnh, chạy thử trang, rồi ghi Đạt hoặc Sửa vào cuối file này.
