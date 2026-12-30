# W1 · Một hạt trời

Một story duyệt riêng cho Raphael. Không liên kết, không đọc thoại, không có bảng chữ. Bản 8 giây do Three.js dựng mới toàn bộ từ cảnh và chuyển động. Không đọc MP4 hay hình cắt từ các phim. Không có bước hẹn lịch, đăng hoặc bình luận.

## Cảnh

Bé Dê đứng bên tiệm bánh đêm. Gió lùa lá và một hạt sáng lăn qua mũi giày. Cậu cúi nhặt. Khi móng chạm hạt, trời sao lan trên mặt đường. Gương xoay theo một nhịp chớp mắt. Cậu đứng lên, hất hạt sáng vào chiếc đèn đường đang tắt.

- Nền nguồn Claude tại 2fef8a329cd13930398831f24742d46806d5476c. Dùng nguyên de-bong.js cho nhân vật và các hàm của may.js. Cảnh cửa tiệm, trụ đèn, bầu trời, nền lát, ánh sáng và kênh chuyển động riêng trong du-an/de-w1.js. Lông dùng 8 trong 11 lớp để giảm tải CPU.
- Từ 2,25 giây máy đặt tại điểm giữa hai mắt tính theo ma trận đầu. Ẩn đầu và thân trong lượt quay này để tránh nhìn xuyên lưới nhân vật, vẫn vẽ cánh tay đang với. Từ giây 3, lượt vẽ qua mặt phẳng đường dùng camera đối xứng theo trục Y. Gương có chủ ý chỉ lấy đầu, hạt sáng phụ và nền sao, sau đó xoay 180 độ. Đây là hiệu ứng cách điệu. Không có mô phỏng quang học toàn phố.
- Giây 4,5 cắt theo vị trí mặt và cú chớp mắt. Hạt bay lên từ giây 5,68, đèn bật ở 6,5 giây. Âm thanh từ tieng.py và w1/nhac.py, nhạc mới 120 BPM với hợp âm rải, chuông và trống thưa. SFX tổng hợp gồm gió, lăn, chạm nước, dâng lên, công tắc và tiếng sáng ngân. Mốc dùng chung ở events.json.
- Storyboard xem trước có 4 khung tại tick 42, 176, 252, 431 trên thang 60 tick/giây. Sau khi xem đã điều chỉnh hướng lăn và ánh mắt đoạn đầu, vị trí gấu áo và dáng qua cú cắt. Bảng Contact lấy trực tiếp từ MP4 hoàn chỉnh.
- Dùng Chromium headless qua ANGLE và Mesa llvmpipe trên máy không GPU. Khung 720 × 1280 ở ngoại cảnh mất khoảng 1,6 giây/khung. Xuất thật 30 fps bằng cách lấy mẫu thời gian cách nhau 2 tick, không nội suy. Một lượt cho mỗi thời điểm, không khử răng cưa theo thời gian như bản Claude nhiều lượt.

## Chạy lại từ marketing/video-3d/src

Môi trường đã dùng có Chromium tại /usr/bin/chromium, flock, FFmpeg, Python với NumPy và Pillow. Cài phụ thuộc Node vào thư mục tạm riêng nếu cần. Xem bốn khung trước khi chạy full. Dùng thư mục khung mới khi sửa mã vì bộ dựng bỏ qua tên khung đã tồn tại.

```sh
set -eu
export PYTHONPATH=.
export W1_MODULES=/tmp/w1/node_modules
npm install --prefix /tmp/w1 --no-audit --no-fund three@0.170.0 esbuild@0.28.2 playwright-core@1.66.1
mkdir -p /tmp/claude-0/s/851725501600/scratchpad
O="$(mktemp -d)"
sh w1/run.sh "$O/Storyboard" 720 42,176,252,431
python w1/board.py "$O"
sh w1/full.sh "$O/frames"
python w1/nhac.py "$O/raw.wav"
sh am.sh "$O/raw.wav" "$O/mix.wav"
sh w1/export.sh "$O/frames" "$O/mix.wav" "$O"
```

Bản đã giao dùng cùng bộ lệnh với các thư mục tạm tách riêng, ghép 50 khung mở đầu đã chỉnh hướng với 190 khung còn lại trong cùng lần dựng W1. Lệnh kiểm độc lập là python w1/qc.py THƯ_MỤC_MP4. Tên file chính là W1.mp4 và W1-iPhone.mp4.
