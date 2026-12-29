"""Kiểm sáu ảnh và xuất đối chiếu. Không gọi bộ mã hóa phim."""
import hashlib, json, subprocess, sys
from pathlib import Path
from PIL import Image
from tieng import timeline, sound, STEP
import numpy as np

cache,out=map(Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
ref=cache/'ref'
ref.mkdir(exist_ok=True)
clips=[
 ('claude','87af2fe:marketing/video-app/go-ten-tiem.mp4','5ef1231120b75a1cbbf9e1341e34d78ee06a6326c88f0fb16a2556ad0b6bd408'),
 ('v2','c71ba3b:marketing/video-app/don-nha-v2/go-ten-tiem-v2.mp4','de67bb9c278f493537cd40fed221abf942ed51c21b1374fada2acec3724346ec')
]
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

for name,src,expected in clips:
    clip=cache/(name+'.mp4')
    if not clip.is_file():
        data=subprocess.check_output(['git','show',src])
        assert hashlib.sha256(data).hexdigest()==expected
        clip.write_bytes(data)
    assert sha(clip)==expected
    for n,t in enumerate([1,9.1,14.8,15.8,22.6,28.5],1):
        dest=ref/f'{name}-{n}-{t}.jpg'
        if not dest.exists():
            subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-i',clip,
                            '-frames:v','1','-q:v','2',dest],check=True)

data=json.loads((cache/'events.json').read_text())
ui=json.loads((cache/'ui.json').read_text())
rects=json.loads((cache/'boxes.json').read_text())
assert len(rects)==len(data['picks'])==6
assert not ui['errors'] and len(ui['hits'])==9 and all(h['inside'] for h in ui['hits'])
assert [h['frame'] for h in ui['hits']]==[e['frame'] for e in data['events'] if e['type']=='click'][:-1]
samples,cues=timeline(data)
assert STEP==800 and len(cues)==37 and samples==1248000
rng=np.random.default_rng(2026)
lengths={k:len(sound(k,rng)) for k in ('key','click')}
assert all(t+lengths[k]<=u for (t,k),(u,_) in zip(cues,cues[1:]))
assert all(d['frame']<1560 for d in data['events'])
print('9/9 điểm bấm DOM. 37 mốc tiếng, không chồng.',lengths)
boxes={name:(x,y,w,h) for name,x,y,w,h in rects[-1]['boxes']}
for k,(x,y,w,h) in boxes.items():
    assert x>=72 and y>=260 and x+w<=940 and y+h<=1460,k
x,y,w,h=boxes['cta']
u,v,_,_=boxes['cursor']
assert x<=u+6<x+w and y<=v+6<y+h
print('Thẻ chốt',boxes)
for sub in ['khung','so-sanh']:
    (out/sub).mkdir(exist_ok=True)
board=Image.new('RGB',(3*360,640*2))
checks=[]
for i,(row,f,t) in enumerate(zip(rects,data['picks'],[1,9.1,14.8,15.8,22.6,28.5]),1):
    file=f'{i:02}-{f:04}.png'
    assert row['id']==file[:-4]
    path=out/'khung'/file
    current=Image.open(path).convert('RGB')
    assert current.size==(1080,1920)
    checks.append((file,sha(path)))
    strip=Image.new('RGB',(3240,1920))
    for j,(name,_,_) in enumerate(clips):
        old=Image.open(ref/f'{name}-{i}-{t}.jpg')
        assert old.size==current.size
        strip.paste(old,(1080*j,0))
    strip.paste(current,(2160,0))
    strip.save(out/'so-sanh'/f'{i:02}.jpg',quality=93,subsampling=0)
    board.paste(current.resize((360,640),Image.Resampling.LANCZOS),((i-1)%3*360,(i-1)//3*640))
board.save(out/'sau-khung.jpg',quality=95,subsampling=0)
ui_sheet=Image.new('RGB',(390*4,844))
for i,name in enumerate(['name','price','pink','color']):
    shot=Image.open(cache/(name+'.png'))
    ui_sheet.paste(shot.resize((390,844),Image.Resampling.LANCZOS),(390*i,0))
ui_sheet.save(out/'thao-tac.jpg',quality=95,subsampling=0)
# Dùng ảnh chụp kết quả X1 để kiểm điểm ảnh sau cắt, bỏ mép bo tròn.
shop=Path(__file__).resolve().parents[3]/'trang-mau/qua-tet'
src=Image.open(shop/'sau-mon.jpg').convert('RGB')
assert src.size==(1600,1180)
result=Image.open(cache/'result.png').convert('RGB')
# Vị trí ảnh thật từ Chromium, không suy ra bằng mắt.
if 'imageBox' in ui:
    x,y,w,h=ui['imageBox']
    assert abs(w/h-10/9)<.001
    crop=result.crop(tuple(round(3*v) for v in (x,y+130*h/1440,x+w,y+1310*h/1440)))
    diff=np.abs(np.asarray(src.resize(crop.size),dtype=float)-np.asarray(crop)).mean()
    print('Sai khác pixel ảnh sau cắt',round(diff,2))
    assert diff<9
else:
    diff=None
(out/'kiem.json').write_text(json.dumps(dict(ui=ui,frames=rects,sha256=dict(checks),crop_error=diff,
   fps=data['fps'],samplesPerFrame=STEP,cues=data['events']),ensure_ascii=False,indent=2)+'\n')
