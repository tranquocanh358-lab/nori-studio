# python3 nhac-de-giat.py su-kien.json ra.wav   112,5 nhịp/phút: tiếng máy giặt làm bộ gõ, trầm kiểu trống gỗ trượt cao độ; nhạc nghe đục như trong lồng rồi mở ra; đuôi tiếng cuộn về đầu
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); B=P['B']; D=P['dai']; N=int(round(R*D)); NN=N+3*R; G=globals(); G.update({k:P[k] for k in('TAT','SIP','THOI','DOI','VAT','KHOA','THA','HET','ROT','TING','BUNG','DAP','LAN','DUNG','VE','TOI','DAY','HUT','DONG','BAM','DINH','TOM','LENBE')}); BUS={k:np.zeros((2,NN)) for k in('nhac','tram','kick','may','sfx')}
def add(s,b,g=1,pan=0,bus='sfx'):
    i=int(round(b*B*R))
    if i<0: i+=N
    s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
hz=lambda m:440*2**((m-69)/12)
em=lambda k:np.clip(k,0,1)**2*(3-2*np.clip(k,0,1))
def go(m,d=.5,g=0): f=hz(m); t=tt(d); p=2*np.pi*np.cumsum(f*(1+g*(1-np.exp(-t*9)))+f*1.6*np.exp(-t*42))/R; return np.tanh(2.6*np.sin(p+.5*np.exp(-t*20)*np.sin(p*2)))*env(d,.003,5.2/d*.6)       # trống gỗ trầm
def phim(m,d=1.7): f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t+1.1*np.exp(-t*4)*np.sin(2*np.pi*f*t))+.18*np.exp(-t*20)*np.sin(2*np.pi*f*9*t))*env(d,.005,2.1)*(1+.16*np.sin(2*np.pi*5.2*t))
def chai(m,d=.42): f=hz(m); t=tt(d); v=f*(1-.06*np.exp(-t*30))*(1+.006*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.2)); x=np.sin(2*np.pi*np.cumsum(v)/R); return (x+.12*np.sin(3*2*np.pi*np.cumsum(v)/R)+.16*loc(rng.standard_normal(len(t)),f*.8,f*2.2)/.5)*env(d,.018,4.2)   # thổi miệng chai
def lac(o=0): return on(.075,38,5200,14000,.018) if not o else on(.13,20,4200,12000,.03)
def soat(d=.4,lo=350,hi=2600): return vut(d,lo,hi)                                     # nước tạt trong lồng
def um(f=62,d=.3): return tron(slide(f*1.7,f,d,9,(1,.35)),.3*on(.09,34,120,700))        # đồ rơi bịch trong lồng
def vo(): return tron(on(.13,28,1300,9000)*.8,.4*tone(210,.12,34,(1,.4)))
def bep(f): return .5*np.tanh(2*np.sin(2*np.pi*f*tt(.11)))*env(.11,.003,6)
def bot(f=600,d=.07): return slide(f,f*2.1,d,22,(1,.1))                                   # bọt nổ lụp bụp
def beee(f=430,d=.55):
    t=tt(d); g=f*(1-.12*t/d)*(1+.035*np.sin(2*np.pi*10.5*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900)))
    return y*(.55+.45*np.sin(2*np.pi*10.5*t+1))*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.12)
def bung(f=150,d=.4): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*16)+.18*np.sin(2*np.pi*15*t)*np.exp(-t*5)))/R)*env(d,.004,8)
def phich(v=1): return tron(.8*bung(120,.16),on(.05,60,400,4500)*.6,.5*on(.12,28,150,900))*v     # vải ướt dính bẹp
# ---------- nhạc: Đô thứ, 4 hợp âm mỗi vòng
CH=[(44,[60,63,67,70]),(43,[59,63,65,69]),(48,[58,62,63,67]),(46,[60,62,65,68])]
im=lambda b:HET-.02<=b<DAP or DUNG-.02<=b<VE or HUT-.02<=b<BAM+.9
GO=[(0,0,1,0),(.75,0,.7,0),(1.5,7,.8,-.12),(2.25,0,.9,0),(2.75,3,.7,.12),(3.5,-2,.95,0)]; GO2=[(0,0,1,0),(.5,0,.6,0),(1.25,3,.8,0),(1.75,7,.9,-.2),(2.5,0,.9,0),(3,5,.8,0),(3.25,3,.7,0),(3.75,-2,.9,.1)]
for q in range(96*4):
    b=q/4; bar=int(b//4); r=b%4; sw=.03 if q%2 else 0
    if im(b): continue
    kin=b<5 or b>=91; no=DAP<=b<DUNG or b>=VE; go_=10<=b<HET or no and b<HUT
    if q%4==0 and b>=4 and b<91: add(kick(47,8,.6),b,.62 if go_ else .45,0,'kick')
    if q%2==0 or b>=5 and b<91: add(lac(q%4==2),b+sw,(.10,.05,.17,.06)[q%4]*(.8 if kin else 1.1),(.25,-.25)[q%2],'may' if kin else 'nhac')
    if go_ and r in(1.75,3.25): add(vo(),b,.2,.15)
    if go_ and r in(.75,1.5,2.75) and bar%2: add(tone(1180 if r!=1.5 else 880,.06,50,(1,.4)),b+sw,.09,-.4)
    if no and q%8==4: add(vo(),b,.3)
    if r==0:
        for j,m in enumerate(CH[bar%4][1]): add(phim(m),b,.085,(j-1.5)*.4,'nhac'); add(phim(m,.7),b+1.5,.055,(1.5-j)*.4,'nhac'); add(phim(m,.6),b+2.75,.045,(j-1.5)*.4,'nhac')
for bar in range(24):
    for(r,iv,g,s) in(GO2 if bar>=13 or 8<=bar<12 and bar%2 else GO):
        b=bar*4+r
        if im(b) or b<8 or b>=88: continue
        lo=CH[bar%4][0]+iv; lo-=12 if lo>=48 else 0; add(go(lo,.42,s),b,.44*g*(.75 if b<10 else 1),0,'tram')
# giai điệu thổi chai: đoạn khoe cục bông và đoạn lăn
ME=[(0,79),(.75,82),(1.5,84),(2.5,82),(3.25,79),(4,77),(4.75,79),(6,75),(6.75,74),(7.25,72)]
for b0 in(52,64,75.99,80):
    for r,m in ME:
        b=round(b0)+r
        if not im(b) and b>=DAP and(b0!=76 or r<4) and b<TOI: add(chai(m),b,.13,.2,'nhac'); add(chai(m,.3),b+.75,.045,-.5,'nhac')
for b0 in(24,28):
    for r,m in((0,72),(.75,75),(1.5,79),(2.5,77)): add(chai(m),b0+r,.09,.2,'nhac')
for b in range(32,46):                                                                      # cao dần theo tốc độ lồng
    for j in range(2 if b<40 else 4): n=(1/2 if b<40 else 1/4)*j; add(phim(60+[0,3,7,10,12,15,19][(b+j*2)%7]+(12 if b>=40 else 0),.4),b+n,.06+.003*(b-32),(-1)**j*.45,'nhac')
# ---------- máy giặt: bịch theo phách, nước tạt nghịch phách, mô tơ rú theo tốc độ lồng thật
for q in range(96*2):
    b=q/2
    if HET<=b<BAM+1: continue
    v=np.interp(b%96,[0,16,32,46,91,96],[1,.75,.6,.35,.6,1])
    if q%2==0: add(um(66 if b%2 else 58),b+.02,.5*v,.1,'may')
    else: add(soat(.36),b-.12,.75*v,-.2 if b%2>1 else .2,'may')
for b in np.arange(32,46,.25): add(on(.09,30,500,5000,.02),b,.07+.012*(b-32),(-1)**int(b*4)*.5,'may')
gq=np.array(P['quay']); bt=np.arange(NN)/R/B; vq=np.interp(bt,np.arange(len(gq)-1)/4+.125,np.diff(gq)*4); vq[bt>=96]=0; f=38+118*vq; ph=2*np.pi*np.cumsum(f)/R
mo=(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3.01*ph)+.16*np.sin(7*ph))*np.clip(vq-.12,0,2)**1.2*.17; mo[bt>=ROT]*=np.where(bt[bt>=ROT]<BAM,0,1); BUS['may']+=mo
hi=loc(rng.standard_normal(NN),700,5200)*np.clip(vq-.4,0,2)**1.5*.17; BUS['may']+=hi
# ---------- tiếng theo hình
add(vut(.24,500,3500),TAT-.5,.38); add(phich(),TAT,.85); add(bot(420),TAT+.7,.2); add(tone(990,.08,30),TAT+.75,.09)
add(vut(.3,300,3800),SIP-.6,.5,-.3); add(phich(1.1),SIP,.9); add(um(70,.3),SIP,.5); add(loc(beee(300,.3),90,620),SIP+.4,.75)                    # quần úp mặt, be bị bịt miệng
w=on((THOI-SIP-.75)*B,-4,500,3800,a=.05); add(w/np.abs(w).max(),SIP+.7,.22)                                                             # hít vào
t_=tt(.42); w=loc(rng.standard_normal(len(t_)),180,5200)*np.abs(np.sin(2*np.pi*(26*t_+9*t_**2)))**.7*np.exp(-t_*5)*np.minimum(1,t_/.006)*np.minimum(1,(.42-t_)/.05); add(w/np.abs(w).max(),THOI,.6)      # phì môi
add(slide(260,1500,.34,5,(1,.2)),THOI+.02,.26,-.2); add(vut(.34,500,6500),THOI,.4,-.4); add(slide(700,300,.25,8),THOI+.25,.13,.3); add(beee(385,.2),THOI+.95,.3)
for i,c in enumerate(DOI): add(vut(.26,600,5500),c-.5,.45,(-1)**i*.4); add(phich(.8+.03*i),c-.03,.62); add(slide(900,260,.4,7),c+.3,.09); add(fm(hz([84,87,91,94,96,99][i]),.5,7,3,.8),c+.12,.10)
for i,c in enumerate(LENBE): add(slide(420,1300,.14,12),c-.9,.16,(i-1)*.5); add(bop(1,190),c,.3,(i-1)*.5); add(beee(600+70*i,.26),c+.25,.13,(i-1)*.5)
for i in range(110):
    b=19+27*np.random.default_rng(i).random()**.7; add(bot(380+900*np.random.default_rng(i+500).random(),.05),b,.045+.03*(i%3),np.sin(i*2.1)*.8)
for b,k in((33,1),(34,-1),(35,1),(36,-1)): add(soat(.4,250,1800),b-.3,.5,k*.4); add(um(72,.25),b+.25,.35,-k*.4)
for b in(39.2,40.9,42.6): add(beee(520,.4),b,.13,.4); add(vut(.8,200,2600),b,.3)
w=on((HET-38)*B,-.32,500,9000,a=.5); add(w/np.abs(w).max()*np.linspace(0,1,len(w))**2.4,38,.20)
for q in range(16): add(vo(),42+q*.25,.05+.013*q)
# khoảng lặng: khựng, tuột xuống, bịch, giọt nước, đèn vẫn rì rì; tinh; cửa rung
add(tron(bung(58,.5),on(.2,16,100,1800)*.6),HET,.8); add(slide(150,34,(ROT-HET)*B,1.2,(1,.5,.3)),HET,.3); add(slide(1500,380,.42,1.5,(1,.1)),HET+.5,.10); add(phich(),ROT,.8)
add(on((BUNG-ROT)*B+.05,.05,90,260),ROT,.10); add(slide(1500,2600,.05,30),ROT+.62,.12,.4); add(slide(1300,2300,.05,30),ROT+1.12,.09,-.4)
for m,g in((96,.34),(103,.17),(108,.08)): add(tone(hz(m),1.3,3.4),TING,g)
add(on(.03,80,1500,7000),TING+.12,.2)
for i in range(12): add(on(.03,80,300,3000),TING+.55+i*(BUNG-TING-.55)/12,.04+.018*i,(-1)**i*.3)
add(slide(120,420,(BUNG-TING-.4)*B,-1.5,(1,.4)),TING+.4,.05)
add(kick(36,3.2),BUNG,1.2,0,'kick'); add(on(1.1,4,150,9000),BUNG,.5); add(bung(70,.9),BUNG,.7); add(slide(300,1900,.2,8,(1,.2)),BUNG,.4); add(tone(880,.5,7,(1,.6,.4)),BUNG+.05,.12); add(beee(360,.75),BUNG+.3,.5)
for i in range(46): r=np.random.default_rng(i+900).random(3); add(bot(300+1100*r[0],.05),BUNG+.25+2.8*r[1],.07,r[2]*1.6-.8)
for i in range(3): add(beee(620+80*i,.4),BUNG+.7+.15*i,.12,(i-1)*.6)
add(kick(40,4.5),DAP,.95,0,'kick'); add(bung(84,.7),DAP,.75); add(on(.5,8,200,3000),DAP,.3)
for j,m in enumerate((56,60,63,67,70,74)): add(phim(m,2.2),52,.12,(j-2.5)*.25,'nhac')
add(tone(740,.07,30),52.7,.09,-.4); add(tone(880,.07,30),53.35,.09,.4)
for c in range(53,60): add(bung(96 if c%2 else 116,.3),c+1 if c%2 else c+1,.36); add(slide(200,420,.16,9),c+.32,.10)
# lăn: sấm nhỏ theo vận tốc, mỗi món dính một nốt, điểm tụt
rl=loc(rng.standard_normal(NN),45,240); xb=np.where((bt>LAN)&(bt<DUNG),np.sin(np.clip((bt-LAN)/(DUNG-LAN),0,1)*np.pi*.62)**1,0)+np.where((bt>VE)&(bt<TOI),np.sin(np.clip((bt-VE)/(TOI-VE),0,1)*np.pi)**.8*1.2,0); BUS['sfx']+=rl*xb*.5*(1+.5*np.sin(2*np.pi*bt*1.5))
add(slide(520,230,.4,3),LAN-1,.13); add(beee(480,.4),LAN-.35,.34)
for i,c in enumerate(DINH): add(phich(),c,.62,(-1)**i*.25); add(moc:=tron(tone(hz([84,82,79,77,75,72,70,67,65,63,60,58,55,51][i]),.35,9,(1,.3,.1)),),c,.17); add(slide(500-i*18,240-i*8,.12,14),c+.12,.08)
for i in range(3):
    for k in range(18): add(on(.03,90,400,2600),63+i*.33+k*.5,.05,-.6)
add(kick(38,3.8),DUNG,1.05,0,'kick'); add(bung(76,.8),DUNG,.8); add(on(.35,10,100,1600),DUNG,.4); add(beee(390,.5),DUNG+.2,.42); add(bung(110,.4),DUNG+1.1,.5)
for i in range(6): add(slide(330-30*(i%2),260+30*(i%2),.16,8),DUNG+.35+i*.26,.10,.5)
add(slide(250,620,.35,3),VE-.55,.13)
for i,c in enumerate(TOM): add(phich(.8),c,.5); add(beee(640+80*i,.42),c+.05,.3,(i-1)*.4)
add(kick(42,5),TOI,.8,0,'kick'); add(bung(90,.6),TOI,.55)
for i in range(3): add(slide(380,1200,.16,10),TOI+.12+.12*i,.2,(i-1)*.5); add(bop(1,180+20*i),TOI+1.22+.12*i,.25,(i-1)*.5)
for i,c in enumerate(DAY): add(bung(100+16*i,.45),c,.72); add(kick(46,7),c,.6,0,'kick'); add(beee(560+60*i,.26),c-.12,.26,-.4); add(beee(660+60*i,.26),c-.06,.24,.4); add(slide(230+40*i,170+40*i,.3,4,(1,.5,.3)),c+.12,.13); [add(vo(),c+.5+j/8,.08+.03*j) for j in range(4)]
add(vut(.34,250,7000),HUT-.1,.75); add(slide(180,1500,.17,3,(1,.2)),HUT+.15,.36); add(tron(slide(1500,190,.1,14),on(.05,60,300,5000)),HUT+.45,.6)
for i in range(14): add(bot(500+70*(i*5%9),.05),HUT+.5+i*.07,.07,np.sin(i)*.7)
add(vut(.3,300,3000),DONG-.6,.4); add(kick(50,8),DONG,.85,0,'kick'); add(on(.16,24,150,3500),DONG,.55); add(tone(410,.3,12,(1,.7,.5)),DONG,.13); add(on(.06,50,800,5000),DONG+.24,.2)
add(bop(1,150),BAM,.4)
for i,m in enumerate((84,88,91)): add(bep(hz(m)),BAM+.05+i*.25,.13)
add(slide(38,72,.9,.5,(1,.5,.3)),BAM+.7,.2)
for i in range(3): add(slide(1200,400,.12,14),91.5+i*.25,.12,(-.6,.6,0)[i])
# ---------- nhạc né trống, đầu và cuối phim nghe đục qua mặt kính, tiếng vang ngắn, cuộn đuôi
d=np.ones(NN)
for q in range(4,91):
    if not im(q): i=int(q*B*R); m=int(.24*R); d[i:i+m]=np.minimum(d[i:i+m],1-.5*np.exp(-np.arange(m)/R*13))
BUS['tram']*=.35+.65*d; BUS['nhac']*=d
mo_=np.interp(bt,[0,3.5,9.6,88,91,96,110],[.18,.18,1,1,.18,.18,.18]); BUS['nhac']=np.stack([loc(c,30,620)*(1-mo_)*1.5+c*mo_ for c in BUS['nhac']])
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),300,6500)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
y=vang(BUS['nhac'],1.1,.2)+BUS['tram']+BUS['kick']*.9+vang(BUS['may'],.35,.18)+vang(BUS['sfx'],.7,.16); z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=z.T; z/=np.percentile(np.abs(z),99.9); z=np.tanh(z*.98); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
