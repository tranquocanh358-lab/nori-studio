"""Ghép các lớp đã lưu, xuất ảnh kiểm hoặc chuyển thẳng từng khung cho FFmpeg."""
import cv2 as cv, numpy as np
import ctypes as ct
import sys, subprocess, math
from pathlib import Path
from functools import lru_cache
from may import smooth,project,clock
D=Path(sys.argv[1]).resolve()
lib=ct.CDLL(str(D/'luoi.so'))
plan=clock()
W,H=1080,1920
def step(f,a,b):
    return smooth((f-a)/(b-a))
def zoom(scale=1,x=0,y=0,cy=960,angle=0):
    M=cv.getRotationMatrix2D((540,cy),angle,scale)
    M[:,2]+=[x,y]
    return M
@lru_cache(18)
def layer(name):
    A=cv.imread(str(D/(name+'.png')),cv.IMREAD_UNCHANGED)
    assert A is not None,name
    if A.shape[2]==4:
        if name.startswith('bg'):return A[:,:,:3].copy()
        return cv.cvtColor(A,cv.COLOR_RGBA2mRGBA)
    return A
def overlay(img,A,opacity=1):
    assert A.shape[2]==4 and A.flags.c_contiguous and img.flags.c_contiguous
    lib.over(ct.c_void_p(img.ctypes.data),ct.c_void_p(A.ctypes.data),A.shape[0]*A.shape[1],round(256*opacity))
def move(A,m):
    return cv.warpAffine(A,m,(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_CONSTANT)
def mix(a,b,q):
    if q<=0:return a
    if q>=1:return b
    return cv.addWeighted(a,1-q,b,q,0)
def paper(f):
    a=layer('bg1')
    for i,l,r in [(2,135,262),(3,407,655),(5,906,1030),(6,1250,1320)]:
        if f<=l:break
        a=mix(a,layer('bg'+str(i)),step(f,l,r))
    M=zoom(1.024+.013*math.sin(.011*f),0,7*math.sin(f*.024))
    base=cv.warpAffine(a,M,(W,H),borderMode=cv.BORDER_REFLECT)
    for j in range(24):
        x=int((j*227+10*math.sin(.016*f+j))%1080)
        y=int((j*383- (.24+.11*(j%4))*f)%1920)
        q=int(60+56*math.sin(.04*f+2*j))
        cv.ellipse(base,(x,y),(j%3+2,2),j*43+f*.6,0,360,(76,92+q,130+q),-1,cv.LINE_AA)
    return base
@lru_cache(2)
def mask(height):
    m=np.zeros((height,1170),np.uint8)
    r=66
    m[r:-r]=255
    m[:,r:-r]=255
    for x in (r,1169-r):
        for y in (r,height-r-1):cv.circle(m,(x,y),r,255,-1,cv.LINE_AA)
    return m
@lru_cache(5)
def ui(f,scroll=0):
    result=f==1035
    h=2100 if result else 2424
    y=round(scroll*3)
    a=layer('ui'+str(f))[y:y+h,:,:3].copy()
    a[:144]=layer('head5' if result else 'head2')[:,:,:3]
    alpha=mask(h)
    a=cv.cvtColor(a,cv.COLOR_BGR2BGRA)
    a[:,:,3]=alpha
    cv.polylines(a,cv.findContours(alpha,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)[0],True,(123,207,253,255),4,cv.LINE_AA)
    return cv.cvtColor(a,cv.COLOR_RGBA2mRGBA)
@lru_cache(2)
def shadow(h):
    m=cv.resize(mask(h),(390,h//3))
    a=cv.GaussianBlur(cv.copyMakeBorder(m,90,90,90,90,cv.BORDER_CONSTANT),(161,161),24)
    return cv.merge([a//14,a//60,a//9,a//2])
keys=[0]+[e['frame'] for e in plan['events'] if e['target']!='ket']
clicks=[e['frame'] for e in plan['events'] if e['type']=='click']
def site(img,f,s,opacity):
    ix=max(i for i,n in enumerate(keys) if n<=f)
    n=keys[ix]
    # Giữ thanh tiêu đề khi cuộn trang xem thử.
    scroll=round(505*step(f,1164,1224)*3)/3
    src=ui(n,scroll)
    P=project(s)
    if f<179:
        # Đưa trang lên từ dưới, không hòa chồng hai lớp chữ.
        P=np.array([[1,0,0],[0,1,1570*(1-step(f,150,179))],[0,0,1]])@P
    P3=P@np.diag([1/3,1/3,1])
    sh=shadow(src.shape[0])
    back=cv.warpPerspective(sh,P@np.array([[1,0,-90],[0,1,-60],[0,0,1.]]),(W,H))
    overlay(img,back,opacity)
    a=cv.warpPerspective(src,P3,(W,H))
    if n in (278,409,672,900,938,982,1035) and f-n<9:
        old=cv.warpPerspective(ui(keys[ix-1]),P3,(W,H))
        if n==672:
            a=mix(old,a,step(f-n,-1,8))
        else:
            # Đổi từng hàng từ trên xuống để tránh ghép hai nửa câu.
            y=round((H+78)*step(f-n,-1,8))-78
            l,r=max(0,y),min(H,y+78)
            a[r:]=old[r:]
            if l<r:
                q=np.linspace(0,1,78,dtype='f')[l-y:r-y,None,None]
                a[l:r]=old[l:r]*q+a[l:r]*(1-q)
    overlay(img,a,opacity)
    if f>=1035:
        q=step(f,1074,1095)*(1-step(f,1160,1179))
        if q:overlay(img,layer('result'),q)
def pointer(img,f,s,opacity):
    x,y=s['cursor'][:2]
    dt=f-max([n for n in clicks if n<=f],default=-100)
    scale=1-.18*math.sin(math.pi*min(dt/11,1))
    if dt<22:
        t=dt/22
        x0,y0=int(x),int(y)
        r=int(23+52*(1-(1-t)**2))
        c=(x0,y0)
        q=img.copy()
        cv.circle(q,c,r+2,(29,58,133),6,cv.LINE_AA)
        cv.circle(q,c,r,(125,222,255),5,cv.LINE_AA)
        cv.addWeighted(q,(1-t)*.9,img,.1+.9*t,0,dst=img)
    l,t=max(0,int(x)-28),max(0,int(y)-28)
    r,b=min(W,l+140),min(H,t+156)
    if r>l and b>t:
        mat=np.array([[scale,0,x-l-26*scale],[0,scale,y-t-26*scale]])
        region=img[t:b,l:r].copy()
        overlay(region,cv.warpAffine(layer('cursor'),mat,(r-l,b-t)),opacity)
        img[t:b,l:r]=region
def frame(f):
    s=plan['state'][f]
    macro=step(f,728,743)*(1-step(f,863,881))
    if macro<1:
        img=paper(f)
        if f<168:
            q=step(f,149,168)
            a=step(f,0,173)
            overlay(img,move(layer('box1'),zoom(.927+.116*a,0,20-42*a,1260,1.8*(a-.5))),1-q)
            overlay(img,layer('headline'),1-step(f,159,167))
        if 150<f<1320:
            site(img,f,s,step(f,150,160))
        if f>=1320:
            a=step(f,1320,1559)
            overlay(img,move(layer('box6'),zoom(.969+.042*a,0,8*math.sin(a*5),330,-1.6*a)))
            overlay(img,layer('offer'))
    if macro>0:
        scene=cv.imread(str(D/f'k{f}.jpg'))
        assert scene is not None
        overlay(scene,layer('macro'),step(f,739,755)*(1-step(f,853,869)))
        img=scene if macro==1 else mix(img,scene,macro)
    if 150<f<1320:
        amt=step(f,170,179)*(1-step(f,699,720)+step(f,875,893))*(1-step(f,1268,1306))
        if amt:
            if f<179:
                s=dict(s,cursor=[s['cursor'][0],s['cursor'][1]+1570*(1-step(f,150,179))])
            pointer(img,f,s,amt)
    if f>=1320:pointer(img,f,s,1)
    return img
if __name__=='__main__':
    if sys.argv[2]=='--kiem':
        for f in map(int,sys.argv[3:]):
            assert cv.imwrite(str(D/f'p{f:04}.jpg'),frame(f),[cv.IMWRITE_JPEG_QUALITY,96])
    else:
        dst=Path(sys.argv[2])
        assert not dst.exists()
        cmd=['ffmpeg','-loglevel','error','-nostdin','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-',
             '-i',str(D/'am.wav'),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
             '-c:v','libx264','-preset','veryfast','-crf','16','-threads','2','-g','120','-colorspace','bt709',
             '-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dst)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
            for f in range(plan['frames']):
                enc.stdin.write(memoryview(frame(f)))
                if f%60==0:print(f,flush=True)
            enc.stdin.close()
            if enc.wait():raise RuntimeError('FFmpeg')
