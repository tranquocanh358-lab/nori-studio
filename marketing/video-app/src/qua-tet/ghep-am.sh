#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
O=${1:?Thư mục đầu ra}
V=../../qua-tet/phim/qua-tet.mp4
N="$O/qua-tet-am.mp4"
python3 -B nhac-x2.py "$O"
ffmpeg -v error -y -i "$V" -i "$O/mix.wav" -map 0:v:0 -map 1:a:0 -c:v copy -af volume=-0.55dB -c:a aac -b:a 256k -movflags +faststart "$N"
for pair in "cu:$V" "moi:$N"; do
    ffmpeg -v error -y -i "${pair#*:}" -ss 0 -t 15 -vn -c:a aac -b:a 256k "$O/${pair%%:*}.m4a"
done
for file in "$V" "$N"; do
    ffmpeg -v error -i "$file" -map 0:v -c copy -f hash -hash sha256 -
done
ffmpeg -nostats -hide_banner -xerror -i "$N" -af ebur128=peak=sample+true:framelog=verbose -f null - 2>&1 |tail -24
ffprobe -v error -show_entries stream=codec_name,avg_frame_rate,width,height,duration,nb_frames,sample_rate,channels,start_time -of compact "$N"
sha256sum "$N"
