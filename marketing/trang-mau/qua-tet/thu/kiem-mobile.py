"""python3 kiem-mobile.py [/tmp/x1-mobile] — cần Chromium, Playwright và Pillow."""
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image, ImageChops, ImageDraw
from playwright.sync_api import expect, sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/x1-mobile')
ORIGIN = 'https://x1.test'
NEXT = 'form:visible .nuts .nut'
PALETTE = '.mau button'


def portrait(path):
    # Dấu vuông giữa ảnh phải còn vuông, hai vạch xanh ở hai đầu phải bị cắt.
    photo = Image.new('RGB', (480, 1440), '#f5d59b')
    d = ImageDraw.Draw(photo)
    for y in [0, 1360]:
        d.rectangle((0, y, 479, y + 79), '#0000ff')
    d.rounded_rectangle((72, 622, 408, 842), 12, '#a62518')
    for x in [156, 240]:
        d.ellipse((x, 552, x + 84, 638), outline='#eeb133', width=15)
    d.rectangle((220, 622, 260, 842), '#eeb133')
    d.rectangle((52, 610, 428, 655), '#d14633')
    d.rectangle((184, 664, 295, 775), '#ff00ff')
    photo.save(path)


def inspect_crop(path):
    with Image.open(path) as im:
        rgb = im.convert('RGB')
        r, g, b = rgb.split()
        mask = Image.eval(g, lambda n: 255 if n < 60 else 0)
        high = lambda n: 255 if n > 200 else 0
        purple = ImageChops.darker(mask, ImageChops.darker(r.point(high), b.point(high)))
        blue = ImageChops.darker(mask, ImageChops.darker(r.point(lambda n: 255 if n < 60 else 0), b.point(high)))
        box = purple.getbbox()
        print(path.name, im.size, 'dấu giữa ảnh', box)
        assert box and not blue.getbbox(), 'Ảnh thiếu tâm hoặc chưa cắt hai đầu'
        x1, y1, x2, y2 = box
        assert x2-x1 > 10 and .9 < (x2-x1)/(y2-y1) < 1.1, 'Ảnh bị kéo méo'


def offline(route, errors):
    # Phục vụ qua bộ nhớ, không mở cổng. Mọi POST và mọi đích ngoài đều bị chặn.
    req = route.request
    url = urlsplit(req.url)
    if req.method == 'GET' and url.netloc == 'x1.test' and not url.query:
        path = (ROOT / url.path.lstrip('/')).resolve()
        if path.is_relative_to(ROOT) and path.is_file():
            return route.fulfill(path=path)
    if req.method == 'GET' and url.netloc == 'fonts.googleapis.com' and 'ladipage' in req.frame.url:
        # Cùng họ chữ với bản gốc, dùng tệp có sẵn để khỏi phụ thuộc mạng.
        css = ''.join(f'@font-face{{font-family:"{family}";font-weight:{weight};'
                      f'src:url({ORIGIN}/qua-tet/thu/font/{file}.woff2)}}'
                      for family, weight, file in [
                          ('Be Vietnam Pro', 400, 'be400'), ('Be Vietnam Pro', 500, 'be600'),
                          ('Be Vietnam Pro', 600, 'be600'), ('Be Vietnam Pro', 700, 'be700'),
                          ('Phudu', 600, 'phudu700'), ('Phudu', 700, 'phudu700')])
        return route.fulfill(content_type='text/css', body=css)
    errors.append((req.method, url.netloc, url.path))
    route.abort()


def measure(page):
    return page.evaluate("""() => ['.o', '.nuts', '.nut'].map(k => {
        const r = document.querySelector('form:not([hidden]) '+k).getBoundingClientRect()
        return [Math.round(r.top), Math.round(r.height)]
    })""")


def run(browser, width, height, original=False):
    folder = 'ladipage' if original else 'qua-tet'
    prefix = f'{folder}-{width}'
    context = browser.new_context(viewport=dict(width=width, height=height), is_mobile=True,
                                  has_touch=True, permissions=['clipboard-read', 'clipboard-write'],
                                  service_workers='block', accept_downloads=True)
    errors = []
    context.route('**/*', lambda route: offline(route, errors))
    page = context.new_page()
    page.set_default_timeout(5000)
    page.on('pageerror', lambda exc: errors.append(str(exc)))
    url = f'{ORIGIN}/{folder}/thu/index.html'
    page.goto(url)
    page.evaluate('document.fonts.ready')
    loc = page.locator

    def shot(step):
        page.wait_for_timeout(650)
        path = OUT / f'{prefix}-{step}.png'
        page.screenshot(path=path)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (prefix, step)
        assert not errors, errors
        return path

    def next_step():
        loc(NEXT).tap()

    def choose():
        with page.expect_file_chooser() as event:
            loc('label[for=anh-file]').tap()
        event.value.set_files(OUT / 'doc.png')
        expect(loc('#bo-anh')).to_be_visible()

    shot('mo')
    if not original:
        expect(loc('#bo-anh')).to_be_hidden()
        original_src = loc('.nha img').get_attribute('src')
        choose()
        expect(loc('#nhac-anh')).to_be_visible()
        inspect_crop(shot('anh'))
        loc('#bo-anh').tap()
        expect(loc('#bo-anh')).to_be_hidden()
        expect(loc('.nha img')).to_have_attribute('src', original_src)
        expect(loc('#nhac-anh')).to_be_hidden()
        shot('bo')
    loc('#ten').fill('Gánh Chạp')
    positions = [measure(page)]
    for step, fields in enumerate([[('#khu', 'Quận 7')], [('#g1', '520000'), ('#g2', '490000')], []]):
        next_step()
        if not original:
            loc('form:visible .lui').tap()
            expect(loc(['#ten', '#khu', '#g1'][step])).to_be_visible()
            next_step()
        for selector, value in fields:
            loc(selector).fill(value)
        shot(f'buoc-{step+2}')
        positions.append(measure(page))
    print(prefix, 'vị trí và chiều cao', positions, flush=True)
    if not original:
        assert all(x == positions[0] for x in positions), positions
        expect(loc('#xem')).to_be_disabled()
        expect(loc(PALETTE)).to_have_count(4)
        for button in loc(PALETTE).all():
            button.tap()
            expect(button).to_have_attribute('aria-pressed', 'true')
            assert loc(PALETTE+'[aria-pressed=true]').count() == 1
            shot(button.get_attribute('value'))
    loc(PALETTE+'[value=troi]').tap()
    next_step()
    page.wait_for_timeout(950)
    shot('xong')
    if not original:
        for selector in ['.dau .dat', '#nhan', '#luu', '#sua']:
            expect(loc(selector)).to_be_in_viewport(ratio=1)
        for selector, price in [('#v-g1', '520.000đ'), ('#v-g2', '490.000đ')]:
            expect(loc(selector)).to_have_text(price)
        before = loc('#bao').text_content()
        loc('.dat').tap()
        expect(loc('#bao')).not_to_have_text(before)
        expect(loc('#bao')).not_to_be_empty()
        loc('#nhan').tap()
        page.wait_for_function('async () => (await navigator.clipboard.readText()).includes("Gánh Chạp")')
        copied = page.evaluate('navigator.clipboard.readText()')
        assert all(s in copied for s in ['Quận 7', '520.000', '490.000', 'Trời']), copied
        loc('#sua').tap()
        expect(loc('#ten')).to_have_value('Gánh Chạp')
        choose()
        for _ in range(3):
            next_step()
        loc(PALETTE+'[value=troi]').tap()
        next_step()
        page.wait_for_timeout(950)
        inspect_crop(shot('xong-anh'))
        with page.expect_download() as event:
            loc('#luu').tap()
        path = OUT / f'{prefix}-tai.png'
        event.value.save_as(path)
        inspect_crop(path)
        assert page.url == url and len(context.pages) == 1
    context.close()
    assert not errors, errors


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True, parents=True)
    portrait(OUT / 'doc.png')
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
        run(browser, 390, 844, original=True)
        for size in [(390, 844), (320, 640)]:
            run(browser, *size)
        browser.close()
    for step in ('mo', 'xong'):
        pair = Image.new('RGB', (780, 844))
        for x, folder in [(0, 'ladipage'), (390, 'qua-tet')]:
            with Image.open(OUT / f'{folder}-390-{step}.png') as shot:
                pair.paste(shot, (x, 0))
        pair.save(OUT / f'so-{step}.png')
