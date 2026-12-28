# python dung.py <cảnh, ví dụ c_33> <thư mục ra> [--ti .25] [--mau 12] [--long 1] [--buoc 1] [--phan 0/2] [--chi 33.5,34]   Khung ra tên theo số khung của phim (giây x 30)
import argparse,importlib,time,os,sys;a=argparse.ArgumentParser();a.add_argument('canh');a.add_argument('ra');a.add_argument('--ti',type=float,default=.25);a.add_argument('--mau',type=int,default=12);a.add_argument('--long',type=int,default=1);a.add_argument('--buoc',type=int,default=1);a.add_argument('--phan',default='0/1');a.add_argument('--chi',default='');a=a.parse_args()
import nen47,bpy;C=importlib.import_module(a.canh);C.dung(a.long);nen47.hinh(a.ti,a.mau);os.makedirs(a.ra,exist_ok=True);R=bpy.context.scene.render;R.threads_mode='AUTO'
K=[round(float(x)*30) for x in a.chi.split(',')] if a.chi else list(range(round(C.KHUNG[0]*30),round(C.KHUNG[1]*30),a.buoc))
i,n=map(int,a.phan.split('/'));K=K[len(K)*i//n:len(K)*(i+1)//n]
for k in K:
    f=f'{a.ra}/{k:05d}.png'
    if os.path.exists(f) and not a.chi:continue
    t=time.time();C.dat(k/30);u=time.time();R.filepath=f+'.tam.png';bpy.ops.render.render(write_still=True);os.replace(f+'.tam.png',f);print('khung',k,round(u-t,2),round(time.time()-u,2),flush=True)
