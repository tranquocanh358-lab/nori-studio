#!/bin/sh
# Dựng nháp 270x480 bốn cảnh của Vịt, Gà rồi ghép tiếng.  sh ghep.sh THUMUC_TAM
set -e
cd "$(dirname "$0")"
T=$1
python3 -B ../../tieng/am47.py ../../tieng/te-47 "$T/am.wav"
for c in c_00:0:2.5 c_21:21:3.5 c_24_5:24.5:2.9 c_27_4:27.4:1.6; do
    IFS=: read -r ten dau dai <<X
$c
X
    python3 -B dung_nhap.py $ten "$T/$ten" > "$T/$ten.log" 2>&1
    ffmpeg -v error -y -framerate 30 -pattern_type glob -i "$T/$ten/*.png" -ss $dau -t $dai -i "$T/am.wav" -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest "$ten.mp4"
    echo XONG $ten
done
printf "file '%s'\n" c_00.mp4 c_21.mp4 c_24_5.mp4 c_27_4.mp4 > ds.txt
ffmpeg -v error -y -f concat -safe 0 -i ds.txt -c copy nhap-vit-ga.mp4
rm ds.txt
echo XONG HET
