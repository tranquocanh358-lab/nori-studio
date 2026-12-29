# đổi sau.npz thành sau.bin (độ cao so với mặt ảnh + toạ độ thật) cho trang dựng phim
import numpy as np,json,sys
from scipy import ndimage as nd
z=np.load(sys.argv[1]+'/sau.npz');D,P=z['D'],z['P'];h,w=D.shape;co=D>0
i=nd.distance_transform_edt(~co,return_distances=False,return_indices=True);D=D[i[0],i[1]];P=P[i[0],i[1]]
a,b=np.percentile(D[co],[1,99]);Dr=np.median(D[co]);D=np.clip(D,a-.3,b+.3);cao=nd.gaussian_filter(nd.grey_closing(Dr-D,size=(17,17)),1.3)
rong=float(sys.argv[2])*Dr  # bề ngang khung nhìn tại độ sâu Dr
o=np.dstack([cao,P]).astype('<f4');o.tofile(sys.argv[1]+'/sau.bin');json.dump(dict(w=w,h=h,min=float(cao.min()),max=float(cao.max()),k=float(1/rong)),open(sys.argv[1]+'/sau.json','w'));print(open(sys.argv[1]+'/sau.json').read(),Dr)
