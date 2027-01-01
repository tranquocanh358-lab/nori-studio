#!/usr/bin/env python3
"""Ghép tên công ty và logo lên nền LED tất niên. Không dựng lại 3D, mỗi đơn chừng một phút.

  python3 ghep-led.py --ten "CÔNG TY MẪU ABC" [--logo logo.png] [--dong "..."] [--mau] [--ra file.mp4]

--ten    tên khách, tự in hoa và tự xuống dòng (tối đa 2 dòng); muốn tự ngắt thì gõ dấu | giữa hai dòng
--logo   ảnh logo, tốt nhất PNG nền trong; logo tối màu tự được đặt trên tấm nền kem viền vàng (--nen-logo co|khong để ép)
--dong   dòng dưới tên, mặc định "TẤT NIÊN 2026 · CHÀO XUÂN ĐINH MÙI 2027"
--mau    thêm dấu BẢN XEM THỬ
--giu-chu  giữ nguyên chữ hoa chữ thường của tên
--ti-le 16:9|2:1|4:3  cỡ màn của khách (chỉ với --kieu sang): 2:1 cho màn 6x3 mét, ra 1920x960; 4:3 cho màn 4x3 mét, ra 1440x1080
--anh S  chỉ xuất một ảnh tại giây S để xem nhanh
"""
import argparse,os,re,subprocess,sys,time,unicodedata
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
G=os.path.dirname(os.path.abspath(__file__));LED=os.path.join(G,'..','led');W,H,FPS,N=1920,1080,30,360
TAM,RONG=922,972                        # tâm và bề rộng tối đa của khối chữ, nằm lọt trong cổng vàng, chừa tai Bé Dê
TREN,DUOI=142,772                        # khoảng cao cho phép; dưới 80% là chỗ người dẫn chương trình đứng
F1,F2=os.path.join(G,'phong/bevietnam-900.ttf'),os.path.join(G,'phong/barlow-cond-800.ttf')
_f={}
def phong(f,s):
    k=(f,int(s));_f.setdefault(k,None)
    if _f[k] is None:_f[k]=ImageFont.truetype(f,int(s))
    return _f[k]
def dai(t,f,s,g=0):return phong(f,200).getlength(t)*s/200+g*s*max(0,len(t)-1)
def vua(t,f,toi,rong,g=0):return min(toi,rong/max(1e-6,dai(t,f,1,g)))
DAU=re.compile(r'^(CÔNG TY (?:CỔ PHẦN|CP|TNHH MỘT THÀNH VIÊN|TNHH MTV|TNHH)|CÔNG TY|TẬP ĐOÀN|TỔNG CÔNG TY|DOANH NGHIỆP TƯ NHÂN|HỢP TÁC XÃ|NGÂN HÀNG|XƯỞNG MAY|XƯỞNG|CỬA HÀNG|NHÀ HÀNG|KHÁCH SẠN|TRƯỜNG)\s+(.+)$')
def chia(ten,logo):
    """trả về [(dòng, cỡ, phông)] tối đa 2 dòng, ưu tiên tên riêng thật to"""
    if '|' in ten:
        a=[x.strip() for x in ten.split('|') if x.strip()][:2]
        s=min(vua(x,F1,150,RONG) for x in a);return [(x,s,F1) for x in a]
    c1=vua(ten,F1,168,RONG)
    if c1>=128:return [(ten,c1,F1)]
    cao=132 if logo else 150;ra=[(c1*.92,[(ten,c1,F1)])]
    w=ten.split()
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]);s=min(vua(a,F1,cao,RONG),vua(b,F1,cao,RONG));le=abs(dai(a,F1,1)-dai(b,F1,1))/max(dai(a,F1,1),dai(b,F1,1))
        ra.append((s-6*le,[(a,s,F1),(b,s,F1)]))
    m=DAU.match(ten.upper())
    if m:
        k=len(m.group(1));a,b=ten[:k],ten[k:].strip();s=vua(b,F1,cao*1.3,RONG);sa=min(vua(a,F1,s*.62,RONG*.8,.04),84)
        ra.append((s*1.02,[(a,sa,F1),(b,s,F1)]))
    d,kq=max(ra,key=lambda x:x[0])
    if min(x[1] for x in kq)<70 and not m:                       # tên quá dài: đổi sang phông hẹp cho chữ cao hơn
        kq=max(([(' '.join(w[:i]),0,F2),(' '.join(w[i:]),0,F2)] for i in range(1,len(w))),key=lambda q:min(vua(x[0],F2,130,RONG,.015) for x in q));s=min(vua(x[0],F2,130,RONG,.015) for x in kq);kq=[(x[0],s,F2) for x in kq]
    if m and kq[-1][1]<78:                                        # tên riêng vẫn dài sau khi tách "CÔNG TY ..."
        q=max(([' '.join(w[:i]),' '.join(w[i:])] for i in range(1,len(w))),key=lambda q:min(vua(x,F2,130,RONG,.015) for x in q));s=min(vua(x,F2,130,RONG,.015) for x in q);kq=[(x,s,F2) for x in q]
    return kq
def cao_dong(ds):
    """từ đáy dòng trên tới chân chữ dòng này, tính theo dấu thật (Ẫ cao hơn A nhiều) nên hai dòng không chạm nhau"""
    ra=[];duoi=0
    for t,s,f in ds:
        b=phong(f,200).getbbox(t,anchor='ls');ra.append(-b[1]*s/200+duoi);duoi=max(0,b[3])*s/200+s*.10+10
    return ra
SS=2
def tam():return Image.new('L',(W*SS,H*SS),0)
def viet(im,t,f,s,x,y,g=0):
    """viết chữ hoa tại chân chữ y, canh giữa x; g là giãn chữ theo tỉ lệ cỡ"""
    d=ImageDraw.Draw(im);q=phong(f,round(s*SS))
    if not g:d.text((x*SS,y*SS),t,font=q,fill=255,anchor='ms');return
    X=x*SS-dai(t,f,s*SS,g)/2
    for i,c in enumerate(t):d.text((X,y*SS),c,font=q,fill=255,anchor='ls');X+=dai(t[:i+1],f,s*SS)-dai(t[:i],f,s*SS)+g*s*SS
def thu(a):return a.reshape(H,SS,W,SS,-1).mean((1,3)).squeeze() if a.ndim==3 else a.reshape(H,SS,W,SS).mean((1,3))
MAU=np.array([[.00,.33,.12,.03],[.16,.62,.31,.07],[.34,.93,.62,.20],[.47,1.0,.86,.50],[.53,.80,.47,.13],[.62,.97,.72,.29],[.80,1.0,.93,.66],[1.0,1.0,.99,.90]],np.float32)
def vang(v):
    v=np.clip(v,0,1);return np.stack([np.interp(v,MAU[:,0],MAU[:,i]) for i in(1,2,3)],-1).astype(np.float32)
class Lop:                                 # lớp tĩnh: màu đã nhân độ phủ, cộng độ phủ
    def __init__(s):s.c=np.zeros((H,W,3),np.float32);s.a=np.zeros((H,W),np.float32)
    def phu(s,c,a):a=a[...,None];s.c=s.c*(1-a)+np.asarray(c,np.float32)*a;s.a=s.a*(1-a[...,0])+a[...,0]
def khoi(L,im,hang,vat,day):
    """chữ vàng khối: im mặt nạ to gấp SS, hang=[(đỉnh chữ, chân chữ)] để tô chuyển sắc theo từng dòng"""
    M=np.asarray(im,np.float32)/255;b=max(2,vat*SS);D=np.minimum(edt(M>.5),b)/b;h=gf(np.sin(D*np.pi/2)*b*.9,1.1);gy,gx=np.gradient(h);nz=1/np.sqrt(gx*gx+gy*gy+1);nx,ny=-gx*nz,-gy*nz
    y=np.arange(H*SS,dtype=np.float32)/SS;t=np.zeros_like(y);v0=np.full_like(y,.8)
    for i,(a,c) in enumerate(hang):
        lo=-1e9 if i==0 else (hang[i-1][1]+a)/2-10;m=y>=lo;v0[m]=np.interp((y[m]-a)/(c-a),[0,.42,.52,.60,1],[.93,.72,.56,.63,.80])
    v=v0[:,None]*(nz**3)+(1-nz**3)*np.clip(.5-.62*ny-.22*nx,0,1);F=vang(v)*M[...,None]
    m=thu(M);c=thu(F)/np.maximum(m,1e-3)[...,None]
    # bóng, viền, thành khối
    d=int(round(day));than=m.copy()
    for k in range(1,d+1):than=np.maximum(than,np.roll(m,(k,int(k*.0)),(0,1)))
    vien=np.clip(3.2-edt(than<.5),0,1)
    L.phu([.03,.0,.008],np.clip(gf(np.roll(than,int(d*1.3),0),d*1.5+7)*.95,0,.85));L.phu([.13,.008,.02],np.maximum(vien,than))
    for k in range(d,0,-1):
        q=k/d;L.phu([.62-.40*q,.28-.215*q,.06-.045*q],np.roll(m,k,0))
    L.phu(np.clip(c,0,1),m);return m,thu(nx),thu(ny)
def hoa(im,x,y,r):
    d=ImageDraw.Draw(im);s=SS
    for i in range(5):
        a=-np.pi/2+i*2*np.pi/5;p=[]
        for u in np.linspace(0,1,40):
            t=u*2*np.pi;rx,ry=r*.36*np.sin(t),r*.66-r*.36*np.cos(t)*1.05;p.append(((x+ry*np.cos(a)-rx*np.sin(a))*s,(y+ry*np.sin(a)+rx*np.cos(a))*s))
        d.polygon(p,fill=255)
    d.ellipse([(x-r*.30)*s,(y-r*.30)*s,(x+r*.30)*s,(y+r*.30)*s],fill=0);d.ellipse([(x-r*.18)*s,(y-r*.18)*s,(x+r*.18)*s,(y+r*.18)*s],fill=255)
def thoi(im,x,y,r):ImageDraw.Draw(im).polygon([(x*SS,(y-r)*SS),((x+r)*SS,y*SS),(x*SS,(y+r)*SS),((x-r)*SS,y*SS)],fill=255)
def vach(im,x0,x1,y,d0,d1):ImageDraw.Draw(im).polygon([(x0*SS,(y-d0/2)*SS),(x1*SS,(y-d1/2)*SS),(x1*SS,(y+d1/2)*SS),(x0*SS,(y+d0/2)*SS)],fill=255)
def doc_logo(f,ep):
    """cắt lề, xét có cần tấm nền không. Trả về ảnh RGBA, có tấm nền?, màu tấm"""
    im=Image.open(f).convert('RGBA');a=np.asarray(im,np.float32);al=a[...,3]/255;goc=np.array([a[0,0],a[0,-1],a[-1,0],a[-1,-1]]);mt=[255,248,232]
    if al.mean()>.985 and goc[:,:3].std(0).max()<12:             # ảnh vuông có nền trơn: dùng luôn màu nền đó làm tấm
        mt=goc[:,:3].mean(0);khac=np.abs(a[...,:3]-mt).max(-1)>18;al=khac.astype(np.float32);can=True
    else:
        rgb=a[...,:3]/255;l=(np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4)*[.2126,.7152,.0722]).sum(-1);ss=(l+.05)/(.028+.05);p=al>.5;can=bool(p.any() and (ss[p]<2.6).mean()>.12)
    ys,xs=np.where(al>.05)
    if len(ys)==0:sys.exit('Logo trống, kiểm lại file.')
    im=im.crop((int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1))
    if min(im.size)<120:print('Cảnh báo: logo nhỏ, lên màn lớn sẽ mờ. Nên xin bản to hơn.')
    if ep:can=ep=='co'
    return im,can,np.asarray(mt,np.float32)/255
def bo_cuc(o):
    L=Lop();im=tam();ten=unicodedata.normalize('NFC',' '.join(o.ten.split()));ten=ten if o.giu_chu else ten.upper();dong=unicodedata.normalize('NFC',o.dong.strip())
    ds=chia(ten,o.logo);CAP={F1:.70,F2:.70};                      # chiều cao chữ hoa
    la=doc_logo(o.logo,o.nen_logo) if o.logo else None
    g=.012;q=[dong];s2=vua(dong,F2,62,RONG*.97,g)
    if s2<46:
        w=dong.split(' · ') if ' · ' in dong else dong.split();j=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(' '.join(w[i:])))) if len(w)>1 else 0
        if j:n=' · ' if ' · ' in dong else ' ';q=[n.join(w[:j]),n.join(w[j:])];s2=min(vua(x,F2,58,RONG*.97,g) for x in q)
    # chiều cao từng phần
    hl=0
    if la:
        lw,lh=la[0].size;pad=22 if la[1] else 0;k=min((172-pad*2)/lh,(520-pad*2)/lw)
        if lw/lh<1.25:k=min((190-pad*2)/lh,(520-pad*2)/lw)
        lw,lh=lw*k,lh*k;hl=lh+pad*2
    dau=hl if la else 92;k1=26 if la else 24;hd=cao_dong(ds);gd=0;k2=max(50,phong(ds[-1][2],200).getbbox(ds[-1][0],anchor='ls')[3]*ds[-1][1]/200+48);hr=22;k3=30;h2=s2*(.70+.24)*len(q)+14*(len(q)-1)
    tong=dau+k1+sum(hd)+gd*(len(ds)-1)+k2+hr+k3+h2-s2*.24
    if tong>DUOI-TREN:
        z=max(.62,1-(tong-(DUOI-TREN))/(sum(hd)+1));ds=[(t,s*z,f) for t,s,f in ds];hd=[x*z for x in hd];tong=dau+k1+sum(hd)+gd*(len(ds)-1)+k2+hr+k3+h2-s2*.24
    y=TREN+(DUOI-TREN-tong)*.48
    if la:
        anh,can,mt=la;x0,y0=TAM-lw/2,y+pad
        if can:
            r=30;b=Image.new('L',(W*SS,H*SS),0);ImageDraw.Draw(b).rounded_rectangle([(x0-pad-8)*SS,(y0-pad)*SS,(x0+lw+pad+8)*SS,(y0+lh+pad)*SS],r*SS,fill=255);b=thu(np.asarray(b,np.float32)/255);trong=np.clip(edt(b>.5)-6,0,1)
            L.phu([.03,0,.01],np.clip(gf(np.roll(b,9,0),12)*.8,0,.8));yy=np.linspace(0,1,H,dtype=np.float32)[:,None]*np.ones((1,W),np.float32);L.phu(vang(.30+.14*np.cos((yy*H-y)/max(1,hl)*6.28)),b);L.phu(mt,trong)
        r=anh.convert('RGBa').resize((max(1,round(lw)),max(1,round(lh))),Image.LANCZOS);r=np.asarray(r,np.float32)/255;X,Y=round(x0),round(y0);A=np.zeros((H,W),np.float32);C=np.zeros((H,W,3),np.float32);hh,ww=r.shape[:2];A[Y:Y+hh,X:X+ww]=r[...,3];C[Y:Y+hh,X:X+ww]=r[...,:3]
        if not can:L.phu([.03,0,.01],np.clip(gf(np.roll(A,6,0),9)*.8,0,.8))
        L.c=L.c*(1-A[...,None])+C;L.a=L.a*(1-A)+A
    else:
        yc=y+46;hoa(im,TAM,yc,46);[hoa(im,TAM+e*92,yc+12,24) for e in(-1,1)]
        for e in(-1,1):vach(im,TAM+e*132,TAM+e*330,yc+12,5,1.2);thoi(im,TAM+e*132,yc+12,7)
    y+=dau+k1;hang=[(yc-40,yc+40)] if not la else []
    for (t,s,f),h in zip(ds,hd):
        y+=h;viet(im,t,f,s,TAM,y,0 if s>90 or f==F2 and s>90 else (.04 if f==F1 else .012));hang.append((y-CAP[f]*s,y));y+=gd
    y+=k2-gd;yr=y+hr/2;co=max(s for _,s,_ in ds);thoi(im,TAM,yr,11)
    for e in(-1,1):vach(im,TAM+e*34,TAM+e*RONG*.44,yr,4.5,1.2);thoi(im,TAM+e*34,yr,6)
    hang.append((yr-6,yr+12));y+=hr+k3
    # quầng tối nhẹ sau cả khối chữ để đứng xa vẫn đọc rõ
    tm=Image.new('L',(W,H),0);ImageDraw.Draw(tm).rounded_rectangle([TAM-RONG*.44,TREN+40,TAM+RONG*.44,DUOI-30],150,fill=255);L2=Lop();L2.phu([.10,0,.016],gf(np.asarray(tm,np.float32)/255,95)*.42)
    m,nx,ny=khoi(L,im,hang,co*.036,max(6,co*.075))
    d=tam()
    for t in q:y+=s2*.70;viet(d,t,F2,s2,TAM,y,g);y+=s2*.24+14
    d=thu(np.asarray(d,np.float32)/255);L.phu([.05,0,.012],np.clip(gf(np.roll(d,4,0),6)*1.3,0,.9));L.phu([.12,.005,.02],np.clip(3.5-edt(d<.5),0,1)*(d<.99));L.phu([1.0,.955,.80],d)
    # gộp quầng tối xuống dưới
    c=L2.c*(1-L.a[...,None])+L.c;a=L2.a*(1-L.a)+L.a;return c,a,m,nx,ny,d,ds
def dau_mau():
    im=Image.new('L',(2600,2600),0);d=ImageDraw.Draw(im);f=phong(F2,92)
    for i,y in enumerate(range(100,2600,330)):
        for x in range(-300+(i%2)*380,2700,760):d.text((x,y),'BẢN XEM THỬ',font=f,fill=255,anchor='ms')
    im=im.rotate(20,Image.BICUBIC).crop((340,760,340+W,760+H));a=np.asarray(im,np.float32)/255;t=Image.new('L',(W,H),0);e=ImageDraw.Draw(t);e.text((W/2,1034),'BẢN XEM THỬ · BẢN CHÍNH KHÔNG CÓ DẤU NÀY',font=phong(F2,40),fill=255,anchor='ms');t=np.asarray(t,np.float32)/255
    vien=np.clip(gf(a,2)*1.4,0,1)*.16;L=Lop();L.phu([0,0,0],vien);L.phu([1,1,1],a*.24);L.phu([0,0,0],np.clip(gf(t,3)*1.5,0,.6));L.phu([1,1,1],t*.9);return L.c,L.a
def sao(r):
    y,x=np.mgrid[-r:r+1,-r:r+1].astype(np.float32)/r;q=np.hypot(x,y);s=np.exp(-np.abs(x)*26)*np.exp(-np.abs(y)*4.2)+np.exp(-np.abs(y)*26)*np.exp(-np.abs(x)*4.2)+np.exp(-q*q*60);return s*np.clip(1-q,0,1)
def ong(f,dang,cn):
    w=W
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc','-pix_fmt',dang,'-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=w*H*cn)
    def doc():
        b=p.stdout.read(w*H*cn);return np.frombuffer(b,np.uint8).reshape((H,w,3) if cn==3 else (H,w)) if len(b)==w*H*cn else None
    return doc
def main():
    global TAM,RONG,W
    P=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);A=P.add_argument;A('--ti-le',choices=['16:9','2:1','4:3'],default='16:9');A('--ten',required=True);A('--logo');A('--nen-logo',choices=['co','khong']);A('--dong',default='TẤT NIÊN 2026 · CHÀO XUÂN ĐINH MÙI 2027');A('--mau',action='store_true');A('--giu-chu',action='store_true');A('--ra',default='led-ra.mp4');A('--anh',type=float);A('--kieu',choices=['de','sang'],default='de',help='de: có Bé Dê; sang: bình mai hai bên, không nhân vật');A('--nen');A('--mat-na');A('--crf',default='13');o=P.parse_args();t0=time.time()
    # đổi cỡ màn: giữ nguyên hai bên (bình mai, cột vàng), chỉ giãn hoặc dồn khoảng rèm đỏ ở giữa; cot[x] là cột ảnh gốc của cột x
    cot=None;W0=W
    if o.ti_le!='16:9':
        if o.kieu!='sang':sys.exit('Cỡ 2:1 và 4:3 mới có cho --kieu sang.')
        W,bo,a0=(2160,0,620) if o.ti_le=='2:1' else (1440,80,600)
        y=np.array([0,a0-bo,W-(a0-bo),W],np.float64);z=np.array([bo,a0,W0-a0,W0-bo],np.float64);cot=np.interp(np.arange(W)+.5,y,z);k_=np.hanning(161);k_/=k_.sum()
        cot=np.convolve(np.pad(cot,80,mode='reflect',reflect_type='odd'),k_,'valid')-.5
    if o.kieu=='sang':TAM,RONG=W//2,{'16:9':900,'2:1':1130,'4:3':650}[o.ti_le]                # bình hoa hai bên, chữ hẹp hơn một chút
    o.nen=o.nen or os.path.join(LED,'nen-sang.mp4' if o.kieu=='sang' else 'nen-tat-nien.mp4')
    if o.kieu=='de':o.mat_na=o.mat_na or os.path.join(LED,'mat-na-be-de.mp4')
    for f in(o.nen,o.mat_na,o.logo):
        if f and not os.path.exists(f):sys.exit('Không thấy file '+f)
    if not o.ten.strip():sys.exit('Tên đang trống.')
    ft,trong=ImageFont.truetype(F1,60),None;trong=bytes(ft.getmask('\uffff'));x=[c for c in dict.fromkeys(o.ten.upper()+o.dong) if c not in ' |' and bytes(ft.getmask(c))==trong]
    if x:sys.exit('Phông không có ký tự: '+' '.join(x))
    c,a,m,nx,ny,d,ds=bo_cuc(o)
    if o.mau:mc,ma=dau_mau();mc=mc*255
    ys,xs=np.where(a>.002);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;S=np.s_[y0:y1,x0:x1];c,a,m,nx,ny,d=[q[S]*(255 if q is c else 1) for q in(c,a,m,nx,ny,d)]
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);U=(xx-(TAM-RONG/2)+.42*(yy-TREN))/RONG;canh=np.clip(np.hypot(nx,ny)*1.6,0,1);chu=(m*(.36+.64*canh))[...,None]*np.array([255,238,190],np.float32);chu2=(d*.0)[...,None]
    # chấm lóe trên các góc chữ, lóe đúng lúc vệt sáng chạy ngang
    r=np.random.default_rng(len(o.ten)*7+3);py,px=np.where((m>.6)&(canh>.75)&(ny<-.25));ch=[]
    for _ in range(4000):
        if len(ch)>=7 or not len(py):break
        i=r.integers(len(py));q=(int(py[i]),int(px[i]))
        if all(abs(q[1]-w[1])>110 for w in ch):ch.append(q)
    w_=W;W=W0;doc,docm=ong(o.nen,'rgb24',3),ong(o.mat_na,'gray',1) if o.mat_na else (lambda z=np.zeros((H,w_),np.uint8):z);W=w_;R=54;ngs=sao(R)[...,None]*np.array([255,240,205],np.float32);ra=None
    if o.anh is None:ra=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf',('scale=1920:960:flags=lanczos:' if o.ti_le=='2:1' else 'scale=')+'out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium',*(['-tune','grain'] if o.kieu=='sang' else []),'-crf',o.crf,'-maxrate','45M','-bufsize','60M','-profile:v','high','-level','4.2','-g','30','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-an','-movflags','+faststart',o.ra],stdin=subprocess.PIPE)
    k=0
    while True:
        f,g=doc(),docm()
        if f is None or g is None:break
        if o.anh is not None and k!=int(round(o.anh*FPS)):k+=1;continue
        if cot is not None:
            i0=np.clip(np.floor(cot).astype(int),0,W0-2);t_=np.clip(cot-i0,0,1).astype(np.float32)[None,:,None];f=(f[:,i0]*(1-t_)+f[:,i0+1]*t_+.5).astype(np.uint8)
        f=f.copy();ho=1-g[S].astype(np.float32)[...,None]/255;q=f[S].astype(np.float32);e=np.zeros_like(q)
        # hai vệt sáng mỗi vòng 12 giây, bắt đầu và kết thúc ngoài chữ nên khớp mối nối
        ph=(k/N*2)%1;v=-.35+2.1*min(1,ph/.62);u=U-v;e+=chu*(np.exp(-(u/.055)**2)*.95+np.exp(-((u+.10)/.022)**2)*.45)[...,None]
        # ánh vàng trên cạnh vát đảo rất chậm
        w=2*np.pi*k/N;e+=(m*np.clip(nx*np.cos(w)*.8+ny*(-.5+.3*np.sin(w)),0,1)**2)[...,None]*np.array([95,72,30],np.float32)
        for i,(sy,sx) in enumerate(ch):
            uu=(v-float(U[sy,sx]))/.16;z=np.exp(-((uu-.15)*2.6)**2)
            if z>.02:
                a0,a1,b0,b1=max(0,sy-R),min(q.shape[0],sy+R+1),max(0,sx-R),min(q.shape[1],sx+R+1);e[a0:a1,b0:b1]+=ngs[a0-sy+R:a1-sy+R,b0-sx+R:b1-sx+R]*z*.9
        q=q*(1-a[...,None]*ho)+c*ho;q+=e*ho*(1-np.clip(q,0,255)/255*.55);f[S]=np.clip(q+.5,0,255).astype(np.uint8)
        if o.mau:f=np.clip(f*(1-ma[...,None])+mc+.5,0,255).astype(np.uint8)
        if o.anh is not None:
            Image.fromarray(f).save(o.ra if not o.ra.endswith('.mp4') else o.ra[:-4]+'.png');print('ảnh xong');return
        ra.stdin.write(f.tobytes());k+=1
    ra.stdin.close()
    if ra.wait() or k!=N:sys.exit(f'HỎNG: ghép được {k} khung, cần {N}')
    print('Dòng tên:',' / '.join(f'{t} ({s:.0f})' for t,s,_ in ds));print(f'Xong {o.ra}: {k} khung, {os.path.getsize(o.ra)/1e6:.1f} MB, {time.time()-t0:.1f} giây')
if __name__=='__main__':main()
