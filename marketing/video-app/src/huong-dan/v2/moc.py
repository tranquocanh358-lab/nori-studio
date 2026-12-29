"""Chụp mốc từ san.html hoặc lấy trực tiếp từ MP4 nếu có."""
import sys, shutil, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE=Path(__file__).resolve().parent
CACHE=Path(sys.argv[1]).resolve()
MP4=HERE.parents[2]/'go-ten-tiem.mp4'
TIMES=(1,5.45,9.1,14.75,20.25,28.6)


def intercept(route):
    url=route.request.url
    if url.startswith('https://fonts.googleapis.com/'):
        file=url.split('/')[-1] if url.endswith('ttf') else 'local.css'
        return route.fulfill(path=CACHE/'font'/file,headers={'Access-Control-Allow-Origin':'*'})
    if not url.startswith('http://localhost/'):
        return route.abort()
    key=url.split('localhost/')[1].split('?')[0]
    if key.startswith('nha/'):
        path=CACHE/key
    elif key.startswith('trang/'):
        path=HERE.parents[3]/'trang-mau/ladipage'/key[6:]
    else:
        path=HERE.parent/key
    return route.fulfill(path=path) if path.is_file() else route.abort()


if __name__=='__main__':
    if MP4.is_file():
        for t in TIMES:
            subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',MP4,'-frames:v','1',
                            '-q:v','1','-y',CACHE/f'goc{t:05.2f}.jpg'], check=True)
    elif not all((CACHE/f'goc{t:05.2f}.jpg').exists() for t in TIMES):
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=shutil.which('chromium'),
                args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
            page=b.new_page(viewport={'width':270,'height':480},device_scale_factor=4)
            page.route('**/*',intercept)
            page.goto('http://localhost/san.html')
            page.evaluate('window.ready')
            for t in TIMES:
                page.evaluate('t=>seek(t)',t)
                page.screenshot(path=CACHE/f'goc{t:05.2f}.jpg',type='jpeg',quality=96)
            b.close()
