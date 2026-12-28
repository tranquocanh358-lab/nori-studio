# python3 in-anh.py <ra.f32> <rộng> <cao> <màu nền trang #hex hoặc -> <ảnh ra> [nền.f32 rộng cao]   khử hạt, khớp nền ảnh với nền trang, chỉnh sáng
import sys,numpy as np
from PIL import Image
import os;sys.path.append(os.environ['TAM']+'/pk');import pyoidn
def doc(f,w,h):
    a=np.fromfile(f,np.float32).reshape(h,w,9);c,al,n=(np.ascontiguousarray(a[...,i:i+3]) for i in(0,3,6))
    return pyoidn.denoise(c,albedo=np.clip(al,0,1),normal=n,hdr=True) if 1 else c
f,w,h,nen,ra=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5];C=doc(f,w,h)
K=.72
cong=lambda x:np.where(x<K,x,K+(1-K)*(1-np.exp(-(np.maximum(x,K)-K)/(1-K))))
nguoc=lambda y:np.where(y<K,y,K-(1-K)*np.log(np.maximum(1e-4,1-(np.maximum(y,K)-K)/(1-K))))
_x=np.concatenate([np.linspace(0,2,4001),np.linspace(2.01,40,2000)]);_g=_x*(1-.30*np.clip(1-_x,0,1)**1.6)  # đậm vùng tối, vùng sáng giữ nguyên
_y=cong(_g);cong=lambda x:np.interp(x,_x,_y);nguoc=lambda y:np.interp(y,_y,_x)
lin=lambda s:np.where(s<=.04045,s/12.92,((s+.055)/1.055)**2.4);srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.maximum(x,1e-9)**(1/2.4)-.055)
if len(sys.argv)>6:
    w2,h2=int(sys.argv[7]),int(sys.argv[8]);L=doc(sys.argv[6],w2,h2);L=np.stack([np.asarray(Image.fromarray(L[...,i]).resize((w,h),Image.BICUBIC)) for i in range(3)],-1)
    p=lin(np.array([int(nen[i:i+2],16)/255 for i in(1,3,5)]));G=nguoc(p)/L;Y=(G*L).sum(-1,keepdims=True)/L.sum(-1,keepdims=True)
    A=np.fromfile(f,np.float32).reshape(h,w,9);la=np.clip(1-np.abs(A[...,3:6]-p).max(-1)*6,0,1)*np.clip((A[...,7]-.9)*10,0,1);la=la[...,None]  # phần điểm ảnh là mặt nền
    C=C*(G*la+Y*(1-la));print('sáng chung',Y.mean().round(3),'bù màu nền',(G/Y).mean((0,1)).round(3))
if len(sys.argv)<=6:C=np.maximum(C-.013,0)*1.12  # ảnh cận cảnh: bớt lớp sương sáng trên giấy
S=srgb(cong(np.maximum(C,0)))
if len(sys.argv)>6: # mặt nền tan dần về đúng màu trang ở sát mép, vật thì giữ nguyên
    q=np.array([int(nen[i:i+2],16)/255 for i in(1,3,5)]);y,x=np.mgrid[0:h,0:w];m=np.minimum.reduce([x,w-1-x,y,h-1-y])/(w*.11);m=np.clip(m,0,1);m=(m*m*(3-2*m))[...,None]
    d=1-S/q;e=np.clip(np.abs(d).max(-1,keepdims=True)/.12,0,1);e=e*e*(3-2*e);S=S*(1-la)+q*(1-d*e*m)*la  # bỏ quầng tối rất nhạt để không lộ khung ảnh
o=Image.fromarray((np.clip(S,0,1)*255+.5).astype(np.uint8));
if ra.endswith('.jpg'):o.save(ra,quality=int(sys.argv[9]) if len(sys.argv)>9 else 90,subsampling=0,optimize=True,progressive=True)
else:o.save(ra)
