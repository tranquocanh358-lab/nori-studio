# Báo Raphael · hiệu suất hợp lệ

**Dùng ngay trong C** với Git, Python và ripgrep sẵn có. Giữ các lệnh đọc ngắn, chỉ lấy hunk cần xem, script kiểm lặp và sổ 5 dòng. [Benchmark](benchmark.md) cho thấy ít byte và ít lệnh trực tiếp hơn trên mẫu, đổi lại CPU tăng. Không có số đo chất lượng phim. Không chuyển wrapper vào A/B đang chạy.

## Phạm vi xác minh

- C đọc README gốc dùng chung, CLAUDE.md, AGENTS.md, sổ phối hợp, ban-giao và hướng dẫn chọn lọc từ claude/awesome-ramanujan-x072nr tại 2fef8a3. Lấy đó làm gốc theo AGENTS. Main ec2cd89 chỉ đối chiếu. Workflow Pages tự chạy khi push main.
- Đối chiếu raphael/nhat-ky f356876, sổ raphael.md và codex/sprint-3112 a1aef35, gồm rau/run.sh và rau/kiem.py. QA có đọc stream và frame qua ffprobe nên bộ lọc log không thay được QA. Hai lần tra remote chưa thấy codex/fantasy-mui-aura-3112, không kết luận về trạng thái job B.
- C có codex-cli 0.172.0-alpha.2, Python 3.12.14, Git 2.56.1, ripgrep 15.2.0. Không thấy claude, rtk, serena, context-mode, context-mode-mcp trên PATH hoặc bộ ba dưới tên tương ứng trong danh sách tool C. Không dò cấu hình riêng hay session. Không kết luận các gói vắng mặt trên toàn máy.
- Context Mode MCP 2.2.25, RTK 1.4.0, Serena 2.1.0 và số giảm status 81%, diff 32%, đọc 15.895 xuống 30 byte, tìm frame là thông tin A báo. Chưa tái kiểm ở C. Không cộng dồn với số đo mới.

## Bốn lựa chọn bổ sung

| Cách và nguồn chính chủ | Phiên bản và giấy phép | Quyền dữ liệu, Cloud và chi phí | Độ khó và rủi ro |
|---|---|---|---|
| [ripgrep](https://github.com/BurntSushi/ripgrep/tree/15.2.0) tìm tên trước khi đọc | 15.2.0, MIT hoặc Unlicense | Có ở C, chỉ đọc đường dẫn được chỉ định, CPU cục bộ | Thấp. Regex có thể trúng comment hoặc bỏ file ignored. Kiểm định nghĩa |
| [Git numstat](https://github.com/git/git/blob/v2.56.1/Documentation/diff-options.adoc) và test chọn lọc | 2.56.1, GPL-2.0, gọi CLI | Có ở C, đọc repo tin cậy, không cần gửi patch đi. Partial clone có thể cần tải blob thiếu | Thấp. Thống kê bỏ nội dung và tệp mới, luôn review trước commit |
| [AST](https://github.com/python/cpython/blob/v3.12.14/Doc/library/ast.rst) và [unittest](https://github.com/python/cpython/tree/v3.12.14/Lib/unittest) | CPython 3.12.14, PSF License v2 | Có ở C, không thêm gói. AST đọc file, test thực thi mã tin cậy trong fixture | Thấp. Chỉ Python, tên trùng thì dừng, tránh input quá lớn |
| [hashlib](https://github.com/python/cpython/blob/v3.12.14/Lib/hashlib.py) và manifest theo đoạn | CPython 3.12.14, PSF License v2 | Có ở C, đọc toàn bộ byte và ghi receipt riêng. Tốn I/O, dung lượng, không cần dịch vụ | Vừa. Thiếu dependency làm cache sai. Khóa đầu vào, xác minh QC, không tin cache ngoài |

Bốn cách dùng công cụ sẵn có, không phát sinh mua dịch vụ. Mã wrapper mới chưa có quyết định cấp phép phân phối riêng. Các phiên bản là bản quan sát tại C, không phải yêu cầu nâng cấp.

## Context và phân vai

- [Codex AGENTS](https://developers.openai.com/codex/guides/agents-md/) và [repo Codex](https://github.com/openai/codex/blob/main/docs/agents_md.md) mô tả đường đọc từ gốc tới thư mục làm việc. Giữ luật chung ngắn, chi tiết riêng theo thư mục, dẫn link thay vì nhét nhật ký. Mặc định tổng hướng dẫn dự án 32 KiB. Bản draft không áp dụng cho thư mục cha. Claude dùng CLAUDE.md, không giả định tự nạp AGENTS. Raphael dùng sổ và SHA.
- [OpenAI caching](https://developers.openai.com/api/docs/guides/prompt-caching/) và [cookbook Anthropic](https://github.com/anthropics/anthropic-cookbook/blob/main/misc/prompt_caching.ipynb) hướng dẫn tái dùng tiền tố. Giữ chỉ dẫn, ví dụ, thứ tự tool ổn định, đặt diff, thời điểm và câu hỏi biến đổi cuối. Chỉ khi có API đã duyệt mới cân nhắc cache_control theo provider. Đo cached_tokens trong input_tokens_details của OpenAI, tách cache_creation_input_tokens và cache_read_input_tokens theo [SDK Anthropic](https://github.com/anthropics/anthropic-sdk-python/blob/main/src/anthropic/types/usage.py). So tổng input, output, thời gian, giá ghi/đọc và chính sách lưu riêng. Không suy hit từ văn bản giống nhau hoặc áp giá API vào thuê bao.
- [Codex compact](https://developers.openai.com/codex/cli/slash-commands/) và [Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) có /compact. Trước khi nén ghi sổ, sau đó đọc SHA, test, quyền và lỗi còn lại. Không dựa vào tóm tắt để khôi phục duyệt. Trang docs Anthropic trả HTTP 403 ở C, dùng tài liệu GitHub chính chủ nêu trên.
- C có discovery theo tên và mô tả. Lọc đúng nhóm, lấy schema cần dùng khi gọi. Claude Code changelog ghi nhận deferred MCP phụ thuộc endpoint hỗ trợ tool search. Nếu thiếu thì dùng CLI có sẵn. Không suy rằng tool ẩn hoàn toàn miễn token. Router trong [bản nháp](draft/AGENTS.md) là quyết định của người điều phối, không tạo agent hay tự đổi model.
- Theo quy tắc bàn giao, người khác chấm QC100 năm ô, mỗi ô 20, lỗi nặng BLOCK. Áp ngưỡng cao hơn của nhiệm vụ này là 93. So cùng cảnh và kích thước, ghi hai cải thiện có chứng cứ, lỗi lớn nhất và kết quả kiểm lại. Chưa có đối chứng phim, không tự chấm. Nếu giảm context gây bỏ sót, mở lại hunk hoặc log cần thiết và giữ nguyên cổng QC.

## Quyết định

**Cần Quốc Anh duyệt trước** khi cài hoặc trust hook, plugin, MCP, sửa cấu hình toàn máy, bật dịch vụ hay lưu cache ngoài, cấp quyền mới, phát sinh phí, đưa luật nháp thành mặc định chung, merge main hoặc phát hành. Chưa thực hiện các việc này.

**Không nên dùng** vòng gọi model theo frame, poll liên tục, bỏ test khi cache hit, đưa log riêng vào repo công khai, cache thiếu phiên bản, đổi tài khoản hoặc tìm cách vượt hạn mức. Dừng sau bản kiểm này.
