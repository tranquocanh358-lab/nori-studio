# sau.npz (độ sâu nét bằng ảnh) → cao.bin (độ cao từng điểm, float16) + sau.bin (toạ độ thật, bản nhỏ).  python lop.py <thư mục có sau.npz> <thư mục nhà có 0..5.png> 0.5742
import numpy as np,json,sys
from scipy import ndimage as nd
from PIL import Image
z=np.load(sys.argv[1]+'/sau.npz');D,P=z['D'],z['P'];h,w=D.shape;co=D>0;N=sys.argv[2]
al=np.max([np.array(Image.open(f'{N}/{i}.png').convert('RGBA').resize((w,h),1))[...,3] for i in (0,5)],0)
a,b=np.percentile(D[co],[1,99]);Dr=np.median(D[co]);H=Dr-np.clip(D,a-.3,b+.3)
i=nd.distance_transform_edt(~co,return_distances=False,return_indices=True)
H=H[i[0],i[1]];hmin=float(H.min())-.05
H=nd.grey_dilation(H,size=(3,3))            # viền khử răng cưa của ảnh đi theo vật ở gần
H=np.where(co|(al>6),H,hmin).astype(np.float32)
H.astype('<f2').tofile(N+'/cao.bin')
f=w//720;o=np.dstack([H[::f,::f],P[i[0],i[1]][::f,::f]]).astype('<f4');o.tofile(N+'/sau.bin')
json.dump(dict(w=o.shape[1],h=o.shape[0],W=w,H=h,min=hmin,max=float(H.max()),k=float(1/(float(sys.argv[3])*Dr))),open(N+'/sau.json','w'));print(open(N+'/sau.json').read())
