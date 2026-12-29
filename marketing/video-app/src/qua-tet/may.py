"""Dựng riêng đoạn khay. Dùng lại ba góc Cycles trên cùng lưới tam giác."""
from pathlib import Path
import sys, json, subprocess, ctypes as ct
import cv2 as cv
import numpy as np

cv.setNumThreads(1)
def clock():
    src="const {plan,at}=require('./canh');console.log(JSON.stringify({...plan,state:Array.from({length:plan.frames},(_,f)=>at(f))}))"
    return json.loads(subprocess.check_output(['node','-e',src],cwd=Path(__file__).parent))

def smooth(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)

def project(s):
    return np.array(s['M']).reshape(4,4).T[[0,1,3]][:,[0,1,3]]

def norm(m):
    return m/np.linalg.norm(m)

def camera(eye,look,size,mm):
    w,h=size
    f=max(w,h)*mm/36
    z=norm(np.subtract(look,eye))
    x=norm(np.cross(z,[0,0,1]))
    R=np.array([x,np.cross(z,x),z])
    u,v,d=np.column_stack([R,-R@eye])
    M=np.array([u*f+(w-1)*.5*d,v*f+(h-1)*.5*d,d,d])
    return M/(d@[0,-6,1,1])

def handoff(s):
    # Vị trí ảnh lấy từ giao diện X1.
    p=project(s)@np.array([[342/40,0,195],[0,-342/40,449+307.8/2-6*342/40],[0,0,1]])
    m=np.insert(p,2,0.,axis=1)
    return np.vstack([m[:2],[0,0,-.02,1],m[2]])/(m[2]@[0,-6,1,1])

def draw(D,frames):
    lib=ct.CDLL(str(D/'luoi.so'))
    mesh=np.load(D/'luoi.npz')
    xyz=np.ascontiguousarray(np.clip(mesh['xyz'],-32,32))
    tri=np.ascontiguousarray(mesh['tri'])
    W,H=1080,1920
    def ptr(a):
        return ct.c_void_p(a.ctypes.data) if a is not None else None
    def render(m,w,h,pts=None):
        dep=np.empty((h,w),'f')
        mat=np.ascontiguousarray(m,'f')
        lib.raster(len(xyz),ptr(xyz),len(tri),ptr(tri),ptr(mat),w,h,ptr(dep),ptr(pts))
        return dep
    top=np.array([[40,0,0,879.5],[0,-40,0,639.5],[0,0,-.02,1],[0,0,0,1.]])
    mid=camera([10,-20,54],[-1,-5,1],(1920,1920),46)
    peak=camera([18.5,-32.25,35.85],[-2.5,-2.25,1.85],(W,H),56)
    refs=[]
    for name,m in zip(['tren','giua','khay'],[top,mid,peak]):
        img=cv.imread(str(D/(name+'.png')))
        h,w=img.shape[:2]
        refs.append((w,h,img,render(m,w,h),np.ascontiguousarray(m,'f')))
    pts=np.empty((H,W,3),'f')
    state=clock()['state']
    for f in frames:
        path=D/f'k{f}.jpg'
        if path.exists():continue
        k=smooth((f-737)/73) if f<=810 else smooth((876-f)/66)
        j=4*k*(1-k)
        flat=handoff(state[f])
        # Máy vòng từ trái tới phải, chiếu đúng ảnh đã chọn ở hai đầu.
        m=flat*(1-k)+peak*k
        m[0]+=m[3]*j*(105 if f<810 else -70)
        m[1]+=m[3]*j*(60 if f<810 else -85)
        depth=render(m,W,H,pts)
        miss=depth>1e5
        pts[miss]=[0,35,-5.45]
        acc=np.zeros_like(pts)
        total=np.zeros((H,W),'f')
        weights=[(1-k)**2+.002,j*.8+.002,k**3+.002]
        for (w,h,img,d,mat),weight in zip(refs,weights):
            lib.color(W*H,ptr(pts),None,w,h,ptr(img),ptr(d),ptr(mat),ct.c_float(weight),ptr(total),ptr(acc))
        acc/=np.maximum(total[:,:,None],1.e-9)
        # Mở rộng nền sân khấu qua biên của ba góc máy. Tắt dần màu nền cũ
        # từ bên ngoài mép khay, giữ bóng đổ gần các cạnh.
        x,y,z=pts.transpose(2,0,1)
        dist=np.maximum(abs(x)-17,abs(y+6)-12.5)
        assert not ((total<=1.e-7)&(z>-5)).any()
        level=np.clip((dist-1)/3,0,1)*(z<-5)
        level=level*level*(3-2*level)
        t=np.arange(H,dtype='f')[:,None]/H
        light=np.exp(-((t-.425)/.28)**2)*(.83+.17*k)
        for c,(base,amp) in enumerate([(8,14),(39,87),(100,122)]):
            acc[:,:,c]+=(base+amp*light-acc[:,:,c])*level
        rgb=cv.convertScaleAbs(acc)
        assert cv.imwrite(str(path),rgb,[cv.IMWRITE_JPEG_QUALITY,97,cv.IMWRITE_JPEG_SAMPLING_FACTOR,cv.IMWRITE_JPEG_SAMPLING_FACTOR_444])
        if f%10==0:print(f,'ok',flush=True)

if __name__=='__main__':
    draw(Path(sys.argv[1]).resolve(),list(map(int,sys.argv[2:])) or range(728,882))
