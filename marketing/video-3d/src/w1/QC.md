# W1 · Một hạt trời

**Tự chấm 86/100. Một bản thử cho Raphael duyệt.** Bản đầy đủ và bản điện thoại cùng nội dung. Chưa đăng, chưa hẹn lịch, chưa tính thêm vào dashboard. Không có story tiếp theo trong lần bàn giao này.

| Mục | Điểm | Quan sát |
|---|---:|---|
| Kể chuyện không lời | 18/20 | Hạt lăn ngang giày, chạm làm đường hóa trời, bay vào đèn. Đọc được lúc tắt tiếng. Động tác hất hạt khá nhanh. |
| Bố cục và ánh sáng | 17/20 | Hạt vàng tách khỏi nền tím, thấy bóng đèn trước và sau khi bật. Ở vài góc tai gần mép, vùng sáng hạt che một phần móng. |
| Diễn hoạt | 17/20 | Mắt đuổi theo trước đầu, có cúi, nhặt, vươn tay và đáp. Lúc cúi sâu gấu áo gần chạm đất, khớp tay còn cứng. |
| Camera và nhịp | 16/20 | POV đặt theo đầu. Cắt ở 4,5 giây theo chớp mắt và khuôn mặt. Trục phản chiếu xoay khá nhanh, mặt lệch nhẹ giữa hai góc. So với phim de-* gốc 1080p60, W1 chỉ 720p30, có răng cưa và lông kém mịn khi chuyển động. |
| Âm nhạc và SFX | 18/20 | Beat, hướng gió, hai nấc lăn, nước, công tắc và đuôi chuông riêng. Đã kiểm tín hiệu và mốc theo mã, chưa nghe thử trên loa điện thoại. |

## Kiểm thực tế

Đã xem storyboard trước khi dựng toàn bộ, kiểm các khung chuyển động gần nhau ở đoạn cúi, gương, chớp mắt và hất hạt. Đã xem contact sheet 16 khung từ bản xuất, không xem bằng mắt từng khung. Lệnh kiểm là python w1/qc.py với thư mục đầu ra làm đối số.

- Cả hai MP4 giải mã hết với ffmpeg -xerror, 240 khung, 30 fps, đúng 8 giây hình và tiếng, PTS cách đều. Không cặp ảnh liên tiếp có MAD dưới 0,02 trên mẫu thu nhỏ. Đây là chỉ số thay đổi ảnh, không đo độ tự nhiên.
- W1.mp4 720 × 1280, AAC stereo 48 kHz, −14,8 LUFS và −3,1 dBTP. W1-iPhone.mp4 540 × 960, 3.406.359 byte, −14,8 LUFS và −3,2 dBTP. ZIP đã kiểm bằng unzip -t. Chưa thử phát trên iPhone thật.
- Độ sáng RGB trung bình vùng đèn bản đầy đủ tăng từ 85,2 lên 145,6 giữa 6,30 và 6,70 giây. Ba thay đổi hình lớn nhất ở khung 68, 135, 195 tương ứng chuyển POV, cắt qua gương và bật đèn.
- decode.txt và SHA256SUMS.txt đi kèm. Chỉ lưu mã và biên bản vào nhánh bàn giao. File phim nằm trong workspace.
