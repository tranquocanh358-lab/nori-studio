1. C · codex/quota-os-3112 · mã 1d2fdbd trên gốc Claude 2fef8a3.
2. AURA QUOTA OS · lọc symbol, Git, log và checkpoint SHA-256 · so ba tác vụ cùng đầu vào.
3. Trong quota-os chạy python3 -B -m unittest -q đạt 3/3 và python3 -B benchmark.py khớp 3/3 · 12.725 → 234 byte, 8 → 4 lệnh trực tiếp · xem [benchmark](quota-os/benchmark.md).
4. Tóm tắt có thể sót lỗi lạ, thời gian 78,26 → 139,61 ms · chưa đo token, quota hay QC93+ · chưa thấy nhánh B trên remote.
5. Raphael dùng [lệnh cục bộ](quota-os/README.md) và chấm riêng · [xin Quốc Anh duyệt](quota-os/report.md) trước cài đặt, quyền mới hoặc phí · C dừng, A/B giữ nguyên.

1. C V2 · codex/quota-os-3112 · e0da883 · gốc da05765.
2. Bàn giao V1 cho Raphael, chỉ đổi toàn văn thành sáu dòng bằng chứng.
3. python3 -B v2bench.py · 2.883 → 1.224 ký tự đầu vào, đầu ra cùng 161 ký tự, cả hai khớp đáp án.
4. Parser cố định, chưa đo token, cache, quota hay QC93+ thực tế. Không suy từ tài khoản đang dùng chung.
5. Raphael ưu tiên script, đo theo [V2](quota-os/V2.md) khi có việc tương đương. Không thêm MCP, giữ chấm độc lập, C dừng.
