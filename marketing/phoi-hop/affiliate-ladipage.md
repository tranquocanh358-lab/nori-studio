# Affiliate LadiPage: làm thêm, đi kèm dịch vụ

Tài khoản affiliate đã được xác thực (chủ kênh báo 28/12). Claude đọc lại trang gốc của hãng chiều 28/12: [chương trình](https://ladipage.vn/affiliate), [điều khoản](https://ladipage.vn/chinhsachaffiliate), [bảng giá](https://ladipage.vn/banggia), [LadiPage MCP](https://ladipage.vn/ladipage-mcp).

**Link giới thiệu:** `https://ladipage.vn/?ref=donghequan`. Luôn nói mình có hoa hồng trước khi gửi. Nhắc khách mở bằng tab thường, không ẩn danh.

## Số thật
| | |
|---|---|
| Hoa hồng | 30% khách mới, 5% gia hạn, tối đa 2.000.000đ mỗi đơn. Gói Core 3.360.000đ một năm cho 1.008.000đ |
| Được trả khi | Đủ 2 khách mới trả phí **và** số dư 500.000đ. Trả ngày 10 đến 15 tháng sau |
| Ghi nhận | 30 ngày từ lúc bấm link. Khách bấm link người khác sau đó, hoặc dùng ẩn danh, thì mất |
| Gói 0đ | 10 trang, 1.000 lượt mỗi tháng, 1 tên miền riêng. **Không có hoa hồng** |
| Mức cạnh tranh | Hơn 6.266 người đăng ký. Hạng 10 tháng 11/2026 mang về 11,3 triệu doanh thu, tức khoảng 3,4 triệu hoa hồng ở mức 30% |

## Điều quyết định
**Sửa 28/12:** gói 0đ chỉ đủ để xem thử, không đủ để bán hàng thật (không có `https` cho tên miền riêng, tên miền miễn phí thì hãng cấm dùng để bán), xem `giao-trang.md`. Quán nhỏ thường không muốn trả 3.360.000đ một năm, nên giới thiệu cho họ gần như không ra tiền. Người có lý do trả tiền là người **chạy quảng cáo, bán khóa học, mở sự kiện**: vượt 1.000 lượt mỗi tháng, cần đơn tự đổ về Google Sheet hoặc Telegram.

## Cách làm (đề nghị)
1. **Không đăng quảng cáo LadiPage lên Mùi Aura.** Người xem Bé Dê không phải người mua phần mềm.
2. **Dựng trang bằng AI.** Hãng cho nối Claude thẳng vào tài khoản để dựng, sửa, xuất bản trang. Bảng giá ghi gói 0đ cũng có. Phải thử thật mới biết giới hạn.
3. **Hai đường tiền từ một khách.** Khách trả công dựng trang cho mình. Khách nào thật sự cần gói trả phí thì đăng ký qua link, mình có thêm hoa hồng và **nói rõ điều đó trước khi gửi link**.
4. Khách tự đứng tên tài khoản LadiPage của họ. Không đăng ký hộ, không tự mua qua link của mình khi hãng chưa trả lời là được.

## Thử nghiệm A1, bắt đầu 29/12 (chủ kênh muốn làm ngay, chạy song song D1 vì khác khách, khác chỗ bán)
- **Trước đó:** dựng xong 1 trang mẫu thật bằng gói 0đ, quay lại quá trình.
- **Đạt:** 1 khách trả công dựng trang, hoặc 1 đơn gói trả phí, trong 14 ngày. **Dừng:** 14 ngày không có ai hỏi.
- Không giành giờ dựng phim của Mùi Aura.

## Không làm
Đặt chữ "LadiPage" trong tên trang, nhóm, kênh, tên miền; mua từ khóa tên hãng; nhắn hàng loạt; giấu hoa hồng; hứa doanh thu. **Bỏ ý bán mẫu trang trên chợ của hãng:** họ đòi trên 30 trang làm sẵn, 2 năm kinh nghiệm và ưu tiên tài khoản trả phí.

## Kết nối (28/12, 14:47)
Chủ kênh đã nối LadiPage với Claude qua `https://api.ladipage.net/2.0/mcp`. Tài khoản gói STARTER 0đ, có 250 credit. Tạo và xuất bản trang đều phải chạy thử rồi hỏi chủ kênh trước.

Trang mẫu đầu tiên: `marketing/trang-mau/banh-chung/index.html` (lớp gói bánh chưng, ghi rõ là trang mẫu, tranh tự vẽ). Chủ kênh duyệt tạo bản nháp chiều 28/12: LadiPage dựng xong, credit trước và sau đều 250. Chưa xuất bản. Form mặc định gửi về email chủ tài khoản và lưu vào Data Leads. Bản xem nhanh (`quick_preview_url`) chỉ là HTML mình gửi, **không phải** bản kéo thả đã chuyển, nên phải soi bản trong trình chỉnh sửa trước khi xuất bản.

**Bẫy:** `base_url` không cứu được ảnh có đường dẫn tương đối, bản nháp đầu mất cả 2 ảnh (chủ kênh duyệt, đã cập nhật lại, bản xem nhanh đủ ảnh, credit vẫn 250; còn chờ soi bản kéo thả). Luôn ghi đường dẫn ảnh đầy đủ `https://` ngay trong HTML.

**Đạt trên iPhone thật (28/12, 15:15):** chủ kênh duyệt xuất bản lên link xem thử `preview.ldpdemo.com`, mở bằng iPhone, gửi 3 ảnh chụp. Phông chữ, hình, form, hỏi đáp đều đúng thiết kế. Tạo, sửa, xuất bản đều không trừ credit (250 trước và sau).

**Link hoa hồng đã chạy trên Đồ Nghề Quán từ 28/12** (chủ kênh duyệt): nút "Xem LadiPage", có nhãn "link có hoa hồng".

**Rút ra cho trang sau:**
- Link xem thử chỉ sống **10 phút**. Báo chủ kênh sẵn sàng rồi mới xuất bản. Giao khách phải có tên miền riêng.
- Dấu chấm đầu dòng của `<ul>` bị teo thành chấm li ti. Vẽ dấu riêng, hoặc dùng vạch màu như phần "từng lớp".
- Hỏi đáp: câu dài một dòng bị lệch lên trên so với mũi tên, câu trả lời tách thành ô riêng. Bỏ đệm trên dưới lệch nhau, thử lại ở trang sau.
- Chưa kiểm: mở danh sách buổi học, gửi thử form về email.

## Còn chưa rõ
Gói 0đ được AI dựng bao nhiêu trang (trang đầu không trừ credit); chuyển trang đã dựng sang tài khoản khách bằng cách nào; mức thuế hãng trừ.
