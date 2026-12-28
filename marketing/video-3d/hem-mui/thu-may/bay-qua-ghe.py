"""Cảnh thử máy dựng, 3 giây: Vịt bay qua ba ghế đỏ (máy quay chạy theo), rồi lao tới tường loa trước mặt Trâu (máy đứng yên)."""
import math,san,duong as DG,vit,trau
from mathutils import Vector as V,Matrix as M
DAI,CAT=3.,1.5
DEN=[]
PHU_DE=[(.15,1.35,'Ngó đâu, tới đó.'),(1.6,2.95,'Ê, thắng sao? Thắng sao?')]
TIENG=[(.12,'../tieng/te-47/03-de-1.flac',0),(1.58,'../tieng/te-47/08-vit-2.flac',0)]
def dung():
    global VT,TR,CHA
    DEN.clear()
    import bpy
    san.dung('dem',2);VT=may.nhan_vat(vit.dung);may.nhan_vat(VT.long,1);TR=may.nhan_vat(trau.dung)
    CHA=bpy.data.objects.new('co-trau',None);bpy.context.scene.collection.objects.link(CHA);CHA.scale=(.47,)*3;TR.goc.parent=CHA
    # đèn riêng cho nhân vật, mỗi cảnh một bộ, đứng yên trong cảnh nên máy vẫn tách lớp được: (cảnh, chỗ đặt, rọi vào, cỡ, sức, màu)
    for i,(c,a,b,co,e,mau)in enumerate(((0,(-1.6,-6.6,2.6),(1.3,-4.0,.8),1.6,95,(1,.80,.58)),(0,(3.6,-1.6,3.4),(1.0,-4.2,.9),1.2,150,(.45,.85,1.)),(0,(2.6,-7.2,3.0),(1.2,-4.0,.9),1.,90,(1.,.35,.62)),
                                       (1,(3.6,2.9,2.3),(1.6,.6,.8),1.2,75,(1,.82,.62)),(1,(-1.0,-1.4,3.2),(1.8,1.2,1.0),1.,170,(1.,.38,.66)),(1,(3.4,-2.4,3.2),(1.8,1.2,1.0),1.,130,(.42,.9,1.)))):
        l=bpy.data.lights.new(f'nv-{i}','AREA');l.size=co;l.energy=e;l.color=mau;l.spread=math.radians(110);o=bpy.data.objects.new(f'nv-{i}',l);bpy.context.scene.collection.objects.link(o);o.location=a;o.rotation_euler=(V(b)-V(a)).to_track_quat('-Z','Y').to_euler();DEN.append((c,l,e))
def bat_den(c):
    for k,l,e in DEN:l.energy=e if k==c else 0
def m(t,a,b):x=min(1,max(0,(t-a)/(b-a)));return x*x*(3-2*x)
def tron(a,b,u):return tuple(x+(y-x)*u for x,y in zip(a,b))
def xoay(h):
    """hướng mặt tính bằng độ: 0 là nhìn về -y"""
    return math.degrees(math.atan2(h[0],-h[1]))
def vit_tren_van(s,quay_mat,thap,**k):
    """s: giây trên đường chạy. Đứng ngang ván, người quay về bên trái hướng chạy"""
    d=DG.duong_vit(s);h,n,p=V(d.h),V(d.n),V(d.p);b=n.cross(h);van=M((h,b,n)).transposed().to_4x4();van.translation=p+n*.082
    g=xoay((-h.y,h.x));tam=p+n*.122;G=M.Translation((tam.x,tam.y,tam.z-thap))@M.Rotation(math.radians(g),4,'Z');I=G.inverted();c=lambda q:tuple(I@(tam+h*q))
    dc=V((0,0,0));ta=k.pop('ta',.27);cao=k.pop('cao',.42);lac=k.pop('lac',0)
    VT.dat(0,goc=(*G.translation,g),chanP=c(.125),chanT=c(-.125),xoay_chanT=8,xoay_chanP=-8,tayP=(-ta,-.05,cao+lac),tayT=(ta,-.03,cao-lac),dau=(k.pop('cui',0),0,quay_mat),van=van@M.Scale(.085,4),**k);return tam
def trau_dat(x,y,g,t,**k):CHA.location=(x,y,0);TR.dat(round(t*60),goc=(0,0,0,g),**k)
def canh(t):
    bat_den(0 if t<CAT else 1);may.cua(.35 if t<CAT else .5)
    if t<CAT:
        s=DG.VIT.moc('bay')[0]-.22+t*.66;bay=m(t,.3,.55)*(1-m(t,1.2,1.4));rung=.02*math.sin(t*31)
        q=vit_tren_van(s,-52,.045*(1-bay)+.05*m(t,1.28,1.4),hong=(8-10*bay,0,-8),nguc=(4,-5*bay,-10),lac=.07*bay+rung,ta=.25+.05*bay,cao=.36+.16*bay,bantayT=.15,bantayP=.15,miT=.12,miP=.12,mayT=.5,mayP=.5,mieng=(.25+.5*bay,.5,.1),nhin=(-.45,.2),duoi=(18*bay,6*math.sin(t*20)),cui=-6*bay)
        trau_dat(2.45,-3.55,-78,t,tayT=tron((.66,-.5,1.66),(.62,-.75,2.55),m(t,.35,.8)),tayP=tron((-.66,-.5,1.66),(-.62,-.75,2.55),m(t,.4,.85)),bantayT=.6,bantayP=.6,co=(0,0,0),dau=(-4*bay,0,34-60*m(t,.2,1.3)),nhin=(.7-1.4*m(t,.2,1.2),.1),miT=.1,miP=.1,mayT=.8*bay,mayP=.8*bay)
        y=q.y;may.quay((-1.6,-6.45+.30*(y+5.2),.52),(.95,y+.28,.72+.35*q.z),27,1.2*math.sin(t*2.1))
    else:
        u=t-CAT;s=2.26+u*.76-.10*u*u;so=m(u,.1,.35);dung_=m(u,.95,1.25)
        vit_tren_van(s,-66+10*so,.03+.035*so*(1-dung_),hong=(6,0,-14),bung=(-6*dung_,7*so,0),nguc=(-4,6*so,-22),lac=.05*math.sin(u*17)*so*(1-.7*dung_),ta=.28,cao=.48+.08*so,bantayT=0,bantayP=0,miT=0,miP=0,mayT=1.,mayP=1.,mieng=(.35+.5*so+.1*math.sin(u*24),-.1,.35),nhin=(-.25,.05),duoi=(20,8*math.sin(u*22)),cui=-4)
        trau_dat(2.28,.42,172+14*m(u,.2,1.),t,hong=(0,2,0),nguc=(4,0,10*m(u,.2,1.)),dau=(4,0,34-58*m(u,.15,1.)),tayT=tron((.66,-.5,1.66),(.44,-1.0,2.5),m(u,.45,.8)),tayP=tron((-.66,-.5,1.66),(-.44,-1.0,2.5),m(u,.5,.85)),bantayT=.5,bantayP=.5,nhin=(.7-1.3*m(u,.1,.8),-.3),miT=.08,miP=.08,mayT=m(u,.3,.6),mayP=m(u,.3,.6))
        may.quay((2.72,3.28,.70),(1.62,.75,.80),23)
