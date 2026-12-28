# Codex · Quota Lite (Nori Studio)

## Phạm vi
- Repo công khai; không ghi dữ liệu cá nhân, khách hàng, doanh thu, token/API key, mật khẩu hay OTP. Không tự đăng bài, nhắn khách, chi tiền, đổi tài khoản hoặc xóa dữ liệu. Không push main hay merge khi chưa được duyệt.
- Mùi Aura / Trạm 0 Đồng: đọc mục công việc hiện tại ở `marketing/phoi-hop/claude.md` (chỉ phần liên quan). Luật dây chuyền và QC: `marketing/phoi-hop/day-chuyen.md`, `marketing/video-3d/src/NGHE-PHIM.md` khi đúng việc. Không nạp trọn CLAUDE.md hoặc toàn bộ lịch sử nếu không cần.
- Không nối công việc nội dung với bot trading; không đặt lệnh thật hoặc quản lý tiền.

## Tiết kiệm context, không cắt chất lượng
- Một việc, một tiêu chí nghiệm thu. `rg -n` hoặc đọc phạm vi dòng trước; nhật ký `marketing/phoi-hop/raphael.md` chỉ xem 50 dòng đầu rồi mở đúng mục cần thiết. Không đưa file media lớn vào context.
- Git: `git status --short`, `git diff --stat`, `git log -5 --oneline`; diff file cần sửa, không dump toàn repo. Nếu RTK chính thức đã có sẵn, thử lệnh đọc như `rtk git status`/ `rtk git diff`; so với nguyên bản trước khi dùng rộng.
- Build/render/test: lưu log đầy đủ trong thư mục tạm không commit, giữ exit code gốc; hiện lỗi đầu tiên, dòng liên quan và tóm tắt. Nếu thiếu bằng chứng, mở đúng đoạn log; không giấu lỗi.
- Thay đổi code: tái hiện hoặc viết kiểm thử trước, sửa phạm vi nhỏ, chạy test liên quan; QC thật với ảnh đích/khung hình, không giảm chuẩn nghiệm thu để tiết kiệm quota. Không đọc lại y nguyên sau khi đã có bằng chứng.
- Không gọi agent/skill/MCP chỉ để lặp việc đã xong; chỉ dùng agent phụ cho việc độc lập rõ ràng. Effort mặc định vừa/nhẹ cho thao tác nhỏ nếu giao diện hỗ trợ, cao cho kiến trúc và lỗi khó. Không tự đổi model người dùng đã chọn.
- Kết thúc: ghi 5 dòng bàn giao (đầu ra, commit/file, kiểm chứng, vướng, tiếp theo). Tách phiên theo việc; compact khi context dài nếu công cụ hỗ trợ, giữ tiêu chí và kết quả test.
- Không cài hook/proxy toàn cục, không tự sửa cấu hình quyền, không gửi secrets. Cài công cụ trong đúng môi trường Codex, thử một công cụ một lần, đo cùng tác vụ. Giảm ký tự log không đồng nghĩa giảm tương ứng quota.

Nguồn: [Codex prompting guide](https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide), [RTK Codex hook](https://github.com/rtk-ai/rtk/tree/develop/hooks/codex).

## Bàn giao kỹ thuật
Khi Quốc Anh giao Codex tiếp tục dự án, mở `marketing/phoi-hop/codex-handoff.md` để làm C1; chỉ tối đa hai agent phụ độc lập ở lượt đầu, Lead tích hợp, không chạy phim đầy đủ hay đụng kênh. Dùng nguồn Claude mới nhất và một nhánh kỹ thuật riêng.
