#!/bin/bash
# nen-led.sh <thư mục khung nền> <thư mục khung mặt nạ>   nén nền và mặt nạ vào ../led
set -e; cd "$(dirname "$0")"; X="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart"
ffmpeg -v error -y -framerate 30 -i "$1/%05d.png" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf ${CRF:-11} -profile:v high -g 30 $X ../led/nen-tat-nien.mp4 &
ffmpeg -v error -y -framerate 30 -i "$2/%05d.png" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 12 -g 30 $X ../led/mat-na-be-de.mp4 & wait
ls -l ../led/*.mp4
