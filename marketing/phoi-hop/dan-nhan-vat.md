# Dựng hội bạn và con hẻm trong Blender

Đích hình: `phac/hem-mui-hoi-ban.jpg`, `phac/hem-mui-boi-canh.jpg` (Raphael phác, 28/12). Tính cách: `series-be-de.md`. Giọng: `giong.md`. Dựng bằng `bpy` (pip), xem `marketing/trang-mau/don-nha/nguon/`, `gia-von/nguon/`, và `marketing/video-3d/blender/` ở nhánh `dung-tam/led`.

## Sửa so với phác
- **Trâu Đô:** áo khoác trong phác có sọc song song trên tay, dễ bị coi là nhái hãng thể thao. Thay bằng **một mảng kem to chéo vai**.
- **Loa phòng thu:** màng loa vàng giống một hãng có thật. Đổi sang màng tím, thùng gỗ.
- **Bé Dê:** giữ đầu to và má phính của bản mình, lấy từ phác cái dáng, quần rộng, tai nghe quàng cổ, mảng cam quanh mắt trái của nó, mặt tỉnh bơ.
- Không giống nhân vật có sẵn nào. Vịt và Cú là hai đứa dễ trùng nhất: giữ mũ tím và tật gõ chân, giữ bút marker và lông tím than.

## Chuẩn chi tiết (chủ kênh chê Vịt mốc 1 ngày 28/12: "tạo hình chi tiết vào, nghệ thuật lên")
Mẫu để so: cái ván trượt `marketing/video-3d/hem-mui/do-vat/van/` (ảnh `chuan.jpg`, mã `van.py`). Nhân vật hay đồ vật nào đặt cạnh cái ván mà trông như đất nặn thì **chưa nộp**. Ba tầng bắt buộc:
1. **Dáng** có nhịp: chỗ căng chỗ chùng, chỗ to chỗ thắt. Không khối hộp, không ống trơn.
2. **Bộ phận thật**, tra cách đồ đó được làm ngoài đời: ván 7 lớp gỗ, trục có chốt, cao su, đai ốc; áo có đường may, bo gân, khóa có răng.
3. **Dấu vết sống:** trầy, mòn, bụi, sờn, tem dán, mỗi thứ có lý do. Ván mòn giữa vì trượt lan can, mòn đuôi vì quẹt đất.
Vật liệu: không bề mặt nào một màu đều hay một độ bóng đều. Lớp `V` trong `van.py` là đồ nghề viết vật liệu, dùng chung được. Tranh và chữ vẽ bằng canvas (`ve.html`) rồi dán lên, có mặt nạ trầy riêng.
Ra khung rồi: vật chính nổi hơn nền. Nền loang lổ là tranh mất mắt.

## Tật khi đứng không (luôn chạy, biên độ nhỏ)
Bé Dê cuộn dây tai nghe. Vịt gõ một bàn chân. Trâu rụt vai, tay trong túi. Cú xoay nắp bút cho thẳng. Gà búng dây mic ra nhịp. Bà Rùa xoay ly về đúng vòng nước.

## Bộ điều khiển chung, đứa nào cũng như nhau
Để một động tác viết một lần, đứa nào diễn cũng được. File: `marketing/video-3d/hem-mui/nhan-vat/<ten>.py`, hàm `dung()` trả về một đối tượng có:
- `dat(khung, **thong_so)`: đặt dáng ở một khung, chỉ phụ thuộc thông số đưa vào.
- **Thân:** `goc` (x, y, z, xoay), `hong`, `bung`, `nguc`, `co`, `dau` (mỗi cái ba góc độ), `nen` (nén giãn, giữ thể tích).
- **Tay chân:** `tayT, tayP, chanT, chanP` là điểm đích, khuỷu và gối tự gập; `bantayT/P` từ 0 (xòe) tới 1 (nắm); điểm gắn đồ ở mỗi bàn tay, lưng và đầu.
- **Mặt:** `nhin` (x, y), `miT, miP` (0 mở tới 1 nhắm), `mayT, mayP`, `nghieng`, `mieng` = (mở, ngang, chu), `ma`.
- **Đồ kéo lê** (tai, lông đuôi, dây, vạt áo): tính sẵn bằng lò xo từ quỹ đạo thân, không để người diễn đặt tay.
- `long(muc)`: 0 không lông, 1 nhẹ, 2 cận mặt. Cảnh toàn dùng mức 1.

Mắt là nhãn cầu trong hốc, mí ôm sát. Miệng có hàm dưới, lưỡi, răng khối; sáu hình miệng: A, E/I, O, U, M/B/P, nghỉ. Mỏ vịt, mỏ gà: mỏ dưới mở, khóe mỏ co giãn.

## Con hẻm
Một bộ hình khối, hai bộ đèn (chiều, đêm). Chia mảnh để bật tắt theo cảnh: quán trà đá, phòng thu trên gác, tường graffiti, dốc ván, dãy nhà cuối hẻm, dây điện, cây. Khung phim là **dọc 9:16**, nên khoảng giữa phải đủ trống cho nhảy và trượt, và từng mảnh phải đẹp khi quay cận. Đặt sẵn 10 góc máy dọc có tên.

## Cửa nhận
Đặt cạnh phác, nhìn trên khổ điện thoại phải nhận ra ngay. Xuất kèm bảng 8 nét mặt, 6 hình miệng, một vòng đi bộ, một vòng đứng không. Thời gian dựng một khung ghi rõ.
