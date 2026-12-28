# Ghép ảnh dựng (nền trong) lên đúng màu nền của trang, nhuộm bóng đổ theo màu ấm, cắt sát rồi nén dưới 400 KB
# python ghep.py <vào.png> <ra.jpg> <mã nền> <rộng> [cắt: trái trên phải dưới, tính theo phần 0..1] 
import sys; import numpy as np; from PIL import Image
BONG={'#F7C643':'#9A5510','#CFE6E5':'#1F5F58','#FFFFFF':'#6B5650'}      # màu bóng đổ đi theo màu nền
v,r,nen,W=sys.argv[1:5]; W=int(W); c=[float(x) for x in sys.argv[5:9]] or [0,0,1,1]
a=np.asarray(Image.open(v).convert('RGBA')).astype(float)/255; h=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)])/255
rgb,al=a[...,:3],a[...,3]; H,L=al.shape
DAM,TUONG=.42,.22     # chỉnh màu sau khi dựng: đậm thêm ở màu vừa, chừa màu nhạt và màu đã gắt; thêm chút tương phản
bh=((rgb.max(2)-rgb.min(2))/np.maximum(rgb.max(2),1e-3))[...,None]
xam=(rgb@np.array([.2126,.7152,.0722]))[...,None]; rgb=np.clip(xam+(rgb-xam)*(1+DAM*bh*(1-bh)*1.6*(1-bh*.35)),0,1); rgb=rgb*(1-TUONG)+TUONG*rgb*rgb*(3-2*rgb); rgb=rgb**1.07
# Tách bóng đổ khỏi vật: chỗ gần đen và còn trong là bóng thuần; ở viền vật thì suy ra độ bóng từ các điểm bóng kề bên, nhờ vậy viền không bị đen
bg=(rgb.max(2)<.05)&(al<.995); w=bg.astype(float); s=al*w
def quanh(x): 
    y=x.copy()
    for d in((0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)): y+=np.roll(x,d,(0,1))
    return y
for _ in range(4): ws,ss=quanh(w),quanh(s); s=np.where(w>0,s,np.where(ws>0,ss/np.maximum(ws,1e-9),0)); w=np.where(w>0,w,(ws>0).astype(float))
s=np.minimum(np.where(w>0,s,0),.98); c_=np.where(bg,0,np.where(al>.995,1,np.clip((al-s)/(1-s),0,1))); s=np.where(s<.012,0,s)
X=(np.arange(L)/L-c[0])/(c[2]-c[0]); Y=(np.arange(H)/H-c[1])/(c[3]-c[1]); m=lambda u,k:np.clip(np.minimum(u,1-u)/k,0,1)**.8; mo=m(X,.07 if W>400 else .34)[None,:]*m(Y,.06 if W>400 else .2)[:,None]      # bóng tan dần về mép ảnh để không lộ khung
k=(s*mo*.88)[...,None]; c_=c_[...,None]; ph=np.clip(rgb**2.2*al[...,None]/np.maximum(c_,.02),0,1)**(1/2.2); vat=np.where(bg[...,None],0,np.where(al[...,None]>.995,rgb,ph*c_))      # chia lại theo ánh sáng tuyến tính
b=vat+(1-c_)*(h(BONG.get(nen,'#5A4A40'))*k+h(nen)*(1-k))
im=Image.fromarray((np.clip(b,0,1)*255+.5).astype('uint8')).crop((int(c[0]*L),int(c[1]*H),int(c[2]*L),int(c[3]*H)))
if im.width!=W: im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
if r.endswith('.png'): im.save(r)
else:
    import os
    for q in range(90,60,-3):
        im.save(r,quality=q,subsampling=0,optimize=True,progressive=True)
        if os.path.getsize(r)<390000: break
    print(r,im.size,os.path.getsize(r)//1024,'KB, chất lượng',q)
