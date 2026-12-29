#!/bin/sh
# sh ghep.sh <thư mục nhà> <thư mục tạm> <ra.mp4>   dựng đủ 60 khung/giây có nhòe chuyển động, làm nhạc, ghép
# Thư mục nhà: 0..5.png (trang-mau/don-nha/nguon/web.py ở cỡ 2160 rồi anhnha.py) và cao.bin, sau.bin, sau.json (sau.py ở cỡ 2160 rồi lop.py)
set -e; cd "$(dirname "$0")"; mkdir -p "$2"; N=$(node -p "require('./canh.js').DAI*60")
MAY=1 node dung.js "$1" "$2" --am; python3 nhac.py "$2/am.json" "$2/a.wav"; sh ../am.sh "$2/a.wav" "$2/b.wav"
node dung.js "$1" "$2/s" 0 "$N"; python3 ../blend.py "$2/s" "$2/f"; python3 tan.py "$2/am.json" "$2/f"
ffmpeg -v error -y -framerate 60 -i "$2/f/%04d.jpg" -i "$2/b.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -ar 48000 -c:a aac -b:a 256k -movflags +faststart -shortest "$3"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$3"
