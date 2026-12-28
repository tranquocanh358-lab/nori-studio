"""29–33: cận mắt trong tối, thở ra, mắt mở, nón tuột ra sau, buông chổi, chổi đứng yên một mình"""
from nen47 import *
KHUNG=(29.,33.)
DUNG=np.array([.34,-2.75,0]);MAT=(.17,-.985,0);TIM=(29.2,30.15,31.0,31.75,32.4);CV=(-.36,-.50,.0)
def ham(t):
    q={**B.NET['tinh_bo']};s=B.NET['dang_song'];w=B.NET['quyet'];tim=sum(nay(t,x,1.6,6) for x in TIM);tho=bz(29.6,31.1,t)-1.25*bz(31.2,32.0,t)+.25*bz(32.0,32.5,t)
    # mí: nặng trĩu, nhắm hẳn khi thở ra, mở bừng ở nhịp tim 31,75 (lố đà rồi về)
    mi=phim(t,(29,.60),(30.1,.56),(30.9,.62),(31.25,1.),(31.68,1.),(31.82,.02),(31.98,.13),(33,.10));mo=bz(31.70,31.85,t)
    di=bz(32.50,32.62,t);vot=max(0,t-32.60)/.22                # 32,5 lấy đà ngược, 32,6 vọt khỏi khung bên trái
    p=DUNG+A(.07*di*(1-min(1,vot)),0,0)+A(-2.6*vot**1.6,.35*vot,0);ng=chuan(A(-.55*min(1,vot)+.10*di*(1-min(1,vot)),0,1))
    buong=bz(32.28,32.42,t);tayP=mix(np.array(CV)+A(0,0,1.02),A(-.62,-.30,.86),bz(32.33,32.6,t))
    r={**B.MAC47,**q,'goc4':khung4(p,chuan(mix(A(*MAT),A(-1,-.35,0),min(1,vot*1.3))),ng),'non':phim(t,(29,1.12),(31.85,1.12),(31.98,1.18),(32.34,.0),(33,0)),
     'miT':mi,'miP':mi+.03*(1-mo),'tron':.22*mo*math.exp(-max(0,t-31.8)*3),'nhin':(phim(t,(29,.10),(30.15,.0),(31.7,0),(32.5,0),(32.62,-.8),(33,-.8)),phim(t,(29,-.42),(30.15,-.30),(31.2,-.3),(31.75,.0),(33,.0))),
     'mayT':mix(0.,-.55,mo),'mayP':mix(.10,-.55,mo),'nghieng':-.75*mo,'mieng':(.16*bz(31.15,31.35,t)*(1-bz(31.8,32.0,t)),-.1,.45*bz(31.1,31.35,t)*(1-bz(31.75,31.95,t))),'cuoi':mix(-.30,.22,bz(32.0,32.4,t)),'lech':.5*bz(32.0,32.4,t),
     'nguc':(.10-.07*tho+.02*tim,0,0),'nen':.022*tho+.006*tim,'dich_hong':(0,0,-.02-.10*di),'hong':(0,0,0),'co':(0,0,0),
     'dau':(.16-.10*tho-.13*bz(31.70,31.95,t)+.10*nay(t,31.95,2.2,5)*mo,.05-.05*mo,.0-.45*di),'tai':-.12-.10*tho+.35*mo*math.exp(-max(0,t-31.8)*2.5),
     'namP':tuple(tayP),'bantayP':mix(.95,.05,buong),'khuyuP':(-.8,.4,-.7),'tayT':(.40,-.12,.62),'bantayT':.4,'chanT':(.215,0,.10,0,.30),'chanP':(-.215,0,.10,0,-.24)}
    return r
def dung(long=1):
    global d,c;dung_san();d=De(long);d.dien(ham,KHUNG);c=Choi();tap2.vet(0)
    den('mat_vien',(-.75,-1.95,1.55),(.34,-2.75,.85),26,.5,'#6f9cff');den('mat_nhe',(1.25,-4.3,1.35),(.34,-2.75,.85),7,.9,'#a9b8ff')
def dat(t):
    d.khung(t);l=.16*nay(t,32.40,1.7,5.5);M=khung4(DUNG,MAT,(0,0,1));c.dat(M,CV,xoay(.35*l,l,0));xe(t,32.05,.30)
    k=bz(31.95,32.55,t);v=mix(A(.52,-3.98,.90),A(.42,-4.55,.80),k);n=mix(A(.33,-2.75,.905),A(.12,-2.78,.66),k);v=v+A(.006*math.sin(t*2.1),0,.005*math.sin(t*1.7))+A(0,.06,0)*bz(29,31.7,t);may(v,n,mix(46,37,k),net=mix(A(.34,-3.0,.9),A(.16,-3.03,.55),bz(32.55,32.8,t)),f=2.0)
