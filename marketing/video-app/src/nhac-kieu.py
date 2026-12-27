# Nhạc tự tổng hợp cho hai kiểu: 'sang' (chậm, vang, ít nốt) và 'lay' (tấu hài, im bặt lúc xỉu, cowbell khi đeo kính)
import numpy as np, wave, sys, json
P=json.load(open(sys.argv[1])); R=48000; D=P['dai']; N=int(R*D); L=np.zeros(N); X=np.zeros(N); rng=np.random.default_rng(5); K=P['nhac']
def add(s,t,g=1,pan=0):
    i=int(t*R)
    if i<0: s=s[-i:]; i=0
    s=s[:max(0,N-i)]*g; L[i:i+len(s)]+=s*(1-max(0,pan)); X[i:i+len(s)]+=s*(1+min(0,pan))
tt=lambda d:np.arange(int(R*d))/R
def tone(f,d,dec,h=(1,),a=.003): t=tt(d); return sum(q*np.sin(2*np.pi*f*(k+1)*t) for k,q in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t/a)*np.minimum(1,(d-t)/.01)
def noise(d,dec,hp=True):
    n=rng.standard_normal(int(R*d)); n=np.diff(n,prepend=0) if hp else np.convolve(n,np.ones(24)/24,'same'); return n*np.exp(-tt(d)*dec)
def slide(a,b,d,dec=0,h=(1,.3)): t=tt(d); f=a*(b/a)**(t/d); p=2*np.pi*np.cumsum(f)/R; return sum(q*np.sin(p*(k+1)) for k,q in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.02)
def kick(f=46,dec=10): t=tt(.4); return np.sin(2*np.pi*(f*t+10*(1-np.exp(-t*30))))*np.exp(-t*dec)
def vang(d,wet):
    global L,X
    n=int(R*d); e=np.exp(-np.arange(n)/R*(6.9/d)); m=1<<int(np.ceil(np.log2(N+n)))
    def c(x):
        r=np.convolve(rng.standard_normal(n),np.ones(7)/7,'same')*e; r/=np.sqrt((r**2).sum()); return np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(r,m),m)[:N]
    a,b=c(L),c(X); L=L+wet*a; X=X+wet*b
if K=='sang':
    C=[(73.4,[220,277.2,329.6,440]),(98,[246.9,293.7,370,493.9]),(61.7,[220,293.7,370,440]),(98,[246.9,329.6,370,493.9]),(55,[220,277.2,329.6,493.9])]
    G=D/5; mel=[0,2,3,1,3,2]
    for i in range(5):
        b=i*G; r,c=C[i]; d=G+.6; t=tt(d); e=np.minimum(1,np.minimum(t/1.1,(d-t)/1.1)).clip(0)
        for j,f in enumerate(c):
            for q in (-.35,.35): add(sum(np.sin(2*np.pi*(f+q)*h*t+j)/h**2.4 for h in range(1,5))*e,b,.03,q)
        add(np.sin(2*np.pi*r*t)*e+.3*np.sin(4*np.pi*r*t)*e,b,.17)
        for j in range(6): add(tone(c[mel[j]]*2,2.4,2.4,(1,.22,.09,.03),.006),b+.15+j*.6,.12-.012*j,.5 if j%2 else -.4)
    for c in P['canh'][1:]: add(kick(40,5),c['t']-.1,.5); add(noise(1.6,2.6)*np.minimum(1,tt(1.6)/.5),c['t']-.6,.02)
    add(tone(880,3,1.6,(1,.3,.12)),14.35,.08); add(tone(1318.5,3,1.6,(1,.25)),14.5,.06,.4)
    vang(2.8,.75)
else:
    B=60/126
    def pizz(f): return tone(f,.22,17,(1,.5,.3,.12))
    # lén lút lúc đầu, dồn dần
    for k in range(13):
        t=.05+k*B/2
        if t<3: add(pizz([146.8,220,155.6,233.1][k%4]),t,.34); add(noise(.04,110),t,.05)
    for m in P['manh']:
        if m.get('bat'): add(tone(1174.7,.12,24,(1,.3)),m['t'],.17,.5*np.sign(m['toi'][0])); add(tone(1568,.2,17,(1,.3)),m['t']+.07,.17,.5*np.sign(m['toi'][0]))
    add(slide(300,1500,.5)*np.linspace(.2,1,int(R*.5)),2.58,.1)
    # xỉu: tắt nhạc, huýt gió tuột xuống, cộc, dế kêu
    add(slide(1300,190,.36),3.1,.24)
    for t,g in ((3.45,1),(3.8,.45),(3.96,.2)): add(kick(70,16)+.35*tone(210,.4,24,(1,.6))+0,t,g*.85)
    for t in (4.2,4.32,4.44,4.72,4.84,4.96): add(tone(4200,.07,30)*(1+np.sin(2*np.pi*62*tt(.07))),t,.05,.3)
    # kính rơi rồi mới vào nhịp
    add(slide(1500,420,.42),5.75,.13); add(kick(60,9),5.98,.9); add(noise(.5,8),5.98,.12)
    s0=5.98; mel=[587.3,0,587.3,698.5,0,587.3,523.3,440,587.3,0,587.3,880,0,784,698.5,523.3]; ro=[73.4,73.4,58.3,65.4]
    def bell(f): t=tt(.26); s=lambda q:np.sign(np.sin(2*np.pi*q*t)); return np.convolve((s(f)+.7*s(f*1.482)),np.ones(5)/5,'same')*np.exp(-t*13)
    n=0; t=s0
    while t<D-.3:
        brk=11.6<=t<11.6+2*B; k=n%8
        if n%2==0 and not brk: add(kick(),t,.75)
        if n%4==2: add(noise(.18,20),t,.15); add(tone(190,.15,24),t,.22)
        if not brk: add(noise(.045,90),t+B/4,.07); f=ro[(n//8)%4]; add(np.tanh(2.2*tone(f,B/2*.95,4,(1,.5,.25))),t,.2)
        for h in range(2):
            f=mel[(n*2+h)%16]
            if f and not brk: add(bell(f),t+h*B/4,.07,.25 if h else -.25)
        n+=1; t=s0+n*B/2
    for h in P['cham_tay']: add(tone(1700,.06,95)+.5*noise(.06,240)+.7*tone(300,.06,60),h['t'],.28)
    for j in range(9): add(noise(.05,70,False)+.5*noise(.05,100),11.75+j*.22,.35)
    add(slide(180,520,.25),11.6,.2); add(slide(200,640,.22),14.0,.2); add(kick(50,7),14.1,.8)
    vang(.5,.08)
y=np.stack([L,X],1); k=int((1.6 if K=='sang' else .4)*R); y[-k:]*=np.linspace(1,0,k)[:,None]; y/=np.abs(y).max(); y=np.tanh(y*(1.2 if K=='sang' else 1.9)); y*=.7/np.abs(y).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((y*32767).astype('<i2').tobytes())
