#!/bin/sh
# sh dung.sh <thư mục tạm> <python có bpy, pillow, numpy>   Dựng lại hình của trang, một nhân CPU.
set -e; N=$(cd "$(dirname "$0")" && pwd); W=$1; P=$2; export NHAN=${NHAN:-1}
"$P" "$N/tram.py" nen "$W/nen.png" 1 80
"$P" "$N/tram.py" xe "$W/xe.png" 1 80
"$P" "$N/tram.py" ve "$W/ve.png" 1 80
for g in 0 30 60 86; do "$P" "$N/tram.py" tay "$W/tay$g.png" 1 48 $g; done
"$P" "$N/tram.py" noi "$W/noi.png" 1 64
"$P" "$N/ghep.py" "$W" "$N/.."
python3 "$N/viet.py"
