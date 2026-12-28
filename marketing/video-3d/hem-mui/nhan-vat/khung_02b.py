# Dựng lại dáng Bé Dê ở khung 2, 4, 7, 9 của phac/hem-mui-02b.jpg. python khung_02b.py <thư mục ra> [2,4,7,9] [--ti .5] [--mau 24] [--long 2]
import argparse;from chung import *;import be_de as B,do_thu as D
a=argparse.ArgumentParser();a.add_argument('ra');a.add_argument('khung',nargs='?',default='2,4,7,9');a.add_argument('--ti',type=float,default=.5);a.add_argument('--mau',type=int,default=24);a.add_argument('--long',type=int,default=2);a=a.parse_args()
def dem():   # đêm: chàm hắt từ trên, ấm từ tia lửa bên dưới
    for x in list(bpy.data.objects):
        if x.type=='LIGHT':bpy.data.objects.remove(x)
    W=bpy.context.scene.world.node_tree.nodes['Background'].inputs;W[0].default_value=(*lin('#2a3f78'),1);W[1].default_value=.5
    den('chinh',(-2.2,-4.6,2.6),(0,0,1.2),150,1.8,'#dfe6ff');den('vien',(2.4,2.2,3.),(0,0,1.3),420,1.2,'#5f8cff');den('vien2',(-2.8,1.8,2.2),(0,0,1.3),260,1.,'#4fb4ff');den('am',(2.4,-2.6,.5),(0,0,1.),90,1.,'#ffb060')
def chieu():
    for ten,cs,mau in(('chinh',230,'#ffd9b0'),('vien',330,'#ff9a5c'),('vien2',220,'#ff7fb4')):l=bpy.data.lights[ten];l.energy=cs;l.color=lin(mau)
NEN={2:'#a8706c',4:'#a8706c',7:'#26345c',9:'#26345c'}
CAI={2:('ngap_choi','ngap',dict(miT=.86,miP=.80,nhin=(.5,-.1),dau=(-.14,-.10,.12)),((-1.1,-6.6,1.15),(-.05,0,1.10),84)),
 4:('do_mam','nghi_ngo',dict(miT=.56,miP=.60,mayT=.2,mayP=.1,nhin=(.75,.0),lech=0,cuoi=-.75,dau=(-.10,.06,.28)),((-.6,-6.6,1.0),(-.04,0,1.12),82)),
 7:('keo_non','quyet',dict(dau=(.12,-.02,-.30),nhin=(-.5,-.05)),((.55,-4.2,1.50),(.04,-.1,1.50),92)),
 9:('ngoi_mam','cuoi_het',dict(dau=(-.46,.14,-.22),nhin=(-.3,-.15)),((-.5,-5.7,1.25),(-.04,-.05,.78),80))}
for k in map(int,a.khung.split(',')):
    canh(810,1080,a.mau,a.ti,nen=NEN[k]);(chieu if k<5 else dem)();d=B.dung(a.long);t,n,them,may=CAI[k];d.dat(1,**{**B.TU_THE[t],**B.NET[n],**them})
    if k==2:D.choi(*B.CHOI_NGAP)
    if k==4:D.choi(*B.CHOI_DUNG);D.mam(d.diem('tayP')+A(-.10,-.02,.105),xoay(.22,-.20,0))
    if k==9:D.mam((0,-.14,.055),to=1.55)
    may_quay(*may,f=7);print(k,round(chup(f'{a.ra}/k{k}.png'),1),flush=True)
