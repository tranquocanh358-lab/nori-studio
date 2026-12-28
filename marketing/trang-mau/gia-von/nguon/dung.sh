#!/bin/sh
# sh dung.sh <thư mục tạm>   Dựng lại mọi hình của trang. Cần Python 3.13, khoảng 40 phút trên 3 nhân CPU, không cần card đồ họa.
set -e; N=$(cd "$(dirname "$0")" && pwd); W=$1; mkdir -p "$W/phong"; W=$(cd "$W" && pwd); cp "$N"/*.py "$W"; cd "$W"
[ -d v ] || { python3.13 -m venv v; v/bin/pip -q install bpy==5.3.1 pillow numpy; }
u=$(curl -s -A curl/8 'https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@700' | grep -o 'https[^)]*' | head -1); curl -s -o phong/hk700.ttf "$u"
# Xem thử: thay "1 200" bằng ".4 48", chừng một phút mỗi hình
v/bin/python ly.py "$W/ly-chot.png" 1 200
v/bin/python can.py "$W/can-chot.png" 1 160
v/bin/python ly.py "$W/du-chot.png" 1 200 du
v/bin/python ghep.py "$W" "$N/.."
node "$N/chup-bang.js" "$N/bang-tinh.html" "$N/../bang-tinh.png" 700 400 2 1
node "$N/tinh.js"
