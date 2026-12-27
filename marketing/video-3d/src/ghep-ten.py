#!/usr/bin/env python3
"""Ghép tên và câu của khách lên nền "Bé Dê chúc Tết gọi đúng tên". Không dựng lại 3D, khoảng nửa phút một đơn.
  python3 ghep-ten.py --ten "Bảo Bảo" --cau "năm nay bớt báo" [--mau] [--ra file.mp4] [--da-duyet]
Cách làm: có hai nền cùng mẫu, một nền bảng đỏ, một nền cả bảng dát vàng. Chỗ nào có mực thì lấy nền vàng,
nên bóng, độ bóng kim loại, tay, tai, giấy vụn che trước đều đúng như dựng thật. du-lieu.npz cho biết mỗi điểm màn hình nằm ở đâu trên bảng.
Mã thoát: 0 xong, 2 nội dung không hợp lệ, 3 cần người duyệt (xem lại rồi thêm --da-duyet)."""
import argparse,json,os,re,subprocess,sys,time,unicodedata
from concurrent.futures import ThreadPoolExecutor
from collections import deque
from itertools import combinations
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
GOC=os.path.dirname(os.path.abspath(__file__)); KHO=os.path.join(GOC,'..','goi-ten'); PHONG=os.path.join(GOC,'phong','dela.ttf')
W,H=1080,1920; TW,TH=2010,1725; TL=.6                      # tấm vẽ ở 2010x1725, thu còn TL trước khi dán
TOIDA_TEN,TOIDA_CAU=24,28
# ---------- Kiểm nội dung
CHU=set(' !"%+,-./0123456789:?“”abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
 'àáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ'
 'ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬĐÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴ')
# Chỉ để gọi người xem lại, không phải danh sách đầy đủ
CAM='''địt đụ đéo đếch lồn cặc buồi đĩ điếm cave dâm hiếp nứng cứt đái chó ngu khốn đểu súc_vật óc_chó mất_dạy con_lợn thằng_chó mẹ_mày bố_mày cha_mày bà_mày
đm dm đmm dmm đcm dcm vcl vkl vl vãi clm clgt cc cl loz lìn cẹc đ!t d!t fuck shit bitch dick pussy sex porn nude nazi hitler
chết giết đâm_chết tự_tử tự_sát ma_túy cần_sa thuốc_lắc cờ_bạc cá_độ lô_đề nhà_cái phản_động khủng_bố chính_phủ đảng lật_đổ
mập béo_ú xấu_xí bệnh_hoạn tâm_thần bê_đê pê_đê ung_thư nợ_tiền đòi_nợ trả_nợ lừa_đảo'''.split()
def sach(s): return re.sub(r'\s+',' ',unicodedata.normalize('NFC',s or '').replace('‘',"'").replace('’',"'")).strip()
def kiem(ten,cau):
    loi,canh=[],[]
    for nhan,s,n in(('Tên',ten,TOIDA_TEN),('Câu',cau,TOIDA_CAU)):
        if not s: loi.append(f'{nhan} đang trống')
        if len(s)>n: loi.append(f'{nhan} dài {len(s)} ký tự, tối đa {n}')
        la=sorted({c for c in s if c not in CHU})
        if la: loi.append(f'{nhan} có ký tự không in được: '+' '.join(f'{c!r}' for c in la))
        if s and not any(c.isalnum() for c in s): loi.append(f'{nhan} không có chữ nào')
    ca=(ten+' | '+cau).lower(); tu=' '+' '.join(re.findall(r'[^\W_]+|[!]',ca))+' '; dinh=re.sub(r'[\s.,\-/!:]+','',ca)
    for c in CAM:
        c=c.replace('_',' ')
        if ' '+c+' ' in tu or ('!' in c and c in ca): canh.append(f'có từ "{c}"')
    for c in('địt','lồn','cặc','đụmá','đéo','fuck','vcl','đcm'):
        if c in dinh and not any(c in x for x in canh): canh.append(f'có thể đang lách từ "{c}"')
    if len(re.findall(r'\d',dinh))>=7: canh.append('giống số điện thoại hoặc số tài khoản')
    if re.search(r'https?:|www\.|\.(com|vn|net|org|shop|xyz)\b',ca): canh.append('giống đường dẫn')
    return loi,canh
# ---------- Vẽ chữ lên tấm trải phẳng
def _chia(tu,n):
    for c in combinations(range(1,len(tu)),n-1):
        k=(0,)+c+(len(tu),); yield [' '.join(tu[a:b]).replace(' \u200b','').lstrip('\u200b') for a,b in zip(k,k[1:])]
def _xep(ds,f,co):
    """Vị trí chân chữ từng dòng: xếp sát theo mực thật (dấu, chân chữ) nhưng không sát quá"""
    b=[f.getbbox(x,anchor='ls') for x in ds]; y=[0.]
    for p,q in zip(b,b[1:]): y.append(y[-1]+max(.90*co,p[3]-q[1]+.075*co))
    return y,b[0][1],y[-1]+b[-1][3]
def _vua(s,rong,cao,to,ndong,phat):
    """Cỡ chữ to nhất vừa khung, thử mọi cách xuống dòng; trả (cỡ, các dòng)"""
    tu=[]
    for x in s.split(' '):   # chữ viết liền quá dài thì cho phép bẻ dòng giữa chữ
        m=-(-len(x)//11) if len(x)>13 else 1; k=-(-len(x)//m); tu+=[('\u200b' if i else '')+x[i:i+k] for i in range(0,len(x),k)]
    tot=None; f0=ImageFont.truetype(PHONG,200)
    for n in range(1,min(ndong,len(tu))+1):
        for d in _chia(tu,n):
            _,a,b=_xep(d,f0,200); w=max(f0.getlength(x) for x in d); co=200*min(to/200,rong/w,cao/(b-a)); lech=(max(map(len,d))-min(map(len,d)))/max(map(len,d)); diem=co*(1-phat*(n-1))*(1-.10*lech)
            if tot is None or diem>tot[0]: tot=(diem,co,d)
    return int(tot[1]),tot[2]
def ve_tam(ten,cau):
    im=Image.new('L',(TW,TH),0); d=ImageDraw.Draw(im); X0,X1,Y0,Y1=150,TW-150,158,TH-158; khe=58
    cc,dc=_vua(cau,X1-X0-20,300,158,2,.24); fc=ImageFont.truetype(PHONG,cc); yc,a2,b2=_xep(dc,fc,cc)
    ct,dt=_vua(ten,X1-X0,Y1-Y0-(b2-a2)-2*khe,620,4,.07); ft=ImageFont.truetype(PHONG,ct); yt,a1,b1=_xep(dt,ft,ct)
    y=Y0+(Y1-Y0-(b1-a1)-(b2-a2)-2*khe)/2
    def viet(ds,f,ys,goc):
        for x,h in zip(ds,ys): q=f.getbbox(x,anchor='ls'); d.text((TW/2-(q[0]+q[2])/2,goc+h),x,font=f,fill=255,anchor='ls')
    viet(dt,ft,yt,y-a1); ym=y+(b1-a1)+khe
    for s in(-1,1): d.rounded_rectangle(sorted_box(TW/2+s*46,ym-4,TW/2+s*330,ym+4),4,fill=255); d.ellipse((TW/2+s*352-9,ym-9,TW/2+s*352+9,ym+9),fill=255)
    d.polygon([(TW/2,ym-22),(TW/2+22,ym),(TW/2,ym+22),(TW/2-22,ym)],fill=255)
    viet(dc,fc,yc,ym+khe-a2); return im
def sorted_box(a,b,c,d): return(min(a,c),b,max(a,c),d)
def lop_muc(ten,cau):
    """3 lớp: mực, bóng hắt quanh nét, gờ nổi (128 là phẳng)"""
    a=np.asarray(ve_tam(ten,cau),np.float32)/255; m=cv2.GaussianBlur(a,(0,0),6.5); gy=cv2.Sobel(m,cv2.CV_32F,0,1,ksize=5); gx=cv2.Sobel(m,cv2.CV_32F,1,0,ksize=5)
    go=np.clip((gx*.55+gy*.85)*.16,-1,1); bo=np.clip(cv2.GaussianBlur(np.roll(a,(13,8),(0,1)),(0,0),7)*1.0+cv2.GaussianBlur(a,(0,0),4)*.55,0,1)
    t=np.dstack([a*255,bo*255,128+127*go]); t=cv2.resize(t,None,fx=TL,fy=TL,interpolation=cv2.INTER_AREA); return np.clip(t,0,255).astype(np.uint8)
# ---------- Ghép một khung
class Bang:
    def __init__(s,ten,cau,kho=KHO):
        z=np.load(os.path.join(kho,'du-lieu.npz')); s.L=np.cumsum(z['L'],axis=0,dtype=np.int32).astype(np.float32)/1e4; s.tu=int(z['tu']); s.buoc=int(z['buoc']); s.cua=float(z['cua'])
        s.t=lop_muc(ten,cau); ys,xs=np.where(s.t[...,1]>6); s.h=(xs.min()/s.t.shape[1]-.01,xs.max()/s.t.shape[1]+.01,ys.min()/s.t.shape[0]-.01,ys.max()/s.t.shape[0]+.01)
    def _map(s,L,x0,y0,x1,y1):
        M=np.float32([[1/s.buoc,0,x0/s.buoc],[0,1/s.buoc,y0/s.buoc]]); m=cv2.warpAffine(L,M,(x1-x0,y1-y0),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        h,w=s.t.shape[:2]; return m*np.float32([w,h])-.5
    def khung(s,R,G,k):
        """R nền đỏ, G nền vàng (có thể ngắn hơn R vì đã cắt phần dưới), k số khung"""
        i=k-s.tu
        if i<0 or G is None: return R
        A,B_=s.L[i],s.L[min(i+1,len(s.L)-1)]; u,v=A[...,0],A[...,1]; q=(u>s.h[0])&(u<s.h[1])&(v>s.h[2])&(v<s.h[3]); q=cv2.dilate(q.astype(np.uint8),np.ones((3,3),np.uint8))
        if not q.any(): return R
        ys,xs=np.where(q); hh=G.shape[0]; x0,x1=max(0,xs.min()*s.buoc),min(W,(xs.max()+1)*s.buoc); y0,y1=max(0,ys.min()*s.buoc),min(hh,(ys.max()+1)*s.buoc)
        if x1<=x0 or y1<=y0: return R
        x0,x1,y0,y1=map(int,(x0,x1,y0,y1)); a,b=s._map(A,x0,y0,x1,y1),s._map(B_,x0,y0,x1,y1); di=float(np.abs(b-a).max())*s.cua; n=int(np.clip(np.ceil(di/1.6),4,20)); tong=np.zeros((y1-y0,x1-x0,3),np.uint16); bw=(a[-1,-1]-a[0,0])/np.float32([x1-x0,y1-y0])
        for j in range(n):   # cùng độ nhòe chuyển động và khử răng cưa với khung phụ của bản dựng
            f=(j+.5)/n*s.cua; le=np.float32([((j*.5+.25)%1-.5)*bw[0],((j*.382+.3)%1-.5)*bw[1]]); tong+=cv2.remap(s.t,a+(b-a)*f+le,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,128))
        t=tong.astype(np.float32)/n; mu=t[...,:1]/255; bo=t[...,1:2]/255; go=(t[...,2:]-128)/127
        r=R[y0:y1,x0:x1].astype(np.float32); g=G[y0:y1,x0:x1].astype(np.float32)
        lo=np.clip((g[...,1:2]-r[...,1:2]-14)/46,0,1)            # chỗ bảng lộ ra (vật che trước thì hai nền giống nhau)
        do=r*(1-.5*bo*lo); va=g*(1-go*.42*lo)+np.maximum(-go,0)*lo*np.float32([38,52,58])
        R=R.copy(); R[y0:y1,x0:x1]=np.clip(do+(va-do)*mu+.5,0,255).astype(np.uint8); return R
# ---------- Dấu xem thử: phủ cả khung, chéo, trôi chậm nên cắt hay xoá đều khó
class Dau:
    def __init__(s):
        w,h=1500,1100; im=Image.new('L',(w*2,h*2),0); vi=im.copy(); f=ImageFont.truetype(PHONG,84); d,e=ImageDraw.Draw(im),ImageDraw.Draw(vi)
        for j in range(8):
            for i in range(-1,4):
                x,y=i*750+(j%2)*375,j*275+60; d.text((x,y),'BẢN XEM THỬ',font=f,fill=255); e.text((x,y),'BẢN XEM THỬ',font=f,fill=255,stroke_width=5,stroke_fill=255)
        s.a=np.asarray(im,np.float32)/255; s.v=np.asarray(vi.filter(ImageFilter.GaussianBlur(2)),np.float32)/255
    def khung(s,R,k):
        g=np.deg2rad(-27); c,q=np.cos(g),np.sin(g); M=np.float32([[c,-q,k*.55],[q,c,900+k*.2]]); lay=lambda t:cv2.warpAffine(t,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_WRAP)[...,None]
        a,v=lay(s.a)*.40,lay(s.v)*.22; return np.clip(R*(1-v)*(1-a)+255*a,0,255).astype(np.uint8)
# ---------- Chạy cả phim
def doc(f,h,ss=0): return subprocess.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','bgr24','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc','-'],stdout=subprocess.PIPE,bufsize=W*h*3)
def lay(p,h):
    b=p.stdout.read(W*h*3); return np.frombuffer(b,np.uint8).reshape(h,W,3) if len(b)==W*h*3 else None
def ghep(ten,cau,ra,mau=False):
    t0=time.time(); tt=json.load(open(os.path.join(KHO,'nen.json'))); B=Bang(ten,cau); D=Dau() if mau else None; do,va=os.path.join(KHO,'nen-do.mp4'),os.path.join(KHO,'nen-vang.mp4'); hv=tt['cao_vang']; p,q=doc(do,H),doc(va,hv); cv2.setNumThreads(1)
    os.makedirs(os.path.dirname(os.path.abspath(ra)),exist_ok=True); tam=ra+'.tam.mp4'
    o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-i',do,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','faster','-crf','17','-maxrate','16M','-bufsize','32M','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-c:a','copy','-movflags','+faststart',tam],stdin=subprocess.PIPE)
    def lam(R,G,k): R=B.khung(R,G,k); return D.khung(R,k) if D else R
    ho=deque(); n=0
    with ThreadPoolExecutor(4) as ex:
        while True:
            R=lay(p,H)
            if R is None: break
            G=lay(q,hv) if n>=tt['tu_vang'] else None; ho.append(ex.submit(lam,R,G,n)); n+=1
            if len(ho)>10: o.stdin.write(ho.popleft().result().tobytes())
        for h in ho: o.stdin.write(h.result().tobytes())
    o.stdin.close()
    if o.wait() or n!=tt['khung']: sys.exit(f'Hỏng: ghép được {n} khung, cần {tt["khung"]}')
    os.replace(tam,ra); return time.time()-t0
def bo_dau(s): return re.sub(r'[^a-z0-9]+','-',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('đ','d')) if not unicodedata.combining(c))).strip('-')
if __name__=='__main__':
    A=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); A.add_argument('--ten',required=True); A.add_argument('--cau',required=True); A.add_argument('--mau',action='store_true',help='đóng dấu BẢN XEM THỬ'); A.add_argument('--ra'); A.add_argument('--da-duyet',action='store_true',help='người đã xem cảnh báo và đồng ý'); A.add_argument('--chi-kiem',action='store_true',help='chỉ kiểm nội dung')
    a=A.parse_args(); ten,cau=sach(a.ten),sach(a.cau); loi,canh=kiem(ten,cau)
    if loi: print('KHÔNG GHÉP: '+'; '.join(loi)); sys.exit(2)
    if canh and not a.da_duyet: print('CẦN NGƯỜI DUYỆT: '+'; '.join(canh)+'. Xem lại, ổn thì chạy lại với --da-duyet.'); sys.exit(3)
    if a.chi_kiem: print('Nội dung ổn'); sys.exit(0)
    ra=a.ra or os.path.join(KHO,'ra',bo_dau(ten)+('-mau' if a.mau else '')+'.mp4'); s=ghep(ten,cau,ra,a.mau); print(f'xong {ra}  {os.path.getsize(ra)/1e6:.1f} MB  {s:.1f} giây')
