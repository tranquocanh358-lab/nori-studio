#!/bin/sh
# sh build.sh <cafe|spa|shop|lop|home> <nhạc Cat Walk .mp3> <thư mục tạm>
# Nhạc: "Cat Walk" của Arulo, tải tại mixkit.co (Mixkit Free License). Không để file nhạc trong repo.
set -e; cd "$(dirname "$0")"; V=$1; T=$3/$V; rm -rf "$T"; mkdir -p "$T"
python3 audio.py "$2" "$T/a.wav"; VAR=$V node render.js "$T/s" 0 886; python3 blend.py "$T/s" "$T/f"
ffmpeg -v error -y -framerate 30 -i "$T/f/%04d.jpg" -i "$T/a.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af "volume=-2.2dB,alimiter=limit=0.75:level=false" -ar 48000 -c:a aac -b:a 224k -movflags +faststart -shortest ../ladipage-$V.mp4
rm -rf "$T/s"; ffprobe -v error -show_entries format=duration,size -of csv=p=0 ../ladipage-$V.mp4
