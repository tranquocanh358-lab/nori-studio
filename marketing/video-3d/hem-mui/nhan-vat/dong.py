# Xem thử chuyển động: python dong.py <thư mục ra> <di_bo|dung_khong|quet_san> [--fps 24] [--ti .35] [--giay 2.3]
import sys,argparse;from chung import *;import importlib,do_thu as D
a=argparse.ArgumentParser();a.add_argument('ra');a.add_argument('ham');a.add_argument('--ten',default='be_de');a.add_argument('--fps',type=int,default=24);a.add_argument('--ti',type=float,default=.35);a.add_argument('--mau',type=int,default=8);a.add_argument('--giay',type=float,default=2.3);a.add_argument('--long',type=int,default=1);a.add_argument('--tu',type=int,default=0);a.add_argument('--buoc',type=int,default=1);a=a.parse_args()
canh(1080,1350,a.mau,a.ti);T=importlib.import_module(a.ten);d=T.dung(a.long);h=getattr(T,a.ham);n=round(a.giay*a.fps);o=None
if 'choi' in h(0):t=set(bpy.data.objects);D.choi(*T.CHOI_QUET);o=D.cha('choi',t)
f=lambda k:{x:y for x,y in h(k/a.fps).items() if x!='choi'}
d.dien(f,0,n,a.fps);may_quay((-2.9,-6.7,1.45),(0,0,1.08),100,f=9);os.makedirs(a.ra,exist_ok=True)
for k in range(a.tu,n,a.buoc):
    d.khung(k)
    if o:D.dat_choi(o,*T.CHOI_QUET,*h(k/a.fps)['choi'])
    print(k,round(chup(f'{a.ra}/{k:04d}.png'),1),flush=True)
