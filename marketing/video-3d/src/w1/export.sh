#!/bin/sh
# Usage: sh w1/export.sh frames audio.wav output
set -eu
mkdir -p "$3"
test "$(find "$1" -name '*.jpg'|wc -l)" -eq 240
ffmpeg -y -v error -xerror -threads 2 -framerate 30 -pattern_type glob -i "$1/*.jpg" -i "$2" \
 -filter_complex '[0:v]scale=720:1280:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split=2[main][src];[src]scale=540:960:flags=lanczos[small]' \
 -map '[main]' -map 1:a -c:v libx264 -threads 2 -preset veryfast -crf 15 -profile:v high -level 3.1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -c:a aac -b:a 224k -movflags +faststart "$3/W1.mp4" \
 -map '[small]' -map 1:a -c:v libx264 -threads 2 -preset veryfast -crf 19 -maxrate 3200k -bufsize 2600k -profile:v main -level 3.1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -c:a aac -b:a 144k -movflags +faststart "$3/W1-iPhone.mp4"
python w1/qc.py "$3" > "$3/decode.txt"
(cd "$3"; zip -0 -q W1-iPhone.zip W1-iPhone.mp4; unzip -t W1-iPhone.zip; sha256sum W1.mp4 W1-iPhone.mp4 W1-iPhone.zip Storyboard.jpg Contact.jpg > SHA256SUMS.txt; sha256sum -c SHA256SUMS.txt)
