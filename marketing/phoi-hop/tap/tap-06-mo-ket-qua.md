# Bé Dê — Giấc mơ: kết quả dựng

- Phim: `marketing/video-3d/be-de-mo-final.mp4`
- Bảng ảnh 96 khung đều nhau: `marketing/video-3d/anh-thu/be-de-mo-contact-96.jpg`
- 44,0 giây, 1080×1920, 60 fps, 2.640 khung, H.264 + AAC 48 kHz. Bản kiểm trên máy: 74.093.806 byte (~74,1 MB).
- Nguồn: https://github.com/tranquocanh358-lab/nori-studio/actions/runs/53121583196 . Đủ 20 phần khung hình; lần ghép đầu không lưu file vì kiểm tra không đạt. Bản này ghép lại từ các khung đã dựng, không dựng lại.

## bash kiem-het.sh — KHÔNG ĐẠT

```
2640 khung | đứng hình 0 | giật [(29.5, 22.7), (29.52, 11.1), (29.53, 13.6), (40.0, 29.4–30.4)] | nối vòng ~29–31 so với bước thường ~8
HỎNG: có chỗ giật
tiếng -14.6 LUFS, đỉnh -2.9 dB
exit=1
```

Kịch bản `kiem-het.sh` cũ trên nhánh gốc báo thêm một lỗi giả về thời lượng hình/tiếng do ffprobe trả dấu phẩy cuối; trên máy đã dùng bản đã sửa, hai luồng đều dài 44 giây.

## Lỗi đã biết
- Giật ở giây 29,5 (vào đường hầm) và 40,0 (thoát giai đoạn cao trào); vòng lặp cuối–đầu chưa liền mạch.
- Một số đoạn máy quay quá gần, Bé Dê bị cắt hoặc bị che mặt khi lộn nhào và khi bị đánh (khoảng 1,8–2,8 giây và 20–24 giây).
- Nền thiên nhiều về tím nhạt, kém hồng và ấm hơn tập trà sữa. Chữ ở bảng ảnh nhỏ khó đọc.
- Chưa nghe trực tiếp âm thanh; chỉ kiểm bằng số liệu.

## Bước tiếp theo
Chờ Claude chấm. Không dựng lại lần hai trước khi có lời chấm. Chưa đăng.
