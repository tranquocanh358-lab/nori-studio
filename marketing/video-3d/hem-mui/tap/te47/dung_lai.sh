#!/bin/sh
# Dựng lại các cảnh đã đổi rồi ghép. Câu thoại nằm trong c_24_5: chỉ dựng lại khung 27–64 (mỏ), phần khóa giữ nguyên.
set -e
cd "$(dirname "$0")"
T=$1
python3 -B dung_nhap.py c_00 "$T/c_00" > "$T/c_00.log" 2>&1
python3 -B dung_nhap.py c_21 "$T/c_21" > "$T/c_21.log" 2>&1
python3 -B dung_nhap.py c_24_5 "$T/c_24_5" --khung "$(seq -s, 27 64)" > "$T/c_24_5.log" 2>&1
python3 -B dung_nhap.py c_27_4 "$T/c_27_4" > "$T/c_27_4.log" 2>&1
for c in c_00:0:2.5 c_21:21:3.5 c_24_5:24.5:2.9 c_27_4:27.4:1.6; do
    IFS=: read -r ten dau dai <<X
$c
X
    ffmpeg -v error -y -framerate 30 -pattern_type glob -i "$T/$ten/*.png" -ss $dau -t $dai -i "$T/am.wav" -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest "$ten.mp4"
done
printf "file '%s'\n" c_00.mp4 c_21.mp4 c_24_5.mp4 c_27_4.mp4 > ds.txt
ffmpeg -v error -y -f concat -safe 0 -i ds.txt -c copy nhap-vit-ga.mp4
rm ds.txt
echo XONG
