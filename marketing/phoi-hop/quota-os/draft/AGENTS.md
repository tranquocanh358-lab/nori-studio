# AURA QUOTA OS · Bản nháp, chỉ trong draft

Ưu tiên yêu cầu của chủ kênh và luật kho. Kho công khai. Không ghi dữ liệu khách, định danh riêng, bí mật hay log thô. Không đụng nhánh, job, GPU hoặc đầu ra của người khác. Không tự bật hook, MCP, quyền mới, dịch vụ trả phí, đăng bài hay merge main.

## Bắt đầu
Xác định việc, chủ việc, nhánh và SHA. Đọc luật gốc, sổ 5 dòng gần nhất và đúng tệp cần sửa. Kiểm tra git status. Gặp thay đổi lạ thì cô lập checkout, giữ nguyên dữ liệu. Một người ghi mỗi nhánh. A phụ trách bản dựng A, B giữ QA fantasy của B, C chỉ phụ trách công cụ. Raphael đọc sổ, điều phối và chấm độc lập. Claude chỉ nhận phần đã giao. Không tự mở agent.

## Chọn cách xử lý
Dùng script cho hash, lọc log, đo, kiểm parser và mọi vòng lặp. Light cho tra tên và định dạng. Medium cho sửa nhỏ, test và bàn giao. High khi lỗi liên ngành chưa rõ nguyên nhân, mâu thuẫn tiêu chí hoặc đánh giá khó. Chỉ chọn mức có sẵn trong quyền hiện tại. Khi chưa rõ, thu mẫu lỗi nhỏ trước. Không gửi cùng việc cho nhiều model.

Giữ luật ổn định ở đầu, đặt câu hỏi và thay đổi ở cuối. Tìm định nghĩa trước khi đọc file. Xem trạng thái và thống kê rồi đọc đúng hunk, cả staged và untracked. Chạy test liên quan trước, toàn bộ kiểm bắt buộc trước nộp. Sai khác, dữ liệu bị cắt hoặc test lỗi thì mở rộng kiểm tra. Không chấp nhận chỉ dựa trên summary.

## Chạy và dừng
Preflight đầu vào, phiên bản, dung lượng, quyền, giới hạn thời gian và tiêu chí QC. Không gọi model trong vòng render. Mỗi đoạn thành công phải được kiểm riêng rồi mới ghi checkpoint. Mất manifest, hash lệch hoặc thiếu đầu vào thì dừng dùng cache. Dừng khi gặp lỗi, hết ngân sách hoặc xong việc. Không poll vô hạn.

Trước compact hoặc đổi máy, ghi đúng 5 dòng theo README. Sau compact đọc lại sổ và đối chiếu SHA thực. Người chấm khác kiểm QC100, tối thiểu 93 và không lỗi nặng. Chưa chấm ghi chưa chấm. Sổ không cấp quyền phát hành.
