#!/bin/bash
# kiem-het.sh <phim.mp4> [số khung phải có]   mọi phép kiểm máy làm được, một lệnh, ra ĐẠT hoặc HỎNG
cd "$(dirname "$0")"; F=$1; T=$(mktemp -d); L=0; h(){ echo "HỎNG: $1"; L=1; }
python3 kiem.py "$F" > $T/a & ffmpeg -hide_banner -nostats -i "$F" -vf blackdetect=d=0.05:pix_th=0.06 -af ebur128=peak=true -f null - > $T/b 2>&1 & wait
N=$(grep -oE '^[0-9]+ khung' $T/a | grep -oE '[0-9]+'); cat $T/a; [ -n "$2" ] && [ "$N" != "$2" ] && h "có $N khung, cần $2"
grep -q 'đứng hình 0 ' $T/a || h "có đoạn đứng hình"; grep -q 'giật \[\]' $T/a || h "có chỗ giật"; grep -q 'chớp \[\]' $T/a || h "có khung chớp màu"; grep -q 'LỆCH' $T/a && h "khung cuối không khớp khung đầu (phim không cần nối vòng thì bỏ qua dòng này)"; grep -q black_start $T/b && h "có khung đen: $(grep -o 'black_start:[0-9.]*' $T/b | head -3 | tr '\n' ' ')"
I=$(grep -E '^ +I:' $T/b | tail -1 | grep -oE '\-[0-9.]+'); P=$(grep -E '^ +Peak:' $T/b | tail -1 | grep -oE '\-?[0-9.]+'); echo "tiếng $I LUFS, đỉnh $P dB"
python3 -c "import sys;i,p=float('${I:-0}'),float('${P:-0}');sys.exit(not(-16<=i<=-13 and p<=-1.5))" || h "độ to ngoài mức (cần -16 đến -13 LUFS, đỉnh dưới -1,5 dB)"
B=$(stat -c %s "$F"); [ $B -lt 95000000 ] || h "nặng $((B/1000000)) MB, quá 95"; V=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$F"); A=$(ffprobe -v error -select_streams a -show_entries stream=duration -of csv=p=0 "$F")
python3 -c "import sys;sys.exit(abs($V-$A)>.06)" || h "hình $V giây, tiếng $A giây"; ffmpeg -v error -y -i "$F" -frames:v 1 -vf scale=120:-1 "${F%.mp4}-bia120.jpg" 2>/dev/null; mv "${F%.mp4}-bia120.jpg" $T/ 2>/dev/null
[ $L = 0 ] && echo "ĐẠT PHẦN MÁY. Còn phải nhìn bằng mắt: con số ở mối nối, chữ, mặt bị che, khung đầu ($T)"; exit $L
