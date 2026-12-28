#!/bin/sh
# sh chuan-bi.sh   Lấy ảnh màn hình từ ../../video-app/src/anh/tet (tạo bằng chup-tet.js) và tải 4 phông Google (giấy phép OFL)
set -e; cd "$(dirname "$0")"; mkdir -p anh phong; A=../../video-app/src/anh/tet; cp $A/xe[123]_*.jpg $A/dung[0-3].jpg $A/dem2.jpg $A/tin.jpg $A/cuon*.jpg anh/
python3 - <<'P'
import urllib.request,urllib.parse,re
vn='aàáảãạăằắẳẵặâầấẩẫậbcdđeèéẻẽẹêềếểễệghiìíỉĩịklmnoòóỏõọôồốổỗộơờớởỡợpqrstuùúủũụưừứửữựvxyỳýỷỹỵfjzw';ch=vn+vn.upper()+'0123456789 .,?!:“”"%+-✓/'
for fam,n in(('Dela+Gothic+One','dela'),('Bricolage+Grotesque:opsz,wght@12..96,700','brico')):
    c=urllib.request.urlopen(urllib.request.Request('https://fonts.googleapis.com/css2?family='+fam+'&text='+urllib.parse.quote(ch),headers={'User-Agent':'curl/8'})).read().decode()
    open(f'phong/{n}.ttf','wb').write(urllib.request.urlopen(re.findall(r'url\(([^)]+)\)',c)[0]).read())
for fam,n in(('Be+Vietnam+Pro:wght@900','bevietnam-900'),('Barlow+Condensed:wght@800','barlow-cond-800')):   # đủ mọi chữ, cho nền LED
    c=urllib.request.urlopen(urllib.request.Request('https://fonts.googleapis.com/css2?family='+fam,headers={'User-Agent':'curl/8'})).read().decode()
    open(f'phong/{n}.ttf','wb').write(urllib.request.urlopen(re.findall(r'url\(([^)]+)\)',c)[0]).read())
P
