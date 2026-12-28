#!/bin/sh
# Dựng lại đủ năm hình của trang quà Tết. Khoảng 40 phút khi máy bận.
#   TAM=<thư mục tạm> NM=<node_modules có three@0.170 và @dimforge/rapier3d-compat> NODE_PATH=<nơi có playwright> sh het.sh
# Thứ tự: hoa-van.js vẽ hoa văn và nhãn, canh.js dựng hình khối bằng three.js, doi.cpp tính ánh sáng, in-anh.py khử hạt và khớp màu nền trang.
# Xem thử nhanh một cảnh: TAM=... NM=... sh chay.sh mo 700 640 16 '#F28C1E' thu.png   (màu nền phải trùng mNen của cảnh trong canh.js; cảnh: mo, tren, mau, logo, giao)
set -e; N=$(cd "$(dirname "$0")" && pwd); export TAM NM; mkdir -p "$TAM/net"; T=$TAM; O=$T/net; cd "$T"
[ -d pk/pyoidn ] || pip install -q --target pk pyoidn
[ -x doi ] || g++ -O3 -march=native -ffast-math -fno-finite-math-only -pthread "$N/doi.cpp" -o doi
[ -f hv/kho.json ] || node "$N/hoa-van.js" hv
[ -f montagu.ttf ] || curl -sA curl/8 'https://fonts.googleapis.com/css2?family=Montagu+Slab:opsz,wght@16..144,700' | grep -oE 'https[^)]+' | head -1 | xargs curl -s -o montagu.ttf
sh "$N/chay.sh" mo 1600 1440 72 '#F28C1E' $O/hop-mo.png
sh "$N/chay.sh" mau 1500 1150 100 '#F6C6C8' $O/hop-mau.png
sh "$N/chay.sh" logo 1800 1350 120 - $O/logo.png
sh "$N/chay.sh" giao 1600 1152 80 '#F28C1E' $O/giao.png
sh "$N/chay.sh" tren 1600 1180 64 '#FBDFBC' $O/sau-mon.png
python3 "$N/danh-so.py" $O/sau-mon.png montagu.ttf $O/sau-mon-so.jpg 100
python3 -c "from PIL import Image;Image.open('$O/giao.png').crop((0,100,1600,1152)).save('$O/giao-cat.png')"
for a in hop-mo:hop-mo.png sau-mon:sau-mon-so.jpg hop-mau:hop-mau.png logo:logo.png giao:giao-cat.png; do python3 "$N/nen-anh.py" "$O/${a#*:}" "$N/../${a%%:*}.jpg"; done
