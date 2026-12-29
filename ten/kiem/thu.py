"""Chạy sau khi mở http://127.0.0.1:7610/ten/. Chỉ dùng dữ liệu mẫu."""
import base64
import io
import runpy
import shutil
import sys
from pathlib import Path

import numpy as np
from fontTools.merge import Merger
from PIL import Image
from playwright.sync_api import sync_playwright

from nen import TEN, KHO, K, BOX, backgrounds

URL = "http://127.0.0.1:7610/ten/"
CHAT = "https://m.me/muiaura.stu"
NAMES = ["An", "Bảo Bảo", "Nguyễn Hoàng Phương Uyên", "Sếp Tuấn"]
WISH = "Năm nay bớt báo!"
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
ref = runpy.run_path(str(KHO.parent / "src/ghep-ten.py"))


def check_rules(page):
    samples = ["", " ", "!!!", "a" * 25, "Tết🧧", "A’B", "Bảo  Bảo",
               "V.c.l", "1234 567", "www.a", "a.vnệ", "a.vn", "https:", "an ơi"]
    samples += [w.replace("_", " ").upper() for w in ref["CAM"]]
    cases = [(s, WISH) for s in samples + sorted(ref["CHU"])]
    cases += [("An", s) for s in ["", "a"*28, "a"*29, "đ-ụ-m-á", "Mẹ Mày", "💛"]]
    expected = []
    for pair in cases:
        a, b = map(ref["sach"], pair)
        errors, warnings = ref["kiem"](a, b)
        expected.append([a, b, bool(errors), bool(warnings)])
    actual = page.evaluate("""async cases => {
        const {clean, error, warning} = await import('./chu.js')
        return cases.map(pair => {
          const [a,b] = pair.map(clean)
          return [a,b, Boolean(error(a,24)||error(b,28)), Boolean(warning(a,b))]
        })
    }""", cases)
    for a, b in zip(expected, actual):
        assert a == b, (a, b)
    print(len(cases), "ca kiểm chữ khớp")


def compare(page, engine, sources):
    for i, name in enumerate(NAMES):
        ms = page.evaluate("""s => {
            const input = document.querySelector('#name')
            input.value = s
            const t = performance.now()
            input.dispatchEvent(new Event('input'))
            return performance.now() - t
        }""", name)
        assert ms < 200, ms
        url = page.locator('canvas').evaluate("c => c.toDataURL()")
        web = Image.open(io.BytesIO(base64.b64decode(url.split(",")[1]))).convert('RGB')
        original = Image.fromarray(ref["Bang"](name, WISH).khung(*sources, K)[:, :, ::-1])
        diff = np.abs(np.float32(web.crop(BOX)) - np.float32(original.crop(BOX)))
        print(name, round(ms, 1), "ms, sai số kênh màu trung bình", round(diff.mean(), 2))
        assert diff.mean() < 6
        if engine == "chromium":
            pair = Image.new('RGB', (2160, 1920))
            pair.paste(original)
            pair.paste(web, (1080, 0))
            pair.save(OUT / f"so-{i+1}.webp", quality=92)


def test(browser, engine, sources):
    mobile = engine == "webkit"
    context = browser.new_context(viewport=dict(width=390, height=844), is_mobile=mobile,
                                  has_touch=mobile, device_scale_factor=3 if mobile else 1)
    if not mobile:
        context.grant_permissions(["clipboard-read", "clipboard-write"])
    # Bắt yêu cầu mở chat ngay trong trình duyệt, không kết nối đến Messenger.
    requests, errors, chat = [], [], []

    def intercept(route):
        if route.request.url.startswith(URL):
            requests.append(route.request.url)
            route.continue_()
        else:
            chat.append(route.request.url)
            route.fulfill(status=200, body="")

    context.route("**/*", intercept)
    page = context.new_page()
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(URL)
    page.locator("#save:enabled").wait_for()
    size = page.evaluate("""performance.getEntriesByType('navigation')[0].transferSize +
        performance.getEntriesByType('resource').reduce((n,e) => n+e.transferSize, 0)""")
    print(engine, size, "byte")
    assert 0 < size < 1200000
    assert not any(".mp4" in url for url in requests)
    assert not chat
    for w, h in [(320, 640), (1280, 900), (390, 844)]:
        page.set_viewport_size(dict(width=w, height=h))
        assert page.evaluate("""document.documentElement.scrollWidth <= window.innerWidth &&
            [...document.querySelectorAll('body *')].every(e =>
                !e.offsetWidth || parseFloat(getComputedStyle(e).fontSize) >= 16)""")
        page.screenshot(path=OUT / f"{engine}-{w}.png", full_page=True, scale="css")

    initial = requests.copy()
    check_rules(page)
    compare(page, engine, sources)
    for text in ["", "x"*25, "V-C-L", "a.vn", "1234 567", "😃"]:
        page.fill('#name', text)
        assert page.is_disabled("#save") and not page.get_attribute("#order", "href")
        assert page.locator(".error:visible").count()
    page.fill("#name", "An")
    page.fill("#wish", "a" * 29)
    assert page.is_disabled("#save")
    page.fill("#wish", WISH)
    page.locator("#save:enabled").wait_for()
    assert page.url == URL and requests == initial and not chat
    assert page.evaluate("!localStorage.length && !sessionStorage.length")
    if not mobile:
        with page.expect_download() as download:
            page.click("#save")
        path = OUT / "mau.jpg"
        download.value.save_as(path)
        assert Image.open(path).size == (1080, 1920)
    page.evaluate("""() => {
      Object.defineProperties(navigator, {
        canShare: {value: data => data.files[0].type === 'image/jpeg'},
        share: {value: async data => window.shared = data.files[0].size}
      })
    }""")
    if mobile:
        page.evaluate("""() => Object.defineProperty(navigator, 'clipboard', {
            value: { writeText: async text => window.copied = text }
        })""")
    page.click("#save")
    assert page.evaluate("window.shared > 0")
    page.focus("#name")
    for selector in ["#wish", "#save", "#order"]:
        page.keyboard.press("Tab")
        assert page.locator(selector).evaluate("el => el === document.activeElement"), selector
    for denied in [False, True]:
        if denied:
            page.evaluate("() => { navigator.clipboard.writeText = async () => { throw Error() } }")
        with page.expect_popup() as popup:
            page.keyboard.press("Enter")
        popup.value.wait_for_load_state()
        popup.value.close()
        assert chat.pop() == CHAT
        expected = f"Mình đặt clip Bé Dê: tên An, câu {WISH}"
        if denied:
            assert page.input_value("#copy") == expected
        else:
            page.bring_to_front()
            assert page.evaluate("window.copied" if mobile else "navigator.clipboard.readText()") == expected
            assert "Đã chép" in page.inner_text("#status")
        page.focus("#order")
    assert not chat and not errors, (chat, errors)
    context.close()


if __name__ == "__main__":
    # Pillow cần TTF, ghép hai tập ký tự từ chính phông web.
    font = Merger().merge(sorted(map(str, (TEN / "phong").glob("*.woff2"))))
    font.flavor = None
    assert ref["CHU"] <= set(map(chr, font.getBestCmap()))
    font.save(OUT / "dela.ttf")
    ref["Bang"].__init__.__globals__["PHONG"] = str(OUT / "dela.ttf")
    frames = backgrounds()
    with sync_playwright() as p:
        for engine in ["webkit", "chromium"]:
            browser = getattr(p, engine).launch(executable_path=shutil.which("chromium") if engine == "chromium" else None)
            test(browser, engine, frames)
            browser.close()
    print("Đạt")
