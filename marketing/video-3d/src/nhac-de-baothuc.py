# python3 nhac-de-baothuc.py su-kien.json ra.wav [danh-sach.md]   Tập 5, 120 nhịp/phút, Fa trưởng, 80 nhịp. Tự tổng hợp hết.
# Tíc tắc làm bộ gõ; đập chăn thành câu trống; kẹt trần nhạc úp ngược; đấu bò gảy đàn vỗ tay; giường đua thả nhịp banjo + 808; im một giây; hộp nhạc ru; tua băng thật; BEEE đè cả ban nhạc; đồng hồ nảy leo thang rồi rơi về đầu
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); B=P['B']; D=P['dai']; N=int(round(R*D)); NN=N+3*R; globals().update({k:v for k,v in P.items() if k.isupper() and k not in('B','D','R','N')}); BUS={k:np.zeros((2,NN)) for k in('nhac','tram','kick','sfx')}; SO={}
def add(s,b,g=1,pan=0,bus='sfx'):
    i=int(round(b*B*R))
    if i<0: i+=N
    s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
def k(ten,s,b,g=1,pan=0): SO.setdefault(ten,[]).append(round(b*B,2)); add(s,b,g,pan)                  # tiếng theo hình, có ghi sổ để nộp danh sách
hz=lambda m:440*2**((m-69)/12); rn=lambda i:np.random.default_rng(int(i)).random()
def cao(x,s): n=int(len(x)/2**(s/12)); return np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x)                       # đổi cao độ
# ---------- nhạc cụ
def gay(m,d=.7,sang=.55,tat=.996):                                                       # dây gảy: vòng trễ có lọc, làm theo từng vòng cho nhanh
    f=hz(m); n=int(round(R/f)); r=np.random.default_rng(m*7+3); x=r.uniform(-1,1,n); x=x*sang+np.roll(x,1)*(1-sang); k=int(np.ceil(R*d/n)); o=np.empty(k*n)
    for i in range(k): o[i*n:(i+1)*n]=x; x=tat*(.5*x+.5*np.roll(x,1))
    t=np.arange(len(o))/R; return o*np.minimum(1,t/.001)*np.minimum(1,(t[-1]-t)/.03)
KHO={}
def banjo(m,d=.42):
    if (m,d) not in KHO: x=gay(m,d,.95,.985); x=loc(x,260,9000)+.7*loc(x,900,2600); KHO[m,d]=x*np.exp(-tt(1)[:len(x)] if len(x)<=R else -np.arange(len(x))/R*4)/np.abs(x).max()
    return KHO[m,d]
def dan(m,d=.9):
    if ('d',m,d) not in KHO: x=gay(m,d,.35,.997); KHO['d',m,d]=x/np.abs(x).max()
    return KHO['d',m,d]
def hop_(m,d=1.6): f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.exp(-t*9)*np.sin(2*np.pi*f*3.98*t)+.12*np.exp(-t*26)*np.sin(2*np.pi*f*9.1*t))*env(d,.002,3.2)
def phim(m,d=1.4): f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t+.9*np.exp(-t*5)*np.sin(2*np.pi*f*t)))*env(d,.006,2.4)*(1+.12*np.sin(2*np.pi*4.6*t))
def t808(m,d=.55,g=0): f=hz(m); t=tt(d); p=2*np.pi*np.cumsum(f*(1+g*(1-np.exp(-t*9)))+f*1.4*np.exp(-t*45))/R; return np.tanh(2.2*np.sin(p))*env(d,.003,3.4)
def keo_(m,d=.5):                                                                        # vĩ cầm quê
    f=hz(m); t=tt(d); g=f*(1-.05*np.exp(-t*22))*(1+.006*np.sin(2*np.pi*6*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; return loc(x,f*.9,5200)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)*.8
def vo(): return tron(on(.13,28,1200,9000)*.8,on(.03,70,1500,8000)*.5,.35*tone(210,.1,34,(1,.4)))
def tic(o=0): return tron(tone(2350 if not o else 1720,.05,85,(1,.5)),.5*on(.02,160,2500,12000))   # tíc, tắc
def hat(): return on(.06,60,6500,15000)
def go_(f=900): return tone(f,.07,48,(1,.35,.1))
def bing(f=130,d=.5): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t*13)+.25*np.sin(2*np.pi*13*t)*np.exp(-t*4)))/R)*env(d,.004,6)   # lò xo nệm
def phich(v=1): return tron(on(.09,45,250,2600)*.8,.9*slide(190,70,.16,16,(1,.3)))*v          # vải đập vải
def bep(v=1): return tron(on(.03,110,900,9000)*.8,.9*on(.09,40,250,2200),.5*tone(240,.08,40))*v   # tát
def be(f=430,d=.55,ru=9.5):
    t=tt(d); g=f*(1-.10*t/d)*(1+.04*np.sin(2*np.pi*ru*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900))); return y*(.55+.45*np.sin(2*np.pi*ru*t+1))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
def reng(d,v=1,cao=0):                                                                   # chuông đồng: hai chén lệch cao, búa gõ 32 lần mỗi giây
    n=int(R*d); o=np.zeros(n+R)
    for i in range(int(d*32)):
        f=(2093 if i%2 else 2489)*2**(cao/12); t=tt(.2); s=sum(a*np.sin(2*np.pi*f*k*t) for a,k in((1,1),(.6,2.76),(.35,5.4),(.3,.5)))*np.exp(-t*17)+.35*on(.2,90,3000,12000); j=int((i/32+.002*rn(i))*R); o[j:j+len(s)]+=s*(.8+.2*rn(i+9))
    o=o[:n+int(.25*R)]; o*=np.minimum(1,(len(o)-np.arange(len(o)))/(.2*R)); return o/np.abs(o).max()*v
def cuoi_(f=900,n=4): return tron(*[np.concatenate([np.zeros(int(R*.085*i)),slide(f*(1-.05*i),f*.72*(1-.05*i),.07,18,(1,.5,.25))]) for i in range(n)])   # hí hí
def ngay(d=.95,f=74): t=tt(d); x=2*((f*t*(1+.1*np.sin(np.pi*t/d)))%1)-1; return (loc(x,80,620)*(.6+.4*np.sin(2*np.pi*23*t))+.35*loc(rng.standard_normal(len(t)),300,1500))*np.sin(np.pi*np.clip(t/d,0,1))**1.4
def huyt(d=.6): t=tt(d); return np.sin(2*np.pi*np.cumsum(1500-620*t/d)/R)*np.sin(np.pi*t/d)*.5
def bo_(x,b0,b1): return b0<=x<b1
# ---------- kho tiếng hoạt hình
def loxo(f=170,d=.7,r=15): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.45*np.sin(2*np.pi*r*t*(1-.35*t/d))*np.exp(-t*3.2)+.5*np.exp(-t*18)))/R+.8*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*7))*env(d,.003,4.2)
def movit(f=300,d=.2): t=tt(d); g=f*(1+.35*np.sin(np.pi*t/d)); p=np.cumsum(g)/R; x=np.sign((p%1)-.32)*.5; return (loc(x,700,1500)+.7*loc(x,2300,3600)+.4*loc(x,250,600))*np.sin(np.pi*t/d)**.4
def sao(a,b,d,ru=0): t=tt(d); f=a*(b/a)**(t/d)*(1+ru*np.sin(2*np.pi*7*t)); p=2*np.pi*np.cumsum(f)/R; return (np.sin(p)+.12*np.sin(2*p)+.05*loc(rng.standard_normal(len(t)),900,6000))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)     # sáo trượt
def nut(f=600): return tron(slide(f*.45,f*2.1,.06,20,(1,.2)),.4*on(.012,200,2000,9000))              # rút nút chai
def buphoi(d=.25): return on(d,13,500,5200,.004)*.9
def rit(a=900,b=2300,d=.45): t=tt(d); f=(a+(b-a)*t/d)*(1+.03*np.sin(2*np.pi*31*t)); p=np.cumsum(f)/R; return (loc(2*(p%1)-1,800,7000)*.6+.5*loc(rng.standard_normal(len(t)),1500,7000))*np.sin(np.pi*np.clip(t/d,0,1))**.5   # bánh trượt
def dia(d=.3,n=2.5,r=0):                                                                                 # rê đĩa
    t=tt(d); v=np.sin(2*np.pi*n*t/d); x=loc(rng.standard_normal(len(t)),300,8000); q=np.cumsum(v)*2.6; s=x[np.clip((q-q.min()).astype(int),0,len(x)-1)]; return (s*.8+.6*np.sin(2*np.pi*np.cumsum(240+420*np.abs(v))/R)*np.abs(v))*np.abs(v)**.4*np.minimum(1,(d-t)/.02)
def chieng(d=1.6,f=196): t=tt(d); return sum(a*np.sin(2*np.pi*f*q*t+1.4*np.exp(-t*2)*np.sin(2*np.pi*f*.51*t))*np.exp(-t*c) for a,q,c in((1,1,2),(.7,1.52,2.6),(.5,2.35,3.5),(.35,3.7,5),(.2,5.9,8)))*np.minimum(1,t/.004)
def choe(d=1.1): return tron(on(d,4.5,3500,15000)*.8,on(.3,14,1500,9000)*.5)                         # chũm chọe
def vo_(): return tron(*[np.concatenate([np.zeros(int(R*.004*i*(1+rn(i*5)))),on(.09,45,2500,14000)*(.4+.6*rn(i+3))]) for i in range(7)])  # vụn rơi
def thuy(): return tron(*[np.concatenate([np.zeros(int(R*.35*rn(i*7)**1.3)),tone(2600+3800*rn(i),.16,26,(1,.4))*(.3+.5*rn(i+11))]) for i in range(12)])
def moc(f=150): return tron(tone(f,.3,14,(1,.55,.35,.2)),on(.05,60,400,5000)*.8,on(.18,16,120,900)*.6)          # gỗ va
def rung_(d=.6,f=70): t=tt(d); return loc(rng.standard_normal(len(t)),f,520)*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*env(d,.01,3)
def hut(d=.4): x=on(d,9,400,9000)[::-1]; return x*np.linspace(.2,1,len(x))                           # hút vào
def gam_(d=.6): t=tt(d); f=78+26*np.sin(np.pi*t/d); x=2*((np.cumsum(f)/R)%1)-1; return np.tanh(2.5*(loc(x,90,1100)+.5*loc(x,1500,2600)))*(.6+.4*np.sin(2*np.pi*27*t))*np.sin(np.pi*t/d)**.6     # giường gầm như bò
def khit(d=.32): t=tt(d); return loc(rng.standard_normal(len(t)),500,3400)*np.sin(np.pi*t/d)**.5*(1+.5*np.sin(2*np.pi*38*t))       # xì mũi
def to_(f=440,n=1): return tron(*[np.concatenate([np.zeros(int(R*.02*i)),loc(np.tanh(3*np.sin(2*np.pi*f*q*tt(.34))),300,4200)*env(.34,.02,5)]) for i,q in enumerate((1,1.26,1.5)[:n+1])])      # kèn đồ chơi xe
def vo8(): return on(.05,60,900,9000)                                                                    # vải phất
def o_(d=.3,f=420): t=tt(d); x=2*((np.cumsum(f*(1-.25*t/d))/R)%1)-1; return (loc(x,350,700)+.5*loc(x,900,1300))*np.sin(np.pi*t/d)**.6                                      # "ô"
def ha_(f=520,d=.12): t=tt(d); x=2*((np.cumsum(f*(1+.2*np.exp(-t*30)))/R)%1)-1; return (loc(x,700,1500)+.4*loc(x,2400,3300)+.25*on(d,20,1500,6000))*np.sin(np.pi*t/d)**.5
def cuoi2(f=560,n=5,x=.95): return tron(*[np.concatenate([np.zeros(int(R*.095*i)),ha_(f*x**i)]) for i in range(n)])     # khà khà của đồng hồ
def ngap_(d=1.2): t=tt(d); u=t/d; f=300+260*np.sin(np.pi*u**.7)-90*u; x=2*((np.cumsum(f*(1+.012*np.sin(2*np.pi*5*t)))/R)%1)-1; return (loc(x,300,900)*(1-u)+loc(x,600,1500)*np.sin(np.pi*u)+.25*loc(rng.standard_normal(len(t)),600,3500))*np.sin(np.pi*u)**.6
def o2(d=.5): t=tt(d); f=120-45*t/d; x=2*((np.cumsum(f*(1+.18*np.sin(2*np.pi*19*t)))/R)%1)-1; return np.tanh(2*loc(x,110,900))*np.sin(np.pi*t/d)**.35       # ợ
def giay_(d=.5): x=rng.standard_normal(int(R*d)); e=np.repeat(np.random.default_rng(5).random(int(d*90)+1)**3,R//90+1)[:len(x)]; return loc(x*e,700,7000)     # vải, giấy sột soạt
def bong_(f=95): return tron(slide(f*2,f,.25,13,(1,.4,.2)),on(.03,90,300,2500)*.5)                   # bóng rổ
def rengc(d,v,c,nhanh=32,mep=0):                                                                         # chuông theo tâm trạng
    n=int(R*d); o=np.zeros(n+R)
    for i in range(int(d*nhanh)):
        f=(2093 if i%2 else 2489)*2**((c+mep*i/max(1,d*nhanh))/12); t=tt(.22); s=sum(a*np.sin(2*np.pi*f*q*t) for a,q in((1,1),(.6,2.76),(.3,5.4),(.4,.5)))*np.exp(-t*15)+.3*on(.22,90,3000,12000); j=int((i/nhanh+.002*rn(i))*R); o[j:j+len(s)]+=s*(.8+.2*rn(i+9))
    o=o[:n+int(.2*R)]; o*=np.minimum(1,(len(o)-np.arange(len(o)))/(.15*R)); return o/np.abs(o).max()*v
def cu(b,v=1,than=None,ten='',duoi=None,pan=0,f=44):                                                     # cú va ba lớp: đánh, thân vật, đuôi; phần giữa 150-900 Hz để loa điện thoại nghe được
    add(kick(f,5),b,.8*v,0,'kick'); add(tron(on(.03,80,900,9000),.9*slide(420,130,.12,16,(1,.6,.35))),b,.55*v,pan)
    if than is not None: k(ten,than,b,.7*v,pan)
    if duoi is not None: add(duoi,b+.06,.35*v,-pan)
# ---------- nhạc
CH=[(41,[60,65,69,72]),(38,[60,65,69,74]),(43,[58,62,65,70]),(36,[58,64,67,72])]; QUE=[(41,[65,69,72,77]),(46,[65,70,74,77]),(43,[62,67,70,74]),(36,[64,67,72,76])]
def ve8(b,m,v=.3): add(t808(m,.42),b,v,0,'tram'); add(dan(m+12,.4),b,v*.35,0,'nhac')
ME=[(0,72),(.5,74),(1,77),(2,74),(2.5,72),(3.5,69),(4,70),(4.5,72),(5,74),(6.5,72),(7,69),(7.5,67)]
for q in range(160):                                                                                      # tíc tắc
    b=q/2
    if bo_(b,DUA,HAT+2.2) or bo_(b,*TUA) or bo_(b,IM,TACH+.8): continue
    add(tic(q%2),b,.11 if not bo_(b,42,60) else .17,(-.3,.3)[q%2],'nhac')
def beat(b0,b1,day=1,ga=1):
    for q in range(int(round((b1-b0)*4))):
        b=b0+q/4; r=b%4; sw=.05 if q%2 else 0; lo,hop=CH[int(b//4)%4]
        if r in(0,1.5,2.5): [add(dan(m),b+.012*i,(.15 if r else .19)*ga,(i-1.5)*.25,'nhac') for i,m in enumerate(hop)]
        if r in(0,2) or (day>1 and r in(.75,2.5,3.75)): add(kick(47,8,.6),b,.62 if r in(0,2) else .42,0,'kick')
        if r in(1,3): add(vo(),b,.32)
        add(hat(),b+sw,(.05,.03,.09,.035)[q%4],(.3,-.3)[q%2],'nhac')
        if r in(0,.75,2.5,3.5): ve8(b,lo+(12 if lo<38 else 0)-12+(7 if r==3.5 else 0),.34*ga)
        for m0,m in ME:
            if abs(b%8-m0)<.01: add(dan(m+12,.6),b,.13*ga,.25,'nhac'); add(hop_(m+12,.5),b,.045*ga,-.25,'nhac')
beat(0,5.75); beat(6.5,NEM); beat(8.5,14.5,2,.8)
for q in range(8): add(vo(),15+q/8,.05+.03*q,(-1)**q*.3)                                                 # dồn vào cú to
for i,(m) in enumerate((65,69,72,77,81,84)): add(hop_(m,1.6),16.5+i*.5,.10,(i-2.5)*.2,'nhac')             # lông rơi: nhạc loãng ra
for q in range(12):                                                                                       # lộn ngược: phách úp ngược, đàn chạy ngược
    b=18.5+q/4
    if b<20: add(dan([65,72,69,77][q%4]+12,.5)[::-1].copy(),b-.6,.12,.3*(-1)**q,'nhac'); add(kick(47,9)[::-1][-int(.2*R):].copy(),b-.3,.18 if q%2==0 else 0,0,'nhac')
for r,m in((20.75,41),(21.25,41),(21.75,40),(22.25,40),(22.75,39)): ve8(r,m,.34)
# đấu bò: rải đàn, vỗ tay, bước hạ
for i,(b,c) in enumerate(((25.75,(53,57,60,65)),(26.25,(53,57,60,65)),(26.5,(51,55,58,63)),(27,(49,53,56,61)),(27.25,(49,53,56,61)),(27.5,(48,52,55,60)),(27.75,(48,52,55,60)))): [add(dan(m+(12 if j>1 else 0),.7),b+j*.03,.24,(j-1.5)*.3,'nhac') for j,m in enumerate(c)]
for b in(25.75,26,26.25,26.75,27,27.25): add(vo(),b,.30,.3); add(vo(),b+.03,.2,-.4)
for q in range(6): add(vo(),27.25+q/8,.08+.05*q,(-1)**q*.4)
# THẢ NHỊP: banjo cuốn + 808 + trống đôi + vĩ cầm
CUON=[0,2,1,3,2,1,3,2]; VC=[(0,77,.45),(.5,79,.2),(.75,81,.2),(1,84,.45),(1.5,81,.2),(1.75,79,.2),(2,77,.7),(3,74,.2),(3.25,77,.2),(3.5,79,.45)]
for q in range(int((BAY-DUA)*4)):
    b=DUA+q/4; bar=int((b-DUA)//2)%4; lo,hop=QUE[bar]; r=(b-DUA)%2
    add(banjo(hop[CUON[q%8]]+(12 if q%8==3 else 0)),b,.27 if q%4==0 else .2,(.35,-.35)[q%2],'nhac')
    if r in(0,.75,1.25): add(kick(48,6,.8),b,.85,0,'kick')
    if q%4==2: add(vo(),b,.42,.1); add(banjo(lo+24,.3),b,.18,-.2,'nhac')
    add(hat(),b,.10 if q%2 else .06,.3,'nhac')
    if r in(0,.75,1.25,1.75): add(t808(lo-12+(12 if lo<40 else 0)+(12 if r==1.75 else 0),.4,.2),b,.5,0,'tram'); add(dan(lo+12,.3),b,.14,0,'nhac')
for b0 in(DUA,DUA+4): 
    for r,m,d in VC: add(keo_(m+(5 if b0>DUA else 0),d*.55),b0+r,.12,-.4,'nhac'); add(keo_(m-8+(5 if b0>DUA else 0),d*.55),b0+r,.06,.4,'nhac')
add(choe(),DUA,.4,.2); add(choe(.7),DUA+4,.3,-.2)
# lơ lửng: trống tắt, hợp âm sáng leo lên rồi tụt
for i,m in enumerate((65,69,72,76,79,84,88,91)): add(phim(m,1.8),BAY+.15+i*.25,.11,(i-3.5)*.2,'nhac')
[add(phim(m,2.2),BAY,.07,p,'nhac') for m,p in((53,-.3),(60,.3),(67,0))]
# hộp nhạc ru
RU=[(0,77),(1,72),(2,74),(2.5,72),(3,69),(4,70),(4.5,72)]
for b0 in(CHUI+.3-3.1,): 
    for r,m in RU:
        if b0+r>48.6 and b0+r<TUA[0]: add(hop_(m+12),b0+r,.13,.15,'nhac')
for r,m in((49.5,77),(50.5,72),(51.5,74),(52,72),(66.75,77),(67.25,72),(67.75,74),(68.25,69)): add(hop_(m+12),r,.12,.15,'nhac'); add(hop_(m,1.2),r,.05,-.2,'nhac')
for i,b in enumerate(np.arange(50.5,52.1,.5)): add(pizz(hz((53,57,60,56)[i])),b,.30,-.2,'nhac')           # rón rén
# BEEE: trống dồn dưới tiếng be, lên nửa cung mỗi hai nhịp
beat(57.5,59.5,1,.7)
for q in range(20):
    b=BE[0]+q/4; m=41+int((b-60)//2)
    if q%2==0: add(kick(48,7,.8),b,.75,0,'kick'); ve8(b,m-0,.42)
    if q%4==2: add(vo(),b,.4)
    add(hat(),b,.09,.3,'nhac'); add(banjo(m+24+[0,4,7,12][q%4]),b,.16,(-1)**q*.3,'nhac')
# đoạn nảy và về đầu
beat(70.5,72,1,.8); beat(72,80,2)
# ---------- tiếng theo hình
k('Chuông réo khoái chí',rengc(.32,1,0),-.02,.36,.4); k('Chuông réo khoái chí',rengc(.24,1,1),1.27,.32,.4); k('Chuông réo khoái chí',rengc(.24,1,2),2.52,.32,.4); k('Chuông réo khoái chí',rengc(.28,1,3),3.72,.34,.4)
k('Lấy đà hít gió',hut(.22),.5,.4,.2); k('Tay quất gió',vut(.18,600,6000),.72,.55,.3); k('Xẹp như bánh tráng',sao(1500,260,.13),.68,.32,.4); add(kick(50,9),1,.45,0,'kick'); k('Gió trượt hụt',vut(.26,1200,8000),1,.5,.6); k('Bật dậy lò xo',loxo(330,.4,17),1.18,.4,.4)
k('Lấy đà hít gió',cao(hut(.2),3),1.75,.4,.2); k('Ngả ngửa kéo dây',sao(420,900,.42,.02),1.5,.22,.4); k('Tay quất gió',vut(.2,500,5000),2.05,.55,.3); add(kick(50,9),2.25,.45,0,'kick'); k('Vèo qua mũi',sao(2300,900,.2),2.25,.3,.6); k('Đồng hồ khà khà',cuoi2(620,4),2.6,.30,.45)
k('Lấy đà hít gió',cao(hut(.2),5),3.02,.4,.2); k('Tách đôi dây thun',cao(loxo(150,.3,24),7),3.2,.35,.4); cu(3.5,.9,moc(190),'Đập mặt tủ gỗ',vo_(),.4); k('Rung cả tủ',rung_(.35),3.55,.3,.4); k('Ráp lại cái tách',tron(nut(900),tone(2093,.3,12,(1,.3))),3.74,.4,.4)
k('Nhún rồi nhảy',sao(300,1100,.3),4.3,.26,.2); k('Đáp lên đầu, bóp mỏ vịt',movit(340,.2),LENDAU,.45); k('Nhảy lò cò trên đầu',go_(1250),5.25,.25,.1); k('Nhảy lò cò trên đầu',go_(1400),5.5,.25,-.1)
k('Tay quất gió',vut(.24,400,5200),TUTAT-.4,.6); cu(TUTAT,1.25,bep(1.2),'Tự tát đầu',on(.3,10,300,3000)); k('Sao xoay quanh đầu',tron(*[np.concatenate([np.zeros(int(R*.07*i)),tone(1800+420*(i%3),.18,18,(1,.2))]) for i in range(6)]),TUTAT+.25,.2,.2); k('Bé Dê "be" nhỏ',be(330,.3),TUTAT+.16,.32)
k('Đồng hồ khà khà',cuoi2(700,5,1.03),7.0,.28,.4); k('Vơ gối sột soạt',giay_(.3),NEM-.8,.5,-.2); k('Ném gối',vut(.34,250,5500),NEM-.12,.65); k('Đồng hồ thụp xuống',sao(900,300,.15),NEM-.25,.24,.4); cu(KINH,1.15,phich(1.5),'Gối dán kín màn hình',on(.25,10,150,1200)); k('Gối trượt kin kít',sao(780,300,.36,.05),KINH+.3,.22); k('Đồng hồ chuồn xuống chăn',vut(.2,700,3000),LAN-.2,.35,.3)
k('Bật dậy trên nệm',loxo(140,.45,13),DUNGD,.45)
NOT=[53,56,58,60,63,65,68,70,72,75,77,80,84]                                                               # mỗi cú một nốt, leo thang
VAI_=[lambda:phich(1.3),lambda:movit(260,.16),lambda:bong_(120),lambda:tron(phich(),nut(500)),lambda:loxo(240,.25,20),lambda:moc(260),lambda:buphoi(.2)]
TV=['Đập: vải bụp','Đập: mỏ vịt','Đập: trống bụng','Đập: nút chai','Đập: lò xo','Đập: gỗ cộp','Đập: xì hơi']
for i,(c,x) in enumerate(DAP):
    k('Tay quất gió',cao(vut(.16,400,4200),i*.7),c-.3 if i<4 else c-.2,.4,x*.3); cu(c,.62+.03*i,VAI_[i%7](),TV[i%7],None,x*.25,46+i); add(banjo(NOT[i],.4),c,.42,x*.3); add(dan(NOT[i]-12,.5),c,.35,-x*.3)
    if i<12: k('Cục chăn trồi lên',cao(nut(420),i),c+.14,.26,-x*.3)
    if i in(1,3,5,8): k('Chuông bịt trong chăn',loc(rengc(.2,1,i),120,1500),c+.2,.22,-x*.3)
k('Gối căng dây lấy đà',sao(240,1500,.46,.01),15.1,.24); k('Bé Dê lấy hơi',be(430,.3),15.2,.24); cu(NEN,1.5,tron(phich(1.6),moc(90)),'Gối nổ tung',on(.8,5,500,7000),0,37); k('Nổ chũm chọe',choe(1.2),NEN,.5); k('Lông vũ rơi leng keng',thuy(),NEN+.5,.20,.3); k('Đồng hồ bắn lên như pháo',sao(380,2600,.62),NEN+.1,.26,.3)
k('Dính trần cái chóc',tron(nut(700),moc(420)),LENTRAN,.45,.4); k('Đồng hồ khà khà',cuoi2(760,4),LENTRAN+.3,.24,.4); k('Nệm nhún lò xo',loxo(105,.8,11),NHUN[0],.75); add(kick(44,6),NHUN[0],.6,0,'kick'); k('Bay lên huýt sáo',sao(300,1900,.8,.01),NHUN[0]+.1,.24,-.2); k('Máy lộn ngược gió xoáy',vut(.7,200,3800),18.7,.45)
cu(KET,1.35,moc(125),'Cụng trần',vo_(),0,38); k('Vụn trần rơi',tron(vo_(),on(.6,6,1200,7000)*.3),KET+.25,.3,.2); k('Chuông gió trong đầu',tone(2637,.8,5,(1,.3)),KET+.1,.12); 
for i in range(3): k('Lộp cộp đi trên trần',go_(900+150*i),DI[0]+i*.24,.3,.6-.1*i)
k('Đồng hồ hít hơi',tron(hut(.3),sao(300,900,.3)*.4),21,.4,.3); k('Chuông réo điên',rengc((ROI-THOI)*B*.95,1,-2,40,5),THOI,.62,.25); add(kick(42,5),THOI,.8,0,'kick'); t=tt((ROI-THOI)*B*.95); k('Gió thổi bẹp mặt',loc(rng.standard_normal(len(t)),260,2600)*(.75+.25*np.sin(2*np.pi*10*t)),THOI,.28,-.2); k('Trần nứt rắc rắc',tron(*[np.concatenate([np.zeros(int(R*(.02+.75*(i/13)**.7))),on(.03,90,900,7000)]) for i in range(14)]),THOI,.3)
for i in range(5): k('Tai vỗ phần phật',cao(vo8(),-3+i),THOI+.15+i*.28,.24,-.4)
cu(ROI,1,moc(170),'Trần bung ra',vo_()); k('Bé Dê la trên không',be(640,.7,12),ROI+.15,.42); k('Rơi huýt sáo xuống',sao(1700,220,.78),ROI+.1,.24); cu(BICH,1.5,tron(moc(80),phich(1.4)),'Rơi sập giường',on(.6,6,300,4000),0,36); k('Nệm nhún lò xo',loxo(78,1.0,9),BICH+.1,.6)
k('Phất vải đỏ',tron(vo8(),np.concatenate([np.zeros(int(.11*R)),vo8()])),VAI,.55,.4); k('Phất vải đỏ',cao(vo8(),3),26.6,.5,.4); k('Phất vải đỏ',cao(vo8(),-2),27.2,.5,.4)
for i,b in enumerate((26.1,26.75,27.4)): k('Chân giường cào sàn',cao(on(.14,18,200,2600),i*2),b,.55,-.2)
k('Giường gầm như bò',gam_(.42),26.35,.5,-.1); k('Giường xì khói mũi',khit(.3),27.42,.55); k('Kèn thách đấu',tron(*[np.concatenate([np.zeros(int(R*q)),loc(np.tanh(2.5*np.sin(2*np.pi*hz(m)*tt(.22))),300,5000)*env(.22,.015,5)]) for q,m in((0,65),(.125,65),(.25,72))]),27.0,.24,.3)
cu(DUA,1.4,moc(100),'Giường phóng đi',on(.5,6,300,5000),0,38); k('Bánh trượt kéééét',rit(700,1900,.4),DUA+.05,.35); k('Giường gầm như bò',gam_(.5),DUA+.1,.4)
for i in range(16): k('Vó gỗ phi',cao(go_(560),(0,3,1,5)[i%4]),DUA+.5*i+.25,.30,(-1)**i*.3); add(cao(go_(430),(0,3)[i%2]),DUA+.5*i,.3,(-1)**i*-.3)
for i,b in enumerate((29.35,30.5,31.6,32.75,33.75,34.75,35.75)): k('Máy quay lướt gió',cao(vut(.34,250,4600),(-3,2,-1,4,0,3,-2)[i]),b,.5,(-1)**i*.6)
k('Chuông réo hoảng',rengc(.3,1,4,44),28.6,.24,.4); k('Chuông réo hoảng',rengc(.35,1,6,46),31.1,.25,-.4); k('Chuông réo hoảng',rengc(.3,1,7,46),33.1,.24,.4); k('Chuông réo hoảng',rengc(.3,1,9,48),35.5,.25,-.3)
k('Rạp đầu xì hơi',sao(800,260,.22),30.35,.3); k('Mảnh trần quẹt gầm bàn',rit(1500,2600,.3),30.6,.3,.2); k('Sách trên bàn đổ',tron(moc(210),np.concatenate([np.zeros(int(.12*R)),moc(260)])),30.7,.45,.3); k('Bật dậy lò xo',loxo(260,.4,16),31.2,.35)
for b,p in((32,.6),(34.6,-.6)): cu(b,.8,moc(140),'Leo lên tường',vo_(),p); k('Trượt sáo theo tường',sao(500,1300,.4),b,.18,p)
for i,b in enumerate((29.6,31.9,34.1)): k('Kèn xe đồ chơi',to_((523,659,440)[i],1+i%2),b,.24,(-1)**i*.5)
for i,b in enumerate((29.9,30.9,32.4,33.4,34.9,35.9)): k('Bóng rổ nảy theo',cao(bong_(),i%3*2),b,.32,(-1)**i*.5)
k('Bé Dê hú khoái',be(520,.5,8),32.9,.3); k('Quất roi',tron(vut(.12,1500,9000),np.concatenate([np.zeros(int(.1*R)),on(.05,40,1800,12000)])),29.25,.5,-.4); k('Quất roi',cao(tron(vut(.12,1500,9000),np.concatenate([np.zeros(int(.1*R)),on(.05,40,1800,12000)])),3),33.25,.5,.4)
cu(BAY,1.2,loxo(95,.9,8),'Giường nhún nhảy vọt',choe(.9)); k('Cả phòng lơ lửng',sao(420,1500,1.0,.015),BAY+.2,.14); k('Đồ chơi leng keng trên không',thuy(),37.4,.16,-.3); k('Rơi huýt sáo xuống',sao(1600,170,.72),38.55,.26)
k('Hút trước cú sập',hut(.5),39,.5); cu(HAT,1.6,tron(moc(70),phich(1.5)),'Giường thắng gấp sập xuống',on(.9,5,300,6000),0,35); k('Bánh trượt kéééét',rit(2400,700,.5),HAT+.05,.36); k('Kính lanh canh',thuy(),HAT+.3,.22,.4); k('Bé Dê la trên không',be(680,.6,13),HAT+.4,.38); k('Chuông réo hoảng',rengc(.5,1,8,40,-6),HAT+.2,.26,-.3)
for i in range(3): k('Tay quạt vù vù',cao(vut(.16,500,4000),i*2),HAT+.5+i*.45,.3,(-1)**i*.4)
cu(DAPD,1.3,phich(1.5),'Đáp đất',on(.3,14,150,3000),.1,37)
x=loc(rng.standard_normal(int(3.2*B*R)),90,700); x*=np.minimum(1,np.arange(len(x))/R/.3)*np.minimum(1,(len(x)-np.arange(len(x)))/R/.3); k('Phòng im phăng phắc',x/np.abs(x).max(),DAPD+.7,.03); k('Chim ngoài cửa sổ',tron(slide(3100,3900,.08,12),np.concatenate([np.zeros(int(.13*R)),slide(3500,4300,.07,12)])),43.2,.05,-.6); k('Chớp mắt cái tách',tron(tone(1450,.05,60),.3*on(.02,120,2000,9000)),44.78,.22)
k('Máy lao vào mặt',vut(.2,500,8000),MAT_,.4); k('Kim đồng hồ tụt',sao(700,330,.4),45.2,.18,-.1)
k('Đồng hồ ngáp',ngap_(1.05),NGAP-.1,.55); t=tt(1.0); k('Hút cả phòng vào miệng',loc(rng.standard_normal(len(t)),300,4000)*np.sin(np.pi*t)**.6*(.7+.3*np.sin(2*np.pi*(6+10*t)*t)),NGAP+.2,.5); k('Rèm căng phần phật',tron(*[np.concatenate([np.zeros(int(R*.09*i)),cao(vo8(),i-4)]) for i in range(9)]),NGAP+.4,.3,-.5)
for i,b in enumerate((46.9,47.15,47.4)): k('Đồ bay vụt qua',cao(vut(.2,600,6000),i*3),b,.4,(-1)**i*.7)
k('Ngậm miệng cái ụp',tron(nut(300),phich()),47.9,.6); k('Ợ',o2(.42),48.25,.5); k('Bụp khói',buphoi(.3),48.32,.4); k('Chui chăn',tron(giay_(.35),phich(.6)),CHUI-.1,.5)
k('Đồng hồ ngáy',ngay(.9,95),50.1,.32,-.3); k('Ngáy huýt sáo',huyt(.45),51.3,.07,-.3); k('Lông mày nhướn',nut(1100),NHIN+.1,.3)
for i in range(3): k('Giày rón rén chút chít',cao(rit(1100,1700,.07),i*2),DIB[0]+.3+i*.5,.22,.3-.2*i); add(on(.05,45,200,1400),DIB[0]+.3+i*.5,.35,.2)
k('Chọc cái póc',tron(nut(800),tone(1450,.09,40,(1,.3))),CHOC,.5); k('Răng cưa lên dây ngược',tron(*[np.concatenate([np.zeros(int(R*(.06*i))),go_(1500-30*i)]) for i in range(22)]),TUA[0]+.15,.16); k('Rê đĩa mở đầu',dia(.3,2.5),TUA[0]-.05,.6); k('Rê đĩa kết',cao(dia(.28,2),4),TUA[1]-.5,.5)
k('Trần đóng lại cái phập',tron(moc(180),nut(500)),TUA[1]-.1,.55); k('Ý tưởng: ting',tron(tone(hz(89),.9,5),np.concatenate([np.zeros(int(.08*R)),tone(hz(96),.8,5)])),YT,.3)
k('Nhún rồi nhảy',sao(260,1200,.42),LENTU-1.05,.26,.2); cu(LENTU,.8,moc(200),'Nhảy lên tủ',None,.3); k('Bé Dê hít sâu',tron(hut(.55),sao(250,800,.55)*.25),HIT,.5,.2)
for i in range(10):                                                                                      # BEEE: be rung như chuông, cao và to dần
    b=BE[0]+i*.5; q=i/9; k('Bé Dê làm chuông BEEE',tron(be(460+190*q+45*(i%2),.24,26),.35*be((460+190*q)*1.5,.24,26)),b,.52+.24*q,.25); add(phich(.6),b,.25+.12*q,.2); add(kick(46,7),b,.4,0,'kick')
    if i<7: k('Chữ rơi xuống nệm',cao(tron(loxo(200,.25,18),.6*phich()),i*2),b+.8,.3,-.6+.15*i)
k('Rèm tung phần phật',tron(*[np.concatenate([np.zeros(int(R*.12*i)),cao(vo8(),i%5-2)]) for i in range(16)]),BE[0]+.3,.22,-.6); k('Đồng hồ rên trong tai bịt',cao(o_(.5,260),-2),61.6,.3,-.4); k('Đồng hồ rên trong tai bịt',o_(.4,300),62.8,.3,-.4)
k('Tay đồng hồ vươn ra',sao(260,900,.7),TAY,.24,-.3); k('Gí móng vào mũi',nut(650),IM,.4); k('Lấy đà hít gió',hut(.2),TACH-.45,.4)
cu(TACH,1.2,tron(bep(1.2),tone(420,.07,45)),'Tắt bằng một cái búng'); k('Bé Dê tắt điện',sao(900,70,.55),TACH+.08,.3)
for i in range(7): k('Chữ đổ đô mi nô',cao(go_(620),-i),TACH+.6+i*.13,.34,-.6+.17*i)
k('Bé Dê ngáy',ngay(.7,86),TACH+.9,.26,.2); t=tt((NGA-DO)*B*.93); k('Cây đổ kẽo kẹt',loc(2*(np.cumsum(95+70*(t/t[-1])**2)/R%1)-1,300,1700)*(np.sin(2*np.pi*np.cumsum(7+26*(t/t[-1]))/R)>.55)*np.linspace(.3,1,len(t)),DO+.1,.18,.2)
cu(NGA,1.5,loxo(88,1.0,10),'Nệm hất như bàn bật',on(.5,7,200,3000),0,36); k('Chuông réo hoảng',rengc(.45,1,5,40,5),NGA+.1,.32,-.2); k('Đồng hồ bắn lên như pháo',sao(420,2100,.6),NGA+.1,.24); k('Bé Dê lộn vòng',tron(*[np.concatenate([np.zeros(int(R*.17*i)),cao(vut(.17,500,4000),i*2)]) for i in range(5)]),NGA+.3,.3,-.2)
k('Đụng chao đèn',chieng(1.2,523),70.4,.34,.4); k('Đập tranh kèn kẹt',tron(moc(240),thuy()*.6),71.5,.6,.4); k('Bé Dê nằm phịch',phich(1.1),NGOI,.4)
k('Nảy trên bụng, mỏ vịt',tron(movit(300,.2),loxo(190,.4,15)),73,.6,-.2); k('Loa dội ngược',tron(bong_(70),t808(41,.5)*.7),74.5,.8,-.5); k('Bật dây rèm',tron(keo_(67,.25)*.8,pizz(hz(79))),76,.5,-.3); k('Bóng rổ đỡ',bong_(110),77.5,.7,.4)
for a,b in((70.4,71.5),(71.5,73),(73,74.5),(74.5,76),(76,77.5),(77.5,VETU)): i=int(a); k('Đồng hồ bay cong vèo',sao(700+60*(i%5),1300+90*(i%7),(b-a)*B*.45),a+.08,.13,(-1)**i*.3); k('Đồng hồ bay cong vèo',sao(1300+90*(i%7),600,(b-a)*B*.45),(a+b)/2,.12,(-1)**i*-.3)
for i,(b,m) in enumerate(((70.4,65),(71.5,69),(73,72),(74.5,77),(76,81),(77.5,84),(VETU,89))): add(kick(46,7),b,.6,0,'kick'); add(banjo(m,.5),b,.4); add(hop_(m+12,.8),b,.16)
k('Đáp tủ gỗ rồi réo',tron(moc(230),on(.05,60,800,6000)),VETU,.6,.4); k('Chuông réo khoái chí',rengc(.3,1,0),VETU+.05,.36,.4); k('Bong bóng ngủ vỡ',nut(1300),VETU+.15,.35,-.2)
# ---------- trộn
d=np.ones(NN)
for b0,sau in [(b,.45) for b in [*TAT,LENDAU,LENTU,*[c for c,_ in DAP],70.4,71.5,73,74.5,76,77.5]]+[(b,.8) for b in(TUTAT,KINH,NEN,KET,BICH,DUA,HAT,DAPD,TACH,NGA)]:
    i=int(b0*B*R); m=int(.35*R); d[i:i+m]=np.minimum(d[i:i+m],1-sau*np.exp(-np.arange(m)/R*9))
bt=np.arange(NN)/R/B; d*=np.interp(bt,[0,THOI-.05,THOI+.1,ROI-.1,ROI+.1,BE[0]-.1,BE[0]+.1,IM-.1,IM,TACH+.5,TACH+.7,NN],[1,1,.4,.4,1,1,.6,.6,0,0,1,1]); BUS['nhac']*=d; BUS['tram']*=.35+.65*d
# lúc máy lộn ngược và lúc kẹt trong chăn thì nhạc đục đi
mo_=np.interp(bt,[0,18.4,18.7,22.9,23.3,110],[1,1,.25,.25,1,1]); BUS['nhac']=np.stack([loc(c,40,900)*(1-mo_)*1.35+c*mo_ for c in BUS['nhac']])
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),300,7000)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
y=vang(BUS['nhac']*1.15,.9,.18)+BUS['tram']*.75+BUS['kick']*.8+vang(BUS['sfx']*1.1,.45,.13)
# phần giữa của tiếng trầm cho loa điện thoại
y+=.22*np.stack([loc(np.tanh(3*c),160,900) for c in(BUS['tram']+BUS['kick']*.7)])
y+=.75*np.stack([loc(c,1100,9000) for c in y])                                                           # sáng lên cho loa nhỏ
# tua băng: chạy ngược đúng tiếng vừa nghe từ lúc sập giường về lúc gối nổ
a,b=int(TUA[0]*B*R),int(TUA[1]*B*R); u=np.linspace(0,1,b-a); q=u*u*(3-2*u); src=(HAT+.4-q*(HAT-NEN+.4))*B*R; i0=src.astype(int); g=np.minimum(1,np.minimum(u/.02,(1-u)/.04))*.6
for c in(0,1): y[c,a:b]=y[c,a:b]*.6+loc(y[c,i0],150,7500)*g
z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=z.T; z=np.stack([loc(c,18,14500) for c in z.T]).T; z/=np.percentile(np.abs(z),99.7); z=np.tanh(z*1.25); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
if len(sys.argv)>3: open(sys.argv[3],'w').write('# Danh sách tiếng tập 5 "Báo thức xin nghỉ"\n\n'+f'{len(SO)} kiểu tiếng theo hình, {sum(map(len,SO.values()))} lần dùng (chưa tính nhạc, trống, tíc tắc). Tự tổng hợp hết bằng code, không lấy mẫu ở đâu.\n\n| # | Tiếng | Giây |\n|---|---|---|\n'+'\n'.join(f"| {i+1} | {n} | {', '.join('%.1f'%(x%D) for x in v)} |" for i,(n,v) in enumerate(SO.items()))+'\n')
print(len(SO),'kiểu tiếng')
