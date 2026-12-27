#!/bin/sh
# sh am.sh <vào.wav> <ra.wav>   đưa về khoảng -14.5 LUFS, chặn đỉnh -2 dB (đo ở 192 kHz để không lọt đỉnh giữa mẫu)
I=$(ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | awk '/^ +I:/{v=$2}END{print v}')
ffmpeg -v error -y -i "$1" -af "volume=$(awk "BEGIN{print -14.5-($I)}")dB,aresample=192000,alimiter=limit=0.68:attack=2:release=60:level=false,aresample=48000" "$2"
