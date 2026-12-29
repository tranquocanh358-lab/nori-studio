"""Đối chiếu trực tiếp MP4 với mốc Claude, V2, lớp giá và tiếng trước khi nén."""
import hashlib, json, subprocess, sys
from pathlib import Path
import cv2 as cv
import numpy as np
from scipy.io import wavfile
from scipy.signal import correlate
from may import clock,project

D=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2])
movie=out/'qua-tet.mp4'
plan=clock()
ui=json.loads((D/'ui.json').read_text())
assert not ui['errors'] and all(hit['inside'] for hit in ui['hits'])
assert len(ui['hits'])==9 and ui['info']['price']==['520.000đ','490.000đ']
# Kiểm phần nhìn thấy sau khi X1 tự cắt ảnh dọc bằng chính ảnh trên trang kết quả.
a=cv.imread(str(D/'tren.png'))[160:1600,80:1680]
b=cv.imread(str(D/'ui1035.png'))
x,y,w,h=[round(v*3) for v in ui['imageBox']]
crop=b[y:y+h,x:x+w]
diff=cv.absdiff(cv.resize(a,(w,h),interpolation=cv.INTER_AREA),crop)[40:-40,40:-40].mean()
assert diff<10,diff
print('Ảnh sau cắt',diff,flush=True)

# Đo độ trễ của từng tiếng bằng tương quan chéo với tệp đầu vào.
rate,wave=wavfile.read(D/'am.wav')
assert rate==48000 and wave.shape==(1248000,2)
ref=wave.mean(axis=1)
pcm=subprocess.check_output(['ffmpeg','-v','error','-i',movie,'-vn','-f','f32le','-ac','2','-'])
dst=np.frombuffer(pcm,dtype='<f4').reshape(-1,2).mean(axis=1)
cues=[]
for e in plan['events']:
    j=e['frame']*800
    a=np.diff(ref[j:j+2200])
    b=np.diff(dst[j-800:j+3000])
    c=correlate(b,a,'valid')
    start=int(c.argmax())
    score=c[start]/np.linalg.norm(a)/np.linalg.norm(b[start:start+len(a)])
    cues.append(dict(**e,delay_samples=start-800,correlation=round(float(score),4)))
lag=max(abs(q['delay_samples']) for q in cues)
assert len(cues)==37 and lag<80,lag
print('Tiếng',len(cues),lag,min(q['correlation'] for q in cues),flush=True)

def sheet(keys,cols,size,name):
    h=size*16//9
    mat=np.full(((h+35)*((len(keys)+cols-1)//cols),size*cols,3),(37,17,34),np.uint8)
    for i,f in enumerate(keys):
        x=i%cols*size
        y=i//cols*(h+35)
        cv.putText(mat,f'f{f}   {f/60:.3f}s',(x+8,y+25),cv.FONT_HERSHEY_SIMPLEX,.64,(199,231,255),1,cv.LINE_AA)
        mat[y+35:y+35+h,x:x+size]=cv.resize(stills[f],(size,h),interpolation=cv.INTER_AREA)
    cv.imwrite(str(out/name),mat,[cv.IMWRITE_JPEG_QUALITY,95])
inside=[710,724,728,732,736,740,743,750,770,785,800,810]
outside=[825,845,852,863,868,872,876,880,881,890,899,900]
steps=[0,156,180,249,278,351,409,471,520,571,672,686,938,958,982,1001,1035,1158,1235,1319,1320,1439,1440,1559]
picks=plan['picks']
jumps=[f for start in [170,876,1318] for f in range(start,start+6)]
want=set(inside+outside+steps+picks+jumps)
stills={}
# Vùng giá, CTA và phí, cắt riêng bên trái vị trí con trỏ.
offer=cv.imread(str(D/'offer.png'),cv.IMREAD_UNCHANGED)
x1,x2,y1,y2=80,690,758,1450
mask=offer[y1:y2,x1:x2,3]>250
def area(rgb):
    return cv.resize(cv.cvtColor(rgb[y1:y2,x1:x2,:3],cv.COLOR_BGR2GRAY),(305,346),interpolation=cv.INTER_AREA)
template=area(offer)
solid=cv.resize(mask.astype('uint8')*255,(305,346),interpolation=cv.INTER_AREA)>245
# Bám các góc chi tiết trên khay để kiểm tra chiều phóng qua cả hai mối nối.
motion={}
def track(i,frame):
    global last
    small=cv.cvtColor(cv.resize(frame,(540,960),interpolation=cv.INTER_AREA),cv.COLOR_BGR2GRAY)
    if i not in (727,862):
        p=np.float32([[[62,506],[326,506],[326,690],[62,690]]])
        poly=cv.perspectiveTransform(p,project(plan['state'][i-1]))[0]*.5
        mask=np.zeros_like(small)
        cv.fillConvexPoly(mask,poly.astype('i'),255)
        a=cv.goodFeaturesToTrack(last,160,.01,6,mask=mask)
        b,ok,_=cv.calcOpticalFlowPyrLK(last,small,a,None,winSize=(23,23),maxLevel=3)
        good=ok.ravel()==1
        M,inliers=cv.estimateAffinePartial2D(a[good],b[good],ransacReprojThreshold=2.5)
        motion[i]=[round(float(np.linalg.norm(M[:,0])),5),int(inliers.sum())]
    last=small
card=[]
cap=cv.VideoCapture(str(movie),cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,1])
for f in range(plan['frames']):
    assert cap.grab()
    on_tray=727<=f<=743 or 862<=f<=881
    if f in want or f>=1318 or on_tray:
        ok,pic=cap.retrieve()
        assert ok
        if on_tray:track(f,pic)
        if f in want:stills[f]=pic
        if f>=1318:card.append(round(float(cv.absdiff(area(pic),template)[solid].mean()),2))
cap.release()
print('Thẻ trước và sau',card[:4],max(card[2:]),flush=True)
assert min(card[:2])>30 and max(card[2:])<15 and len(card[2:])==240
sheet(inside,4,320,'vao-khay.jpg')
sheet(outside,4,320,'ra-khay.jpg')
sheet(steps,6,320,'thao-tac.jpg')
sheet(jumps,6,224,'bien-do.jpg')
for i,(f,t) in enumerate(zip(picks,[1,9.1,14.8,15.8,22.6,28.5]),1):
    # Hai cột trái từ bộ đối chiếu đã duyệt. Chỉ thay cột phải bằng khung phim thật.
    old=cv.imread(str(Path(__file__).resolve().parents[2]/'qua-tet'/'so-sanh'/f'{i:02}.jpg'))
    old[:,2160:]=stills[f]
    cv.imwrite(str(out/f'so-{i:02}.jpg'),old,[cv.IMWRITE_JPEG_QUALITY,95])
data=dict(sha256=hashlib.sha256(movie.read_bytes()).hexdigest(),ui=ui,crop_mae=round(float(diff),3),
          cues=cues,card=dict(before=card[:2],first=1320,last=1559,frames=len(card)-2,max_mae=max(card[2:])),
          entry=inside,exit=outside,steps=steps,scale_and_inliers=motion)
(out/'doi-chieu.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
