"""Dựng thật bằng dữ liệu giả, không mở trình duyệt hay liên hệ tiệm."""
import json
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
sample = json.loads((root / 'khach-mau.json').read_text(encoding='utf8'))
mess = ['--messenger', 'Trang.Mau.X3']
zalo = ['--zalo-oa', '2' * 18]
count = 0

def build(data, args=(), error=None):
    global count
    with TemporaryDirectory() as temp:
        txt = isinstance(data, str)
        src = Path(temp) / ('tin.txt' if txt else 'mau.json')
        src.write_text(data if txt else json.dumps(data, ensure_ascii=False), encoding='utf8')
        dest = Path(temp) / 'nhap'
        result = subprocess.run([sys.executable, root/'dung.py', src, dest, *args],
                                env=dict(os.environ, X3_NO_SHOT='1'), text=True, capture_output=True)
        count += 1
        if error:
            assert result.returncode and not dest.exists(), data
            assert result.stderr.startswith('CHƯA DỰNG:') and error in result.stderr, result.stderr
            return
        assert not result.returncode, result.stderr
        return (dest/'index.html').read_text(encoding='utf8')

for value in ['0đ','1.2.3đ','-900.000đ','0,00 triệu','0k','từ 0đ','1.200,000đ',
              '90đ0k','900.00đ','1,2','900.000đabc','abc','']:
    for label in ['Căn hộ từ','Nhà 2 tầng từ']:
        build(f'Tên: Ví Dụ\n{label}: {value}', error='giá dương')
    build(dict(sample,gia=[['Căn hộ','','900.000đ'],['Nhà khác','',value]]),error='giá dương')
    build(dict(sample,them=[['Rửa máy',value+'/máy']]),error='giá dương')

for value in ['từ 900.000đ','900000','1.200.000','1,200,000','1,2 triệu','1.5tr',
              '1tr2','1tr250','900000 đồng','900 nghìn đồng','900k','900 nghìn','1200000đ']:
    for data in [f'Tên: Ví Dụ\nCăn hộ từ: {value}', dict(sample,gia=[['Căn hộ','',value]])]:
        page=build(data)
        price=('từ '+value if isinstance(data,str) and not value.startswith('từ ') else value)
        assert f'data-price="{price}"' in page and 'từ từ ' not in page

for args in ([], mess, zalo):
    page=build(sample,args)
    assert sample['loi'] in page and '180.000đ/máy' in page
    assert 'Zalo' not in page if args!=zalo else 'Messenger' not in page
for name,ok,wrong in [('Zalo',zalo,mess),('Messenger',mess,zalo)]:
    text='Gửi video nhà qua '+name+'.'
    data=dict(sample,loi=text)
    assert text in build(data,ok)
    build(data,wrong,name)
    build(data,[],name)
    build(dict(sample,cac_buoc=[text.upper()]),wrong,name)
    build(dict(sample,hoi=[['Gửi qua đâu?',text]]),wrong,name)
print(f'Qua {count} ca giá và kênh.')
