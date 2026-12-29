# giống nen-anh.py nhưng giữ cỡ nét, ra png: python3 anhnha.py <thư mục vào> <thư mục ra> <0,1,...>
import sys,numpy as np
from PIL import Image; from scipy import ndimage as nd
for i in sys.argv[3].split(','):
    a=np.asarray(Image.open(f'{sys.argv[1]}/{i}.png').convert('RGBA')).astype('f4').copy();H,W=a.shape[:2];y,x=np.mgrid[:H,:W].astype('f4');q=W/1080
    m=np.clip(np.minimum.reduce([x,W-1-x,y,H-1-y])/90/q,0,1);m=m*m*(3-2*m);xa=nd.distance_transform_edt(a[...,3]<200).astype('f4')/q;xa=np.where(y<.6*H,xa*1.7,xa);m=m*np.exp(-(xa/70)**2)*np.clip((y/H-.52)/.22,0,1)
    bong=(a[...,3]<200)&(a[...,:3].max(2)<70);al=a[...,3];a[...,3]=np.where(bong,np.clip(al-6,0,255)*m,al);Image.fromarray(a.clip(0,255).astype('u1'),'RGBA').save(f'{sys.argv[2]}/{i}.png',compress_level=1)
