#!/bin/bash
# Chạy từ thư mục mã nguồn, truyền thư mục đệm riêng rồi thư mục nhận phim.
set -euo pipefail
cd "$(dirname "$0")"
D="${1:?Thiếu đường dẫn tuyệt đối thư mục đệm}"
OUT="${2:?Thiếu đường dẫn tuyệt đối thư mục nhận phim}"
mkdir -p "$D" "$OUT"
test ! -e "$OUT/qua-tet.mp4" || { echo 'Đích đã có phim.' >&2; exit 1; }
# Chỉ tạo lại các góc còn thiếu. Nếu sửa hình học hoặc đường máy, dùng thư mục đệm mới.
for mode in tren giua; do
    if ! test -s "$D/$mode.png"; then
        blender -b -t 2 --python-exit-code 1 -P khay.py -- "$D/$mode.png" 100 10 "--$mode"
    fi
done
if ! test -s "$D/khay.png"; then
    blender -b -t 2 --python-exit-code 1 -P khay.py -- "$D/khay.png" 100 16
fi
if ! test -s "$D/luoi.npz"; then
    blender -b -t 1 --python-exit-code 1 -P khay.py -- "$D/luoi.npz" 100 16 --luoi
fi
g++ -O3 -ffast-math -fPIC -shared luoi.cpp -o "$D/luoi.so"
node canh.js > "$D/events.json"
node ui.js "$D" --phim
node lop.js "$D"
python3 -B am-phim.py "$D/events.json" "$D/am.wav"
python3 -B may.py "$D"
python3 -B phim.py "$D" "$OUT/qua-tet.mp4"
python3 -B qc-phim.py "$OUT/qua-tet.mp4" "$OUT"
python3 -B doi-chieu.py "$D" "$OUT"
