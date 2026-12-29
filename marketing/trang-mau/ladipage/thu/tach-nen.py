# Tách căn nhà khỏi nền vàng, giữ bóng đổ dạng đen mờ để đặt lên màu nào cũng hợp. python3 tach-nen.py ../../don-nha/nha.jpg nha.webp
import sys,numpy as np;from PIL import Image,ImageFilter;from scipy import ndimage as nd
c=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype('f4');B=np.array([247,198,67],'f4')
s=(c@B)/(B@B);d=np.sqrt(((c-s[...,None]*B)**2).sum(2))/np.maximum(s,.2)       # lệch khỏi tia màu nền
nen=(d<9)&(s>.45)&(s<1.06);nen=nd.binary_opening(nen,iterations=1)
mx,mn=c.max(2),c.min(2);h=60*(c[...,1]-c[...,2])/np.maximum(mx-mn,1);yy,xx=np.mgrid[:c.shape[0],:c.shape[1]]
nen|=(xx>1432)&(yy>760)&(np.abs(h-43)<7)&((mx-mn)/np.maximum(mx,1)>.6)                              # bóng đậm sát tường phải
l,n=nd.label(nen);to=np.bincount(l.ravel());ngoai=np.zeros(n+1,bool)
vien=np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]);ngoai[vien]=True;ngoai[0]=False
H,W=nen.shape;tam=nd.center_of_mass(nen,l,range(1,n+1))
for i,(y,x) in enumerate(tam,1):                                                  # lỗ lan can và khe dây phơi: nền thật nhưng bị rào kín
    if to[i]>12 and d[l==i].mean()<4.5 and (y<330 or (x<470 and 560<y<790)):ngoai[i]=True
m=ngoai[l]|(nen&(xx>1432)&(yy>760))|((d<16)&(s>.75)&((yy<235)|((xx<335)&(yy>580)&(yy<760))));m=nd.binary_dilation(m,iterations=1)&(d<26)|m;xa=nd.distance_transform_edt(~m)
# mép: màu thật là điểm lệch nền nhất trong ô 7x7, độ đặc là tỉ lệ khoảng cách tới nền
k=np.sqrt(((c-B)**2).sum(2))*(~m);F=c.copy();kF=k.copy()
for dy in range(-3,4):
    for dx in range(-3,4):
        z=np.roll(k,(dy,dx),(0,1));t=z>kF*1.02;kF=np.where(t,z,kF);F=np.where(t[...,None],np.roll(c,(dy,dx),(0,1)),F)
mep=(~m)&(xa<=3.2)&(np.abs(h-43)<16)&((mx-mn)/np.maximum(mx,1)>.25);a=np.where(m,0,np.where(mep,np.clip(k/np.maximum(kF,1),0,1),1)).astype('f4')
F=np.where(mep[...,None],F,c);bong=np.where(m,np.clip(1-s,0,.6),0);bong=nd.gaussian_filter(bong,1.2)*(1-a)
A=a+bong*(1-a);R=np.where(A[...,None]>1e-3,F*a[...,None]/np.maximum(A,1e-3)[...,None],0)
o=Image.fromarray(np.dstack([R,A*255]).clip(0,255).astype('u1'),'RGBA').resize((1200,1051),Image.LANCZOS);o.save(sys.argv[2],quality=84,method=6)
