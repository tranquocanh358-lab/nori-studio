# Nhạc và hiệu ứng tự tổng hợp, không dùng mẫu của ai. node xuất cấu hình ra JSON: python3 audio.py <json> <ra.wav>
import numpy as np, wave, sys, json
P=json.load(open(sys.argv[1])); R=48000; D=P['dai']; N=int(R*D); L=np.zeros(N); X=np.zeros(N); rng=np.random.default_rng(11); G=.1
def add(s,t,g=1,pan=0):
    i=int(t*R)
    if i<0: s=s[-i:]; i=0
    s=s[:max(0,N-i)]*g; L[i:i+len(s)]+=s*(1-max(0,pan)); X[i:i+len(s)]+=s*(1+min(0,pan))
tt=lambda d:np.arange(int(R*d))/R
def tone(f,d,dec,h=(1,)): t=tt(d); return sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t/.003)
def noise(d,dec,hp=True):
    n=rng.standard_normal(int(R*d)); n=np.diff(n,prepend=0) if hp else np.convolve(n,np.ones(24)/24,'same'); return n*np.exp(-tt(d)*dec)
def kick(): t=tt(.34); return np.sin(2*np.pi*(46*t+10*(1-np.exp(-t*30))))*np.exp(-t*10)
def whoosh(d): t=tt(d); return noise(d,0,False)*(t/d)**2.2*np.minimum(1,(d-t)/.04)*2.4
def pluck(f): return tone(f,.34,12,(1,.45,.25,.1))
C=[(98,[293.7,392,493.9]),(82.4,[246.9,329.6,392]),(130.8,[261.6,329.6,392]),(73.4,[293.7,370,440])]
S=[c['t'] for c in P['canh']][1:]; E=S[-1]
for n,b in enumerate(np.arange(G,D-.3,.5)):
    c=C[int((b-G)//2)%4]; full=b>=S[0]-.01; brk=E-1<=b<E-.01
    if full and not brk: add(kick(),b,.75); add(noise(.05,85),b+.25,.1)
    if full and n%2 and not brk: add(noise(.2,22),b,.12); add(tone(185,.12,28),b,.2)
    for k in range(4):
        q=b+k*.125
        if full or k%2==0: add(pluck(c[1][(n*4+k*2)%3]*(2 if (n+k)%3==0 else 1)),q,.1 if full else .07,.45 if k%2 else -.45)
    if full and not brk:
        for k,g in ((0,.34),(.25,.24),(.375,.2)): add(tone(c[0]/2 if c[0]>90 else c[0],.2,8,(1,.6,.3)),b+k,g)
for i,b in enumerate(np.arange(G,D,2)):
    d=min(2,D-b); e=np.minimum(1,np.minimum(tt(d)/.06,(d-tt(d))/.1))
    for f in C[i%4][1]:
        for dt in (-.5,.5): add(sum(np.sin(2*np.pi*(f+dt)*h*tt(d))/h**1.8 for h in range(1,6))*e,b,.022,dt)
for t in S: add(whoosh(.42),t-.36,.5); add(tone(41,.9,4),t,.55); add(noise(.7,7),t,.07)
for i in range(8): add(noise(.05,60),E-.5+i*.0625,.05+.015*i)
for h in P['cham_tay']: add(tone(1700,.06,95)+.5*noise(.06,240)+.7*tone(300,.06,60),h['t'],.32)
for a,b in P.get('nhanh',[]): add(noise(.3,9)*np.linspace(.3,1,int(R*.3)),a,.2,.2)
for m in P.get('manh',[]):
    if not m.get('dung'): add(whoosh(.7),m['t']+.3,.22,-.5 if m['tu'][0]<0 else .5)
    else: add(tone(240,.12,30)+noise(.12,90),m['t']+.18,.22)
for j,f in enumerate([392,493.9,587.3,784]): add(pluck(f*2),E+.55+j*.09,.13)
y=np.stack([L,X],1); k=int(.6*R); y[-k:]*=np.linspace(1,0,k)[:,None]; y=np.tanh(y*1.1); y*=.7/np.abs(y).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((y*32767).astype('<i2').tobytes())
