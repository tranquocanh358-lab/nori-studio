#!/bin/bash
# may-dung.sh <dự án> <từ khung> <đến khung> <nhánh>   dựng từng khúc 200 khung, nén gần như không mất nét, đẩy lên nhánh tạm
set -e; cd "$(dirname "$0")"; DA=$1; A=$2; B=$3; N=$4; K=/tmp/khung-$DA${NHO:+-nhap}; R=/tmp/ra-$DA${NHO:+-nhap}; URL=$(git remote get-url origin)
mkdir -p $K $R; cd $R; [ -d .git ] || { git init -q; git checkout -q --orphan "$N"; git remote add origin "$URL"; git config user.name Claude; git config user.email noreply@anthropic.com; }; cd - >/dev/null
for ((i=A;i<B;i+=200)); do e=$((i+200)); ((e>B)) && e=$B
  VAR=$DA TAB=4 node dung.js $K $i $e; F=$(printf %05d $i)-$(printf %05d $e).mp4
  ffmpeg -v error -y -framerate 60 -start_number $i -i $K/%05d.jpg -frames:v $((e-i)) -c:v libx264 -preset medium -crf 10 -pix_fmt yuvj420p -color_range pc -an $R/$F
  n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $R/$F); [ "$n" = $((e-i)) ] || { echo "SAI SỐ KHUNG $F $n"; exit 1; }
  (cd $R; git add $F; git commit -qm "Khúc $F"; for k in 1 2 3 4; do git push -q -u origin "$N" && break; sleep $((k*5)); done; ls -l $F)
done; echo "HẾT $DA $A-$B"
