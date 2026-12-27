# python3 nhac-goi-ten.py su-kien.json ra.wav   120 nhịp/phút, 10 giây, không nối vòng: đàn gảy ngũ cung, trống bịt da, trầm trượt; tự viết, tự tổng hợp hết
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); B=P['B']; D=P['dai']; N=int(round(R*D)); NN=N+3*R; globals().update({k:v for k,v in P.items() if k not in('B','dai')}); BUS={k:np.zeros((2,NN)) for k in('nhac','tram','trong','sfx')}
def add(s,b,g=1,pan=0,bus='sfx'):
    i=int(round(b*B*R)); s=s[max(0,-i):]; i=max(0,i); s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
hz=lambda m:440*2**((m-69)/12)
def gay(m,d=1.1,rung=0,sang=.5):   # dây gảy: nhiễu ngắn chạy vòng trong ống trễ, nhấn nhá cuối nốt
    f=hz(m); n=int(R*d); p=int(R/f); x=rng.uniform(-1,1,p); x=np.convolve(np.r_[x,x[:3]],np.ones(3)/3,'same')[:p]*(1-sang)+x*sang; o=np.empty(n); y=x-x.mean(); k=0
    while k<n: m_=min(p,n-k); o[k:k+m_]=y[:m_]; k+=m_; y=.996*(.5+.0*f)*(y+np.roll(y,1))
    t=tt(d)
    if rung: q=np.arange(n)+rung*R*.0009*np.sin(2*np.pi*5.8*t)*np.clip((t-.14)/.2,0,1); o=np.interp(q,np.arange(n),o)
    return o*np.minimum(1,(d-t)/.05)
def da(f=92,d=.42,v=1): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-t*38)))/R)*env(d,.002,9)+.35*np.sin(2*np.pi*f*1.59*t)*env(d,.002,17)+v*.4*on(d,55,300,3500)     # trống da
def tang(v=1): return tron(on(.05,85,1500,9000)*.8,.6*tone(880,.05,70,(1,.5)),.4*tone(1370,.04,80))*v                               # gõ vành trống
def chap(d=1.1,v=1): t=tt(d); return sum(np.sin(2*np.pi*f*t+2.2*np.sin(2*np.pi*f*1.413*t)) for f in(421,634,887,1213))*.25*env(d,.002,4.2)*v+on(d,5,4000,14000)*.5*v    # chập chõa
def cong(d=2.6): t=tt(d); return sum(a*np.sin(2*np.pi*f*(1+.012*np.exp(-t*3))*t)*np.exp(-t*c) for f,a,c in((98,1,1.3),(147.5,.7,1.7),(233,.55,2.1),(311,.4,2.6),(466,.28,3.4),(702,.16,5)))*np.minimum(1,t/.004)
def tr8(m,d=.55,g=0): f=hz(m); t=tt(d); return np.tanh(2.1*np.sin(2*np.pi*np.cumsum(f*(1+g*(1-np.exp(-t*8)))+f*1.4*np.exp(-t*40))/R))*env(d,.003,3.2)
def vo(): return tron(on(.16,22,1100,9000)*.9,.45*tone(192,.15,30,(1,.5)),*[np.r_[np.zeros(int(R*.011*k)),on(.03,120,900,7000)]*.4 for k in(1,2)])
def hat(o=0): return on(.2 if o else .04,14 if o else 100,7500)
def beee(f=430,d=.55):
    t=tt(d); g=f*(1-.12*t/d)*(1+.035*np.sin(2*np.pi*10.5*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900)))
    return y*(.55+.45*np.sin(2*np.pi*10.5*t+1))*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.12)
def bung(f=150,d=.4): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*16)+.18*np.sin(2*np.pi*15*t)*np.exp(-t*5)))/R)*env(d,.004,8)
def keo(d,a,b): t=tt(d); f=np.linspace(a,b,len(t)); x=np.sign(np.sin(2*np.pi*np.cumsum(f)/R)); return loc(x*rng.uniform(.3,1,len(t)),500,3200)*np.sin(np.pi*t/d)**.7      # dây thừng căng kèn kẹt
def dap(d,n0,n1,lo=700,hi=7000):   # giấy phần phật
    t=tt(d); f=np.linspace(n0,n1,len(t)); return loc(rng.standard_normal(len(t)),lo,hi)*(np.maximum(0,np.sin(2*np.pi*np.cumsum(f)/R))**2+.12)
# ---------- 1) nhịp nhỏ mở đầu, Bé Dê tưởng mình ngầu
MO=[(0,67,.8),(.25,74,.5),(.75,72,.6),(1.25,69,.6),(1.5,67,.7),(2,62,.7),(2.25,64,.6),(2.5,67,.8)]
for b,m,g in MO: add(gay(m,.8,1),b,.34*g,.15,'nhac')
for b in(0,.75,1.5): add(kick(47,8,.7),b,.55,0,'trong'); add(tr8(31,.4),b,.24,0,'tram')
for b in(.5,1.5,2.5): add(tang(),b,.22,-.2,'trong')
for q in range(10): add(hat(),q/4+(.02 if q%2 else 0),(.08,.05)[q%2],.25,'trong')
add(keo(.17,60,120),G1-.38,.3,.2); add(da(120,.3),G1,.6,.35); add(bop(1,150),G1,.4,.35); add(slide(300,420,.1,16),G1+.12,.14,.3)
add(keo(.24,50,190),G2-.5,.42,.15); add(vut(.22,300,2600),G2-.4,.3,-.2); add(da(78,.5),G2,.95,.3); add(kick(44,6),G2,.6,0,'trong'); add(slide(210,520,.12,10),G2+.05,.2,-.2)
# cục phồng chạy lên ống rồi... pẹt
L=(XIT-G2-.15)*B; t=tt(L); add(np.sin(2*np.pi*np.cumsum(70+230*(t/L)**2)/R)*(.6+.4*np.sin(2*np.pi*13*t))*np.linspace(.3,1,len(t)),G2+.15,.42,.3)
t=tt(.24); pet=loc(rng.standard_normal(len(t)),220,2600)*np.maximum(0,np.sin(2*np.pi*(46*t-50*t**2)))**.6*np.exp(-t*9)*np.minimum(1,t/.004); add(pet/np.abs(pet).max(),XIT,.62,.3); add(slide(520,170,.2,9,(1,.5,.3)),XIT,.24,.3); add(on(.02,120,3000,9000),XIT+.02,.2,.3)
# ---------- 2) im: dế, giấy đáp mũi, chớp mắt
for b in(XIT+.72,XIT+1.72,NHAY-.65):
    for j in range(3): add(tone(4300,.05,36)*(1+np.sin(2*np.pi*64*tt(.05))),b+j*.17,.055,-.45)
add(slide(1900,1300,(MUI-XIT-.35)*B,1.2,(1,.05))*(1+.5*np.sin(2*np.pi*5*tt((MUI-XIT-.35)*B)))*.5,XIT+.25,.045,.1); add(fm(1568,.3,13,3.5,.6),MUI,.17); add(on(.03,90,2000,8000),MUI,.12)
for c in(CHOP[1],CHOP[2]): add(slide(900,600,.035,40),c+.02,.12); add(slide(700,950,.035,40),c+.14,.08)
add(bung(130,.25),NHAY,.4); add(vut(.36,300,3500),NHAY+.02,.4,.1); add(slide(260,760,.28,4),NHAY,.15); add(da(140,.3),BAM,.6,.2); add(tone(620,.3,12,(1,.6,.4)),BAM,.12,.2)
add(slide(420,470,.09,18),BAM+.32,.14); L=(NO-BAM-.22)*B; t=tt(L); k=t/L; add(np.tanh(2*np.sin(2*np.pi*np.cumsum(48+150*k**2.4)/R))*k**1.3*(.7+.3*np.sin(2*np.pi*(9+14*k)*t)),BAM+.2,.5,.1); w=on(L,-3,200,6000,a=.1); add(w/np.abs(w).max()*k**2,BAM+.2,.2)
for q in range(7): add(da(110+q*9,.14,.6),BAM+.36+.6*(q/7)**.8,.12+.05*q,.1,'trong')
# ---------- 3) BÙM, cuộn giấy vọt lên, lơ lửng, móc trăng, tuột ra
add(kick(35,2.9,2),NO,1.35,0,'trong'); add(on(1.3,3.8,60,9000),NO,.62); add(da(62,.9),NO,.9); add(on(.05,40,1500,14000),NO,.5); add(beee(520,.5),NO+.12,.4,-.3)
add(slide(260,2300,.62,1.6,(1,.25)),NO+.05,.2,.1); add(vut(.75,300,8000),NO,.5)
for i in range(26): add(fm(hz([79,81,84,86,88,91,93][i*3%7]),.4,9,3,.7),NO+.3+1.1*(i/26)**.9,.075,np.sin(i*1.7)*.7)
add(fm(2093,.9,5,2.76,1.3,5),MOC,.24); add(gay(43,.8,1,.9),MOC+.02,.4); add(tone(3136,.6,7),MOC+.02,.08); add(slide(420,250,.14,10),MOC+.04,.15)
L=(BUNG-TU)*B; add(dap(L,16,52)*np.linspace(.25,1,int(R*L)),TU,.5); add(slide(240,900,L,-1),TU,.12)
for q in range(8): add(da(100+q*8,.13,.8),TU+(BUNG-TU)*(q/8)**.75,.2+.06*q,(-1)**q*.3,'trong')
# ---------- 4) TÊN BUNG: cồng, chập chõa, hợp âm; nửa nhịp sau cốp vào đầu
add(cong(),BUNG,.55); add(chap(1.8),BUNG,.62,.1); add(kick(37,3.4,1.6),BUNG,1.25,0,'trong'); add(da(70,.8),BUNG,.9,0,'trong'); add(on(.05,50,1200,12000),BUNG,.55); add(tr8(31,1.0),BUNG,.5,0,'tram')
for j,m in enumerate((55,62,67,71,74,79,83)): add(gay(m,2.2,1),BUNG+j*.028,.42,(j-3)*.2,'nhac')
for i in range(20): add(fm(hz([91,93,95,98,100,103][i*5%6]),.5,8,3,.7),BUNG+.05+i*.07,.07,np.sin(i*2.1)*.8)
add(tone(790,.22,20,(1,.55,.3)),COP,.55); add(tone(1330,.09,40),COP,.35); add(bop(1,210),COP,.7); add(bung(92,.6),COP+.02,.75); add(beee(610,.3),COP+.05,.42); add(on(.2,18,200,1800),COP+.03,.25)
# ---------- 5) nhạc chính từ nhịp 10 tới nhịp 19,5
CH=[(43,[59,62,67,71]),(40,[59,64,67,71]),(48,[60,64,67,72]),(38,[57,62,66,69])]
ME=[(10,79,1),(10.75,76,.8),(11.25,74,.8),(11.5,76,.9),(12,79,1),(12.5,81,.8),(12.75,79,.7),(13.25,76,.9),(14,83,1),(14.5,81,.8),(15,79,.9),(15.5,76,.8),(16,74,.9),(16.75,76,.8),(17,79,1),(18,81,1),(18.5,83,.9),(18.75,81,.7),(19,79,.9)]
for b,m,g in ME: add(gay(m,1.0,1.4),b,.36*g,.18,'nhac'); add(gay(m-12,.8,1),b+.01,.14*g,-.25,'nhac'); add(gay(m,.5,1),b+.75,.07*g,-.6,'nhac')
for q in range(40,78):
    b=q/4; r=b%2; bar=int((b-10)//2)%4; sw=.03 if q%2 else 0; lo,ch=CH[bar] if b>=10 else CH[0]
    if LIEC-.02<=b<LIEC+.6 or UP+.5<=b<18.5: # hai khoảng khựng để cái mặt nói chuyện
        continue
    if r in(0,.75,1.25): add(kick(45,7),b+sw,.95 if r==0 else .7,0,'trong'); add(tr8(lo-12 if lo>43 else lo,.5,.0),b+sw,.42,0,'tram')
    if r==1: add(vo(),b,.5,0,'trong'); add(tang(),b,.2,.3,'trong')
    if r==1.75: add(da(130,.22),b+sw,.34,.3,'trong'); add(tr8(lo,.3,-.1),b+sw,.26,0,'tram')
    if q%2 or r in(.5,1.5): add(da(165,.12,.5),b+sw,.14,-.35,'trong')
    add(hat(r==1.5),b+sw,(.11,.06)[q%2],.2,'trong')
    if r==0:
        for j,m in enumerate(ch): add(fm(hz(m),1.0,2.6,1,.8,4),b,.055,(j-1.5)*.4,'nhac'); add(fm(hz(m),.3,7,1,.8,5),b+.75,.04,(1.5-j)*.4,'nhac')
add(chap(.5),14,.16,-.3,'trong'); add(chap(.5),18.5,.2,.3,'trong')
# diễn: rũ lông, liếc, gật, bao lì xì
add(dap(.42,15,15,500,6000),LAC,.4); add(beee(480,.35)*np.abs(np.sin(2*np.pi*7.5*tt(.35))),LAC+.05,.3)
for i,b in enumerate((DOC,DOC+.5,DOC+.95)): add(bop(.5,300+50*i),b,.16,(i-1)*.4)
add(slide(330,250,.32,3,(1,.4,.2)),LIEC+.05,.24); add(tone(247,.5,4,(1,.5,.3)),LIEC+.12,.1)
for c in GAT: add(bung(120,.22),c,.35)
add(vut(.2,700,8000),RUT-.12,.45,.2); add(fm(1760,.35,11,3.5,.8),RUT+.12,.16,.2)
for c in LX:
    for k,g in((-.25,.6),(0,1),(.25,.6)): add(on(.07,45,2500,11000,.008),c+k,.3*g,.2)
add(slide(700,260,.3,5),UP-.02,.2,.15); add(vut(.2,500,4000),UP-.1,.25,.15); add(slide(1500,900,.5,2,(1,.05)),UP+.45,.05,.15); add(fm(1568,.25,15,3.5,.5),UP+1.2,.13,.15)
for i,c in enumerate(GOI): add(beee((520,520,660)[i],.24 if i<2 else .4),c,.34); add(slide(500,1100,.09,16),c-.02,.1)
for b,p in HOA:   # pháo hoa xa, nghe đục
    if b>BUNG+.2: add(on(.5,8,60,700),b+.12,.16,np.sign(p)*.6); add(on(.5,6,2500,8000)*(rng.random(int(R*.5))>.985)*2.4,b+.35,.09,np.sign(p)*.6)
# kết gọn đúng nhịp 19,5
add(kick(40,6),19.5,1.0,0,'trong'); add(da(80,.5),19.5,.7,0,'trong'); add(tang(),19.5,.35,.2,'trong'); add(tr8(31,.24),19.5,.45,0,'tram')
for j,m in enumerate((55,67,74,79)): add(gay(m,.5,0),19.5+j*.012,.36,(j-1.5)*.3,'nhac')
# ---------- trộn: nhạc né trống, vang ngắn, tắt êm 50 mili giây cuối
d=np.ones(NN)
for q in[NO,BUNG,COP]+[10+i for i in range(0,10,2)]: i=int(q*B*R); m=int(.22*R); d[i:i+m]=np.minimum(d[i:i+m],1-.5*np.exp(-np.arange(m)/R*13))
BUS['tram']*=(.4+.6*d)*.75; BUS['nhac']*=d*2.4; BUS['trong']*=.85; BUS['sfx']*=1.1
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),300,7000)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
y=vang(BUS['nhac'],1.0,.2)+BUS['tram']+vang(BUS['trong'],.5,.08)+vang(BUS['sfx'],.8,.15); z=y[:,:N].T; z*=np.minimum(1,(N-np.arange(N))/(.05*R))[:,None]; z/=np.percentile(np.abs(z),99.8); z=np.tanh(z*.95); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
if len(sys.argv)>3:   # in độ to theo từng nửa nhịp cho từng lớp để soi cân bằng
    for k,q in BUS.items(): print(k.rjust(6),' '.join(f'{20*np.log10(np.sqrt((q[:,int(i*B/2*R):int((i+1)*B/2*R)]**2).mean())+1e-6):4.0f}' for i in range(40)))
