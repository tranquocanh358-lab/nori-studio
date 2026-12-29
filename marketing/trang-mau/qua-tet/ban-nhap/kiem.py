"""python -B kiem.py [thư mục ảnh kiểm ngoài kho] · Cần Pillow, Playwright và Chromium."""
import json
from pathlib import Path
import shutil
import sys
import tempfile

from PIL import Image
from playwright.sync_api import sync_playwright

from dung import GOC, chup, dung


def kiem(root):
    # Xoay 90° thành ảnh dọc. Hai đầu đỏ phải nằm ngoài khung cắt.
    pic = Image.new('RGB', (1200, 500), 'red')
    pic.paste('green', (360, 0, 840, 500))
    exif = Image.Exif()
    exif[274], exif[315] = 6, 'TEST'
    pic.save(root / 'doc.jpg', exif=exif)
    cases = {
        'du': dict(ten='Xuân An', khu='Hà Nội', gia1=450000, gia2='410.000đ', mon=['Trà nhài', 'Hạt điều']),
        'thieu': dict(ten='Mai'),
        'dai': dict(ten='W'*22, mau='hong', gia2='520,000', mon='Mứt sen'),
        'ky-tu': dict(ten='Quà <b> & Tết', khu='<script>alert(1)</script>', mon=['<b> & "']),
        'doc': dict(ten='An', anh='doc.jpg', mau='troi', gia1='425 000 ₫'),
        'tin': 'Tên: Tết An\nKhu: Huế\n30–49 hộp: 320.000đ/hộp\n50–99 hộp: 300000\nMàu: Lá',
    }
    root.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
        for name, data in cases.items():
            txt = isinstance(data, str)
            src = root / (name + ('.txt' if txt else '.json'))
            src.write_text(data if txt else json.dumps(data), encoding='utf-8')
            dest = root / name
            page = browser.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.on('requestfailed', lambda r: errors.append(r.url))
            chup(page, dung(src, dest))
            assert not errors, errors
            assert page.locator('img').evaluate('i=>i.naturalWidth') == 1200
            assert page.locator('figure a').get_attribute('href') == 'hop.jpg'
            assert page.locator('h1').inner_text() == ('Tết An' if txt else data['ten'])
            if name == 'thieu':
                assert not page.locator('section,form,header p').count()
            if name == 'ky-tu':
                assert not page.locator('h1 b,li b,script').count()
                assert page.locator('li').inner_text() == '<b> & "'
            if name == 'doc':
                with Image.open(dest / 'hop.jpg') as photo:
                    assert not photo.getexif() and photo.size == (1200, 1080)
                    assert photo.getextrema()[0][1] < 10
                assert not page.locator('figure span').count()
            if name in ('du', 'tin'):
                assert page.locator('summary').bounding_box()['y'] + 48 <= 844
                page.locator('summary').click()
                for n, result in [(49, '22.050.000đ' if name == 'du' else '15.680.000đ'),
                                  (50, '20.500.000đ' if name == 'du' else '15.000.000đ'),
                                  (100, 'Chọn 30–99 hộp')]:
                    page.locator('input').fill(str(n))
                    assert page.locator('output').inner_text() == result
            for w in (320, 360, 390, 820, 1280):
                page.set_viewport_size({'width': w, 'height': 844})
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), (name, w)
                if w == 1280:
                    page.screenshot(path=dest / 'pc.png', full_page=True)
            # Chạm vào ảnh phóng lớn, chỉ phục vụ tệp cục bộ của bản nháp.
            page.route('**/*', lambda route: route.fulfill(path=dest / 'hop.jpg')
                       if route.request.url == 'http://localhost/hop.jpg' else route.abort())
            page.locator('figure a').click()
            page.wait_for_url('http://localhost/hop.jpg')
            assert page.locator('img').evaluate('el => el.naturalWidth') == 1200
            assert not errors, errors
            page.close()
            print('OK', name)
        browser.close()

    invalid = [{}, {'ten': ' '}, {'ten': 'a'*23}, {'ten': 'An', 'mau': 'red'},
               {'ten': 'An', 'gia2': -1}, {'ten': 'An', 'gia1': '1.5'}]
    for data in invalid:
        test = root / 'sai.json'
        test.write_text(json.dumps(data))
        try:
            dung(test, root / 'sai')
        except ValueError:
            continue
        raise AssertionError(data)
    print('OK', len(invalid), 'ca sai dữ liệu')


if __name__ == '__main__':
    folder = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(tempfile.mkdtemp())
    if folder.is_relative_to(GOC.parents[2]):
        sys.exit('Chọn thư mục thử ngoài kho.')
    folder.mkdir(parents=True, exist_ok=True)
    print(folder)
    kiem(folder)
