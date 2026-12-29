"""python assets.py /đường/dẫn/cache — cần Blender 4.3, Pillow, NumPy và SciPy khi dựng mới."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / 'trang-mau/don-nha/nguon'
SITE = ROOT / 'trang-mau/ladipage/thu'
CSS = ('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700'
       '&family=Phudu:wght@600;700&display=swap')
BLACK = 'https://raw.githubusercontent.com/google/fonts/main/ofl/bevietnampro/BeVietnamPro-Black.ttf'


def fresh(outputs, inputs=()):
    since = max((p.stat().st_mtime_ns for p in inputs), default=0)
    return all(p.is_file() and p.stat().st_size and p.stat().st_mtime_ns >= since for p in outputs)


def download(url):
    with urlopen(url, timeout=30) as response:
        return response.read()


def fonts(folder, tmp):
    folder.mkdir(exist_ok=True)
    css = folder / 'local.css'
    names = re.findall(r'url\(/font/([\w-]+\.ttf)\)', css.read_text()) if css.exists() else []
    if len(names) == 6 and fresh(folder / name for name in names):
        return
    data = '\n'.join(s + '}' for s in download(CSS).decode().split('}') if 'url(' in s)
    urls = re.findall(r'url\((https://fonts\.gstatic\.com/[^)]+\.ttf)\)', data)
    if len(urls) != 6:
        raise ValueError('Cần 4 kiểu Be Vietnam Pro và 2 kiểu Phudu dạng TTF')
    for url in urls:
        name = url.rsplit('/', 1)[1]
        if not fresh([folder / name]):
            (tmp / name).write_bytes(download(url))
            (tmp / name).replace(folder / name)
        data = data.replace(url, '/font/' + name)
    (tmp / 'local.css').write_text(data)
    (tmp / 'local.css').replace(css)


def depth(cache, tmp, sources):
    # tx.py tìm phông theo đường dẫn tương đối. Chỉ chỉnh bản sao tạm.
    work = tmp / SRC.relative_to(ROOT)
    work.mkdir(parents=True)
    for p in sources:
        shutil.copyfile(p, work / p.name)
    black = cache / 'bevietnam-900.ttf'
    if not fresh([black]):
        (tmp / black.name).write_bytes(download(BLACK))
        (tmp / black.name).replace(black)
    font = tmp / 'video-3d/src/phong' / black.name
    font.parent.mkdir(parents=True)
    shutil.copyfile(black, font)
    shutil.copyfile(work / 'bong0.png', work / 'hoi.png')  # sau.py ẩn màn hình này
    phim = work / 'phim.py'
    phim.write_text(phim.read_text().replace("y.denoiser='OPENIMAGEDENOISE'", 'y.use_denoising=False'))
    subprocess.run([sys.executable, 'tx.py'], cwd=work, check=True)
    expr = ("import sys;sys.path.insert(0,'.');"
            f"sys.argv=['sau.py','1','2160',{str(tmp)!r},'0'];exec(open('sau.py').read())")
    subprocess.run(['blender', '-b', '-t', '2', '--python-exit-code', '1', '--python-expr', expr],
                   cwd=work, env=dict(os.environ, ONG='57', SX='-.02', SY='.0', TL='1.1'), check=True)
    for name in ('bien.json', 'vitri.exr', 'sau.npz'):
        (tmp / name).replace(cache / 'nha' / name)


def prepare(cache, tmp):
    fonts(cache / 'font', tmp)
    house = cache / 'nha'
    house.mkdir(exist_ok=True)
    for i in range(6):
        webp, png = SITE / f'nha-{i}.webp', house / f'{i}.png'
        if not fresh([png], [webp]):
            from PIL import Image
            with Image.open(webp) as im:
                im.save(tmp / png.name, compress_level=1)
            (tmp / png.name).replace(png)

    sources = [SRC / f'{s}.py' for s in ('tx', 'do', 'doc_dung', 'nha', 'phim', 'sau')]
    sources += [SRC / f'bong{i}.png' for i in range(6)]
    if not fresh([house / 'bien.json', house / 'sau.npz'], sources):
        depth(cache, tmp, sources)
    layers = [house / name for name in ('cao.bin', 'sau.bin', 'sau.json')]
    if not fresh(layers, [SRC / 'lop.py', house / 'sau.npz', house / '0.png', house / '5.png']):
        for name in ('0.png', '5.png'):
            shutil.copyfile(house / name, tmp / name)
        subprocess.run([sys.executable, SRC / 'lop.py', house, tmp, '.5742'], check=True)
        for p in layers:
            (tmp / p.name).replace(p)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('python assets.py /đường/dẫn/cache')
    cache = Path(sys.argv[1]).resolve()
    cache.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=cache) as scratch:
        prepare(cache, Path(scratch))
