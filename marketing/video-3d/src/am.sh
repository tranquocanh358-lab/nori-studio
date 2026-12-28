#!/bin/sh
# sh am.sh <vào.wav> <ra.wav>   đưa về khoảng -14.5 LUFS, chặn đỉnh -2 dB (đo ở 192 kHz để không lọt đỉnh giữa mẫu)
# Bộ chặn đỉnh trễ khoảng 2 ms: xử lý trên 3 vòng ghép rồi cắt vòng giữa, để chỗ nối vòng không có tiếng tách
N=$(ffprobe -v error -show_entries stream=duration_ts -of csv=p=0 "$1")
I=$(ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | awk '/^ +I:/{v=$2}END{print v}')
ffmpeg -v error -y -stream_loop 2 -i "$1" -af "volume=$(awk "BEGIN{print -14.5-($I)}")dB,aresample=192000,alimiter=limit=0.68:attack=2:release=60:level=false,aresample=48000,atrim=start_sample=$((N+96)):end_sample=$((2*N+96)),asetpts=N/SR/TB" "$2"
