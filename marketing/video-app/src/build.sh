#!/bin/sh
# [FPS=60] sh build.sh <dự án> <thư mục tạm>   ra ../<dự án>.mp4. Trước đó: node chup-<dự án>.js, và đóng gói engine.js:
# npm i three@0.170 esbuild (ở thư mục tạm) rồi: NODE_PATH=<tạm>/node_modules <tạm>/node_modules/.bin/esbuild engine.js --bundle --minify --outfile=engine.build.js
set -e; K=${FPS:-30}; cd "$(dirname "$0")"; V=$1; T=$2/$V; rm -rf "$T"; mkdir -p "$T"
node -e "global.window={};require('./du-an/$V.js');console.log(JSON.stringify(window.DU_AN))" > "$T/c.json"
N=$(node -e "console.log(require('$T/c.json').dai*$K)"); python3 "$(node -e "console.log(require('$T/c.json').nhac?'nhac-kieu.py':'audio.py')")" "$T/c.json" "$T/a.wav"; sh am.sh "$T/a.wav" "$T/b.wav"
VAR=$V node render.js "$T/s" 0 "$N"; python3 blend.py "$T/s" "$T/f"
ffmpeg -v error -y -framerate $K -i "$T/f/%04d.jpg" -i "$T/b.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -ar 48000 -c:a aac -b:a 224k -movflags +faststart -shortest "../$V.mp4"
rm -rf "$T/s"; ffprobe -v error -show_entries format=duration,size -of csv=p=0 "../$V.mp4"
