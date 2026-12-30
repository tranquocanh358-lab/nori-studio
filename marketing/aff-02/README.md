# AFF-02 · Ai giành nét của Bé Dê?

Bản xem trước cho Raphael. Không có thao tác đăng, hẹn giờ hoặc thay đổi nhánh nguồn.

Bé Dê quay outfit đón Tết. Khung lấy nét bỏ mặt Dê để đi tìm xơ vải. Máy chuyển sang cận áo, trục lăn cuốn xơ lên, nét về lại mặt. Liễn Tết chốt “Xơ thì lăn. Đời thì kệ.”

## Cảnh và tiếng

- Nguồn Claude tại `2fef8a329cd13930398831f24742d46806d5476c`, nhánh `claude/awesome-ramanujan-x072nr`. Dùng hình từ `de-giaothua.mp4` và `goi-ten/nen-do.mp4`. Giữ nguyên diễn xuất, ánh sáng, lông và trang phục từ phim 3D. Cận áo có khung lấy nét là ảnh dừng có chuyển động máy. Vải và trục lăn trong đoạn minh họa được tạo bằng mã.
- Nhạc hip-hop mới 100 BPM, không lời, dùng bộ tổng hợp `src/tieng.py` cùng bước cân âm `am.sh`. Tiếng màn trập, trượt cao độ và tiếng keo lăn đều tổng hợp. Story giữ tiếng phim nguồn, thêm fade hai đầu.
- Hình trục lăn mang tính minh họa. Không xác nhận màu, cấu tạo phiên bản, hiệu quả cụ thể, giá, số bán hoặc hoa hồng. Không dùng lời kể trải nghiệm.
- Phân biệt AFF-01 bằng trò máy quay tự lấy nét và liễn đỏ. Chưa có bản AFF-01 để đối chiếu trực tiếp. Raphael kiểm tra hai bản trước khi duyệt.
- Link và caption riêng nằm trong gói bàn giao ngoài kho công khai. Facebook dùng link ở caption. Shorts chỉ dẫn hồ sơ sau khi đã thiết lập và thử link. TikTok ưu tiên theo dõi, không gắn giỏ khi chưa đủ điều kiện.

## Dựng và kiểm lại

Chạy từ thư mục này trên Linux có FFmpeg với libx264, drawtext, ffprobe và Python có NumPy, Pillow, OpenCV. Không cần render lại rig, không cần trình duyệt hoặc GPU. Dùng thư mục đầu ra trống.

```sh
export O="$(mktemp -d)"
export PYTHONPATH="../video-3d/src${PYTHONPATH:+:$PYTHONPATH}"
python beat.py "$O/raw.wav"
sh ../video-3d/src/am.sh "$O/raw.wav" "$O/beat.wav"
python film.py "$O/beat.wav"
python stories.py
python qc.py film
python qc.py stories
echo "$O"
```

`qc.py` đọc thông số bằng ffprobe, giải mã trọn hai luồng bằng FFmpeg với -xerror, đếm khung, đo EBU R128 và đỉnh thực, xuất contact sheet. Chỉ số MAD đo chênh lệch tuyệt đối trung bình giữa hai hình thu nhỏ liên tiếp. Mã SHA-256 nhận diện bản đã kiểm, có thể khác khi thay phiên bản bộ mã hóa.
