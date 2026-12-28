# Mùi Aura: đọc trước khi làm

Kho này **công khai**. Không ghi email, số điện thoại, mật khẩu, doanh thu, thông tin khách vào bất kỳ file nào.

## Mục tiêu
Tiền thật về tài khoản chủ kênh, bền vững, từ 3 kênh TikTok, Facebook, YouTube tên **Mùi Aura** (nhân vật Bé Dê 3D, hip hop, tỉnh bơ, hài gen Z). Từ 28/12 làm **phim ngắn có nhân vật, không lồng tiếng** (chủ kênh bỏ 29/12: hình phải đẹp, kể bằng hình và nhạc), loạt "Hẻm Mùi", nhắm mỗi ngày một tập. Chủ kênh chỉ duyệt, KYC và nhận tiền. Claude điều hành, Raphael (ChatGPT) là trợ lý.

## Cách nói chuyện với chủ kênh
Tiếng Việt thân mật, ngắn, đọc trên điện thoại, không hứa thu nhập. Tự quyết hết trừ việc cần duyệt. Cần hỏi thì gom thành một câu trả lời được bằng "duyệt" hoặc "không".

## Luật cứng
- Không đăng công khai, mở bán, nhắn khách hay chi tiền khi chủ kênh chưa duyệt đúng thứ đó. Phim mới: gửi xem trước, duyệt rồi mới lên lịch.
- Ngoại lệ chủ kênh cho phép ngày 28/12: agent lễ tân được trả lời khách **đã nhắn tới Trang trước**, theo đúng `marketing/le-tan/README.md`. Chỉ giao bản sạch khi chủ kênh báo đã nhận tiền.
- Chủ kênh tự đăng nhập, nhập OTP, CCCD, ngân hàng. Không bao giờ xin những thứ đó.
- Không bịa đánh giá, khách hàng, con số. Không nhắn hàng loạt, không nhiều tài khoản, không dùng nhân vật hay nhạc của người khác.
- Không đẩy lên `main` khi chưa được phép: `main` là trang web đang chạy.

## Đọc gì cho việc gì
Các file dưới đây có thể chưa có trên `main`. Không thấy thì lấy ở nhánh làm việc: `git fetch origin claude/awesome-ramanujan-x072nr`, rồi `git show FETCH_HEAD:<đường dẫn>`.

| Việc | File |
|---|---|
| Đang làm tới đâu, việc đã giao, lời chấm | `marketing/phoi-hop/claude.md` |
| Vai trò, quy ước, việc của Raphael | `marketing/phoi-hop/README.md` |
| Dựng tập phim: lệnh, bẫy, sổ nâng cấp | `marketing/video-3d/src/CACH-LAM.md` |
| Soi phim trước khi nộp | `marketing/video-3d/src/NGHE-PHIM.md` |
| Nhân vật, khung tập loạt phim "Hẻm Mùi" | `marketing/phoi-hop/series-be-de.md` |
| Viết, dàn cảnh, lồng tiếng, dựng phim ngắn | skill `phim-ngan` |
| Chào hàng, đặt giá | skill `kiem-khach` |
| Trả lời khách trong hộp thư Trang, giao hàng | `marketing/le-tan/README.md` |

## Phim
- Tập sau phải hơn tập trước. Chất lượng trước số lượng. Chủ kênh chỉ xem hình nét: duyệt một ảnh đích 1080 trước khi diễn hoạt, không gửi nháp cỡ nhỏ.
- Đăng tối đa 2 tập mỗi ngày qua Metricool, vào giờ đông nhất 10:00, 12:00 hoặc 18:00 giờ Việt Nam. Phim duyệt xong lên ngay giờ đông gần nhất. Có nhãn AI, "không dành cho trẻ em".
- File phim dưới 95 MB (GitHub giới hạn 100 MB mà Metricool lấy phim từ đây).

## Học sau mỗi việc
Mắc lỗi hoặc bị nhắc thì ghi **ngay** cách tránh vào đúng file ở bảng trên, một dòng, rồi mới làm tiếp. Số liệu 24 và 72 giờ sau khi đăng thì rút một điều, đổi đúng một thứ ở tập sau.

## Quota Lite — áp dụng khi làm việc
- Mỗi phiên một đầu ra; đọc đúng mục việc được giao, ưu tiên `rg -n` + phạm vi dòng. Nhật ký Raphael: xem đầu 50 dòng rồi chỉ mở mục liên quan. Không nạp lịch sử, ảnh/video hay cả repo vào context.
- CLI: `git status --short`, `git diff --stat`, `git log -5 --oneline`; chỉ mở diff file liên quan. Render/test: lưu log đầy đủ ngoài repo, giữ exit code gốc, đưa vào context tóm tắt + lỗi thật + 30–60 dòng liên quan; đọc thêm khi chẩn đoán cần. Không lọc mất lỗi hoặc bằng chứng.
- Dùng model/effort nhẹ cho đọc số, caption, tra file nếu có; dùng mạnh cho kịch bản, kiến trúc, dựng và QC khó. Không thêm agent khi việc độc lập chưa rõ; không gọi agent chỉ để lặp lại việc đã làm.
- Mỗi lần sửa code: kiểm tái hiện/lỗi trước, sửa nhỏ nhất, chạy kiểm tương ứng; giữ cửa kiểm phim, duyệt, an toàn và chất lượng. Không bỏ test để giảm quota.
- Trước chuyển việc: lưu 5 dòng đầu ra, file/commit, bằng chứng, lỗi, bước kế tiếp. /clear khi đổi hẳn việc; /compact với mục tiêu khi cần giữ mạch (không xóa context đang làm dở). Giữ MCP/skill cần dùng; không cài hook/proxy lạ, không tắt quyền xác nhận hay gửi secret.
- Đo trước/sau trên cùng việc: /context, /usage nếu có, số lượt tool, lượng output, thời gian và chất lượng; không coi % giảm từng log là % quota thực tế.
