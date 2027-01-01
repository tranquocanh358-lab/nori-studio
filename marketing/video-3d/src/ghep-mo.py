#!/usr/bin/env python3
"""Ghép đoạn mở đầu "2027 đá văng 2026" với phim lặp đã có tên khách (ghep-genz.py), tuỳ chọn thêm nhạc.
  python3 ghep-mo.py --mo <thư mục khung 00000.png hoặc mo-dau.mp4> --lap <phim lặp 12 giây> [--vong 4] [--nhac nhac.wav] --ra file.mp4
Khung cuối của đoạn mở nối liền khung đầu phim lặp. --vong 0: chỉ xuất đoạn mở đầu để khách chạy một lần rồi chuyển sang phim lặp."""
import argparse,os,subprocess,sys,numpy as np
from PIL import Image
P=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);A=P.add_argument;A('--mo',required=True);A('--lap',required=True);A('--vong',type=int,default=4);A('--nhac');A('--mau',action='store_true',help='in dấu chìm lên đoạn mở; phim lặp phải là bản --mau');A('--ra',required=True);A('--crf',default='16');o=P.parse_args()
W,H,NM,NL=1920,1080,216,360
em=lambda k:(lambda k:k*k*(3-2*k))(min(1,max(0,k)))
def mep(t):k=em((t-3.55)/3.35);return 1-min(1,max(0,k+.040*np.sin(k*2*np.pi*3)))   # trùng MEP trong led-mo.js
def nguon(f,loop=0):return subprocess.Popen(['ffmpeg','-v','error',*(['-stream_loop',str(loop)] if loop else []),*(['-framerate','30','-i',f+'/%05d.png'] if os.path.isdir(f) else ['-i',f]),'-vf',f'scale={W}:{H}:in_color_matrix=bt709:out_range=pc','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
def doc(p):b=p.stdout.read(W*H*3);return np.frombuffer(b,np.uint8).reshape(H,W,3) if len(b)==W*H*3 else None
if o.mau:
    import importlib.util;sp=importlib.util.spec_from_file_location('gl',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ghep-led.py'));G=importlib.util.module_from_spec(sp);sp.loader.exec_module(G);mc,ma=G.dau_mau();mc=mc*255;ma=ma[...,None]
# thanh vàng ở mép tấm, có vệt sáng, và bóng đổ phía trước
BW=34;x=np.linspace(-1,1,BW);sang=(.42+.58*np.sqrt(1-x*x*.96))+.55*np.exp(-((x+.35)/.16)**2);TH=np.clip(np.array([255,186,52])[None]*sang[:,None],0,255);TH=np.repeat(TH[None],H,0);TH*=(1+.06*np.sin(np.arange(H)/H*np.pi*26))[:,None,None]
BG=150;BO=.50*(np.arange(BG)/BG)**2.2
ra=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-',*(['-i',o.nhac] if o.nhac else []),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf',o.crf,'-maxrate','40M','-bufsize','50M','-profile:v','high','-level','4.2','-g','30','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',*(['-c:a','aac','-b:a','256k','-shortest'] if o.nhac else ['-an']),'-movflags','+faststart',o.ra],stdin=subprocess.PIPE)
# phim lặp chạy sẵn từ khung (k-216) để lúc tấm phủ kín là đúng khung 0
lap=nguon(o.lap);cuoi=[]
k=0
while True:
    f=doc(lap)
    if f is None:break
    if k>=NL-NM:cuoi.append(f.copy())
    k+=1
if k!=NL:sys.exit(f'Phim lặp có {k} khung, cần {NL}')
mo=nguon(o.mo)
for k in range(NM):
    f=doc(mo)
    if f is None:sys.exit(f'Đoạn mở chỉ có {k} khung, cần {NM}')
    if o.mau:f=np.clip(f*(1-ma)+mc+.5,0,255).astype(np.uint8)
    X=mep(k/30+.15+.5/60)*(W+BW+6)-BW-4;i=int(np.floor(X))
    if i<W:
        g=f.astype(np.float32);fr=X-i
        a,b=max(0,i-BG),max(0,min(W,i))
        if b>a:g[:,a:b]*=1-BO[BG-(b-a) if a==0 else 0:][:b-a][None,:,None] if a else 1-BO[BG-(i-0):][:b-a][None,:,None]
        s=i+BW;x0=max(0,s)
        # tấm đứng yên tương đối với thanh: trượt cả ảnh
        if x0<W:g[:,x0:]=cuoi[k][:,x0-s if s>=0 else 0:][:,:W-x0]
        c0,c1=max(0,i),min(W,i+BW)
        if c1>c0:g[:,c0:c1]=TH[:,c0-i:c1-i]
        f=np.clip(g+.5,0,255).astype(np.uint8)
    if k==NM-1:f=cuoi[-1]
    ra.stdin.write(f.tobytes())
n=NM
if o.vong:
    p=nguon(o.lap,o.vong-1)
    while True:
        f=doc(p)
        if f is None:break
        ra.stdin.write(f.tobytes());n+=1
ra.stdin.close()
if ra.wait() or n!=NM+NL*o.vong:sys.exit(f'HỎNG: {n} khung')
print(f'Xong {o.ra}: {n/30:.1f} giây, {os.path.getsize(o.ra)/1e6:.1f} MB')
