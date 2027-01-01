#!/usr/bin/env python3
"""Ghép tên, logo, dòng sự kiện lên nền LED Gen Z. Chữ dựng 3D đúng một ảnh, phim nền dùng lại, mỗi đơn vài phút.
  python3 ghep-genz.py --mau-so 1 --ten "CÔNG TY CỔ PHẦN|SAO MAI" [--logo logo.png] [--dong "..."] [--mau] --ra file.mp4
--ten dùng dấu | để tách dòng nhỏ phía trên và tên riêng thật to. --anh S: chỉ xuất một ảnh ở giây S. --chu thư-mục: giữ lớp chữ để ghép lại."""
import argparse,base64,importlib.util,json,mimetypes,os,subprocess,sys,tempfile,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
G=os.path.dirname(os.path.abspath(__file__));sp=importlib.util.spec_from_file_location('gl',os.path.join(G,'ghep-led.py'));L=importlib.util.module_from_spec(sp);sp.loader.exec_module(L);W,H,N=1920,1080,360
P=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);A=P.add_argument;A('--mau-so',choices='123',default='1');A('--ten',required=True);A('--logo');A('--dong',default='TẤT NIÊN 2026 · XUÂN ĐINH MÙI 2027');A('--mau',action='store_true');A('--ra',default='led-ra.mp4');A('--anh',type=float);A('--nen');A('--chu');A('--crf',default='15');o=P.parse_args()
nen=o.nen or os.path.join(G,'..','led',f'nen-genz-{o.mau_so}.mp4')
for f in(nen,o.logo):
    if f and not os.path.exists(f):sys.exit('Không thấy file '+f)
T=o.chu or tempfile.mkdtemp();kh={'ten':o.ten.upper(),'dong':o.dong}
if o.logo:kh['logo']=f"data:{mimetypes.guess_type(o.logo)[0]};base64,"+base64.b64encode(open(o.logo,'rb').read()).decode()
if not os.path.exists(T+'/3/b000.png'):
    ps=[subprocess.Popen(['node',os.path.join(G,'dung-led.js'),f'{T}/{k}','--s','0'],env={**os.environ,'VAR':'led-gz'+o.mau_so,'LOP':str(k),'PHU':'32','TAB':'1','KHACH':json.dumps(kh)},stdout=subprocess.DEVNULL) for k in(2,3)]
    if any(p.wait() for p in ps):sys.exit('Dựng lớp chữ hỏng')
c=np.asarray(Image.open(T+'/2/b000.png').convert('RGB'),np.float32);a=np.asarray(Image.open(T+'/3/b000.png').convert('L'),np.float32)/255;a=np.clip((a-.01)/.98,0,1)**(1/1.5)
c[a<.004]=0;ys,xs=np.where(a>.02)
if len(ys)<5000:sys.exit('Lớp chữ trống')
x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();bong=np.clip(gf(np.roll(a,(10,0),(0,1)),13)*.55,0,.55)
if o.mau:mc,ma=L.dau_mau();mc=mc*255;ma=ma[...,None]
M=a[...,None];yy,xx=np.mgrid[:H,:W].astype(np.float32);U=(xx-x0+.45*(yy-y0))/(x1-x0);sang=(c.max(-1)>150)*a;tia=L.sao(70)[...,None]*np.array([255,250,235],np.float32);cho=[(x0+.02*(x1-x0),.30),(x0+.97*(x1-x0),.55),(x0+.5*(x1-x0),.33)]
doc=L.ong(nen,'rgb24',3);ra=None
if o.anh is None:ra=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf',o.crf,'-maxrate','40M','-bufsize','50M','-profile:v','high','-level','4.2','-g','30','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-an','-movflags','+faststart',o.ra],stdin=subprocess.PIPE)
k=0;R=slice(max(0,y0-50),min(H,y1+60))
while True:
    f=doc()
    if f is None:break
    if o.anh is not None and k!=round(o.anh*30):k+=1;continue
    f=f.astype(np.float32);q=f[R]*(1-bong[R][...,None]);q=q*(1-M[R])+c[R]*M[R]
    ph=(k/N*3)%1;u=U[R]-(-.3+2.0*min(1,ph/.5));q+=(sang[R]*np.exp(-(u/.05)**2))[...,None]*np.array([90,88,75],np.float32);f[R]=q
    for i,(sx,sy) in enumerate(cho):
        z=max(0,np.sin(np.pi*min(1,((k/N*4+i/3)%1)/.45)))**2;cy,cx=int(y0+sy*(y1-y0)),int(sx)
        if z>.01 and 70<=cx<W-71 and 70<=cy<H-71:f[cy-70:cy+71,cx-70:cx+71]+=tia*z
    if o.mau:f=f*(1-ma)+mc
    f=np.clip(f+.5,0,255).astype(np.uint8)
    if ra is None:Image.fromarray(f).save(o.ra);print('ảnh xong');sys.exit()
    ra.stdin.write(f.tobytes());k+=1
if ra is None:sys.exit('Không có khung đó')
ra.stdin.close()
if ra.wait() or k!=N:sys.exit(f'HỎNG: {k} khung, cần {N}')
print(f'Xong {o.ra}: {k} khung, {os.path.getsize(o.ra)/1e6:.1f} MB')
