# python3 nhac-de-baothuc.py su-kien.json ra.wav   Tập 5, 120 nhịp/phút, Fa trưởng: tíc tắc đồng hồ làm bộ gõ, đàn gảy rón rén, đoạn giường quậy là banjo pha hip hop, im, hộp nhạc ru, tua băng ngược thật, đuôi cuộn về đầu
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); B=P['B']; D=P['dai']; N=int(round(R*D)); NN=N+3*R; globals().update({k:v for k,v in P.items() if k.isupper() and k not in('B','D','R','N')}); BUS={k:np.zeros((2,NN)) for k in('nhac','tram','kick','sfx')}
def add(s,b,g=1,pan=0,bus='sfx'):
    i=int(round(b*B*R))
    if i<0: i+=N
    s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
hz=lambda m:440*2**((m-69)/12); rn=lambda i:np.random.default_rng(int(i)).random()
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
# ---------- hòa âm, mỗi ô 4 nhịp
CH=[(41,[60,65,69,72]),(38,[60,65,69,74]),(43,[58,62,65,70]),(36,[58,64,67,72])]; QUE=[(41,[65,69,72,77]),(41,[65,69,72,77]),(46,[65,70,74,77]),(36,[64,67,72,76])]
im=lambda b:bo_(b,KET,ROI) or bo_(b,HAT,TUA[0]) or bo_(b,TUA[0],TUA[1]) or bo_(b,IM,NGA+2)
for q in range(96*2):                                                                    # tíc tắc: xương sống, chỉ ngưng lúc tua và lúc Bé Dê bị tắt
    b=q/2
    if bo_(b,BO[0],DAPD+.4) or bo_(b,*TUA) or bo_(b,TACH,VETU): continue
    add(tic(q%2),b,.13 if not im(b) else .20,(-.25,.25)[q%2],'nhac')
for q in range(96*4):
    b=q/4; r=b%4; bar=int(b//4); sw=.045 if q%2 else 0; lo,hop=CH[bar%4]
    if im(b) or bo_(b,LEN,HAT): continue
    ron=b<NEM or b>=VETU; day=bo_(b,DUNGD-.6,KET) or bo_(b,LENTU,TACH)
    # rón rén: gảy lệch phách
    if r in(0,1.5,2.5): [add(dan(m),b+.012*i,.15 if r else .19,(i-1.5)*.25,'nhac') for i,m in enumerate(hop)]
    if q%2==1 and ron and r in(.75,2.75,3.25): add(dan(hop[int(r)%4]+12,.5),b+sw,.12,.35,'nhac')
    if not ron or b>=RENG: 
        if q%4==0: add(kick(47,8,.6),b,.62,0,'kick')
        elif r in(1.75,2.5) and day: add(kick(47,10,.5),b,.42,0,'kick')
        if r in(1,3): add(vo(),b,.34)
        add(hat(),b+sw,(.05,.03,.09,.035)[q%4],(.3,-.3)[q%2],'nhac')
    elif r in(1,3): add(go_(1100),b,.16,.2)
for bar in range(24):
    lo=CH[bar%4][0]
    for r,iv,g in((0,0,1),(.75,0,.6),(1.5,12,.55),(2.5,0,.85),(3.25,7,.6),(3.5,5,.6)):
        b=bar*4+r
        if im(b) or bo_(b,LEN,HAT) or b<4: continue
        add(t808(lo+(12 if lo<38 else 0)-12+(iv if iv<12 else 12),.42),b,(.30 if b<NEM or b>=VETU else .46)*g,0,'tram')
ME=[(0,72),(.5,74),(1,77),(2,74),(2.5,72),(3.5,69),(4,70),(4.5,72),(5,74),(6.5,72),(7,69),(7.5,67)]     # giai điệu huýt bằng đàn gảy, gốc của tập này
for b0,g in((0,.12),(16,.16),(24,.14),(88,.13),(72,.15)):
    for r,m in ME:
        if not im(b0+r): add(dan(m+12,.6),b0+r,g,.25,'nhac'); add(hop_(m+12,.5),b0+r,g*.35,-.25,'nhac')
# ---------- giường bò tót: banjo cuốn, vỗ tay, 808, vĩ cầm; thêm lớp ở lúc cả phòng nhảy
CUON=[0,2,1,3,2,1,3,2]
for q in range(int((HAT-.6-LEN)*4)):
    b=LEN+q/4; bar=int((b-40)//2)%4 if b>=40 else 0; lo,hop=QUE[bar]; r=b%2
    if bo_(b,50,HAT): continue
    add(banjo(hop[CUON[q%8]]+(12 if q%8==3 else 0)),b,.26 if q%4==0 else .19,(.3,-.3)[q%2],'nhac')
    if b>=BO[0]:
        if q%4==0: add(kick(48,7,.7),b,.8,0,'kick')
        if q%4==2: add(vo(),b,.36,.1); add(banjo(lo+24,.3),b,.18,-.2,'nhac')
        if b>=PHONG: add(hat(),b,.09,.3,'nhac'); 
        if b>=PHONG and q%4==3: add(kick(48,10,.5),b,.45,0,'kick')
        if q%4==0: add(t808(lo-12+(12 if lo<40 else 0)+(7 if r==1 else 0),.4),b,.5,0,'tram')
VC=[(0,77,.45),(.5,79,.2),(.75,81,.2),(1,84,.45),(1.5,81,.2),(1.75,79,.2),(2,77,.7),(3,74,.2),(3.25,77,.2),(3.5,79,.45)]
for b0 in(PHONG,):
    for r,m,d in VC: add(keo_(m,d*.55),b0+r,.10,-.35,'nhac'); add(keo_(m-8 if m in(77,84) else m-5,d*.55),b0+r,.05,.35,'nhac')
for i in range(16): add(vo(),XOAY[0]+i/8,.05+.018*i,(-1)**i*.3)
add(slide(180,980,(XOAY[1]-XOAY[0])*B*.55,.4,(1,.3)),XOAY[0],.13); add(slide(980,240,(XOAY[1]-XOAY[0])*B*.45,.4,(1,.3)),XOAY[0]+1.1,.11)
for k in range(5): add(vut(.26,300,3000),XOAY[0]+.1+k*.36,.4,(-1)**k*.7)
for i in range(6): add(phim([65,69,72,76,79,84][i],1.2),50+i*.22,.09,(i-2.5)*.2,'nhac')
add(on(1.4*B,-1.2,60,240),50,.3); [add(go_(300+i*30),50+i*.2,.12+.03*i) for i in range(7)]
# ---------- tiếng theo hình
for b0,d,v,p in((-.05,.92,.34,.45),(94,1.0,.34,.45),(LENDAU+.15,.62,.36,0),(8.2,.28,.30,.4),(9.05,.2,.26,.4),(HET[0],.38,.34,.3),(THOI,.66,.56,.3),(LEN,.5,.26,.4)): add(reng(d),b0,v,p)
for b in range(40,52): add(reng(.17,1,[0,0,2,-1][b%4]),b+.02,.17,.45)
for c in TAT: add(vut(.22,500,4500),c-.42,.4,.3); add(bep(),c-.03,.8,.3); add(slide(500,1500,.12,9,(1,.2)),c+.02,.16,.45)
add(cuoi_(980,3),2.2,.10,.4); add(cuoi_(1050,3),3.2,.10,.4)
for i in range(4): add(go_(700+130*i),4.1+i*.22,.2,.3-.1*i)
add(phich(),LENDAU,.4); add(vut(.24,500,4500),TUTAT-.4,.45); add(bep(1.1),TUTAT-.02,1.0); add(be(330,.32),TUTAT+.12,.34); add(vut(.5,300,2600),6.8,.3,.2); add(go_(520),8,.35,.4); add(cuoi_(900,5),8.8,.13,.4)
add(vut(.4,250,3200),NEM-.35,.6); add(vut(.46,300,6500),NEM+.12,.5,.1); add(kick(44,5),KINH,.9,0,'kick'); add(phich(1.3),KINH,1.0); add(on(.25,10,120,900),KINH,.5); t=tt(.7); add(np.sin(2*np.pi*np.cumsum(520-380*t/.7+30*np.sin(2*np.pi*9*t))/R)*np.sin(np.pi*t/.7)**.6*loc(np.ones(len(t)),0,9000),KINH+.2,.12)   # kin kít trượt xuống kính
for i in range(12): add(on(.05,50,250,1600),12.2+i*.16,.22,.5-i*.08)                       # sột soạt dưới chăn
add(loc(reng(.75),90,900),12.3,.30,.1); add(be(400,.22),13.4,.2); add(bing(150),DUNGD,.4)
for i,n in enumerate(NHO[1:]): add(slide(300+30*i,880+50*i,.09,14,(1,.25)),n[0]+.04,.28,n[2]*.3); add(loc(reng(max(.1,min(.45,(n[1]-n[0])*B-.06))),90,1500),n[0]+.12,.12,n[2]*.3)
for i,(c,x) in enumerate(DAP): add(vut(.18,300,3200),c-.36,.34,x*.3); add(phich(1),c-.02,.85,x*.25); add(go_(1300+90*i),c,.10,x*.3)
add(slide(260,1300,.6,.3,(1,.25)),NEN-1.4,.16); add(be(520,.4),NEN-1.3,.2); add(kick(38,3.6),NEN,1.15,0,'kick'); add(phich(1.4),NEN,1.0); add(on(.9,5,900,9000),NEN,.35); add(bing(84,.7),NEN,.7)
add(slide(420,1700,.8,1.2,(1,.2)),NEN+.05,.15,.3); add(go_(800),DOI,.4,.35); add(cuoi_(1000,4),DOI+.5,.12,.35)
for i,c in enumerate(NHUN): add(bing(110-18*i,.7),c,.8); add(kick(44,6),c,.6,0,'kick'); add(slide(240,700+300*i,.5+.2*i,1.4,(1,.2)),c+.1,.14)
add(kick(40,5),KET,1.0,0,'kick'); add(on(.2,18,300,5000),KET,.7); add(tone(155,.4,9,(1,.6,.4)),KET,.35); add(on(.7,6,1200,7000),KET+.15,.10)
for i in range(5): add(go_(430+20*(i%2)),KET+.75+i*.37,.05,(-1)**i*.2)                       # chân đung đưa kẽo kẹt
for i in range(7): add(go_(900 if i%2 else 1050),DI[0]+i*.24,.24,.6-.05*i)                  # lộp cộp đi trên trần
for i in range(14): add(on(.03,90,900,7000),HET[0]+.2+i*.12,.05+.02*i,(-1)**i*.3)              # trần nứt
t=tt((ROI-THOI)*B*.95); add(loc(rng.standard_normal(len(t)),260,2400)*np.sin(np.pi*t/t[-1])**.5*(.75+.25*np.sin(2*np.pi*10*t)),THOI,.30,-.2); add(slide(300,900,.2,3,(1,.2)),THOI-.4,.16,.3)      # hít hơi rồi thổi bay tai
for i in range(6): add(on(.05,40,200,1500),THOI+.2+i*.2,.16,-.4)                           # tai vỗ phần phật
add(on(.35,9,200,6000),ROI,.8); add(be(610,.55,12),ROI+.1,.42); add(slide(1250,210,.62,.4,(1,.2)),ROI+.05,.18); add(kick(36,3.4),BICH,1.1,0,'kick'); add(bing(72,.9),BICH,.8); add(phich(1.3),BICH,.8); add(go_(700),LEN,.35,.4)
for b in range(40,48): add(tron(kick(42,6),on(.12,24,120,1400)*.6),b,.55,(-1)**b*.15); add(bing(96+8*(b%2),.3),b+.04,.28); add(slide(420,300,.12,14),b+.5,.06)
for b in(40.5,43.5,46.5): add(on(.05,40,1800,12000),b,.55,-.4); add(vut(.16,1200,8000),b-.3,.3,-.4)           # quất roi
for b in np.arange(PHONG,48,.5): add(go_(500+240*rn(b*2)),b+.02,.13,1.2*rn(b*2+5)-.6); add(on(.08,30,300,2600),b+.03,.14,1.2*rn(b*2+7)-.6)
add(tron(kick(38,4),on(.3,12,120,2400)*.6),50,1.0); add(vut(.42,200,5200),HAT-.5,.8); add(bing(60,.7),HAT-.1,.6); add(slide(300,1100,.95,.2,(1,.2)),HAT,.15); add(be(600,.7,12),HAT+.15,.4)
add(vut(.2,300,3200),XOAY[0]-.45,.4); add(bep(),XOAY[0]-.02,.7); add(tron(kick(46,7),go_(420)),XOAY[0],.6); add(vut(.18,300,3000),XOAY[1]-.1,.3)
add(kick(37,3.6),DAPD,1.15,0,'kick'); add(on(.3,14,150,3000),DAPD,.6); add(tron(kick(44,7),on(.2,18,120,1600)*.5),HAT+1.4,.6,-.2)
# im: tiếng phòng, chim, một sợi lông; ngáp, chui chăn, hộp nhạc ru và tiếng ngáy
x=loc(rng.standard_normal(int((TUA[0]-DAPD)*B*R)),90,700); x*=np.minimum(1,np.arange(len(x))/R/.4); add(x/np.abs(x).max(),DAPD+.2,.022)
for b,f in((55.3,3100),(55.6,3500),(56.6,2900)): add(slide(f,f*1.25,.08,12),b,.035,-.6)
add(tone(1760,.6,7,(1,.2)),DAPD+2.05,.06,.2)
t=tt(.75); add(loc(2*(np.cumsum(330-150*(t/.75)**1.5+0*t)/R%1)-1,250,2300)*np.sin(np.pi*t/.75)**.8,NGAP+.05,.22,.1)
add(vut(.3,300,2000),CHUI-1,.25); add(phich(.8),CHUI,.45); add(vut(.4,250,1800),CHUI+.1,.35)
RU=[(0,77),(1,72),(2,74),(2.5,72),(3,69),(4,70),(4.5,72)]
for r,m in RU:
    if CHUI+.5+r<TUA[0]: add(hop_(m+12),CHUI+.5+r,.13,.15,'nhac'); add(hop_(m-7 if r%2==0 else m-3,1.2),CHUI+.5+r,.05,-.2,'nhac')
for b in(NGAY,NGAY+2,NGAY+4): add(ngay(),b,.30,-.1); add(huyt(.5),b+1.1,.05,-.1)
add(go_(1900),NHIN,.14); add(slide(500,760,.1,12),NHIN+.15,.10)
for i in range(4): add(tron(on(.06,45,200,1400),.5*tone(120,.08,30)),DIB[0]+.2+i*.45,.4,.2)
add(tron(tone(1450,.09,40,(1,.3)),on(.03,90,900,5000)),CHOC,.35)
# hộp nhạc ru đợt hai, trống trơn rồi ý tưởng: ting
add(tone(hz(89),.8,5),67.7,.20); add(tone(hz(96),.8,5),67.85,.14)
for i in range(3): add(tron(on(.06,45,200,1400),.5*tone(120,.08,30)),68.1+i*.22,.2,.3)
add(slide(260,900,.4,1.5,(1,.2)),LENTU-1.15,.16); add(tron(kick(48,8),on(.1,30,200,2500)*.6),LENTU,.8,.3)
add(vut((BE[0]-HIT)*B+.05,400,5000),HIT-.05,.45,.3)
for i,b in enumerate(np.arange(BE[0],IM-.05,.5)):                                       # Bé Dê làm chuông: be run nhanh, cao và to dần
    k=i/14; add(be(470+150*k+40*(i%2),.235,26),b,.40+.26*k,.3); add(be(705+225*k,.235,26),b,.13+.12*k,.35); add(phich(.6),b,.22+.12*k,.3)
for b in(72,73,74,75,76,77): add(bing(150,.25),b+.1,.18,-.2)
add(cuoi_(300,3),74.4,.12,-.2); add(slide(210,640,(IM-THO)*B,.2,(1,.3)),THO,.11)
add(tron(tone(1200,.05,70,(1,.6)),on(.03,110,1200,9000),tone(420,.07,45)),TACH,.95); add(slide(700,60,.55,3,(1,.4,.2)),TACH+.04,.22)
for b in(TACH+1.2,DO+.8): add(ngay(.8,88),b,.20,.3)
t=tt((NGA-DO)*B*.93); add(loc(2*(np.cumsum(95+70*(t/t[-1])**2)/R%1)-1,300,1700)*(np.sin(2*np.pi*np.cumsum(7+26*(t/t[-1]))/R)>.55)*np.linspace(.3,1,len(t)),DO+.2,.14,.2)                  # cây đổ kẽo kẹt
add(vut(.3,200,3000),NGA-.55,.5); add(kick(36,3.6),NGA,1.15,0,'kick'); add(phich(1.3),NGA,.9); add(bing(76,.8),NGA,.8); add(slide(300,1500,.7,.5,(1,.2)),NGA+.05,.18,.2); [add(vut(.2,500,4000),NGA+.5+.55*i,.22,-.2+.2*i) for i in range(5)]
add(phich(1),NGOI,.6); add(bing(120,.4),NGOI,.35); add(tron(on(.1,30,300,5000),tone(700,.12,30)),VETU,.75,.45); add(reng(.22),VETU+.02,.22,.45); add(go_(700),VETU+.7,.25,.45); add(go_(760),VETU+1.1,.15,.45)
for b in(88.3,90.3,92.3): add(ngay(.85,86),b,.20,-.15); add(huyt(.45),b+1,.035,-.15)
add(tone(1568,.18,16,(1,.3)),TINH,.2,.4); add(tone(1175,.2,16,(1,.3)),TINH+.3,.15,.4); add(cuoi_(620,4),DEU+.3,.16,.4); add(slide(300,170,.4,2),RENG-1,.12,.4); add(tron(tone(900,.05,60),on(.03,120,2000,9000)),RENG+.12,.4,-.1); add(be(360,.18),RENG+.6,.22)
# ---------- nhạc né trống
d=np.ones(NN)
for q in range(96):
    if not im(q) and (NEM<=q<VETU): i=int(q*B*R); m=int(.22*R); d[i:i+m]=np.minimum(d[i:i+m],1-.45*np.exp(-np.arange(m)/R*13))
BUS['nhac']*=d; BUS['tram']*=.4+.6*d
bt=np.arange(NN)/R/B; mo_=np.interp(bt,[0,7.5,10,86,90,96,110],[.35,.35,1,1,.35,.35,.35]); BUS['nhac']=np.stack([loc(c,40,900)*(1-mo_)*1.35+c*mo_ for c in BUS['nhac']])   # còn ngái ngủ thì nhạc đục
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),300,7000)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
y=vang(BUS['nhac']*1.25,.9,.18)+BUS['tram']*.8+BUS['kick']*.85+vang(BUS['sfx'],.45,.14)
# tua băng: lấy đúng tiếng đoạn nhịp 24 tới 52 vừa nghe, chạy ngược, nhanh dần rồi hãm lại
a,b=int(TUA[0]*B*R),int(TUA[1]*B*R); u=np.linspace(0,1,b-a); k=u*u*(3-2*u); src=(HAT-k*(HAT-NEN))*B*R; i0=src.astype(int); g=np.minimum(1,np.minimum(u/.02,(1-u)/.04))*.62
for c in(0,1): y[c,a:b]=y[c,a:b]*.35+loc(y[c,i0],150,7500)*g
add2=vut((TUA[1]-TUA[0])*B,600,7000)*.10; y[:,a:a+len(add2)]+=add2[None,:b-a]
z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=z.T; z/=np.percentile(np.abs(z),99.9); z=np.tanh(z*1.0); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
