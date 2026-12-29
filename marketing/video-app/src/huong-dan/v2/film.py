"""Bộ dựng dọc cho máy CPU. Mỗi khung chỉ lấy trạng thái đã lưu và đồng hồ chung."""
import sys, math, ctypes, json, re, time, subprocess
from pathlib import Path
from functools import lru_cache
import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFont

cv.setNumThreads(1)
D = Path(sys.argv[1]).resolve()
J = json.loads((D/'line.json').read_text())
ui = json.loads((D/'ui.json').read_text())
fps = J['fps']
W,H = 1080,1920
BLUE = '#10283a'
GOLD = '#ffd34d'
NIGHT = '#0b1436'
COLORS = dict(vang='#f7c643',hong='#f8c9c4',xanh='#bfe3d6',troi='#bbddf2')
ACCENTS = dict(vang='#cb1f34',hong='#b3233f',xanh='#0e6b52',troi='#0f5c96')
FONTS = {(family,int(weight)):D/f[1:] for family,weight,f in re.findall(
    r"family: '([^']+)';\s+font-style: normal;\s+font-weight: (\d+);.*?url\((.*?)\)",
    (D/'font/local.css').read_text(), re.S)}
def ramp(x): return max(0,min(1,x))
def smooth(x):
    x=ramp(x)
    return x*x*(3-2*x)
def out(x): return 1-(1-ramp(x))**3
def rgb(hex): return tuple(bytes.fromhex(hex[1:])[::-1])
def lerp(a,b,k): return a+(b-a)*k
def tint(a,b,k): return tuple(round(lerp(x,y,k)) for x,y in zip(rgb(a),rgb(b)))
def mat(x,y,z=1): return np.array([[z,0,x],[0,z,y],[0,0,1.]])
def plane(M,z=0):
    p=M[[0,1,3]].copy()
    p[:,3]+=p[:,2]*z
    return p[:,[0,1,3]]
def xy(M,x,y):
    a,b,c=M @ (x,y,1)
    return a/c,b/c
def corners(M,w,h):
    return np.float32([xy(M,*p) for p in ((0,0),(w,0),(w,h),(0,h))])

@lru_cache(150)
def font(size,weight=700,phudu=False):
    return ImageFont.truetype(str(FONTS[('Phudu' if phudu else 'Be Vietnam Pro',weight)]),size)

def bgr(im):
    return cv.cvtColor(np.asarray(im),cv.COLOR_RGB2BGR)

@lru_cache(150)
def letters(text,size,weight=700,phudu=False):
    f=font(size,weight,phudu)
    l,t,r,b=f.getbbox(text)
    im=Image.new('L',(r-l+6,b-t+6))
    ImageDraw.Draw(im).text((3-l,3-t),text,font=f,fill=255)
    return np.asarray(im)

def mix(dst,layer,mask,x=0,y=0,opacity=1):
    x,y=round(x),round(y)
    L,T=max(0,-x),max(0,-y)
    R,B=min(mask.shape[1],dst.shape[1]-x),min(mask.shape[0],dst.shape[0]-y)
    if R<=L or B<=T or opacity<=0: return
    sub=dst[y+T:y+B,x+L:x+R]
    a=mask[T:B,L:R]
    if opacity<1: a=cv.convertScaleAbs(a,alpha=opacity)
    a=cv.cvtColor(a,cv.COLOR_GRAY2BGR)
    fg=layer[T:B,L:R] if isinstance(layer,np.ndarray) else layer
    sub[:]=cv.add(cv.multiply(sub,cv.bitwise_not(a),scale=1/255),cv.multiply(a,fg,scale=1/255))

def text(dst,s,x,y,size,color,weight=700,center=False,opacity=1,phudu=False,maxw=970):
    glyph=letters(s,size,weight,phudu)
    if glyph.shape[1]>maxw:
        glyph=cv.resize(glyph,(maxw,round(glyph.shape[0]*maxw/glyph.shape[1])),interpolation=cv.INTER_AREA)
    mix(dst,rgb(color),glyph,x-glyph.shape[1]/2 if center else x,y,opacity)

def rect(w,h,r):
    im=Image.new('L',(w,h))
    ImageDraw.Draw(im).rounded_rectangle((0,0,w-1,h-1),r,fill=255)
    return np.asarray(im)

@lru_cache(6)
def bg(key):
    y,x=np.mgrid[0:480,0:270].astype('f')
    v=np.exp(-((x-151)/142)**2-((y-274)/203)**2)
    base,shine=('#050b21','#27458a') if not key else (COLORS[key],'#fffef0')
    a=np.array(rgb(base));b=np.array(rgb(shine))
    return cv.resize((a+v[...,None]*(b-a)*.83).astype('uint8'),(W,H))

def backdrop(dst,t):
    # Bụi sáng ngoài rìa, chừa tâm khung cho chữ.
    for i in range(49):
        x=(i*263+math.sin(i+t*.45)*14)%W
        y=(i*79-t*(8+i%15))%H
        if x>150 and x<930 and 250<y<1560: continue
        k=(.5+.5*math.cos(i+t*2))*.46
        col=tint('#0c1738','#ffdb91',k) if t<18.15 else tint(COLORS.get(next((c['v'] for c in reversed(J['BAM']) if c['t']<=t and c['v'] in COLORS),'troi')),'#ffffff',k)
        cv.circle(dst,(int(x),int(y)),1+i%4,col,-1,cv.LINE_AA)

@lru_cache(6)
def panel(i):
    data=ui[i]
    raw=cv.imread(str(D/'ui'/f'{i}.png'))
    a=np.full((120,1170,3),rgb('#f4f8fc' if data['mau'] else '#202f60'),np.uint8)
    for x in (58,100,142): cv.circle(a,(x,60),14,rgb('#97a6bd' if data['mau'] else '#677ab8'),-1,cv.LINE_AA)
    text(a,'Tên tiệm, khu vực và giá dọn là ví dụ',642,34,42,BLUE if data['mau'] else '#e1e8ff',500,True)
    return np.vstack((a,raw))

MASK=rect(1170,2202,50)
def screen(dst,i,f,M,opacity):
    if opacity<=0:return
    sc=int(f['scroll']*3+.5)
    a=panel(i)
    assert sc+2082<=len(a)-120
    page=np.vstack((a[:120],a[120+sc:2202+sc])) if sc else a
    t=f['t']
    caret=ui[i]['caret']
    if caret and (t-ui[i]['t'])%1<.62:
        x,y=map(lambda n:round(n*3),caret)
        page=page.copy()
        cv.line(page,(x,y+124),(x,y+187),rgb(BLUE),4,cv.LINE_AA)
    # Lớp sáng lan từ đúng nút màu, kể cả trên nền trang.
    if ui[i]['mau'] and t-ui[i]['t']<.43 and ui[i]['step']==3:
        old=panel(i-1)
        click=next(c for c in J['BAM'] if c['v']==ui[i]['mau'])
        mask=np.zeros_like(MASK)
        cv.circle(mask,(click['x']*3,click['y']*3+120),int(out((t-ui[i]['t'])/.43)*2240),255,-1,cv.LINE_AA)
        page=cv.copyTo(page,mask,old.copy())
    Q=M@mat(0,-40,1/3)
    a=cv.warpPerspective(page,Q,(W,H),borderMode=cv.BORDER_REPLICATE)
    alpha=cv.warpPerspective(MASK,Q,(W,H))
    small=cv.resize(alpha,(135,240))
    shadow=cv.resize(cv.GaussianBlur(small,(33,33),6),(W,H))
    mix(dst,(8,9,27),shadow,0,30,opacity*.48)
    if opacity==1: cv.copyTo(a,alpha,dst)
    else: mix(dst,a,alpha,opacity=opacity)

N=D/'nha'
depth=np.fromfile(N/'cao.bin',dtype='<f2').astype('f').reshape(2376,2160)
xyz=np.fromfile(N/'sau.bin',dtype='<f4').reshape(792,720,4)
scale=json.loads((N/'sau.json').read_text())['k']*.5
sign=np.float32(json.loads((N/'bien.json').read_text()))
zs=np.array([xyz[int(v*792),int(u*720),0] for u,v in sign])
shader=ctypes.CDLL(str(D/'proj.so')).project
shader.argtypes=[ctypes.c_void_p]*4+[ctypes.c_float]*2+[ctypes.c_int]*4
shader.restype=None

@lru_cache(6)
def texture(i):
    a=cv.imread(str(N/f'{i}.png'),cv.IMREAD_UNCHANGED)
    for c in range(3):a[...,c]=cv.multiply(a[...,c],a[...,3],scale=1/255)
    return a

@lru_cache(5)
def distance(i):
    e=J['DEN'][i]
    center=xyz[int(e['v']*792),int(e['u']*720),1:]
    d=np.linalg.norm(xyz[:,:,1:]-center,axis=-1)/6
    return cv.resize(d,(1080,1188))

def light(t):
    k=max((i for i,e in enumerate(J['DEN']) if t>=e['t']),default=-1)
    if k<0:return texture(0)
    e=J['DEN'][k]
    u=t-e['t']
    a,b=texture(k),texture(k+1)
    if u>=.84: return b
    if k==0:
        q=next(v for end,v in [(.06,.8),(.13,.1),(.2,1),(.31,.25),(.36,.9),(.42,.45),(1,1)] if u<end)
        return cv.addWeighted(a,1-q,b,q,0)
    if k==4:
        d=np.arange(1188,dtype='f')[:,None]/1188
        glow=np.broadcast_to(np.clip((out(u/.8)*1.6-d)*3,0,1),(1188,1080))
    else:
        glow=np.clip((u*3.1-distance(k))/.22,0,1)
    mask=(glow*glow*(3-2*glow)*255).astype('uint8')
    mask=cv.merge([mask]*4)
    return cv.add(cv.multiply(b,mask,scale=1/255),cv.multiply(a,255-mask,scale=1/255))

@lru_cache(100)
def billboard(name,sub,color):
    im=Image.new('RGBA',(1000,280))
    dr=ImageDraw.Draw(im)
    for s,y,h,w,c in [(name,100 if sub else 140,150,700,color),(sub,212,60,600,'#30201a')]:
        if not s: continue
        f=font(h,w,True)
        base=ui[-1]['name'] if w==700 and s!='Tên tiệm bạn' else s
        size=min(h,int(912*h/f.getlength(base)))
        f=font(size,w,True)
        dr.text((500-f.getlength(base)/2,y),s,font=f,anchor='lm',fill=c)
    return cv.cvtColor(np.array(im),cv.COLOR_RGBA2BGRA)

def decal(dst,im,Q,opacity=1):
    h,w=im.shape[:2]
    p=corners(Q,w,h)
    x,y=np.maximum(0,np.floor(p.min(0)).astype(int))
    a,b=np.minimum((W,H),np.ceil(p.max(0)).astype(int))
    if x>=a or y>=b:return
    r=cv.warpPerspective(im,mat(-x,-y)@Q,(int(a-x),int(b-y)),borderMode=cv.BORDER_REPLICATE)
    mix(dst,r[:,:,:3],r[:,:,3],x,y,opacity)

def house(dst,data,f,M,finish):
    t=f['t']
    x,y,w,h=data['box']
    if t>=21.05:
        k=out((t-21.05)/.78)
        x,y,w,h=[lerp(a,b,k) for a,b in zip(ui[-2]['box'],data['box'])]
    y-=f['scroll']
    z=46*(1-smooth((t-21)/.95)+finish)
    P=plane(M,z)@mat(x,y,w/W)
    rect=corners(P,1080,1188)
    lo=np.maximum(0,np.floor(rect.min(0)).astype(int))
    hi=np.minimum((W,H),np.ceil(rect.max(0)).astype(int))
    inv=np.linalg.inv(P).astype('f',order='C')
    kx=math.tan(math.radians(f['ry']))*scale*1080
    ky=-math.tan(math.radians(f['rx']))*scale*1080
    tex=light(t)
    shader(dst.ctypes.data,tex.ctypes.data,depth.ctypes.data,inv.ctypes.data,kx,ky,*map(int,(*lo,*hi)))
    g=sign*[1080,1188]-zs[:,None]*[kx,ky]
    Q=P@cv.getPerspectiveTransform(np.float32([(0,0),(1000,0),(1000,280),(0,280)]),np.float32(g))
    # Chỉ đưa giá lên biển khi gõ xong.
    name=data['name']
    sub=data['sub'] if not 12.2<t<13.01 else ui[24]['sub']
    col=ACCENTS.get(data['mau'],'#bd1b2f')
    if finish>.55: sub='Tiệm minh họa'
    if t<3.45: name='Tên tiệm bạn'
    elif t<5.8: name=''.join(p['c'] for p in J['PHIM'] if p['o']=='ten' and p['t']+.03+J['BAY']<=t)
    decal(dst,billboard(name,sub,col),Q,.5 if t<3.45 else 1)
    if 3<=t<5.8:
        for p in J['PHIM']:
            k=(t-p['t']-.03)/J['BAY']
            if p['o']!='ten' or p['c']==' ' or not 0<k<1:continue
            source=xy(plane(M),40+font(18,600).getlength(data['name'][:p['i']]),164)
            end=xy(Q,110+p['i']*50,130)
            xx,yy=[lerp(a,b,smooth(k)) for a,b in zip(source,end)]
            pulse=math.sin(math.pi*k)
            text(dst,p['c'],xx+pulse*45,yy-42-80*pulse,62,GOLD,center=True,opacity=pulse,phudu=True)

def cursor():
    im=Image.new('RGBA',(112,136))
    dr=ImageDraw.Draw(im)
    p=[(13,11),(13,99),(36,79),(52,119),(73,110),(56,71),(86,69)]
    dr.polygon(p,fill='#101323')
    dr.line(p+[p[0]],fill='white',width=8,joint='curve')
    return cv.cvtColor(np.array(im),cv.COLOR_RGBA2BGRA)
POINTER=cursor()
def pointer(dst,f,M,focus):
    t=f['t']
    scale=1-.2*max([0]+[1-abs(t-c['t'])/.15 for c in J['BAM']])
    for c in J['BAM']:
        k=(t-c['t'])/.46
        if not 0<=k<1: continue
        x,y=xy(M,c['x'],c['y']) if c['v']!='ket' else (618,1430)
        mask=np.zeros((226,226),np.uint8)
        cv.circle(mask,(113,113),int(10+92*out(k)),255,6,cv.LINE_AA)
        mix(dst,rgb(GOLD if t<18 else '#ffffff'),mask,x-113,y-113,1-k)
    if t<25.95:
        x,y=xy(M,*f['cursor'])
        a=smooth((t-.75)/.38)*(1-smooth((t-25.15)/.57))
    else:
        k=smooth((t-28.56)/.86)
        x=lerp(1140,618,k)
        y=lerp(1700,1430,k)-90*math.sin(k*math.pi)
        a=1-smooth((t-29.9)/.5)
    if a>0:
        a*=1-focus
        s=scale*(.75 if t<26 else .93)
        decal(dst,POINTER,mat(x-13*s,y-11*s,s),a)

STEPS=[(2.48,6.03,'Gõ tên tiệm'),(8,9.51,'Điền khu vực'),
       (11.62,15,'Nhập hai mức giá'),(16.93,18.13,'Chọn màu')]
def headings(dst,t):
    if t<2.54:
        a=1-smooth((t-2.12)/.4)
        text(dst,'DỌN NHÀ TẾT    /    QUẢNG CÁO',82,92,34,GOLD,600,opacity=a)
        text(dst,'Khách hỏi giá,',78,147,85,'#ffffff',opacity=a)
        text(dst,'lại gõ bảng giá?',78+30*(1-out((t-.14)/.45)),251,87,GOLD,opacity=a)
    for i,(start,end,caption) in enumerate(STEPS):
        if not start<=t<end: continue
        a=out((t-start)/.34)*(1-smooth((t-end+.25)/.25))
        text(dst,f'0{i+1}',78,113,87,GOLD,phudu=True,opacity=a)
        text(dst,caption,213+(1-a)*27,130,64,'#ffffff',opacity=a,maxw=765)
    if 21.12<t<23.02:
        a=out((t-21.12)/.55)*(1-smooth((t-22.6)/.4))
        text(dst,'Trang xem thử',540,82,59,BLUE,center=True,opacity=a)
def offer(dst,t):
    if t<25.66:return
    k=out((t-25.66)/.8)
    y=int(815+158*(1-k))
    mix(dst,rgb('#0a1c38'),slab,0,y,k)
    text(dst,'TRẠM 0 ĐỒNG    /    DỰNG TRANG DỌN NHÀ TẾT',540,y+63,34,'#badff5',600,True,k)
    text(dst,'1.490.000đ',540,y+119,116,GOLD,700,True,k)
    a=out((t-26.02)/.47)
    text(dst,'Phác màn đầu miễn phí',540,y+274+(1-a)*24,64,'#ffffff',700,True,a)
    text(dst,'Ưng mới cọc  •  2 vòng sửa',540,y+375,50,'#ffffff',500,True,a)
    q=out((t-27.5)/.52)
    pulse=max(0,1-abs(t-29.5)/.19)
    w=int(768*(1-.04*pulse))
    mix(dst,rgb(GOLD),rect(w,142,36),540-w/2,y+504+24*(1-q),q)
    text(dst,'Nhắn DỌN NHÀ',540,y+538+24*(1-q),68,BLUE,700,True,q)
    v=out((t-26.45)/.5)
    text(dst,'Phí nền tảng và tên miền (nếu cần)',540,y+706,40,'#e0edff',500,True,v)
    text(dst,'bạn trả trực tiếp cho hãng.',540,y+766,40,'#e0edff',500,True,v)
slab=rect(W,1190,72)

yy,xx=np.mgrid[-334:334,-334:334]
warm=(255*np.exp(-(xx*xx+yy*yy)/24200)).astype('uint8')

def frame(n):
    f=J['frames'][n]
    t=f['t']
    M=np.array(f['M']).reshape(4,4).T
    P=plane(M)
    i=max(k for k,v in enumerate(ui) if v['t']<=t+1e-8)
    data=ui[i]
    dst=bg(data['mau']).copy()
    if data['mau'] and data['step']==3 and t-data['t']<.42:
        e=next(c for c in J['BAM'] if c['v']==data['mau'])
        center=tuple(map(round,xy(P,e['x'],e['y'])))
        layer=bg(ui[i-1]['mau']).copy()
        mask=np.zeros((H,W),np.uint8)
        cv.circle(mask,center,int(out((t-data['t'])/.42)*2070),255,-1,cv.LINE_AA)
        dst=cv.copyTo(dst,mask,layer)
    backdrop(dst,t)
    end=smooth((t-25.16)/.61)
    # Khi đèn bật, lùi giao diện để dành cả khung cho mô hình nhà.
    focus=max(smooth((t-start)/.29)*(1-smooth((t-stop)/.42))
              for start,stop in [(6,7.50),(9.5,11.1),(15,16.45)])
    idx=i-1 if i in (18,25,41) and 0<=t-data['t']<.25 else i
    screen(dst,idx,f,P,(1-end)*(1-focus))
    house(dst,data,f,M,end)
    for e in J['DEN'][:4]:
        u=t-e['t']
        if 0<u<.78:
            x,y,w,h=data['box']
            cx,cy=xy(plane(M,46),x+w*e['u'],y+h*e['v'])
            mix(dst,(110,192,255),warm,cx-334,cy-334,.23*math.sin(u*math.pi/.78))
    if focus>.8:
        caption='Bật đèn phòng khách' if t<9 else 'Thêm khu vực lên biển' if t<13 else 'Giá hiện ngay trên biển'
        text(dst,caption,540,222,62,'#ffffff',700,True,smooth((focus-.8)/.2))
    headings(dst,t)
    offer(dst,t)
    pointer(dst,f,P,focus)
    return dst

if __name__=='__main__':
    times=[1,5.45,9.1,14.75,20.25,28.6]
    t0=time.monotonic()
    if sys.argv[2]=='preview':
        for t in times:
            im=frame(round(t*fps))
            cv.imwrite(str(D/f'v{t:05.2f}.jpg'),im,[cv.IMWRITE_JPEG_QUALITY,97])
            print(t,round(time.monotonic()-t0,2),flush=True)
    elif sys.argv[2]=='final':
        from collections import deque
        from concurrent.futures import ThreadPoolExecutor
        target=Path(sys.argv[3])
        if target.exists(): raise FileExistsError(target)
        target.parent.mkdir(parents=True,exist_ok=True)
        cmd=['ffmpeg','-nostdin','-n','-loglevel','error','-f','rawvideo','-s','1080x1920',
             '-pix_fmt','bgr24','-r',str(fps),'-i','pipe:0','-i',str(D/'final.wav'),
             '-filter_threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
             '-c:v','libx264','-preset','veryfast','-threads','2','-crf','16',
             '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
             '-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',str(target)]
        # Hàng đợi ngắn để giữ thứ tự khung mà không lưu hàng nghìn ảnh tạm.
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc, ThreadPoolExecutor(2) as pool:
            work=deque()
            for n in range(len(J['frames'])):
                work.append(pool.submit(frame,n))
                if len(work)>=3: enc.stdin.write(work.popleft().result().data)
                if n%60==0: print(n,round(time.monotonic()-t0,2),flush=True)
            for pending in work: enc.stdin.write(pending.result().data)
            enc.stdin.close()
            if enc.wait(): raise RuntimeError('Lỗi ghép MP4')
        print(target, time.monotonic()-t0)
    else:
        sys.exit('film.py <cache> preview | final <phim.mp4>')
