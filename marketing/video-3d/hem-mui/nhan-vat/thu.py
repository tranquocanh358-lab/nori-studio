# python thu.py <ra.png> [--goc chinh|34|mat|...] [--long 0|1|2] [--ti .5] [--mau 32] [--p "miT=1,..."]
import sys,argparse,time;sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.')
from chung import *;import importlib
a=argparse.ArgumentParser();a.add_argument('ra');a.add_argument('--ten',default='be_de');a.add_argument('--goc',default='34');a.add_argument('--long',type=int,default=1);a.add_argument('--ti',type=float,default=.5);a.add_argument('--mau',type=int,default=32);a.add_argument('--p',default='');a.add_argument('--w',type=int,default=1080);a.add_argument('--h',type=int,default=1350);a.add_argument('--do',default='');a=a.parse_args()
t=time.time();canh(a.w,a.h,a.mau,a.ti);d=importlib.import_module(a.ten).dung(a.long);t1=time.time();P=eval(f'dict({a.p})');T_=importlib.import_module(a.ten);P={**getattr(T_,'TU_THE',{}).get(P.pop('tu_the',''),{}),**getattr(T_,'NET',{}).get(P.pop('net',''),{}),**P};d.dat(1,**P);t2=time.time()
if a.do:
    import do_thu as D
    if a.do=='choi':D.choi(*(T_.CHOI if P.get('non')and'namT'in P and P['namT'][2]>1 else T_.CHOI_QUET))
    else:D.mam((0,0,.035))
MAY={'k7':((1.1,-4.0,1.40),(0.03,0,1.30),92),'chinh':((0,-7.4,1.35),(0,0,1.10),103),'34':((-3.7,-6.3,1.5),(0,0,1.10),103),'34t':((3.7,-6.3,1.5),(0,0,1.06),92),'mat':((-.9,-4.2,1.62),(0,-.1,1.52),110),'mat0':((0,-4.3,1.55),(0,-.1,1.50),110),'nghieng':((-7.4,-.4,1.35),(0,0,1.06),92),'tay':((-.6,-3.2,1.0),(0,-.2,.82),110)}
for g in a.goc.split(','):
    may_quay(*MAY[g],f=5.6 if 'mat' in g else 9);r=a.ra if ',' not in a.goc else a.ra.replace('.png','-'+g+'.png');x=chup(r);print(g,f'dựng {x:.1f}s',flush=True)
print(f'tạo {t1-t:.1f}s, đặt dáng {t2-t1:.2f}s, sợi',sum(len(c.curves) for c in bpy.data.hair_curves))
