#!/bin/sh
# TAM=<thư mục tạm> NM=<node_modules có three, rapier> sh chay.sh <cảnh> <rộng> <cao> <mẫu> <màu nền trang | -> <ảnh ra>
# TAM cần có sẵn hv/ (hoa-van.js), doi (doi.cpp đã dịch), pk/ (pyoidn). LUONG = số luồng, mặc định 3.
set -e; N=$(cd "$(dirname "$0")" && pwd); T=$TAM; export NM
node "$N/canh.js" $1 $T/hv $T/$1.bin; nice -n 5 $T/doi $T/$1.bin $T/$1.f32 $2 $3 $4 ${LUONG:-3}
if [ "$5" = - ]; then python3 "$N/in-anh.py" $T/$1.f32 $2 $3 - $6; exit; fi
nice -n 5 $T/doi $T/$1.bin $T/$1-n.f32 $(($2/4)) $(($3/4)) 96 ${LUONG:-3} nen >/dev/null
python3 "$N/in-anh.py" $T/$1.f32 $2 $3 "$5" $6 $T/$1-n.f32 $(($2/4)) $(($3/4))
