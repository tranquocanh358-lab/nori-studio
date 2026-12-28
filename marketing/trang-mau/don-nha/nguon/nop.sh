# sh nop.sh : ghép mọi hình lên màu nền trang, bỏ vào thư mục nộp
cd "$(dirname "$0")"; N=${1:-..}; P=v/bin/python; [ -x $P ] || P=python3
$P ghep.py ra/nha.png $N/nha.jpg '#F7C643' 1520 .085 .105 .895 .93
$P ghep.py ra/xo.png $N/ba-xo.jpg '#CFE6E5' 1600 0 .05 1 .97
for a in "bep-truoc bep-truoc" "bep bep-sau"; do set -- $a; $P ghep.py ra/$1.png $N/$2.jpg '#F7C643' 1300 .085 .085 1 1; done
$P ghep.py ra/tam.png $N/nha-tam.jpg '#F7C643' 1300 .09 .09 1 1
$P ghep.py ra/khach.png $N/phong-khach.jpg '#F7C643' 1300 .0 .0 .955 .955
$P ghep.py ra/ngu.png $N/phong-ngu.jpg '#F7C643' 1300 0 .0 .96 .96
$P ghep.py ra/to.png $N/to-nghiem-thu.jpg '#FFFFFF' 1200 0 .165 .9 .925
for c in do vang ngoc; do $P ghep.py ra/xo-$c.png $N/xo-$c.jpg '#FFFFFF' 300; done
ls -la $N
