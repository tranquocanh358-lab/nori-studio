"""33–38,3: nhảy lên mâm, lao xuống dốc, lướt sàn, xoắn lên cột người ngang mặt đất, vệt ngọc mọc theo chân, phóng khỏi cột"""
from nen47 import *
KHUNG=(33.,38.3);CAT=34.42;CAN=(35.24,35.93);DAP=33.42
def quay_(t):   # mặt quay theo hướng chạy bao nhiêu phần, cộng một vòng xoay trên không lúc rời cột
    return phim(t,(33,.0),(33.7,.10),(34.2,.10),(35.0,-.10),(35.4,.60),(36.1,.72),(36.35,.55),(36.6,.38),(36.9,.50),(37.3,.55),(37.45,.40),(38.3,.40))+4*phim(t,(33,0),(37.42,0),(37.55,-.03),(38.12,1.02),(38.3,1.))
def goc(t):
    M=tren_mam(t,quay_(t))
    if t<DAP:u=(t-33.)/(DAP-33.);n=A(.6,0,.8);M=M.copy();N=khung4((0,0,0),(.25,-1,0),(.15,0,1));M[:3,:3]=N[:3,:3]*(1-bz(.35,1.,u))+M[:3,:3]*bz(.35,1.,u);U,_,V=np.linalg.svd(M[:3,:3]);M[:3,:3]=U@V;M[:3,3]=M[:3,3]+(A(-.95,-.10,.0)*(1-u)+A(0,0,1)*(.75*(1-u)+1.5*u*(1-u)))/CO*.62
    return M
def ham(t):
    bay=bz(33.,33.1,t)*(1-bz(DAP-.08,DAP,t));nen=max(0.,nay(t,DAP,1.5,4.5));vao=max(0.,nay(t,35.16,1.25,4.));cot=bz(35.1,35.45,t)*(1-bz(37.25,37.45,t));nhun=bz(37.08,37.28,t)*(1-bz(37.36,37.47,t));kh=bz(37.46,37.62,t)*(1-bz(38.12,38.3,t));lay=bz(33.52,33.66,t)*(1-bz(33.72,33.92,t));lao=bz(33.7,34.1,t)*(1-bz(35.0,35.3,t))
    lac=math.sin(t*9.);sau=.10+.20*nen+.20*vao+.16*nhun+.15*lay+.07*lao+.08*cot+.12*kh+.02*lac*(lao+cot)
    e=tron(B.NET['quyet'],B.NET['dang_song'],bz(35.2,36.0,t));e.pop('dau',None);g=B.NET['dang_song']
    tT=mix(A(.62,-.30,1.00),A(.72,-.42,1.12),cot);tP=mix(A(-.70,.10,1.05),A(-.74,.05,1.32),cot)
    tT=tT+A(0,-.04,.10)*lac*.5+A(.04,0,.30)*bay+A(0,-.10,.16)*nen;tP=tP+A(0,.04,-.10)*lac*.5+A(-.04,0,.28)*bay+A(0,0,.18)*nen
    tP=mix(tP,A(-.52,-.22,.40),kh);tT=mix(tT,A(.50,-.05,1.50),kh)      # trên không: một tay chụp mép mâm, tay kia vung cao
    nghi_g=.18*lao*lac*.3
    r={**B.MAC47,**e,'goc4':goc(t),'non':0.,'nhin':(.35*lao,.05-.15*bay),
     'dich_hong':(.04*lac*(lao+cot),.10*sau,-sau),'hong':(.25+.6*sau-.25*bay,.05*lac,.25*lao+.10*cot),'bung':(.10+.3*sau,0,.10*lao),'nguc':(.10+.35*sau-.22*nhun,.10*lac*(lao+cot),.15*lao+.12*cot),
     'dau':(-.25-.9*sau-.22*cot+.12*nay(t,DAP+.05,2.4,5),-.10*lac*cot,phim(t,(33,.0),(33.7,.35),(34.3,.45),(35.2,.45),(36.1,.12),(37.3,.35),(38.3,.3))),
     'tayT':('nguc',tuple(tT)),'tayP':('nguc',tuple(tP)),'bantayT':.15,'bantayP':mix(.15,.8,kh),'khuyuT':(.5,.8,-.2),'khuyuP':(-.5,.8,-.2),
     'chanT':(.24,-.02,.10+.30*bay*math.sin(PI*min(1,(t-33.)/.42)),0,.55),'chanP':(-.24,.04,.10+.36*bay*math.sin(PI*min(1,(t-33.)/.42)),0,-.25)}
    h=cham(t)[1];w=lao+cot+.8*kh;r['gio']=tuple(-h*.55*w+A(.10*lac,0,.06*math.sin(t*23))*w);r['gio_tai']=tuple(-h*.20*w+A(0,0,.05*math.sin(t*19))*w);r['tai']=-.35*w-.6*bay;return r
def muc(t):M=goc(t);return (M[:3,3]+M[:3,2]*1.05)*CO
def dung(long=1):
    global d,m;dung_san();d=De(long);d.dien(ham,KHUNG);m=do_san.mam('sach')
def dat(t):
    d.khung(t);u=tau(t);p,h,n,k=cham(t);M=goc(t);do_san.tia_lua(t*.8,p+n*.004,h,170,.42 if 35.18<t<37.38 else 0.);rung=.10*nay(t,33.02,5.,5.) if t<DAP else 0
    if t<DAP:dat_vat(m,p+n*.01,h,n+h*rung)
    else:dat_vat(m,p,M[:3,0],n)
    tap2.vet(u if t>34 else 0);xe(t,34.0,.5)
    if t<CAT:
        f=tre(muc,t,.05,33.);v=mix(A(-.95,-3.05,.42),A(-.55,-2.75,.55),bz(33.6,34.4,t));may(v,mix(A(-2.75,-.4,1.75),f,.80+.15*bz(33.55,33.9,t))-A(0,0,.12),phim(t,(33,46),(33.42,50),(33.75,46),(34.1,32),(34.42,30)),.05*bz(33.7,34.3,t));den_theo(muc(t),v,16,.8*bz(33.9,34.3,t),-M[:3,2])
    elif CAN[0]<=t<CAN[1]:      # cận mâm nghiến cột: máy chạy vòng trước mũi mâm, ngoái lại nhìn
        a=math.atan2(p[1]-duong.COT[1],p[0]-duong.COT[0]);b=a+math.radians(mix(64,50,bz(*CAN,t)));r_=duong.COT[2]+.30;v=A(duong.COT[0]+r_*math.cos(b),duong.COT[1]+r_*math.sin(b),max(.14,p[2]+.10))
        may(v+A(0,0,.008*math.sin(t*70)),p+n*.20,25,len_=n);den_theo(p+n*.25,v,9,.8,-n)
    elif t<CAN[0]:              # máy đón đầu sát sàn, Dê lao tới rồi vụt qua
        f=tre(muc,t,.05,CAT-.5);v=mix(A(.95,-1.62,.40),A(1.70,-1.30,.62),bz(34.5,35.2,t));may(v,f-A(0,0,.16),phim(t,(34.42,40),(34.72,30),(35.24,34)),.06*math.sin(t*9));den_theo(muc(t),v,17,1.,-M[:3,2])
    else:
        f=tre(muc,t,.09,CAT-.5);nh=mix(f,A(2.75,1.35,1.70),.34*bz(35.0,35.5,t)*(1-bz(37.3,37.6,t)));v=mix(A(.45,-2.55,.62),A(.62,-2.05,.55),bz(34.6,36.9,t));cs=17+16*bz(35.7,36.0,t)*(1-bz(36.45,36.65,t));v=mix(v,A(.10,-2.75,.55),bz(37.2,38.0,t));va=.05*nay(t,35.2,7.,6.)
        may(v+A(va,0,va),nh,mix(mix(29,24,bz(35.1,35.4,t)),40,bz(35.75,36.15,t)*(1-.55*bz(36.8,37.3,t))),-.10*bz(35.2,36.0,t)*(1-bz(37.2,37.7,t)));den_theo(muc(t),v,cs,1.,-M[:3,2])
