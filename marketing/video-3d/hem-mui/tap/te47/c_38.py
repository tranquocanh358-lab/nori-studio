"""38,3–41,7: mâm nghiến thanh vàng, tia lửa soi mặt, lần duy nhất Dê cười hết cỡ, tay vung giữ thăng bằng"""
from nen47 import *
KHUNG=(38.3,41.7);C0=38.33
def goc(t):
    M=tren_mam(t,phim(t,(38.3,.40),(39.2,.55),(41.7,.62)));p,h,n,k=cham(t);l=.10*math.sin((t-C0)*4.6)*bz(38.5,39.,t)+.16*nay(t,C0,1.6,3.5);R=quay(h,l);M=M.copy();M[:3,:3]=R@M[:3,:3];return M
def ham(t):
    dap=max(0.,nay(t,C0,1.3,3.2));cuoi=bz(38.75,39.35,t);a=(t-C0)*4.6;lac=math.sin(a);l2=math.sin(a-.7);cui=bz(38.9,39.3,t)*(1-bz(40.0,40.45,t));nhun=bz(41.25,41.6,t)
    e=tron(B.NET['dang_song'],B.NET['cuoi_het'],cuoi);e.pop('dau',None);sau=.10+.26*dap+.10*cui+.10*nhun+.015*math.sin(t*31)*.6
    ha=.60+.14*math.sin(t*17)*math.sin(t*5)
    if cuoi>0:e['mieng']=(e['mieng'][0]*ha,e['mieng'][1]*.72,0)
    tT=A(.70,-.16,1.10)+A(0,-.08,.26)*lac+A(0,0,.20)*dap;tP=A(-.74,.02,1.14)-A(0,-.08,.26)*l2+A(0,0,.20)*dap
    tT=mix(tT,A(.40,-.62,.62),cui)                            # cúi thấp, tay chạm gần mép mâm rồi bung lên
    r={**B.MAC47,**e,'goc4':goc(t),'non':0.,'nhin':(phim(t,(38.3,.3),(39.0,.1),(39.6,-.2),(40.4,.25),(41.7,.1)),phim(t,(38.3,-.45),(39.0,-.35),(39.5,.0),(41.7,.05))),
     'dich_hong':(.07*l2,.12*sau,-sau),'hong':(.25+.75*sau,-.10*l2,.10*lac),'bung':(.10+.35*sau,.08*lac,0),'nguc':(.08+.45*sau,.16*lac,-.14*l2),
     'dau':(-.22-1.05*sau+.05*math.sin(t*17)*cuoi+.14*nay(t,C0+.06,2.2,4),-.18*l2,phim(t,(38.3,.15),(39.2,-.05),(41.7,.10))),
     'tayT':('nguc',tuple(tT)),'tayP':('nguc',tuple(tP)),'bantayT':.12,'bantayP':.10,'khuyuT':(.5,.8,-.2),'khuyuP':(-.5,.8,-.2),'cotayT':(-.4*lac,0,0),'cotayP':(.4*l2,0,0),
     'chanT':(.24,-.02,.10,0,.55),'chanP':(-.24,.04,.10,0,-.25)}
    h=cham(t)[1];r['gio']=tuple(-h*.16+A(.20+.16*math.sin(t*9),0,.95+.16*math.sin(t*13)));r['gio_tai']=tuple(-h*.05+A(0,0,.03*math.sin(t*18)));r['tai']=0.;q=(t-C0)*7.5;r['taiT']=-.95-.32*math.sin(q)-.5*dap;r['taiP']=-.95-.32*math.sin(q-.9)-.5*dap;return r   # tai phất ngang, hai bên lệch nhịp, không dán ra sau
def muc(t):M=goc(t);return (M[:3,3]+M[:3,2]*1.22)*CO
def dung(long=1):
    global d,m,l;dung_san();d=De(long);d.dien(ham,KHUNG);m=do_san.mam('tray');tap2.vet(2.8)
    l=den('lua_mat',(0,0,0),(0,-1,0),10,.25,'#ff9440')
def dat(t):
    d.khung(t);p,h,n,k=cham(t);M=goc(t);dat_vat(m,p,M[:3,0],M[:3,2]);xe(t,40.2,.25)
    lua=bz(38.30,38.38,t)*(.78+.22*math.sin(t*37)*math.sin(t*11))+.6*max(0,nay(t,C0,1.2,5));do_san.tia_lua(3.+(t-38.3)*.42,p+A(0,-.02,-.004),h,300,max(.05,min(1.25,lua)))
    o=bpy.data.objects['lua_mat'];o.location=p+A(-.42,-.62,.18);o.data.energy=30*lua*(.75+.25*math.sin(t*53));o.rotation_euler=(Vector(muc(t).tolist())-o.location).to_track_quat('-Z','Y').to_euler()
    f=tre(muc,t,.18,38.3);k=bz(38.7,40.2,t);k2=bz(40.6,41.7,t);v=mix(A(-.05,-3.75,.52),f+A(-.72,-1.45,-.18),k);v=mix(v,f+A(-.62,-1.80,-.16),k2);va=.035*nay(t,C0,7,5)+.004*math.sin(t*41)
    may(v+A(va,0,va),f-A(0,0,.16+.10*(1-k)),mix(27,31,k),.10*math.sin((t-C0)*2.3)*bz(38.5,39.,t),net=f,f=4.)
