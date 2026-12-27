# Nhạc + hiệu ứng tự tổng hợp (không dùng mẫu có bản quyền). 120 BPM.
import numpy as np, wave, sys
R=48000; D=22.5; N=int(R*D); L=np.zeros(N); X=np.zeros(N); rng=np.random.default_rng(7)
def add(s,t,g=1,pan=0):
    i=int(t*R); s=s[:max(0,N-i)]*g; L[i:i+len(s)]+=s*(1-max(0,pan)); X[i:i+len(s)]+=s*(1+min(0,pan))
tt=lambda d:np.arange(int(R*d))/R
def tone(f,d,dec,h=(1,)): t=tt(d); return sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t/.003)
def noise(d,dec,hp=True):
    n=rng.standard_normal(int(R*d)); n=np.diff(n,prepend=0) if hp else np.convolve(n,np.ones(24)/24,'same'); return n*np.exp(-tt(d)*dec)
def kick(): t=tt(.32); return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*11)
def whoosh(d=.4): t=tt(d); return noise(d,0,False)*np.sin(np.pi*t/d)**2*2.2
def click(): return tone(1900,.07,90)+.5*noise(.07,260)+.8*tone(320,.07,60)
def ding(f): return tone(f,.5,9,(1,.35,.12))
# 0-3.6 ly rơi; 3.6-10.5 nhạc; 10.75/11.17 hai ly cuối; 14.7-17.4 máy in phiếu; 19 kết
for i in range(60):
    if i%2==0: add(tone(520+i*9,.06,60)+.25*noise(.06,200),i*.022+.05,.16,.4 if i%4 else -.4)
add(kick(),1.55,.8); add(tone(55,.6,6),1.55,.4)
ch=[(110,[220,261.6,329.6]),(87.3,[220,261.6,349.2]),(130.8,[196,261.6,329.6]),(98,[196,246.9,293.7])]
def bed(t0,t1,drums):
    for k,t in enumerate(np.arange(t0,t1,2)):
        b,c=ch[k%4]; d=min(2,t1-t); e=np.minimum(1,np.minimum(tt(d)/.05,(d-tt(d))/.08))
        for f in c:
            for dt in (-.4,.4): add(sum(np.sin(2*np.pi*(f+dt)*h*tt(d))/h**1.7 for h in range(1,6))*e,t,.03,dt)
        for q in np.arange(0,d-.1,.25):
            if q%.5: add(tone(b/2 if b>100 else b,.24,7,(1,.5,.2)),t+q,.3)
            add(tone(c[int(q*4)%3]*2,.3,11,(1,.3)),t+q,.07,.5 if int(q*4)%2 else -.5)
    if drums:
        for n,b in enumerate(np.arange(t0,t1-.2,.5)):
            add(kick(),b,.7); add(noise(.05,95),b+.25,.09)
            if n%2: add(noise(.16,26),b,.1); add(tone(190,.12,28),b,.2)
bed(3.6,10.5,True); bed(12.2,22.5,True)
for i,t in enumerate(np.arange(3.9,6,.09)): add(tone(700+i*22,.05,70),t,.07)
add(ding(880),6.05,.2); add(ding(1318.5),6.13,.18)
for n,t in enumerate([10.95,11.37]): add(kick(),t,.8); add(tone(330+n*110,.3,9,(1,.4)),t,.3)
add(tone(41,1.2,3),11.5,.6); add(whoosh(.5),11.95,.4)
for t,d in [(14.7,.5),(15.5,.35),(16.2,.35),(16.9,.5)]:
    for z in np.arange(t,t+d,.035): add(noise(.03,120)+.6*tone(1250,.03,90),z,.16)
for j,f in enumerate([659.3,880,1318.5]): add(ding(f),17.45+j*.07,.18)
add(whoosh(.5),18.95,.4); add(kick(),19.5,.8)
for j,f in enumerate([523.3,659.3,784,1046.5]): add(ding(f),19.75+j*.08,.15)
y=np.stack([L,X],1); y[-int(.7*R):]*=np.linspace(1,0,int(.7*R))[:,None]; y=np.tanh(y*1.15); y*=.89/np.abs(y).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((y*32767).astype('<i2').tobytes())
