"""Tạo gói đối chiếu ngoài kho. Không thay đổi Git hay triển khai."""
from pathlib import Path
import hashlib, io, subprocess, sys
from PIL import Image

SRC = Path(__file__).resolve().parents[1]
BASE = 'cdc39f478ae5c72fb92be93a81d3ff134d8f9a85'
PAGES = ['banh-chung', 'gia-von', 'don-nha', 'qua-tet']
FILES = ['index.html', 'duong-noi.jpg', 'tram.jpg', 'thanh-chan.webp', 've.webp', 'xe.webp',
         *[f'mau-{page}.jpg' for page in PAGES], 'thu/index.html', 'thu/nha.webp',
         *[f'thu/nha-{i}.webp' for i in range(6)]]


def git(*args):
    return subprocess.check_output(['git', *args], cwd=SRC.parents[2])


def digest(data):
    return hashlib.sha256(data).hexdigest() if data is not None else '-'


def build(dest):
    if dest.is_relative_to(SRC.parents[2]):
        raise ValueError('Chọn thư mục mới ngoài kho')
    dest.mkdir(parents=True, exist_ok=False)
    previous = git('ls-tree','-r','--name-only',BASE,'tram-0d/').decode().splitlines()
    assert set(previous) == {'tram-0d/'+f for f in FILES[:12]}
    before, after = {}, {}
    for page in PAGES:
        git('cat-file','-e',f'{BASE}:mau/{page}/index.html')
    lines = ['nguon\tdich\tthao_tac\tsha256_truoc\tsha256_sau']
    for name in FILES:
        path = 'tram-0d/'+name
        if path in previous:
            before[path] = git('show',BASE+':'+path)
        data = (SRC/name).read_bytes()
        if name == 'index.html':
            for page in PAGES:
                key = f'href="../{page}/"'.encode()
                assert data.count(key)==1, page
                data = data.replace(key, f'href="../mau/{page}/"'.encode())
        if name.endswith('.html'):
            assert '1.490.000đ'.encode() in data
        else:
            with Image.open(io.BytesIO(data)) as im:
                if name.startswith('thu/nha-'):
                    assert im.size==(1080,1188)
                im.load()
        after[path] = data
        old = before.get(path)
        op = 'giữ' if old == data else ('thay' if old else 'thêm')
        lines.append(f'marketing/trang-mau/ladipage/{name}\t{path}\t{op}\t{digest(old)}\t{digest(data)}')
    for group, files in [('truoc',before),('sau',after)]:
        for key, value in files.items():
            out = dest/group/key
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(value)
    (dest/'manifest.tsv').write_text('\n'.join(lines)+'\n', encoding='utf8')
    # Thử hoàn nguyên trên bản sao đã đóng gói, so từng byte với Git.
    restored = {key:(dest/'sau'/key).read_bytes() for key in after}
    for key in after:
        if key not in before:
            del restored[key]
        elif restored[key]!=before[key]:
            restored[key]=(dest/'truoc'/key).read_bytes()
    assert restored == before
    print('Ảnh đã giải mã 16/16 · đích mẫu 4/4 · khôi phục 12/12 ·', dest)


if __name__ == '__main__':
    build(Path(sys.argv[1]).resolve())
