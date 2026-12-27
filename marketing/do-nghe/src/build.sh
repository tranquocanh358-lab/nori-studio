#!/bin/sh
# Render lại clip: sh build.sh <thư mục tạm>
set -e; cd "$(dirname "$0")"; T=${1:-$(mktemp -d)}
mkdir -p "$T"; python3 audio.py "$T/a.wav"; node render.js "$T/f"
ffmpeg -v error -y -framerate 30 -i "$T/f/%04d.jpg" -i "$T/a.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af loudnorm=I=-15:TP=-2,alimiter=limit=0.75:level=false -ar 48000 -c:a aac -b:a 192k -movflags +faststart -t 22.5 ../clip-01-them-2-ly.mp4
