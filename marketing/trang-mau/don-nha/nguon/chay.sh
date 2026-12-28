#!/bin/sh
# Dựng lại toàn bộ hình của trang này từ đầu. Đứng ở đâu cũng được: sh nguon/chay.sh
# Cần python3.13. Máy 4 nhân mất chừng 30 đến 60 phút, mỗi lúc chỉ một hình. Mọi hoa văn, đồ đạc, chữ đều vẽ bằng mã, không lấy hình ở đâu.
#   tx.py       hoa văn: gạch bông, gạch men, chăn hoa, lịch    do.py       đồ nghề: khối, ống, vật liệu, lớp bẩn, máy ảnh
#   doc_dung.py đồ đạc và đồ nghề của đội                      nha.py      căn nhà, từng phòng (bep-truoc là bếp chưa dọn)
#   xo.py       ba cái xô                                      to.py       tờ nghiệm thu, đọc 25 việc thẳng từ index.html
#   ghep.py     đặt hình lên đúng màu nền trang rồi nén        nop.sh      xuất hết ra thư mục trang
set -e; cd "$(dirname "$0")"; mkdir -p tx ra phong
[ -x v/bin/python ] || { python3 -m venv v; v/bin/pip install -q bpy==5.3.1 pillow numpy; }
python3 - <<'P'
import urllib.request,re
for fam,n in(('Reddit+Sans:wght@500','rs'),('Reddit+Sans:wght@700','rsb'),('Paytone+One','pt'),('Patrick+Hand','ph')):
    c=urllib.request.urlopen(urllib.request.Request('https://fonts.googleapis.com/css2?family='+fam,headers={'User-Agent':'curl/8'})).read().decode()
    open(f'phong/{n}.ttf','wb').write(urllib.request.urlopen(re.findall(r'url\(([^)]+)\)',c)[0]).read())
P
P=v/bin/python; $P tx.py
for c in do vang ngoc; do $P xo.py 500 48 $c; done; $P xo.py 1600 64
$P nha.py nha 1900 72; for c in bep bep-truoc tam khach ngu; do $P nha.py $c 1480 48; done
$P to.py 1400 64
sh nop.sh ..
