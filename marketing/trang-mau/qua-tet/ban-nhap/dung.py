"""Dựng bản xem trước ở ngoài kho. Cần Pillow.
python dung.py tin.txt /tmp/xem
python dung.py khach.json /tmp/xem --chup
JSON có ten (1–22 ký tự), tùy chọn khu, gia1, gia2 (đồng/hộp), mau
(vang, xanh, troi, hong), anh (đường dẫn tính từ JSON), mon (chữ hoặc danh sách).
--chup cần Playwright và Chromium.
"""
import argparse
from html import escape
import json
from pathlib import Path
import re
import shutil
import unicodedata

from PIL import Image, ImageOps

MAU = {'vang': ('#59102b', '#ffcf75'), 'xanh': ('#0c463c', '#bee6b7'),
       'troi': ('#133957', '#bfe5ff'), 'hong': ('#681638', '#ffbdcd')}
TEN_MAU = {'vàng': 'vang', 'lá': 'xanh', 'trời': 'troi', 'hồng': 'hong'}
BAC = ('30–49 hộp', '50–99 hộp')
GOC = Path(__file__).resolve().parents[1]



def doc_tin(text):
    d = {}
    for line in text.splitlines():
        key, sep, value = line.partition(':')
        if sep and value.strip():
            d[key.strip().lower().replace('-', '–')] = value.strip()
    color = d.get('màu', 'vàng').lower()
    return dict(ten=d.get('tên'), khu=d.get('khu'), mau=TEN_MAU.get(color, color),
                gia1=d.get(BAC[0]), gia2=d.get(BAC[1]))


def tien(raw):
    if raw is None or raw == '':
        return None
    m = re.fullmatch(r'(\d+|\d{1,3}(?:[., ]\d{3})+)\s*(?:đ|₫|vnđ|vnd)?(?:\s*/\s*hộp)?',
                     str(raw).strip(), re.I)
    if not m or not 0 < (n := int(re.sub(r'\D', '', m[1]))) <= 9007199254740991 // 99:
        raise ValueError('Giá cần là số đồng nguyên dương, ví dụ 350.000đ.')
    return n


def luu_anh(src, dst):
    if src.resolve() == dst.resolve():
        raise ValueError('Hãy chọn thư mục ra khác thư mục ảnh gốc.')
    with Image.open(src, formats=('JPEG', 'PNG', 'WEBP')) as photo:
        rgba = ImageOps.fit(ImageOps.exif_transpose(photo).convert('RGBA'), (1200, 1080),
                            method=Image.Resampling.LANCZOS)
        # Tạo ảnh mới để bỏ EXIF, vị trí, tên tác giả và làm phẳng nền trong suốt.
        out = Image.new('RGB', rgba.size, '#fff8eb')
        out.paste(rgba, mask=rgba.getchannel('A'))
        out.save(dst, quality=91, optimize=True)


def bang_gia(prices):
    rows, ranges = [], []
    for label, price, (low, high) in zip(BAC, prices, [(30, 49), (50, 99)]):
        if price:
            number = f'{price:,}'.replace(',', '.')
            rows.append(f'<div><dt>{label}</dt><dd>{number}đ</dd></div>')
            ranges.append([low, high, price])
    if not ranges:
        return ''
    return f'''<section><h2>Giá mỗi hộp</h2><dl>{''.join(rows)}</dl>
<details><summary>Tính tiền theo số hộp</summary>
<form onsubmit="return false"><label for="sl">Số hộp</label>
<div class="tinh"><input id="sl" type="number" inputmode="numeric" step="1"
 min="{ranges[0][0]}" max="{ranges[-1][1]}" value="{ranges[0][0]}">
<output for="sl" aria-live="polite"></output></div></form></details></section>
<script>
const sl=document.querySelector('#sl'), gia={json.dumps(ranges)};
function tinh(){{
  const n=sl.valueAsNumber, bac=gia.find(([a,b])=>a<=n && n<=b);
  document.querySelector('output').value=bac && Number.isInteger(n)
    ? (bac[2]*n).toLocaleString('vi-VN')+'đ' : 'Chọn '+sl.min+'–'+sl.max+' hộp';
}}
sl.addEventListener('input',tinh); tinh();
</script>'''


STYLE = """
@font-face{font-family:"Be Vietnam Pro";font-weight:400;src:url(font/be400.woff2)}
@font-face{font-family:"Be Vietnam Pro";font-weight:600;src:url(font/be600.woff2)}
@font-face{font-family:"Be Vietnam Pro";font-weight:700;src:url(font/be700.woff2)}
@font-face{font-family:Phudu;font-weight:700;src:url(font/phudu700.woff2)}
*{box-sizing:border-box}
body{margin:0;background:#fff8eb;color:var(--man);font:16px/1.5 "Be Vietnam Pro",sans-serif;overflow-wrap:anywhere}
main{max-width:560px;margin:auto;padding:0 24px 40px}
header{background:var(--man);color:#fff8eb;text-align:center;padding-bottom:24px}
.tren{display:flex;align-items:center;justify-content:space-between;gap:8px;height:64px;border-bottom:1px solid #fff8eb54;font-size:15px}
.tren b{display:flex;align-items:center;gap:8px}
svg{width:24px;color:var(--kim)}
h1,h2{margin:0;font:700 48px/1.1 Phudu,sans-serif;text-wrap:balance}
h1{padding-top:16px;color:var(--kim);font-size:clamp(30px,var(--co),60px)}
p{margin:8px 0 0}
figure{margin:0;position:relative}
figure:before{content:"";position:absolute;z-index:-1;bottom:50%;height:150vh;left:50%;width:100vw;transform:translateX(-50%);background:var(--man)}
img{display:block;width:100%;height:auto;border-radius:16px;outline:1px solid var(--kim);outline-offset:4px}
figure a{display:block}
figure span{position:absolute;bottom:8px;left:8px;padding:4px 8px;background:var(--man);color:white;border-radius:8px;font-size:15px}
figure svg{position:absolute;bottom:8px;right:8px;padding:8px;width:40px;background:var(--man);border-radius:50%;color:white}
section{margin-top:24px}
h2{font-size:28px}
dl,ul{margin:8px 0 0;padding:0}
dl div,.tinh{display:flex;align-items:center;justify-content:space-between;gap:8px}
dl div,li{padding:8px 0;border-bottom:1px solid #dacbb6;min-height:48px}
ul{list-style:none}
li:before{content:"✦";margin-right:8px}
dt{flex-shrink:0}
dd,output{font-size:20px;text-align:right;font-weight:700;margin:0;font-variant-numeric:tabular-nums}
summary,input{border-radius:8px;font:600 16px/24px "Be Vietnam Pro",sans-serif;padding:12px 16px}
summary{margin-top:16px;color:white;background:var(--man);text-align:center;cursor:pointer}
label{display:block;margin:16px 0 8px}
input{width:96px;min-width:72px;border:1px solid var(--man);color:inherit}
@media(max-width:359px){main{padding-inline:16px}dd,output{font-size:17px}}
@media(min-width:960px){
body{background:linear-gradient(90deg,var(--man) 50%,#fff8eb 50%);display:grid;min-height:100vh;align-items:center}
main{width:100%;max-width:1168px;display:grid;grid-template-columns:1fr 1fr;column-gap:128px;padding:40px 64px}
header,figure{grid-column:1}figure:before{display:none}article{grid-column:2;grid-row:1/3;align-self:center}
article:empty{display:none}main:has(article:empty) figure{grid-column:2;grid-row:1}main:has(article:empty) header{align-self:center}
}
"""


def dung(file, out):
    out = out.resolve()
    if out.is_relative_to(GOC.parents[2]):
        raise ValueError('Kho công khai. Hãy đặt thư mục ra ngoài kho.')
    text = unicodedata.normalize('NFC', file.read_text(encoding='utf-8-sig'))
    d = doc_tin(text) if file.suffix.lower() == '.txt' else json.loads(text)
    if not isinstance(d, dict) or not isinstance(d.get('ten'), str) or not 1 <= len(d['ten'].strip()) <= 22:
        raise ValueError('Tên tiệm cần từ 1 đến 22 ký tự.')
    name = d['ten'].strip()
    area, photo, items = (d.get(key) or '' for key in ('khu', 'anh', 'mon'))
    if isinstance(items, str):
        items = [items] if items.strip() else []
    if not (isinstance(area, str) and isinstance(photo, str) and isinstance(items, list)
            and all(isinstance(x, str) and x.strip() for x in items)):
        raise ValueError('Khu và ảnh phải là chữ. Món là chữ hoặc danh sách tên món.')
    color = d.get('mau') or 'vang'
    if color not in MAU:
        raise ValueError('Màu cần là vang, xanh, troi hoặc hong.')
    plum, gold = MAU[color]
    content = bang_gia([tien(d.get(key)) for key in ('gia1', 'gia2')])
    if items:
        lis = ''.join(f'<li>{escape(x.strip())}</li>' for x in items)
        content += f'<section><h2>Trong hộp có gì?</h2><ul>{lis}</ul></section>'
    out.mkdir(parents=True, exist_ok=True)
    luu_anh(file.parent / photo if photo else GOC / 'hop-mo.jpg', out / 'hop.jpg')
    shutil.copytree(GOC / 'thu/font', out / 'font', dirs_exist_ok=True)
    location = f'<p>{escape(area.strip())}</p>' if area.strip() else ''
    caption = '' if photo else '<span>Ảnh minh họa</span>'
    title = escape(name)
    html = f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><meta name="ladipage-rules" content="v2"><meta name="referrer" content="no-referrer">
<title>{title} · Hộp quà Tết · Bản xem trước</title>

<style>:root{{--man:{plum};--kim:{gold};--co:{min(13, 158/len(name)):.2f}vw}}{STYLE}</style></head>
<body><main><header><div class="tren"><b><svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor">
{''.join(f'<ellipse cx="12" cy="6" rx="4" ry="6" transform="rotate({a} 12 12)"/>' for a in range(0,360,72))}
<circle cx="12" cy="12" r="3" fill="var(--man)"/></svg>Hộp quà Tết</b><span>Trang mẫu</span></div>
<h1>{title}</h1>{location}</header>
<figure><a href="hop.jpg" aria-label="Xem ảnh hộp quà cỡ lớn"><img src="hop.jpg" width="1200" height="1080" alt="Hộp quà Tết">{caption}
<svg aria-hidden="true" viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="2">
<circle cx="10" cy="10" r="7"/><path d="M15 15l6 6M6 10h8M10 6v8"/></svg></a></figure>
<article>{content}</article></main></body></html>'''
    path = out / 'index.html'
    path.write_text(html, encoding='utf-8')
    return path


def chup(page, path):
    page.set_viewport_size({'width': 390, 'height': 844})
    def local(route):
        prefix = 'http://localhost/'
        url = route.request.url
        if url.startswith(prefix):
            src = (path.parent / url[len(prefix):]).resolve()
            if src.is_relative_to(path.parent) and src.is_file():
                return route.fulfill(path=src)
        route.abort()

    page.route('**/*', local)
    page.goto('http://localhost/index.html')
    page.unroute('**/*', local)
    page.evaluate('document.fonts.ready')
    page.screenshot(path=path.with_name('man-dau.png'))
    page.screenshot(path=path.with_name('ca-trang.png'), full_page=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--chup', action='store_true')
    args = parser.parse_args()
    try:
        path = dung(args.file, args.out)
    except (ValueError, OSError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))
    print(path)
    if args.chup:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
            chup(browser.new_page(device_scale_factor=3), path)
            browser.close()
