# python3 nhac-de-giaothua.py su-kien.json ra.wav   nhịp tăng dần theo bản đồ nhịp của phim, mỗi lần bắt một số thì cả bài lên nửa cung; im; hắt xì; bung ở 140 nhịp; xẹp; tuyết; cuộn về đầu
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); TT=np.array(P['T']); D=P['dai']; N=int(round(R*D)); NN=N+4*R; G=globals(); G.update({k:P[k] for k in('IM','SOI','HIT','HAT','CHU','TAN','LOP','GIU','TU','MUOI','BUNGP')}); C={int(k):v for k,v in P['C'].items()}
BUS={k:np.zeros((2,NN)) for k in('nhac','tram','trong','sfx')}
Tg=lambda b:np.interp(b%112,np.arange(len(TT))/4,TT)+D*np.floor(b/112)
def addt(s,t,g=1,pan=0,bus='sfx'):
    i=int(round(t*R)); i=i+N if i<0 else i
    s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
def add(s,b,g=1,pan=0,bus='sfx',tre=0): addt(s,(Tg(b) if b>=0 else Tg(b+112)-D)+tre,g,pan,bus)
hz=lambda m:440*2**((m-69)/12); dn=lambda b:Tg(b+.5)-Tg(b-.5) if b>=.5 else .476
rr=lambda i:np.random.default_rng(i).random()
# ---------- nhạc cụ
def slap(m,d=.3,g=0): f=hz(m); t=tt(d); p=2*np.pi*np.cumsum(f*(1+g*np.exp(-t*14)))/R; x=np.sin(p+2.6*np.exp(-t*16)*np.sin(p)+.5*np.sin(2*p)*np.exp(-t*9)); return np.tanh(2.2*x)*env(d,.002,6)
def ken(ms,d=.28,g=.06):                                                                   # cụm kèn đồng, nhấn
    t=tt(d); o=0
    for m in ms:
        for c in(-.05,.05): f=hz(m+c)*(1-g*np.exp(-t*30)); p=np.cumsum(f)/R; o=o+(2*(p%1)-1)
    o=loc(o,140,900)*.6+loc(o,200,4200)*np.minimum(1,t/.02)*np.exp(-t*7); return o*env(d,.006,4)/len(ms)
def chuong(m,d=1.1): return tron(fm(hz(m),d,4.2,3.5,1.1,9),.35*fm(hz(m+12),d*.6,8,2.01,.6))
def gay(m,d=.34): f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t+1.8*np.exp(-t*26)*np.sin(2*np.pi*f*2*t))+.3*np.sin(4*np.pi*f*t)*np.exp(-t*20))*env(d,.002,10)
def day(ms,d,lo=300,hi=3000):
    t=tt(d); o=0
    for m in ms:
        for c in(-.11,-.04,.05,.12): p=(np.cumsum(np.full(len(t),hz(m+c)))/R+rng.random())%1; o=o+2*p-1
    return loc(o,lo,hi)/len(ms)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.12)
def hh(o=0): return on(.16,18,6500,15000) if o else on(.045,75,7000,16000)
def vo(): return tron(on(.012,200,1000,8000)*.6,np.concatenate([np.zeros(int(.011*R)),on(.012,200,1000,8000)*.7]),np.concatenate([np.zeros(int(.022*R)),on(.2,20,900,9000)]))
def go(f=1250): return tron(tone(f,.07,55,(1,.5,.25)),.3*on(.01,300,2000))
def tamm(f=140,d=.24): return tron(slide(f*1.6,f*.8,d,12,(1,.3)),.2*on(.03,120,400,4000))
def beee(f=430,d=.5,run_=10.5):
    t=tt(d); g=f*(1-.12*t/d)*(1+.035*np.sin(2*np.pi*run_*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900)))
    return y*(.55+.45*np.sin(2*np.pi*run_*t+1))*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.1)
def nay(f=150,d=.35): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*16)+.16*np.sin(2*np.pi*16*t)*np.exp(-t*6)))/R)*env(d,.004,9)
def phup(v=1): return tron(loc(rng.standard_normal(int(R*.22)),120,1500)*env(.22,.003,24)*1.1,.7*nay(105,.22),.25*on(.03,90,1500,7000))*v     # vật rơi vào bông: mềm, tối
def phong(f=170,d=.34): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+1.5*(1-np.exp(-t*9))+.05*np.sin(2*np.pi*24*t)))/R)*np.sin(np.pi*np.minimum(1,t/d))**.7*.8+.3*vut(d,300,2500)  # lông phồng
def bup(f=700,d=.06): return slide(f,f*1.9,d,24,(1,.1))
def chan_(f=420): return tron(bup(f,.05)*.7,.3*on(.02,160,800,5000))
# ---------- bản nhạc: Mi thứ, mỗi số bắt được lên nửa cung
CA=[10,9,8,7,6,5,4,3,2,1]; tong=lambda b:sum(1 for k in CA[1:] if C[k]<=b<HAT)
CH=[[52,55,59,62],[48,52,55,59],[57,60,64,67],[47,51,54,57]]; BA=[28+12,24+12,33,35]
CELL=[(0,0,1),(.75,12,.55),(1.25,0,.8),(1.75,7,.7)]; CELL2=[(0,0,1),(.5,12,.6),(.75,10,.6),(1.25,7,.8),(1.5,3,.7),(1.75,5,.7)]
DIEU=[(0,71),(.5,74),(.75,76),(1.5,79),(2,76),(2.75,74),(3,71),(3.5,69)]
def doan(b0,b1,muc):
    for h in range(int((b1-b0)*4)):
        b=b0+h/4; q=int(round(b*4)); k=q%8; s=tong(b); sw=.012 if q%2 and b<40 else 0
        if k==0: add(kick(50,8,.7),b,.95,0,'trong')
        if muc>1 and k in(3,5): add(kick(50,10,.5),b,.55,0,'trong')
        if k==4: add(tron(snare(),vo()*.7),b,.55,0,'trong')
        if q%2==0 or muc>=3: add(hh(muc>1 and k==6),b,(.20 if q%2==0 else .11),.25*(-1)**q,'trong',sw)
        if muc>=2 and k in(3,7): add(go(1180+60*s),b,.10,-.45,'trong')
        if muc>=4 and k in(6,7): add(snare(),b,.16,.2,'trong')
    for h in range(int((b1-b0)/2)):
        b=b0+2*h; i=int(b//8)%4; s=tong(b); lo=BA[i]+s; lo-=12 if lo>=42 else 0
        for r,iv,g in(CELL2 if muc>=3 else CELL):
            if b+r<b1: add(slap(lo+iv,.32,.6 if iv==12 else 0),b+r,.42*g,0,'tram')
        add(ken([m+s for m in CH[i]],.2),b+.5,.20,-.25,'nhac'); add(ken([m+s for m in CH[i]],.12),b+1.5,.15,.25,'nhac')
        if muc>=3: add(ken([m+s+12 for m in CH[i][1:]],.1),b+1.75,.10,.4,'nhac')
doan(4,8,1); doan(8,16,1); doan(16,24,2); doan(24,32,2); doan(32,38,3); doan(38,44,3); doan(44,50,3); doan(50,54,4); doan(54,57,4)
for h in range(16): b=h/4; add(hh(h%8==6),b,.13+.02*(h%2==0),.3*(-1)**h,'trong'); (h%4==0) and add(go(1200),b,.12,-.3,'trong')                       # tích tắc đầu phim
for h in range(0,16,4): add(kick(50,9,.6),h/4,.5,0,'trong')
for r,m in((0,40),(.75,52),(1.5,40),(2,43),(2.75,55),(3.25,45)): add(slap(m,.3),r,.34,0,'tram')
for b0,oc in((8,0),(16,0),(24,0),(32,0),(40,0),(44,12)):                                       # câu nhạc gảy, tự viết
    for r,m in DIEU:
        if b0+r<b0+4: add(gay(m+oc+tong(b0+r)),b0+r,.17,.15,'nhac'); add(gay(m+oc+tong(b0+r),.2),b0+r+.5,.05,-.5,'nhac')
    for r,m in((4,71),(4.5,69),(5.25,67),(6,64),(6.5,67)): b0<40 and add(gay(m+oc+tong(b0+r)),b0+r,.15,.15,'nhac')
for h in range(int((57-50)*4)): add(gay([64,67,71,74,76,79,83][h%7]+tong(50+h/4)+(12 if h>12 else 0),.2),50+h/4,.10,.5*(-1)**h,'nhac')
b=57                                                                                       # sau cú đáp: chỉ còn tích tắc cho số 1 bé xíu
for h in range(12): add(go(1900+(h%2)*300),57.5+h/2,.11,.2*(-1)**h,'trong')
for r,m in((59,76),(59.5,79),(60,81),(60.5,83)): add(gay(m+tong(59),.25),r,.13,.4,'nhac')
t=tt(Tg(IM)-Tg(57)); add(day([40+tong(58),47+tong(58)],len(t)/R,80,700)*np.linspace(.1,1,len(t))**2,57,.10,0,'nhac')
# ---------- mười cú bắt
for i,k in enumerate(CA):
    c=C[k]; s=tong(c); v=1+.05*i
    add(vut(.26,400,5000),c-.5,.34,(-1)**i*.3); add(phup(v),c,.95); add(phong(190-11*i,.36+.03*i),c+.12,.42); add(kick(52-1.6*i,7-.35*i),c,.55+.05*i,0,'trong')
    add(ken([52+s,59+s,64+s,67+s,71+s],.5 if k>1 else 1.0,.03),c,.30,0,'nhac'); add(chuong(76+s,.8),c,.10,.3,'nhac')
add(beee(400,.42),C[10]+.35,.42); add(slide(300,1100,.2,7,(1,.2)),.55,.20,.5)
for h in range(14): add(chan_(380+30*(h%3)),h*.26-.2,.17,.4)                                 # chân số 10 chạy
add(slide(180,520,Tg(3.3)-Tg(.8),-.6,(1,.35)),.8,.085,.3); add(tron(slide(900,160,.13,12),on(.04,70,500,5000)),3.4,.45)       # dây giãn rồi bật
for b,p in((9.35,.4),(11.35,-.4),(13.8,.4)): add(nay(230,.4),b,.40,p); add(slide(300,760,.3,4,(1,.2)),b,.13,p)
for h in(8.7,9.1,10.6,11,12.6,13.1,13.5): add(bup(520),h,.18,.3)
for b,p in((18.6,-.3),(20.9,.3)): t=tt(.75); add(np.sin(2*np.pi*np.cumsum(170+120*np.sin(np.pi*t/.75)+26*np.sin(2*np.pi*17*t))/R)*env(.75,.03,1.5)+.4*vut(.75,200,1800),b,.23,p)
add(nay(150,.3),18.7,.25); add(vut(.6,250,4200),21,.42,.2); add(on(.5,5,1200,7000,.1),21.2,.14)                            # trượt gối
for h in range(6): add(pizz(hz([64,67,66,69,68,71][h]+tong(24))),25+h,.23,-.4); add(loc(vut(.3,900,6000),900,9000),25+h,.16,.2)   # rón rén, moonwalk
for h in range(13): b=32.4+h*.37; add(slide(340+36*h,520+40*h,.2,6,(1,.3)),b,.09,.7*np.sin(h*1.7)); add(chan_(500),b,.10,.7*np.sin(h*1.7))
for h in range(6): add(vut(.22,400+120*h,4200+500*h),34.3+h*.46,.34,(-1)**h*.6)
for b in(38.8,39.6): add(slide(420,980,.24,6),b,.15,-.3); add(chan_(600),b+.8,.22)
for r,m in((0,76),(.12,81),(.24,88)): add(pizz(hz(m)),40.6+r,.24,.4)
add(phup(.7),41,.5); add(tamm(90,.3),41,.4)
for h in range(6): add(tone(520 if h%2 else 390,.08,18,(1,0,.5,0,.3)),44.2+h*.25,.12,.4)
for h in range(6): add(vut(.3,250,2400),45.5+h*.62,.36,(-1)**h*.7)
for b in(45.55,46.85,48.1): add(slide(330,900,.18,9),b,.16,.4); add(chan_(450),b+.75,.2,.4)
for h in range(18): add(loc(vut(.09,200,2200),200,3000),50.2+h*.15,.22,.7*np.sin(h*.8))        # vỗ cánh
for h in range(7): add(vut(.2,500,7000),50.7+h*.37,.32,(-1)**h*.7)
add(slide(520,760,.8,1.2,(1,.12)),54.3,.10,-.3); add(slide(1500,260,Tg(57)-Tg(55.6),.4,(1,.15)),55.6,.17,.1); add(vut(.5,200,4000),55,.4)
add(kick(34,3.0),57,1.15,0,'trong'); add(nay(66,.9),57,.8); add(on(.6,7,120,2200),57,.36); add(beee(620,.35),57.4,.16,.6); add(beee(700,.3),57.6,.14,-.6)
for h in range(9): add(tone(2100+130*(h%3),.035,60),58.7+h*.28,.20,.6-.07*h); add(bup(1300,.03),58.7+h*.28,.09,.6-.07*h)
add(slide(900,1400,.12,10),61.45,.18); add(beee(900,.22,16),61.9,.13); add(slide(700,1800,.22,8,(1,.1)),62.2,.17)
# ---------- im: chỉ còn gió nền thật nhỏ, một sợi bông rơi, mũi giật, ba hơi hít
n=int((Tg(HAT)-Tg(IM))*R); w=loc(rng.standard_normal(n),90,420)*(1+.4*np.sin(np.arange(n)/R*2.2)); add(w,IM,.036)
t=tt(Tg(SOI)-Tg(64.4)); add(np.sin(2*np.pi*np.cumsum(2300-900*t/t[-1]+90*np.sin(t*9))/R)*np.sin(np.pi*t/t[-1]),64.4,.040,.2)
for h in range(11): h not in(3,4,8) and add(bup(900+90*(h%3),.025),SOI+.3+h*.15,.13)
def hit(d,a,b): t=tt(d); x=rng.standard_normal(len(t)); u=t/d; y=loc(x,a,a*2.6)*(1-u)+loc(x,b,b*2.4)*u; return (y*1.6+.35*beee(330+a*.12,d,7)*u)*u**1.3*np.minimum(1,(d-t)/.03)
for i,(c,d) in enumerate(zip(HIT,(.3,.42,.55))): add(hit(d,420+90*i,900+260*i),c,.36+.12*i)
def hatxi():
    t=tt(.62); x=rng.standard_normal(len(t)); a=sum(g*loc(2*((np.cumsum(520*np.exp(-t*2.4)+90)/R)%1)-1,c*.8,c*1.25) for g,c in((1,900),(.8,1500),(.5,2700)))*np.exp(-t*12)*2.2; return a+loc(x,1400,9500)*np.exp(-np.abs(t-.1)*11)*np.minimum(1,t/.02)*1.3
add(hatxi(),HAT-.12,.8); add(kick(32,2.4),HAT,1.35,0,'trong'); add(on(1.6,3,90,9000),HAT,.5); add(nay(58,1.1),HAT,.7); add(vut(1.1,300,9000),HAT+.05,.6)
for h in range(26): add(bup(500+1100*rr(h),.05),HAT+.3+2.2*rr(h+70),.08,rr(h+140)*1.6-.8)
# ---------- bung 2027: kèn và dây sáng, trống nửa nhịp
for i in range(4): add(ken([[64,71,76],[67,74,79],[71,76,83],[76,83,88]][i],.5,.02),CHU-.35+i*.1,.26,(i-1.5)*.4,'nhac'); add(chuong([76,79,83,88][i],1.6),CHU-.35+i*.1,.2,(i-1.5)*.4,'nhac')
HOA=[[52,59,64,67,71],[48,55,64,67,71],[55,59,62,66,74],[50,57,62,66,69]]; NB=[28,24,31,26]
for j in range(4):
    b=CHU+j*2; d=Tg(b+2)-Tg(b)+.05; add(day([m+12 for m in HOA[j]],d,220,6500),b,.17,0,'nhac'); add(day(HOA[j],d,150,1500),b,.13,0,'nhac')
    f=hz(NB[j]+12); t=tt(d); add(np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f*(1+1.2*np.exp(-t*40)))/R))*np.exp(-t*1.5)*np.minimum(1,(d-t)/.05),b,.55,0,'tram'); add(kick(40,5),b,1.0,0,'trong'); add(tron(snare(),vo()),b+1,.75,0,'trong'); add(kick(46,8),b+1.5,.6,0,'trong')
    for h in range(8 if j%2 else 6): add(hh(),b+h/(4 if j%2 else 3),.16,.3*(-1)**h,'trong')
for r,m in((0,83),(.5,88),(1,86),(1.5,83),(2,79),(2.75,81),(3,83),(4,86),(4.5,88),(5.25,91),(6,90),(6.5,86),(7,81)): add(chuong(m,1.0),CHU+r,.20,.12,'nhac'); add(gay(m-12,.5),CHU+r,.13,-.2,'nhac'); add(chuong(m,.5),CHU+r+.5,.05,-.6,'nhac')
for i,q in enumerate(P['BUNGP']):
    p=q[1]/6; add(slide(500,1500,.2,6,(1,.1)),q[0]-.45,.09,p); add(phup(1.1),q[0],.55,p); add(nay(80,.3),q[0],.35,p); [add(bup(1500+1500*rr(i*20+h),.03),q[0]+.2+1.6*rr(i*20+h+9),.05,p+.3*(rr(h)-.5)) for h in range(14)]
add(day([64,71],1.5,300,2500)*np.exp(-tt(1.5)*2.2),TAN,.10,0,'nhac'); add(slide(620,110,1.1,1.6,(1,.3)),TAN,.12)
# ---------- trụi lông: tuba một mình, răng gõ cầm cập, vải kéo ken két
def tuba(m,d=.4): t=tt(d); f=hz(m)*(1-.05*np.exp(-t*22)); p=np.cumsum(f)/R; return loc(2*(p%1)-1,40,520)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.07)*np.exp(-t*3.5)*1.6
for b,m in((84.5,40),(85.5,47),(86.5,39),(87.5,46),(89,40),(90,47),(91,38),(92,45),(93,35)): add(tuba(m,.32),b,.33,0,'tram')
for b in(85,87,89.5,90.5,91.5,92.5): add(pizz(hz(76 if b%2>1 else 79)),b,.11,.3,'nhac')
for h in range(int((Tg(LOP[0])-Tg(84))*13)): b=84+h*(LOP[0]-84)/((Tg(LOP[0])-Tg(84))*13); (int(b*1.0)%3!=2) and add(on(.012,260,1800,7000),b,.13,-.15)
add(tone(1174,.07,30),88,.16); add(tone(1568,.09,24),88.12,.14); add(slide(420,760,.22,3,(1,.5,.3)),88.65,.15); add(vut(.24,900,5000),88.6,.26)
add(beee(560,.4),85,.16,-.6); add(beee(640,.4),85.2,.14,.6); add(beee(390,.3,15),92.95,.24)
# ---------- tuyết bông: chuông nhỏ, từng cụm đậu xuống, lông mọc lại, rũ
for i,(b,m) in enumerate([(83.5,88),(86.25,83),(88.75,86),(91,81),(92.5,83),(93.5,86),(95.5,88),(96.5,91),(97.5,90),(98,95)]): add(chuong(m,1.4),b,.09,.4*(-1)**i,'nhac')
for j,(b,ms) in enumerate(((94,[52,59,64]),(96,[55,62,67]),(98,[57,64,69]))): add(day(ms,Tg(b+2)-Tg(b),200,1600),b,.09,0,'nhac')
for i,c in enumerate(LOP): add(phup(.7),c,.6); add(phong(200+36*i,.3),c+.05,.32); add(gay([64,67,71,76][i]),c,.18,0,'nhac')
for h in range(9): add(loc(vut(.07,250,3000),200,4000),GIU+h*.13,.42,.5*(-1)**h)
add(phup(1.1),GIU+1.1,.6); add(beee(430,.32),100.1,.22)
for i in range(9): add(chuong([88,86,83,81,79,76,74,71,69][i],.7),TU+.6+i*.62,.17,-.7+i*.17); add(bup(500+60*i,.05),TU+.6+i*.62,.24,-.7+i*.17)     # chín số hiện lại trên lan can
n=int((Tg(MUOI)-Tg(TU+.2))*R); add(vut(n/R,250,2600),TU+.2,.24,.3); add(phong(120,.5),MUOI-1.5,.4,.3); add(phup(1),MUOI-.4,.6,.3)
for r,m in((0,76),(.25,83)): add(pizz(hz(m)),MUOI+.6+r,.22,.3)
for h in range(8):                                                                          # nhịp trở lại, số 10 rón rén
    b=104+h; add(kick(50,8,.6),b,.45 if h%2==0 else .2,0,'trong'); h%2 and add(vo(),b,.22,0,'trong'); [add(hh(),b+q/2,.12,.3*(-1)**q,'trong') for q in range(2)]; add(go(1200),b,.10,-.3,'trong')
    add(slap([40,43,45,47,40,43,45,47][h],.3),b,.34,0,'tram'); add(slap([52,55,57,59,52,55,57,59][h],.2),b+.75,.2,0,'tram')
    if 2<h<7: add(pizz(hz([71,74,72,76][h%4])),b,.22,.35); add(chan_(520),b+.03,.14,.35)
add(vut(.4,300,5500),110.7,.45,-.2); add(slide(900,1500,.12,9),110.35,.17,.4)
for h in range(7): add(chan_(380+30*(h%3)),110.4+h*.23,.17,.4)
# ---------- nhạc né trống, vang ngắn, cuộn đuôi về đầu
bt=np.interp(np.arange(NN)/R,TT,np.arange(len(TT))/4); d=np.ones(NN)
for c in [q for q in range(0,57)]+[CHU+2*j for j in range(4)]+[HAT]:
    i=int(Tg(c)*R); m=int(.2*R); d[i:i+m]=np.minimum(d[i:i+m],1-.45*np.exp(-np.arange(m)/R*15))
BUS['nhac']*=d; BUS['tram']*=.4+.6*d; cam=np.ones(NN); a=int(Tg(IM)*R); z=int(Tg(HAT-.13)*R)
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),350,6500)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
nen=vang(BUS['nhac'],1.0,.2)+BUS['tram']+vang(BUS['trong'],.4,.07)
e=np.ones(NN); k=int(.12*R); e[a:a+k]=np.linspace(1,0,k)**2; e[a+k:z]=0; y=nen*e+vang(BUS['sfx'],.7,.15)
u=np.ones(NN); u[a+k:z]=1.0; y=y*np.where(np.arange(NN)<N,np.interp(bt,[0,3.4,4,82,85,94,110,112],[1.35,1.35,1,1,1.25,1.7,1.45,1.35]),1.35); z_=y[:,:N].copy(); z_[:,:NN-N]+=y[:,N:]; z_=z_.T; z_/=np.percentile(np.abs(z_),99.7); z_=np.tanh(z_*.95); z_*=.7/np.abs(z_).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z_*32767).astype('<i2').tobytes())
