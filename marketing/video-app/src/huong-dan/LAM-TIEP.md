# Phim hướng dẫn từng bước "ảo diệu"

Chủ kênh chọn kiểu này ngày 29/12 cho video quảng cáo: hướng dẫn từng bước, máy quay phóng vào phóng ra, con trỏ lướt, tiếng bấm chuột.

- `canh.js`: kịch bản theo giây (gõ phím, bấm, con trỏ, máy quay, cuộn, chữ, đèn). Làm phim mới thì sửa file này trước.
- `san.js`: sân khấu. Trang trong cửa sổ là **trang thật** (`ladipage/thu/`), căn nhà và biển hiệu nhấc ra thành lớp nổi, có bản đồ độ sâu.
- `nhac.py`: đọc thời điểm từ kịch bản nên tiếng luôn khớp hình. Sửa `canh.js` xong chạy lại là khớp.
- Xem nhanh: `node dung.js <nhà> <ra> --s 0.8,5.1,18.1`. Dựng đủ: `sh ghep.sh <nhà> <tạm> <ra.mp4>`.

Bẫy đã dính:
- Trang phải phóng `zoom:4` ở lớp trong, ma trận đặt ở lớp ngoài. Không thì chữ nhòe hoặc lệch chỗ.
- Ô nhập được chọn sẽ tự cuộn màn hình: luôn dùng `preventScroll`.
- Con trỏ không được đứng đè lên chữ đang gõ hay con số cần đọc.
- Phóng to thì tiêu đề không được mất chữ ở mép. Trang rộng 390: phóng trên 2,9 lần là bắt đầu cắt.
- Mép tường răng cưa, trần bị kéo sọc khi máy nghiêng: bản đồ độ sâu phải nét bằng ảnh (`sau.py` ở cỡ 2160 rồi `lop.py`), không làm mờ, không nội suy qua mép. Chỗ khuất lộ ra thì lấp bằng mặt vừa bay qua, soi gương qua mép (đã có trong `san.js`).
- **Soi góc nghiêng bằng ảnh nhà cỡ thật trước khi dựng đủ.** Ảnh thử cỡ nhỏ giấu hết răng cưa.
- Đang gõ dở một con số thì chỗ khác trên trang không được nhảy theo.
- Bấm sang bước mới mà câu cũ tắt ngay thì màn hình chớp một khung: `tan.py` cho tan mềm trong 8 khung.
