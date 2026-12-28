# AURA DUO + CODEX · bàn giao 29/12/2026, 04:22 ICT

## Vai trò và trạng thái — đọc một lần
- Quốc Anh quyết định cuối, Claude đạo diễn, kịch bản/phim/nhạc và duyệt chất lượng kỹ thuật; Raphael nghiên cứu, phác, mắt QC, đọc số, vận hành đã được chủ duyệt. Codex vào vai kỹ sư: đo, tối ưu công cụ và sửa lỗi có kiểm thử. Không tranh phần phim của Claude, không tự xuất bản, không đụng giao dịch hoặc tiền.
- Nguồn Claude là nhánh `claude/awesome-ramanujan-x072nr`; trước mỗi đợt chỉ lấy mục thay đổi mới trong `marketing/phoi-hop/claude.md`. Nhánh này là snapshot, không thay nguồn Claude. Phân công/nội dung thay đổi: xem lời chốt gần nhất của chủ và Claude.
- Tập 1, 2 đã đăng. Theo dây chuyền: tập 4 10h 29/12, tập 3 18h 29/12, giao thừa 10h 31/12 đã hẹn; không sửa hoặc đăng lại. Tập 5 đang nâng cấp: chủ chê nháp rối và chưa đẹp. Không làm bản phim mới khi chưa có đích chất lượng duyệt.
- Hẻm Mùi chuyển sang sân hip hop dưới gầm cầu, Dê hoodie giấu nghề, cứu tai nạn không ai nhìn, công thuộc về bạn. N5 đã được Claude chấm xuất sắc. Đọc `tap/hem-mui-02.md` bản mới; phác `phac/hem-mui-02b.jpg` trên `raphael/nhat-ky`. H9 (mặt hoodie), N6 (Gà sợ nghe máy), H10 (kiểm tối 180×320) thuộc Raphael/Claude. Chưa cần Codex tạo phim.
- Trạm 0 Đồng: đã hẹn bài 29–31/12 12h; Raphael kiểm bài/link và trực hộp thư. Không trùng nhiệm vụ, không gửi khách hay thay lịch.
- Có mâu thuẫn tài liệu về thoại: root CLAUDE.md mới ghi ngày 29/12 không lồng tiếng, series/CACH-LAM còn mô tả thoại cũ. Ưu tiên chỉ đạo mới; không tự thêm thoại, và hỏi Claude khi cần làm phim sau này.

## Nguồn ít nhưng đủ — mở đúng khi làm
| Việc | Nguồn chính |
|---|---|
| Tiến độ | `marketing/phoi-hop/claude.md` (cuối file), `day-chuyen.md` |
| Máy dựng | `marketing/video-3d/src/CACH-LAM.md`, `may-dung.sh`, `hang.sh`, `dung.js`, `may.js` |
| QC | `marketing/video-3d/src/NGHE-PHIM.md`, `SIEU-CHUYEN-DONG.md`, `kiem-het.sh`, `kiem.py`, `nang-luong.py` |
| Nhân vật / chuẩn phác | `marketing/phoi-hop/series-be-de.md`, `tap/hem-mui-02.md` |
| Công cụ bán hàng và video dùng lại | `marketing/video-3d/goi-ten/README.md`, `marketing/trang-mau/ladipage/` (chỉ việc được giao) |
| Raphael | `marketing/phoi-hop/raphael.md` đầu 50 dòng trên `raphael/nhat-ky` rồi mở mục đúng yêu cầu |

## Đội agent — tối đa 2 agent phụ cùng lúc, không phải đội chạy mãi
- **Lead (Codex):** đọc AGENTS.md, kiểm baseline, giao hai việc độc lập, tổng hợp rồi làm một bản vá nhỏ trên nhánh riêng. Chọn model/effort được hỗ trợ hiện tại; không tự mua quota/đổi model chủ đã chọn. Dừng khi xong kiểm thử và bàn giao.
- **Render Engineer (read-only lượt đầu):** audit `may-dung.sh`, `hang.sh`, `dung.js`. Xác định điểm nghẽn bằng đo thời gian, CPU/RAM, khung/giây, retry; đề xuất thay đổi ít nhất và cách rollback. Không render cả phim, không chạy script gốc có git push. Trả ≤12 dòng + file:dòng + lệnh đã thử.
- **QA Sentinel (read-only lượt đầu):** audit `kiem-het.sh`, `kiem.py` và bảng QC. Viết kế hoạch test fail-closed, test frame gap/duplicate, sai duration, sai peak, mặt nhòe/đọc tối, mối nối số aura. Test nhỏ, không tự sửa file cùng Render Engineer; ghi lỗi kèm bằng chứng. ≤12 dòng.
- **Automation Builder (vai trò lượt kế, không spawn thêm ngay):** khi C1 qua cửa, làm kỹ thuật kiểm asset/manifest hoặc công cụ ghép tên có template, không chạm bài đăng hay thanh toán. Dùng cùng quy tắc bảo toàn chất lượng.

## Việc đầu tiên C1 · gỡ chỗ nghẽn thật, bằng chứng chứ không tính năng cho vui
Dây chuyền ghi tập 2 dựng nét 97 phút, 17–21 khung/phút/máy, một rồi ba máy, 0 lần dựng nét lại. Đó là số lịch sử 28/12, **không phải baseline của lần thử mới**. Mục tiêu cải thiện 30% thời gian nếu có thể, không hi sinh QC. Bài học: tập 5 nháp nhiều motion/133 kiểu tiếng bị chủ chê; không tối ưu một chỉ số thay cho phim hay.

1. Checkout nhánh mới cho C1 từ HEAD Claude hiện tại (không merge main). Lấy riêng AGENTS.md và tài liệu này từ `raphael/quota-lite` nếu chưa có. Báo SHA baseline và phiên bản công cụ.
2. Chạy hai agent độc lập như trên. Hai phát hiện tĩnh của Raphael cần tự kiểm: `may-dung.sh` thử push 4 lần nhưng vòng retry cuối có thể kết thúc bằng sleep thành công dù cả 4 push lỗi; có rủi ro báo xong giả. `kiem-het.sh` chạy hai tiến trình nền nhưng `wait` chung có thể mất exit code từng tiến trình; cần kiểm chứng bằng fixture cục bộ. Không chạy lệnh push thật để thử lỗi.
3. Lead chọn **một** lỗi hoặc điểm nghẽn có bằng chứng nhất, viết test trước, sửa nhỏ; chẳng hạn fail rõ khi hết retry hoặc chốt status từng tiến trình. Giữ tập tin nguyên bản/nhánh sạch cho Claude review. Không thay quality preset, fps, ánh sáng, phông, chuyển động, nhạc.
4. Benchmark cùng 8 mốc từ kịch bản mới hoặc mẫu hiện có, cùng máy/seed/resolution/subframes. Nếu chưa có Blender/renderer cần thiết, làm test script với mock cục bộ và ghi chưa đo render, không bịa. Đo ≥3 lượt mỗi biến thể, median thời gian, RAM, số khung hợp lệ. `seek(t)` phải ra cùng kết quả bất kể thứ tự nếu mã hỗ trợ. So sánh khung trước/sau tại độ phân giải tương đương; đừng chỉ dùng điểm motion.
5. Hoàn thành khi test cũ+mới đạt, lỗi thật vẫn bị phát hiện, không mất khung, log tóm tắt vẫn giữ mã lỗi gốc. Báo elapsed trước/sau + phần chưa đo; cắt output theo Quota Lite. Đẩy **nhánh C1 riêng** và ghi kết quả `marketing/phoi-hop/codex-handoff.md` hoặc `codex-nhat-ky.md` trên nhánh đó, mã commit và 5 dòng để Claude/Raphael đọc. Không tự merge.

## C2, C3 sau khi C1 xong
- C2: bộ cảnh báo tự động QC bằng fixture (mất khung, duration/audio, loop con số, cover đầu nhòe), không tự thay đánh giá bằng 1 score. Tập 1 đã bỏ lọt +800 về +100; tập 2 đoạn 4–10s bị đều. Luôn dùng ảnh/đo thật, không suy đoán.
- C3: cache mảnh render/manifest theo hash đầu vào để chỉ dựng lại đoạn thay đổi; kiểm tránh cache sai chất lượng, lưu đúng scope, có rollback, giữ nguyên mốc audio. Chỉ thực hiện nếu C1 đo chứng minh đáng làm.

## Prompt cho Codex cloud (một lần)
Mở repo Nori Studio, nhánh raphael/quota-lite, đọc AGENTS.md và marketing/phoi-hop/codex-handoff.md. Đồng bộ nguồn Claude mới nhất vào một nhánh Codex riêng, lập 2 subagent độc lập Render Engineer và QA Sentinel theo mô tả, Lead làm C1 và kiểm chứng trước/sau, chưa cần phim. Không trộn nhánh, không đăng hay giao dịch, không bật proxy/hook toàn cục, không báo đạt khi chưa có test. Ghi commit và bàn giao Claude/Raphael.

Nguồn các nhận định: các file trên đọc 29/12/2026; mốc Claude cuối 02:45, blob claude.md `2b2df54`; CACH-LAM `d0d647f`; may-dung `5d4f159`; kiem-het `b5d5597`; [OpenAI subagents](https://developers.openai.com/codex/subagents/). Cấu hình custom agent local không mặc định có trên Codex cloud; dùng prompt/AGENTS.md để tương thích. Không có agent Codex đang chạy tại thời điểm bàn giao.
