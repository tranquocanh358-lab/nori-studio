#!/bin/sh
# sh ghep.sh <dự án> <thư mục khung> <thư mục sự kiện> [file nhạc .py, mặc định nhac.py]   ra ../<dự án>.mp4
set -e; cd "$(dirname "$0")"; python3 "${4:-nhac.py}" "$3/su-kien.json" "$3/a.wav"; sh am.sh "$3/a.wav" "$3/b.wav"
ffmpeg -v error -y -framerate 60 -i "$2/%05d.jpg" -i "$3/b.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 18 -maxrate 24M -bufsize 48M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -ar 48000 -c:a aac -b:a 224k -movflags +faststart -shortest "../$1.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames -show_entries format=duration,size -of csv=p=0 "../$1.mp4"
