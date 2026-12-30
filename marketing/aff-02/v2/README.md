# AFF-02 V2 · Máy bắt nét nhầm xơ vải

Một vòng sửa từ bản AFF-02 ở e630fd0, trên cùng nhánh codex/affiliate-a02. Không thay phim nguồn, bản V1 hoặc bảy story. Không có tác vụ đăng. Hai MP4, caption và liên kết tiếp thị nằm trong gói duyệt riêng.

## Những gì đã ghép

- 0–2,4 giây và 4,8–6 giây giữ hình V1. Giữa hai đoạn là 144 khung liên tiếp của de-giaothua từ 38 giây, canh vị trí theo chữ GOAT. Bé Dê đổi nét mặt, áo co, mặt mất nét và xơ vải lên nét. Phần mở cần mã hóa lại do điểm cắt không trùng khung khóa.
- 6–10,8 giây dùng mô hình Blender gồm trục, cán, móng chẻ và tay lông kem. Dùng một lần render Cycles ở góc cố định, ghép chuyển động tay, bóng, vải và phép chiếu xơ trên mặt trụ bằng OpenCV. Không mô phỏng từng đốt tay hay biến dạng vải vật lý. Xơ đợi tới đường tiếp xúc rồi mới cuốn theo trục. Không dùng hiệu ứng hút hay săn điểm của AFF-01 theo mô tả Raphael.
- 10,8–13,2 giây sao chép trực tiếp luồng hình V1. 13,2–18 giây dùng nền liễn của Claude, giữ “Xơ thì lăn. Đời thì kệ.” và thay đoạn quay về đầu bằng CTA theo kênh từ giây 15,6.
- Facebook dùng link trong mô tả. Shorts hướng dẫn tìm BINTHA.VNM trên Shopee do chưa xác nhận hồ sơ có link. Tìm thủ công không đảm bảo ghi nhận affiliate. Cả hai giữ nhãn minh họa và tiếp thị liên kết, không khẳng định giá hay mức hoa hồng.

## Tái lập nếu cần

Từ marketing/aff-02 trên Linux, dùng Blender 4.3, Python với OpenCV, NumPy và Pillow, FFmpeg và ffprobe. Cần khoảng 1 GB dung lượng tạm trong /tmp/a2. Dùng đúng MP4 V1 trong thư mục có stories và measurements.txt của lần trước. Không gọi stories.py.

```sh
export V=/workspace/AFF-02/AFF-02.mp4
export O="$(mktemp -d)"
sh v2/build.sh
```

Đã chạy từng bước tạo cảnh, ghép bằng sh v2/join.sh và kiểm tra với python v2/check.py. build.sh gom các lệnh để tái lập, chưa chạy lại toàn bộ bằng script này để tránh render lần hai. Sang máy khác, SHA có thể đổi theo bộ mã hóa. Chạy kiểm độc lập bằng cách trỏ O vào thư mục có hai MP4 hoàn chỉnh và gọi python v2/check.py.
