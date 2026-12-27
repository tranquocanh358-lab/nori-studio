# python3 nhac.py su-kien.json ra.wav   Nhạc và tiếng động tự tổng hợp, bám sự kiện xuất từ cảnh 3D
import numpy as np, wave, sys, json
P=json.load(open(sys.argv[1])); R=48000; D=P['dai']; N=int(R*D); BUS={k:np.zeros((2,N)) for k in('nhac','bass','kick','sfx')}; rng=np.random.default_rng(7); B=P['B']; NO,D0,C,E=P['NO'],P['D0'],P['C'],P['E']
def add(s,t,g=1,pan=0,bus='sfx'):
    i=int(t*R)
    if i<0: s=s[-i:]; i=0
    s=s[:max(0,N-i)]*g; b=BUS[bus]; b[0,i:i+len(s)]+=s*min(1,1-pan); b[1,i:i+len(s)]+=s*min(1,1+pan)
tt=lambda d:np.arange(int(R*d))/R
def tron(*x):
    o=np.zeros(max(map(len,x)))
    for a in x: o[:len(a)]+=a
    return o
def env(d,a,dec): t=tt(d); return np.exp(-t*dec)*np.minimum(1,t/a)*np.minimum(1,(d-t)/.01)
def tone(f,d,dec,h=(1,),a=.003): t=tt(d); return sum(q*np.sin(2*np.pi*f*(k+1)*t) for k,q in enumerate(h))*env(d,a,dec)
def fm(f,d,dec,r=2,i=2,idec=12): t=tt(d); return np.sin(2*np.pi*f*t+i*np.exp(-t*idec)*np.sin(2*np.pi*f*r*t))*env(d,.003,dec)
def loc(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); X*=1/(1+(lo/np.maximum(f,1))**6)*1/(1+(f/hi)**6); return np.fft.irfft(X,len(x))
def on(d,dec,lo=200,hi=16000,a=.001): return loc(rng.standard_normal(int(R*d)),lo,hi)*env(d,a,dec)
def slide(a,b,d,dec=0,h=(1,.3)): t=tt(d); f=a*(b/a)**(t/d); p=2*np.pi*np.cumsum(f)/R; return sum(q*np.sin(p*(k+1)) for k,q in enumerate(h))*env(d,.008,dec)
def kick(f=48,dec=8,cl=1): t=tt(.42); return tron(np.sin(2*np.pi*(f*t+9*(1-np.exp(-t*34))))*np.exp(-t*dec),cl*.25*on(.012,300,1500))
def snare(): return tron(on(.2,19,900,12000)*.8,tone(196,.2,26,(1,.5))*.5)
def bop(v=1,f=170): return tron(slide(f*1.7,f*.7,.13,22,(1,.4,.15)),.35*on(.05,90,700,6000)*v)   # nhựa đập vào nhau
def vut(d=.4,lo=300,hi=5000):
    n=int(R*d); x=rng.standard_normal(n); a=loc(x,lo,lo*3); b=loc(x,hi/3,hi); k=np.linspace(0,1,n); return (a*(1-k)+b*k)*np.sin(np.pi*k)**2
def pizz(f): return tron(fm(f,.24,16,1,1.4,30),.3*tone(f*2,.12,30))
def bell(f):
    t=tt(.24); s=lambda q:np.tanh(3*np.sin(2*np.pi*q*t)); return loc(s(f)+.7*s(f*1.48),300,7000)*env(.24,.002,14)
ping=lambda:(fm(1174.7,.16,20,3.5,.6),fm(1568,.3,13,3.5,.6))
# 1. Bị dội tin: bước lén lút dồn dần, mỗi tin rơi một cú nhựa, tiếng báo tin chen vào
k=0; t=.05
while t<3.2:
    add(pizz([146.8,220,155.6,233.1][k%4]),t,.42,-.15,'nhac'); add(on(.03,140,5000),t,.05,.2); k+=1; t+=B/2 if t<1.6 else B/4
last=-1
for h in P['roi']:
    p=max(-.7,min(.7,h['x']/4)); v=min(1,h['v']/20)
    add(bop(v,150+97*((h['i']*7)%5)/2),h['t'],.2+.42*v,p)
    if h['dau']and v>.6: add(fm(330,.22,16,1.41,3,20),h['t'],.32,p)          # cộc vào đầu
    if h['t']-last>.11 and h['t']<3.2: a,b=ping(); add(a,h['t']-.03,.12,p); add(b,h['t']+.045,.12,p); last=h['t']
add(slide(240,1500,1.5)*np.linspace(0,1,int(R*1.5))**2,1.72,.12)
# 2. Im bặt: chớp mắt, dế kêu, phất cờ, "alo?"
for q in(3.52,3.72,4.02): add(fm(900,.05,70,1.5,1),q,.13); add(fm(700,.05,70,1.5,1),q+.08,.08)
for t0 in(3.78,4.12):
    for j in range(3): add(tone(4300,.055,34)*(1+np.sin(2*np.pi*64*tt(.055))),t0+j*.085,.045,.5)
add(vut(.3,200,1600),3.6,.12,.4)
# 3. Kính rơi, nổ chậm
add(slide(2100,500,NO-4.52),4.52,.13); add(on(.5,5,30,300)*1.2,NO,1.0); add(kick(38,4),NO,1.0); add(on(1.1,3.2,300,7000),NO,.28); add(fm(1760,1.0,4,2.76,1.5,3),NO+.02,.14)
sl=tt(1.25); w=np.sin(2*np.pi*np.cumsum(34+20*np.exp(-sl*3))/R)*np.exp(-sl*1.6); add(w,NO+.02,.5)
rv=(on(D0-5.35,-3.2,500,9000,a=.1)); rv/=np.abs(rv).max(); add(rv*np.linspace(0,1,len(rv))**2,5.35,.3); add(slide(130,1100,D0-5.4)*np.linspace(0,1,int(R*(D0-5.4)))**2,5.4,.14)
# 4. Nhịp chính, 126 nhịp/phút
mel=[587.3,0,587.3,698.5,0,587.3,523.3,440,587.3,0,587.3,880,0,784,698.5,523.3]; m2=[880,0,784,0,698.5,784,0,587.3,523.3,0,587.3,698.5,0,587.3,440,523.3]; ro=[73.4,73.4,58.3,65.4]; ch=[[293.7,349.2,440],[293.7,349.2,440],[233.1,293.7,349.2],[261.6,329.6,392]]
n=0
while D0+n*B/2<D-.25:
    t=D0+n*B/2; beat=n/2; chill=C-.45<=t<C+3*B; bar=(n//8)%4; end=t>=E-.01
    if n%2==0 and not (C-.45<=t<C): add(kick(),t,.95,0,'kick')
    if n%4==2 and not chill: add(snare(),t,.3); add(on(.09,40,1200,9000),t-.012,.1)
    if n%2==1: add(on(.12,26,7000),t,.13,.15)
    for q in range(2): add(on(.03,130,8000),t+q*B/4,.05 if q else .08,-.25)
    if not (C-.45<=t<C):
        f=ro[bar]; L=B/2*.92; s=tone(f,L,3.5,(1,.55,.3,.18,.1)); add(np.tanh(2.4*s),t+(0 if n%2 else B*.0),.24 if n%2 else .13,0,'bass')
    if n%2==1 and not chill:
        for j,f in enumerate(ch[bar]): add(fm(f*2,.16,18,1,1.2,20),t,.05,(j-1)*.5,'nhac')
    for h in range(2):
        f=(m2 if end else mel)[(n*2+h)%16]
        if f and not chill: add(bell(f),t+h*B/4,.085,.25 if h else -.25,'nhac')
        if f and chill and t>=C: add(pizz(f/2),t+h*B/4,.3,.2,'nhac')
    n+=1
for d in(D0,C,E): add(kick(42,5),d,.7); add(on(.9,5,2500,15000),d,.17); add(bop(1,90),d,.5)
for a,c,h in P['nhay']: add(slide(210,640,.2,3),a,.16); add(bop(1,120),c,.3)
# khách nhảy, chạm màn hình, xé lịch
for i,tp in enumerate(P['TAP']):
    for q in(tp-3*B,tp-2*B+.05): add(slide(330,700,.13,6),q,.09,.5); add(bop(.5,240),q+B*.95,.2,.4)
    add(slide(300,800,.16,5),tp-.68*B,.12,.2); add(fm(1046.5*[1,1.122,1.26][i],.4,10,2,1),tp,.24); add(bop(1,200),tp,.35)
    if i<2: r=on(.26,6,1500,12000)*(1+.8*np.sign(np.sin(2*np.pi*70*tt(.26)))); add(r,tp+.03,.2,-.1)
    add(vut(.55,300,3500),tp+.35,.22,-.6)
# ăn mứt: tung, chụp, nhai
for c in P['AN']:
    add(slide(420,1250,.4),c-.86,.1,.3); add(slide(1250,600,.36),c-.42,.08,.1); add(slide(500,180,.09,10),c,.5); add(fm(1318.5,.3,12,2,1),c+.01,.13)
    for j in range(4): add(tron(on(.045,60,900,6000),.6*on(.05,70,200,900)),c+.16+j*B/3,.17)
a,b=ping(); add(a,P['loi'],.3,.4); add(b,P['loi']+.08,.3,.4)
for j in range(6): add(fm(1568*2**([0,3,7,10,12,15][j]/12),.35,10,3,.8),P['gia']+j*.045,.09,(j-2.5)/4)
# nhạc nhường chỗ cho trống
duc=np.ones(N); n=0
while D0+n*B<D:
    i=int((D0+n*B)*R); m=min(N-i,int(.28*R))
    if m>0 and not C-.45<=D0+n*B<C: duc[i:i+m]=np.minimum(duc[i:i+m],1-.6*np.exp(-np.arange(m)/R*13))
    n+=1
BUS['bass']*=duc; BUS['nhac']*=.35+.65*duc
def vang(x,d,wet):
    n=int(R*d); m=1<<int(np.ceil(np.log2(N+n))); o=x.copy()
    for c in(0,1):
        r=loc(rng.standard_normal(n),300,7000)*np.exp(-np.arange(n)/R*(6.9/d)); r/=np.sqrt((r**2).sum()); o[c]+=wet*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:N]
    return o
y=vang(BUS['nhac'],1.1,.2)+BUS['bass']+BUS['kick']*.85+vang(BUS['sfx'],.7,.13); y=y.T; k=int(.35*R); y[-k:]*=np.linspace(1,0,k)[:,None]; y/=np.percentile(np.abs(y),99.9); y=np.tanh(y*.95); y*=.7/np.abs(y).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((y*32767).astype('<i2').tobytes())
