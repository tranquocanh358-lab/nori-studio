# Bảng nét mặt và miệng: python bang.py <thư mục ra> [net|mieng] [--ti .5] [--mau 24] [--long 2]
import sys,argparse;from chung import *;import importlib
a=argparse.ArgumentParser();a.add_argument('ra');a.add_argument('loai');a.add_argument('--ten',default='be_de');a.add_argument('--ti',type=float,default=.5);a.add_argument('--mau',type=int,default=20);a.add_argument('--long',type=int,default=2);a.add_argument('--chi',default='');a=a.parse_args()
canh(800,800,a.mau,a.ti);T=importlib.import_module(a.ten);d=T.dung(a.long);may_quay((-.95,-4.2,1.62),(0,-.1,1.53),105,f=8)
B=T.NET if a.loai=='net' else {k:dict(mieng=v,miT=.3,miP=.3,cam_day=0) for k,v in SAU_HINH.items()}
for k,v in B.items():
    if a.chi and k not in a.chi.split(','):continue
    d.dat(1,**v);print(k,round(chup(f'{a.ra}/{a.loai}-{k}.png'),1),flush=True)
