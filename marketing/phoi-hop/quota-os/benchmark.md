# Benchmark C · một lượt hoàn tất

Chạy `python3 -B benchmark.py` tại thư mục này trên Cloud Linux, Python 3.12.14, Git 2.56.1. Lần thử đầu dừng do log untracked làm sai đáp án status. Đã đưa log vào commit mẫu trước khi đo lại. Dưới đây chỉ dùng lần hoàn tất, cùng đầu vào cho hai cách. Không chạy renderer hay gọi API.

| Tác vụ | Cách | Byte UTF-8 | Ký tự | Lượt lệnh | Thực ms | CPU ms | Đáp án |
|---|---|---:|---:|---:|---:|---:|---|
| Tìm hàm | Đọc 4 tệp | 10523 | 10522 | 4 | 6.71 | 3.16 | Đúng |
| Tìm hàm | AST | 15 | 15 | 1 | 28.89 | 28.58 | Đúng |
| Git + test | Status, patch, verbose | 589 | 589 | 3 | 69.32 | 68.71 | Đúng |
| Git + test | Thống kê, quiet | 155 | 155 | 2 | 86.83 | 86.45 | Đúng |
| Log | Đọc toàn bộ | 1613 | 1553 | 1 | 2.23 | 0.94 | Đúng |
| Log | Lọc | 64 | 64 | 1 | 23.89 | 23.73 | Đúng |
| Tổng | Gốc | 12725 | 12664 | 8 | 78.26 | 72.81 | 3/3 |
| Tổng | Gọn | 234 | 234 | 4 | 139.61 | 138.76 | 3/3 |

## Đo cái gì

- Mỗi lượt lệnh là một subprocess trực tiếp từ harness trong phần đo. Toàn bộ harness chạy trong một lần gọi shell. Không đo lượt MCP, suy luận hay lượt tính phí. Bên trong diff có ba lệnh Git, tính cả chúng thì cách gọn chạy 7 tiến trình lệnh kể cả wrapper, so với 8. Có thể gộp nhiều lệnh gốc trong một shell.
- Cộng stdout và stderr trả cho harness, kể cả xuống dòng. Đếm byte UTF-8 và code point Python. Đây là proxy kích thước phần trả về, không tính prompt, schema, xử lý đáp án hay lịch sử. Không có số token runtime cho từng cách. Không quy đổi sang token, tiền hay quota.
- Đo wall bằng perf_counter và CPU con bằng RUSAGE_CHILDREN user + system. Loại chuẩn bị fixture, kiểm đáp án và dọn dẹp. Thứ tự gốc rồi gọn, không kiểm soát cache hệ điều hành. Một mẫu có nhiễu, không suy tốc độ dài hạn. Khởi động Python và đọc lại Git có chi phí. Ưu tiên lệnh trực tiếp nếu output vốn ngắn.

## Phạm vi tương đương

1. Tìm duy nhất def summary trong bốn tệp Python của bộ này. So tên tệp và số dòng với định nghĩa thật, không thực thi mã nguồn để tìm hàm.
2. Git tạm sửa giá trị khởi tạo warnings từ 1 về 0 trong aura.py. Đáp án chung là một mục M chưa stage, thêm một bỏ một, index sạch và đúng một test parser qua. Patch gốc còn được kiểm cả nội dung. Bản gọn không đủ để review nội dung.
3. Log giả lập cố định 60 dòng, frame cuối 60, một cảnh báo dòng 7, một lỗi dòng 30. Phải tìm được lỗi dù dòng cuối bình thường và wrapper phải trả mã 1. Không đánh giá codec hay hình ảnh.

Điểm yếu nhất là mất chi tiết ngoài câu hỏi. Parser có thể bỏ sót thông báo lạ, đếm nhầm “0 errors” ở định dạng khác hoặc bỏ qua frame bị thiếu. Khi đổi định dạng cần fixture mới và kiểm chéo log gốc. Chưa kiểm log sản xuất, hiệu năng render, điểm QC93+ hay mức dùng tài khoản.
