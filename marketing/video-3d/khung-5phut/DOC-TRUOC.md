# Khung đã dựng của "5 phút nữa" bản 1080x1920, 60 khung/giây

Đã có khung **0 tới 1426** (1427/2400, tức 23,8 giây đầu). **Còn thiếu 1427 tới 2399** (973 khung).
Dựng bằng code ở commit 0f63420. Tên khúc = khung đầu, khung cuối (tính cả hai đầu). Nén x264 crf 12, SSIM so khung gốc 0,984.

| Khúc | Khung | Số khung |
|---|---|---|
| khuc-00000-00239.mp4 | 0–239 | 240 |
| khuc-00240-00479.mp4 | 240–479 | 240 |
| khuc-00480-00719.mp4 | 480–719 | 240 |
| khuc-00720-00959.mp4 | 720–959 | 240 |
| khuc-00960-01199.mp4 | 960–1199 | 240 |
| khuc-01200-01426.mp4 | 1200–1426 | 227 |

Khung JPG gốc còn thì dùng khung gốc. Mất rồi thì bung lại, trong thư mục này, `$D` là thư mục khung:

    for f in khuc-*.mp4; do a=$(echo $f | cut -d- -f2); ffmpeg -nostdin -v error -i $f -fps_mode passthrough -q:v 1 -start_number $((10#$a)) $D/%05d.jpg; done

Rồi `VAR=de-5phut TAB=4 node dung.js $D 0 2400` trong `src` chỉ dựng khung còn thiếu.
Phim xong và đã đẩy thì xoá thư mục này khỏi nhánh.
