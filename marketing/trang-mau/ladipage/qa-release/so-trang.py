"""Dùng sau dong-goi.py, ảnh đối chiếu ở thư mục so/ của gói tạm."""
import os, shutil, sys
from pathlib import Path
from urllib.parse import urlsplit
from PIL import Image
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve()
out = root/'so'
out.mkdir(exist_ok=True)
cache = root/'fonts'
cache.mkdir(exist_ok=True)
origin = 'https://tram.test'
errors = []


def serve(route):
    req = route.request
    url = urlsplit(req.url)
    if url.hostname in ('fonts.googleapis.com','fonts.gstatic.com'):
        if url.hostname == 'fonts.googleapis.com':
            name = next((key for key in ['Paytone','Overpass'] if key in url.query),'local')+'.css'
        else:
            name = Path(url.path).name
        target = cache/name
        if not target.exists():
            response = route.fetch(headers={'User-Agent':'Python-urllib/3'})
            assert response.ok
            target.write_bytes(response.body())
        return route.fulfill(path=target,headers={'Access-Control-Allow-Origin':'*'})
    if req.method=='GET' and url.netloc=='tram.test':
        path = (folder/url.path.lstrip('/')).resolve()
        if path.is_dir():
            path = path/'index.html'
        if path.is_relative_to(folder) and path.is_file():
            return route.fulfill(path=path)
    errors.append(url.path)
    route.abort()


def shot(label):
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(550)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), (side,w,label)
    page.screenshot(path=root/f'{side}-{w}-{label}.png',animations='disabled')


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    for w,h in [(320,640),(390,844)]:
        for side in ['truoc','sau']:
            folder = root/side
            page = browser.new_page(viewport=dict(width=w,height=h),is_mobile=True,has_touch=True)
            page.route('**/*',serve)
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('requestfailed',lambda r:errors.append(urlsplit(r.url).path))
            page.goto(origin+'/tram-0d/')
            page.evaluate("async()=>{for(const i of document.images){i.loading='eager';await i.decode()}}")
            shot('tram')
            if side=='sau':
                assert '1.490.000đ' in page.inner_text('.gia1')
                assert page.locator('a[href^="../mau/"]').count()==4
                page.fill('#tiem','Tiệm <b> & Tết')
                page.tap('#fthu button')
                page.wait_for_selector('#ten',timeout=12000)
                print(page.url, errors, flush=True)
                assert page.input_value('#ten')=='Tiệm <b> & Tết'
            page.goto(origin+'/tram-0d/')
            page.goto(origin+'/tram-0d/thu/')
            page.fill('#ten','Tiệm Hoa Mai')
            shot('ten')
            page.locator('form:visible .nut').first.tap()
            page.fill('#khu','Thành phố Hà Nội')
            shot('khu')
            assert not errors,errors
            page.close()
            print(w,side,'OK',flush=True)
        for label in ('tram','ten','khu'):
            pair=Image.new('RGB',(2*w,h))
            for x,side in enumerate(('truoc','sau')):
                with Image.open(root/f'{side}-{w}-{label}.png') as img:
                    assert img.size==(w,h)
                    pair.paste(img,(x*w,0))
            pair.save(out/f'{w}-{label}.png')
    browser.close()
