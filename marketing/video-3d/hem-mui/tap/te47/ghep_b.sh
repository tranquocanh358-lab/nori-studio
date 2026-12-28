#!/bin/sh
# Dựng nháp 270x480, 30 khung/giây, các cảnh 2,5–21 của máy B rồi ghép tiếng.  sh ghep_b.sh THUMUC_TAM [cảnh cần dựng lại...]
# Cần cùng cây thư mục: san/ (awesome-ramanujan-x072nr); vit, ga, goc, dien, chung47, c_00, dung_nhap (giat-a ea0a083); be_de, chung, do_thu, nen47 (domino); trau, rua (giat-b); src/phong/dela.ttf; pip: scipy scikit-image soundfile.
set -e
cd "$(dirname "$0")"
T=$1; shift
mkdir -p "$T"
python3 -B ../../tieng/am47.py ../../tieng/te-47 "$T/am.wav"
: > ds.txt
for c in c_2_5:2.5:1.5 c_4:4:3 c_7:7:2 c_9:9:3 c_12:12:2 c_14:14:2.5 c_16_5:16.5:1.5 c_18:18:3; do
    IFS=: read -r ten dau dai <<X
$c
X
    case " $* " in *" $ten "*) rm -rf "$T/$ten";; esac
    if [ ! -f "$T/$ten.mp4" ] || [ ! -d "$T/$ten" ]; then
        python3 -B dung_nhap.py $ten "$T/$ten" > "$T/$ten.log" 2>&1
        ffmpeg -v error -y -framerate 30 -pattern_type glob -i "$T/$ten/*.png" -ss $dau -t $dai -i "$T/am.wav" -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -t $dai "$T/$ten.mp4"
    fi
    echo "file '$T/$ten.mp4'" >> ds.txt
    echo XONG $ten
done
ffmpeg -v error -y -f concat -safe 0 -i ds.txt -c copy nhap-2_5-21.mp4
rm ds.txt
echo XONG HET
