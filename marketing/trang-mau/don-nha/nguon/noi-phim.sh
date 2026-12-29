# chờ phim xong rồi tự dựng phần web, ghép, nén. Chạy lại được, khung có rồi thì bỏ qua.
S=/tmp/claude-0/s/851725501600/scratchpad; V=/home/user/nori-studio/marketing/video-app/src; cd $S/bl
while [ $(ls ra/phim/*.png 2>/dev/null | wc -l) -lt 255 ]; do pgrep -f "phim.py 22 80" >/dev/null || { echo "MÁY DỰNG DỪNG ở $(ls ra/phim | wc -l)"; exit 1; }; sleep 20; done; sleep 5
rm -rf webs; (cd $V; for k in 0:108 108:216 216:324 324:432; do VAR=don-nha node render.js $S/bl/webs ${k%:*} ${k#*:} || exit 1; done) || { echo WEB HỎNG; exit 1; }
python3 $V/blend.py webs w && rm -rf webs hk && v/bin/python hauky.py ra/phim w hk
sh $V/am.sh a.wav b.wav; ffmpeg -v error -y -framerate 30 -i hk/%04d.jpg -i b.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 16 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -ar 48000 -c:a aac -b:a 224k -movflags +faststart -shortest 23-40.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 23-40.mp4; echo XONG PHIM
