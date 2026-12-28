# Ba cái xô, ba màu khăn. python xo.py <rộng> <số mẫu>
import sys; from doc_dung import *; import do
moi(); RONG,MAU=int(sys.argv[1]),int(sys.argv[2])
CHE=sys.argv[3] if len(sys.argv)>3 else 'ba'
if CHE!='ba':
    nhom((0,0,0),-.15,f=lambda:xo({'do':DO,'vang':VANG,'ngoc':NGOC}[CHE],goc=-1.45,hat=2))
else:
    nhom((-.50,.05,0),.25,f=lambda:xo(DO,goc=-1.55,hat=1)); nhom((0,-.02,0),-.1,f=lambda:xo(VANG,goc=-1.35,hat=4)); nhom((.50,.05,0),-.3,f=lambda:xo(NGOC,goc=-1.2,hat=9))
    nhom((-.245,-.15,0),.5,f=lambda:binhxit(DO)); nhom((.255,-.14,0),-.35,f=lambda:binhxit(VANG)); nhom((.755,-.04,0),-.5,f=lambda:binhxit(NGOC))
    nhom((-.47,-.24,0),-.25,f=lambda:banchai(DO)); nhom((.03,-.29,0),.3,f=lambda:banchai(VANG)); nhom((.53,-.25,0),.12,f=lambda:khangap([NGOC,'#8CC5BC'],lop=3))
    nhom((-.80,-.03,0),.3,.95,f=lambda:khangap([DO,'#E77C86'],lop=3))
bongdat(0,20); den((-2.2,-1.6,2.6),(0,0,.1),70,1.3,'#FFF4E8'); den((2.6,-1.2,1.4),(0,0,.1),16,1.8,'#FFE2E2'); den((0,2.6,1.8),(0,0,.2),26,1.4)
if CHE!='ba': chup(GOC+'/ra/xo-'+CHE+'.png',(.02,-3.15,1.25),(0,0,.19),230,RONG,RONG,MAU,nen=(1,.97,.96),sang=.7,look='High Contrast')
else: chup(GOC+'/ra/xo.png',(.02,-3.15,1.32),(-.02,-.02,.14),64,RONG,int(RONG*.5),MAU,nen=(1,.97,.96),sang=.7,look='High Contrast')
