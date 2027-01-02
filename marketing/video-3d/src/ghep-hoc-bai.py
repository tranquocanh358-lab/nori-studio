# Ghép kho đoạn thành đồng hồ học 1 tiếng, có bảng LED đếm giờ.
#   python3 ghep-hoc-bai.py chuanbi <kho.mp4> <su-kien.json> <thư mục tạm>
#   python3 ghep-hoc-bai.py anh     <thư mục tạm> <ra.png> <giây>           một khung để soi
#   python3 ghep-hoc-bai.py doan    <thư mục tạm> <ra.mp4> <từ giây> <tới giây>   (bội số của 4)
#   python3 ghep-hoc-bai.py nhanh   <thư mục tạm> <ra.mp4>                  bản xem nhanh gần 1 phút
# Cách ghép: nền = ảnh phòng đứng yên ở mức bừa k; cộng thêm phần chênh của đoạn diễn (quay ở phòng sạch) so với ảnh phòng sạch, chừa chỗ bị đống đồ che.
import sys,os,json,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);W,H,FPS=1920,1080,30
CX,CY,CW,CH=560,300,840,584   # vùng Bé Dê, bàn, Cục Aura
SK=24;HOC1,NGHI1,HOC2,HET=1500,1800,3300,3600
def doc(mp4,dau,n,crop=None):
    vf=f'select=between(n\\,{dau%60}\\,{dau%60+n-1})'+(f',crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]}' if crop else '');w,h=(crop[2],crop[3]) if crop else (W,H);k=w*h*3//2
    p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',str(dau//60),'-i',mp4,'-vf',vf,'-vsync','0','-frames:v',str(n),'-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
    for _ in range(n):
        b=p.stdout.read(k);assert len(b)==k,(dau,n,_);yield np.frombuffer(b,np.uint8)
    p.stdout.read();p.wait()
def tach(a,w,h):return a[:w*h].reshape(h,w),a[w*h:w*h*5//4].reshape(h//2,w//2),a[w*h*5//4:].reshape(h//2,w//2)
def cat(a):
    y,u,v=tach(a,W,H);return y[CY:CY+CH,CX:CX+CW],u[CY//2:(CY+CH)//2,CX//2:(CX+CW)//2],v[CY//2:(CY+CH)//2,CX//2:(CX+CW)//2]
def chuanbi(mp4,sk,tm):
    os.makedirs(tm,exist_ok=True);d=json.load(open(sk));D={x['ten']:x for x in d['doan']}
    T=np.stack(list(doc(mp4,D['tinh0']['dau'],SK+1)));np.save(tm+'/tinh.npy',T);S=[x.astype(np.int16) for x in cat(T[SK])]
    for x in d['doan']:
        if x['ten'][:3]=='don' or x['ten'][:4]=='tinh':continue
        A=np.lib.format.open_memmap(f"{tm}/{x['ten']}.npy",'w+',np.int8,(x['n'],CW*CH*3//2))
        for i,f in enumerate(doc(mp4,x['dau'],x['n'],(CX,CY,CW,CH))):A[i]=np.clip(np.concatenate([(p.astype(np.int16)-s).ravel()//2 for p,s in zip(tach(f,CW,CH),S)]),-127,127)
        A.flush();print(x['ten'],x['n'],flush=True)
    json.dump({'mp4':os.path.abspath(mp4),**d},open(tm+'/d.json','w'))

# ---- lịch: 900 nấc, mỗi nấc 4 giây
def lich():
    L=[None]*900;moc=[60+round(i*(1420-60)/11/4)*4 for i in range(12)]+[1848+round(i*(3276-1848)/11/4)*4 for i in range(12)]
    for k,t in enumerate(moc):L[t//4]=('don%d'%k,0)
    r=np.random.default_rng(2027);DAI={'viet':2,'viet2':2,'nghi':2,'uong':2,'ngap':2,'guc':3,'nhin':2,'lat':1,'quay':2,'nhun':2,'quay2':2,'rangon':2};i=0;gan=[];dem=0
    while i<900:
        if L[i]:i+=1;dem+=1;continue
        t=i*4;con=1
        while i+con<900 and con<3 and not L[i+con] and (i+con)*4 not in(HOC1,NGHI1,HOC2):con+=1
        nghi=HOC1<=t<NGHI1 or t>=HOC2
        if nghi:ten='rangon' if t in(HOC1,HOC2) else r.choice(['nhun','nhun','quay2','quay2','rangon'],p=[.3,.3,.15,.15,.1])
        else:
            la=[x for x in('nghi','uong','nhin','lat','quay','ngap','guc') if x not in gan[-4:] and DAI[x]<=con]
            ten=r.choice(la) if la and dem>=2 and r.random()<.55 else ('viet' if r.random()<.5 else 'viet2')
            if t<16:ten=['viet','viet','nhin','nhin'][i]
            if t==HOC2-8 or t==HOC1-8:ten='viet'
        ten=str(ten)
        if DAI[ten]>con:ten='lat' if not nghi else None
        if ten is None or (ten=='lat' and gan[-1:]==['lat']):L[i]=('nhun' if nghi else 'viet',0);i+=1;continue   # nấc lẻ: lấy 4 giây đầu, đoạn viết lặp theo 4 giây nên vẫn liền
        for j in range(DAI[ten]):L[i+j]=(ten,j)
        if ten in('viet','viet2'):dem+=1
        else:dem=0;gan.append(ten)
        i+=DAI[ten]
    return L
# ---- bảng LED
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abfgcd'}
GOC=os.path.dirname(os.path.abspath(__file__));FO=lambda k:ImageFont.truetype(GOC+'/phong/bevietnam-900.ttf',k)
def bang(t,k):
    w,h=740,400;im=Image.new('RGB',(w,h));d=ImageDraw.Draw(im)
    if t<HOC1:nh,c,m='TẬP TRUNG  1/2',(255,150,40),HOC1
    elif t<NGHI1:nh,c,m='NGHỈ XÍU ĐI',(70,235,150),NGHI1
    elif t<HOC2:nh,c,m='TẬP TRUNG  2/2',(255,150,40),HOC2
    else:nh,c,m='XONG! NGHỈ THÔI',(255,110,170),HET
    con=max(0,m-int(t));d.text((w/2,50),nh,font=FO(50),fill=c,anchor='mm')
    def so(x,ch,sw=118,sh=196,y=100,b=25):
        P={'a':[(0,0),(sw,0)],'g':[(0,sh/2),(sw,sh/2)],'d':[(0,sh),(sw,sh)],'f':[(0,0),(0,sh/2)],'b':[(sw,0),(sw,sh/2)],'e':[(0,sh/2),(0,sh)],'c':[(sw,sh/2),(sw,sh)]}
        for g,((x0,y0),(x1,y1)) in P.items():
            on=g in SEG[ch];f=c if on else tuple(int(v*.055) for v in c);e=b/2-1;q=4
            if y0==y1:p=[(x0+q,y0),(x0+q+e,y0-e),(x1-q-e,y0-e),(x1-q,y0),(x1-q-e,y0+e),(x0+q+e,y0+e)]
            else:p=[(x0,y0+q),(x0+e,y0+q+e),(x0+e,y1-q-e),(x0,y1-q),(x0-e,y1-q-e),(x0-e,y0+q+e)]
            d.polygon([(x+a,y+b_) for a,b_ in p],fill=f)
    s='%02d%02d'%(con//60,con%60)
    for x,ch in zip((60,222,402,564),s):so(x,ch)
    for y in(158,238):d.ellipse((371-13,y-13,371+13,y+13),fill=c)
    pt=round(100*k/SK);d.rounded_rectangle((60,342,430,372),15,fill=tuple(int(v*.14) for v in c))
    if pt:d.rounded_rectangle((60,342,60+max(30,370*pt/100),372),15,fill=c)
    d.text((682,356),f'SẠCH {pt}%',font=FO(38),fill=c,anchor='rm');return np.asarray(im,np.float32)
class Led:
    def __init__(s,led):
        q=np.float32(led);s.x0,s.y0=int(q[:,0].min()-90)//2*2,0;s.w,s.h=min(W-s.x0,540)//2*2,(int(q[:,1].max()+90))//2*2
        s.M=cv2.getPerspectiveTransform(np.float32([[0,0],[740,0],[740,400],[0,400]]),q-np.float32([s.x0,s.y0]));s.nho={}
    def lay(s,t,k):
        key=(int(t),k)
        if key not in s.nho:
            a=cv2.warpPerspective(cv2.GaussianBlur(bang(t,k),(0,0),.9),s.M,(s.w,s.h),flags=cv2.INTER_AREA);e=a+.30*cv2.GaussianBlur(a,(0,0),9)+.22*cv2.GaussianBlur(a,(0,0),30)
            e*=np.clip(np.minimum.outer(np.arange(s.h)[::-1],np.r_[0:s.w//2,s.w//2:0:-1][:s.w])/30,0,1)[...,None];R,G,B=e[...,0],e[...,1],e[...,2]
            Y=.2126*R+.7152*G+.0722*B;U=(B-Y)/1.8556;V=(R-Y)/1.5748;f=lambda x:cv2.resize(x,(s.w//2,s.h//2),interpolation=cv2.INTER_AREA)
            s.nho={key:[(z).astype(np.int16) for z in(Y*219/255,f(U)*224/255,f(V)*224/255)]}
        return s.nho[key]
    def dan(s,Y,U,V,t,k):
        for P,d,c in zip((Y,U,V),s.lay(t,k),(1,2,2)):
            y,x=s.y0//c,s.x0//c;z=P[y:y+d.shape[0],x:x+d.shape[1]];z[:]=np.clip(z+d,16,240 if c==2 else 235).astype(np.uint8)
class Phim:
    def __init__(s,tm):
        s.d=json.load(open(tm+'/d.json'));s.T=np.load(tm+'/tinh.npy',mmap_mode='r');s.tm=tm;s.K={};s.D={x['ten']:x for x in s.d['doan']};s.led=Led(s.d['led']);s.mk={};s.sach=[p.astype(np.int16) for p in cat(s.T[SK])]
        b=np.minimum.outer(np.minimum(np.arange(CH),np.arange(CH)[::-1]),np.minimum(np.arange(CW),np.arange(CW)[::-1]));s.ria=np.clip(b/24,0,1).astype(np.float32)
    def che(s,k):
        if k not in s.mk:
            n=cat(s.T[k]);e=sum(np.abs(cv2.resize(p.astype(np.float32)-q,(CW,CH),interpolation=cv2.INTER_LINEAR)) for p,q in zip(n,s.sach));o=(e>26).astype(np.uint8);o=cv2.morphologyEx(o,cv2.MORPH_OPEN,np.ones((3,3)));o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((15,15)))
            o[:,830-CX:1215-CX]=0;o[:880-CY-60,720-CX:1215-CX]=0   # người Bé Dê không bao giờ bị che
            m=(1-cv2.GaussianBlur(o.astype(np.float32),(0,0),1.3))*s.ria;m2=cv2.resize(m,(CW//2,CH//2),interpolation=cv2.INTER_AREA)
            s.mk={k:[np.round(z*128).astype(np.int16) for z in(m,m2,m2)]}
        return s.mk[k]
    def dien(s,ten,i,k):
        if ten not in s.K:s.K[ten]=np.load(f'{s.tm}/{ten}.npy',mmap_mode='r')
        f=s.T[k].copy();a=s.K[ten][i]
        for P,d,m in zip(cat(f),tach(a,CW,CH),s.che(k)):P[:]=np.clip(P+((d.astype(np.int16)*m)>>6),0,255).astype(np.uint8)
        return f
    def chieu(s,f,t,k):s.led.dan(*tach(f,W,H),t,k);return f
def nen(ra,tp=()):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r',str(FPS),'-i','-',*tp,'-c:v','libx264','-preset','veryfast','-threads','1','-crf',os.environ.get('CRF','21'),'-g','150','-profile:v','high','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',ra],stdin=subprocess.PIPE)
def mucbua(L,i):return sum(1 for x in L[:i] if x[0][:3]=='don')
def khung(P,L,a,b):
    for i in range(a//4,b//4):
        ten,j=L[i];k=mucbua(L,i)
        if ten[:3]=='don':
            # đống đồ trong đoạn dọn lệch ảnh tĩnh vài điểm ảnh: 1 giây đầu và 1 giây cuối tan dần vào nhau, không thì giật
            for n,f in enumerate(doc(P.d['mp4'],P.D[ten]['dau'],120)):
                f=f.copy();e=min(n,119-n)/30
                if e<1:w=round(256*e*e*(3-2*e));f=((f.astype(np.int32)*w+P.dien('viet',n+120*(n>60),k+(n>60)).astype(np.int32)*(256-w)+128)>>8).astype(np.uint8)
                yield P.chieu(f,i*4+n/FPS,k+(n>100))
        else:
            le=j==0 and P.D[ten]['n']==240 and L[i+1:i+2]!=[(ten,1)]   # chỉ lấy 4 giây đầu: giây cuối tan sang đoạn kết của nó cho liền
            for n in range(120):
                f=P.dien(ten,j*120+n,k)
                if le and n>=90:e=(n-89)/30;w=round(256*e*e*(3-2*e));f=((P.dien(ten,120+n,k).astype(np.int32)*w+f.astype(np.int32)*(256-w)+128)>>8).astype(np.uint8)
                yield P.chieu(f,i*4+n/FPS,k)
if __name__=='__main__':
    c,*A=sys.argv[1:]
    if c=='chuanbi':chuanbi(*A)
    elif c=='lich':
        L=lich();print(' '.join(x[0]+('' if x[1]==0 else '.') for x in L));from collections import Counter;print(Counter(x[0][:3] if x[0][:3]=='don' else x[0] for x in L))
    elif c=='anh':
        P=Phim(A[0]);t=float(A[2]);L=lich();i=int(t//4);n=int(t%4*FPS);ten,j=L[i];k=mucbua(L,i)
        f=list(doc(P.d['mp4'],P.D[ten]['dau'],n+1))[-1].copy() if ten[:3]=='don' else P.dien(ten,j*120+n,k)
        open(A[1]+'.yuv','wb').write(P.chieu(f,t,k).tobytes());subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-color_range','tv','-colorspace','bt709','-i',A[1]+'.yuv','-vf','scale=in_color_matrix=bt709:in_range=tv',A[1]],check=True);os.remove(A[1]+'.yuv');print(ten,j,k)
    elif c=='doan':
        P=Phim(A[0]);p=nen(A[1])
        for f in khung(P,lich(),int(A[2]),int(A[3])):p.stdin.write(f.tobytes())
        p.stdin.close();assert p.wait()==0
    elif c=='nhanh':
        P=Phim(A[0]);L=lich();p=nen(A[1]);moc=[i*4 for i,x in enumerate(L) if x[0][:3]=='don']
        for n in range(54):p.stdin.write(P.chieu(P.dien('nhin',10+n,0),n/FPS,0).tobytes())
        for k,t in enumerate(moc):
            for n,f in enumerate(doc(P.d['mp4'],P.D['don%d'%k]['dau'],120)):
                if n%2==0 and 6<=n<118:p.stdin.write(P.chieu(f.copy(),t+(n>60)*(40 if k<23 else 20),k+(n>100)).tobytes())
        for ten,a,b in(('rangon',0,210),('nhun',0,210)):
            for n in range(a,b):p.stdin.write(P.chieu(P.dien(ten,n,SK),HOC2+(0 if ten=='rangon' else 8)+n/FPS,SK).tobytes())
        p.stdin.close();assert p.wait()==0
