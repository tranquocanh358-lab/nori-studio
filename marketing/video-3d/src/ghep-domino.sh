#!/bin/bash
# ghep-domino.sh <thư mục các khúc mp4> <su-kien.json> <ra.mp4>   nối khúc nét với nhạc tập 4
# Nhạc tập này tự cân độ to theo vòng tròn, KHÔNG chạy qua am.sh: am.sh làm lệch vài mẫu ở mép nên nghe được mối nối.
set -e; cd "$(dirname "$0")"; T=$(mktemp -d); python3 nhac-de-domino.py "$2" $T/a.wav; for f in "$1"/*.mp4; do echo "file '$(realpath "$f")'"; done | sort > $T/l
ffmpeg -v error -y -f concat -safe 0 -r 60 -i $T/l -i $T/a.wav -vf "scale=in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 18 -maxrate 13M -bufsize 26M -profile:v high -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -ar 48000 -c:a aac -b:a 224k -movflags +faststart -shortest "$3"
