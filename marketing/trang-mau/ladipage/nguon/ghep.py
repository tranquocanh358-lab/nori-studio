# Nền trạm lên đúng màu trang (JPG), xe và thanh chắn giữ nền trong (WebP). python ghep.py <thư mục hình gốc> <thư mục trang>
import sys,json;from PIL import Image;import numpy as np
G,O=sys.argv[1:3];NEN=(18,87,201)
def m(x):x=np.clip(x,0,1);return x*x*(3-2*x)
V={}
def mo(i,tan=0):  # bỏ sương bóng rất nhạt để không lộ khung hình
    a=np.asarray(i.convert('RGBA')).astype(float);A=a[...,3]/255;y=np.arange(len(A))[:,None]/(.13*len(A));A=np.where(A>.9,A,A*m(y)) if tan else A;a[...,3]=np.where(A>.9,A,np.clip((A-.05)/.95,0,1))*255;return Image.fromarray(np.uint8(a+.5))
for a,r in(('noi','duong-noi'),('nen','tram')):
    n=mo(Image.open(f'{G}/{a}.png'),1);b=Image.new('RGBA',n.size,NEN+(255,));Image.alpha_composite(b,n).convert('RGB').save(f'{O}/{r}.jpg',quality=86,optimize=True,progressive=True,subsampling=0);W,H=n.size
for t in('xe','ve'):
    i=mo(Image.open(f'{G}/{t}.png'));c=i.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();i.crop(c).save(f'{O}/{t}.webp',quality=86,alpha_quality=90,method=6);V[t]='left:%.3f%%;top:%.3f%%;width:%.3f%%'%(c[0]/W*100,c[1]/H*100,(c[2]-c[0])/W*100)
F=[mo(Image.open(f'{G}/tay{g}.png')) for g in(0,30,60,86)];B=[f.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox() for f in F]
c=(min(b[0] for b in B),min(b[1] for b in B),max(b[2] for b in B),max(b[3] for b in B));w,h=c[2]-c[0],c[3]-c[1];s=Image.new('RGBA',(w*4,h))
for k,f in enumerate(F):s.paste(f.crop(c),(k*w,0))
s.save(O+'/thanh-chan.webp',quality=88,alpha_quality=92,method=6);V['tay']='left:%.3f%%;top:%.3f%%;width:%.3f%%;aspect-ratio:%d/%d'%(c[0]/W*100,c[1]/H*100,w/W*100,w,h);json.dump(V,open(sys.path[0]+'/vi-tri.json','w'));print(V)
