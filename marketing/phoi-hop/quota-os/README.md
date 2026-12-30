# AURA QUOTA OS

[V2 · Ngân sách token, gói ngữ cảnh và phép thử bàn giao](V2.md)

Bộ lệnh cục bộ cho Mùi Aura · [Số đo](benchmark.md) · [Đánh giá và nguồn](report.md) · [Luật dự thảo](draft/AGENTS.md)

## Khôi phục Cloud

Dùng thư mục mới, Python 3.11+ trên Linux, Git và cat có sẵn. Không phụ thuộc phiên cũ. Nếu máy đã có checkout riêng của C thì xác minh nhánh và SHA trước, bỏ qua bước clone. Không switch trong workspace A/B.

```sh
git clone --depth=2 --filter=blob:none --sparse --single-branch -b codex/quota-os-3112 https://github.com/tranquocanh358-lab/nori-studio.git aura-c
cd aura-c
git sparse-checkout set marketing/phoi-hop/quota-os
git status -sb
git log -2 --oneline
python3 -V
git --version
cd marketing/phoi-hop/quota-os
python3 -B -m unittest -q
python3 -B aura.py symbol summary aura.py checkpoint.py benchmark.py test_aura.py
python3 -B aura.py diff
```

Lệnh tái đo khi thực sự cần là `python3 -B benchmark.py`. Chạy một lần, thoát ngay nếu lệch đáp án. Chỉ dùng bản mã đã tin cậy. Kho thử trong thư mục tạm, tự dọn sau khi kết thúc. Không chạy benchmark mỗi lần khởi động.

## Checklist một lượt

- [ ] Đối chiếu SHA trong sổ, quyền, phạm vi và công cụ hiện có. Thiếu công cụ thì báo thiếu, không tự cài. Đọc đúng luật ở gốc và thư mục đích. Bản nháp nằm riêng, không thay luật gốc.
- [ ] Tìm hàm Python bằng AST trên các đường dẫn tường minh có tên cơ sở khác nhau. Trả tên tệp và dòng bắt đầu, lỗi nếu thiếu hoặc trùng. Với JS dùng `rg -n 'function frame\b' -- file.js` rồi kiểm ngữ cảnh.
- [ ] `diff` trả số mục status, tối đa 12 mã XY, thống kê index và work theo thứ tự dòng thêm, dòng bỏ, tệp nhị phân. Không hiện tên và nội dung. Git gom thư mục mới, không tính dòng untracked. Kiểm `git status --short -uall`, `git diff -U2 -- path`, `git diff --cached -U2 -- path` và tệp mới tại máy. Tránh in bí mật. Chạy test đúng phần đổi rồi toàn bộ test bắt buộc.
- [ ] `python3 -B aura.py log "$LOG"` với log UTF-8 đã đóng, mỗi sự kiện một dòng, tối đa 65.536 ký tự/dòng. Nhận Fra: hoặc frame=, đếm dòng cảnh báo/lỗi, vị trí lỗi đầu và frame cuối thấy được. Có lỗi hoặc thiếu frame trả khác 0. Mọi JSON của aura.py tối đa 512 byte ASCII cộng xuống dòng. Không gửi dòng log. Chỉ dùng file thường đáng tin và vừa dung lượng máy.
- [ ] Không coi exit 0 của bộ lọc là render xong. Đối chiếu exit của tiến trình gốc, số frame, giải mã, âm thanh, hình và QC độc lập. Nếu lỗi thì xem cục bộ vài dòng quanh vị trí lỗi, che thông tin trước khi trích. Không bỏ kiểm tra cuối.

## Checkpoint cho người phụ trách job đã được duyệt

Trước khi chạy, kiểm dung lượng, đường dẫn tách biệt, giới hạn số đoạn và timeout, phiên bản renderer, đầu vào bất biến, seed, khoảng frame, fps, độ phân giải, codec, backend và tiêu chí QC. Ghi thông số vào tệp cấu hình. Liệt kê cả script, asset, font và phụ thuộc theo thứ tự cố định. Thiếu thông tin thì bỏ qua tái sử dụng. Mỗi đoạn, một người ghi trong thư mục riêng, trên đĩa hỗ trợ hardlink. Ví dụ tự kiểm với dữ liệu giả, không dựng phim.

```sh
d=$(mktemp -d) || exit 1
printf 'fixture seed=1 frames=1-2' > "$d/spec"
printf 'fixture only' > "$d/out"
python3 -B checkpoint.py record "$d/m.json" "$d/out" "$d/spec" aura.py
python3 -B checkpoint.py check "$d/m.json" "$d/out" "$d/spec" aura.py
```

Trong script của job, duyệt danh sách đoạn hữu hạn. Chạy check trước mỗi đoạn. MATCH cho phép tái dùng sau khi xác minh biên bản QC cũ đúng đoạn. MISS hoặc lỗi I/O thì dừng để phân loại. Nếu cần chạy lại, dùng thư mục mới, giới hạn một lần theo quyền đã có. Chỉ record sau khi tiến trình thành công, tệp đóng và kiểm kỹ thuật đạt. Không gọi model trong vòng lặp. Manifest ghi đường dẫn và SHA-256, không ghi đè. Hash không chứng minh nguồn gốc hay chất lượng. Giữ manifest, bằng chứng QC và artifact cùng nhau trong vùng riêng đã duyệt. Khi đổi máy khôi phục cùng đường dẫn tương đối, kiểm hash lại. Mất dữ liệu thì coi là MISS.

## Sổ 5 dòng

Mỗi vai ghi trên nhánh của mình. Raphael đọc theo SHA, tránh chép log giữa phiên. Dùng trước compact, đổi máy hoặc kết thúc.

1. Vai · nhánh · SHA mã đã kiểm
2. Việc · phạm vi · mốc so sánh
3. Kết quả · lệnh kiểm · vị trí bằng chứng sạch
4. Lỗi nặng nhất · QC độc lập hoặc chưa chấm · quyền còn thiếu
5. Người tiếp nhận · bước tiếp · điều kiện dừng
