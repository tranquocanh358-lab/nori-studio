#!/bin/sh
# sh dong.sh <thư mục khung> <am.wav> <ra.mp4>   ghép khung 1080x1920 60 khung/giây với tiếng
ffmpeg -v error -y -framerate 60 -i "$1/%05d.jpg" -i "$2" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 17 -maxrate 14M -bufsize 28M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -ar 48000 -c:a aac -b:a 224k -movflags +faststart -shortest "$3"
