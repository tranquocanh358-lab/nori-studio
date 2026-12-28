# Đặt hình dựng lên đúng màu nền của trang rồi nén. python ghep.py <thư mục hình gốc> <thư mục trang>
import sys;from PIL import Image,ImageFilter,ImageDraw;import numpy as np
G,O=sys.argv[1:3]
def muot(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def ghep(vao,ra,nen,bong=None,mo=0,cat=None):
    a=np.asarray(Image.open(f'{G}/{vao}').convert('RGBA')).astype(float)/255;h,w=a.shape[:2];A=a[...,3:]
    if mo: # bóng đổ tan hết trước khi chạm mép để không lộ khung hình
        y,x=np.mgrid[0:h,0:w];d=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))/(mo*w);k=muot((A-.8)/.18);A=np.clip((A-.03)/.97,0,1)*(muot(d)[...,None]*(1-k)+k)
    c=np.array([int(nen[i:i+2],16) for i in(1,3,5)])/255;N=np.broadcast_to(c,(h,w,3)).copy()
    if bong: # bóng tiếp đất mềm
        for (x,y,rx,ry,den,blur) in bong:
            m=Image.new('L',(w,h));ImageDraw.Draw(m).ellipse(((x-rx)*w,(y-ry)*h,(x+rx)*w,(y+ry)*h),fill=255);m=np.asarray(m.filter(ImageFilter.GaussianBlur(blur*w))).astype(float)/255*den;N=N*(1-m[...,None])+N*np.array([.62,.42,.55])*m[...,None]
    i=Image.fromarray(np.uint8(np.clip(a[...,:3]*A+N*(1-A),0,1)*255+.5))
    if cat:i=i.crop(cat)
    i.save(f'{O}/{ra}',quality=88,optimize=True,progressive=True,subsampling=0);print(ra,i.size,i.getpixel((0,0)),i.getpixel((i.width-1,i.height-1)))
import os
if os.path.exists(f'{G}/ly-chot.png'):ghep('ly-chot.png','ly-tach-lop.jpg','#F6BCC8')
if os.path.exists(f'{G}/du-chot.png'):ghep('du-chot.png','ly-pha-xong.jpg','#FBDFE4',[(.56,.908,.23,.02,.5,.024),(.558,.9,.17,.01,.6,.008)])
if os.path.exists(f'{G}/can-chot.png'):ghep('can-chot.png','can-bep.jpg','#E9ECFA',mo=.16)
