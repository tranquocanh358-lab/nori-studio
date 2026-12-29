"""Kiểm tin chép từ giao diện thật sang bản nháp, không dùng mạng."""
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright
from dung import GOC, dung, chup

with TemporaryDirectory() as tmp, sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    page = browser.new_page(permissions=['clipboard-read', 'clipboard-write'])
    page.route('**/*', lambda r: r.fulfill(path=GOC / 'thu' / r.request.url.split('/')[-1])
               if r.request.url == 'http://localhost/index.html'
               else r.fulfill(path=GOC / 'thu/font' / r.request.url.split('/')[-1])
               if r.request.url.startswith('http://localhost/font/')
               else r.fulfill(path=GOC / 'thu/hop.webp') if r.request.url == 'http://localhost/hop.webp'
               else r.abort())
    page.goto('http://localhost/index.html')
    for selector, value in [('#ten','Gánh Chạp'),('#khu','Quận 7'),('#g1','520k')]:
        page.fill(selector, value)
        if selector == '#g1':
            page.fill('#g2','490000')
        page.locator('form:visible .nut').click()
    page.click('.mau button[value=troi]')
    page.click('#xem')
    page.click('#nhan')
    page.wait_for_function("document.getElementById('bao').textContent.startsWith('Đã chép')")
    src = Path(tmp) / 'tin.txt'
    src.write_text(page.evaluate('navigator.clipboard.readText()'), encoding='utf8')
    page.close()
    page = browser.new_page()
    chup(page, dung(src, Path(tmp) / 'nhap'))
    assert page.inner_text('h1') == 'Gánh Chạp'
    assert page.inner_text('header p') == 'Quận 7'
    assert page.locator('dd').all_text_contents() == ['520.000đ', '490.000đ']
    page.click('summary')
    for qty, expected in [('49','25.480.000đ'),('50','24.500.000đ')]:
        page.fill('#sl', qty)
        assert page.inner_text('output') == expected
    print('OK · Chép tin → dựng trang → tính 49 và 50 hộp')
    browser.close()
