# Kiểm luồng Trạm 0 Đồng

Chạy từ `marketing/trang-mau/ladipage/thu` với Python 3, Node và Playwright Chromium.

```sh
anh=$(mktemp -d)
node kiem.js "$anh"
node kiem-gia.js "$anh"
node kiem-tin.js "$anh"
```

- `kiem.js` đi hết các bước ở 320×640, 360×560, 390×664, 430×850 và 1280×800. Hai lần đo ở mỗi cỡ nhỏ ứng với ô tên và khu. Gọi `phim()` với chiều cao còn lại sau khi trừ 335 px. Hai số trong log là khoảng trống dưới và trên biển, đơn vị px. Ảnh cắt đúng phần còn lại.
- `kiem-gia.js` thử 20 ca bàn giao và 5 ca bổ sung. Kiểm thêm nhập sai, quay lại, xóa, chép thất bại và sửa tin. Mô phỏng Messenger.
- `kiem-tin.js` điền form bằng dữ liệu giả, chuyển nguyên văn `tin()` sang `dung.py` rồi mở HTML trong Chromium qua Playwright route. Sáu ca bàn giao gồm khu thường, trống, 14 và 16 chữ, bỏ giá, ký tự HTML. Ca thứ bảy dùng tên 22 và khu 16 chữ W liền nhau để kiểm xuống dòng cả chân trang.

Lần chạy lưu ở đây dùng Chromium hệ thống và chặn tải ngoài qua Playwright, hiển thị phông dự phòng. Chưa kiểm iPhone, bàn phím thật, phông Google tải thành công hoặc trang công khai. Ảnh nháp chỉ là màn đầu. Chưa ai chấm chéo.
