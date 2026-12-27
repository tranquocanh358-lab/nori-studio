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
# mở đầu: tin nhắn + nhịp trầm
for i,t in enumerate([.02,.6,1.2,1.8]): add(ding(880),t,.22); add(ding(1174.7),t+.08,.2)
for t in np.arange(0,2.5,.5): add(tone(55,.35,9),t,.3)
add(tone(220,.9,4,(1,.5,.3)),2.5,.25); add(tone(207.65,.9,4,(1,.5,.3)),2.5,.22); add(tone(41,1,3.5),2.5,.5)
add(whoosh(.5),3.15,.35); add(kick(),3.5,.9); add(tone(41,1.2,3),3.5,.5); add(kick(),3.75,.7); add(whoosh(.55),4.5,.45)
# phần demo: Am F C G, mỗi hợp âm 2 giây
ch=[(110,[220,261.6,329.6]),(87.3,[220,261.6,349.2]),(130.8,[196,261.6,329.6]),(98,[196,246.9,293.7])]
side=np.ones(N)
for b in np.arange(5,21.5,.5): i=int(b*R); m=int(.22*R); side[i:i+m]=np.minimum(side[i:i+m],np.linspace(.35,1,m)[:max(0,N-i)])
pl,pr=L.copy(),X.copy(); L[:]=0; X[:]=0
for k,t in enumerate(np.arange(5,22.5,2)):
    b,c=ch[k%4]; d=min(2,D-t); e=np.minimum(1,np.minimum(tt(d)/.05,(d-tt(d))/.08))
    for j,f in enumerate(c):
        for dt in (-.4,.4): add(sum(np.sin(2*np.pi*(f+dt)*h*tt(d))/h**1.7 for h in range(1,6))*e,t,.035,dt)
    for q in np.arange(0,d-.1,.25): 
        if q%.5: add(tone(b/2 if b>100 else b,.24,7,(1,.5,.2)),t+q,.32)
        add(tone(c[int(q*4)%3]*2,.3,11,(1,.3)),t+q,.075,.5 if int(q*4)%2 else -.5)
L=L*side+pl; X=X*side+pr
for b in np.arange(5,20.5,.5):
    add(kick(),b,.75)
    if round((b-5)*2)%2: add(noise(.16,26),b,.11); add(tone(190,.12,28),b,.22)
    add(noise(.05,95),b+.25,.09)
for c in [6,6.75,7.75,8.75,11,11.75,12.75,13.75,15.75,16.5,17.25,20.5]: add(click(),c,.42)
for t in [8.8,13.8,17.3]: 
    for j,f in enumerate([659.3,880,1318.5]): add(ding(f),t+j*.07,.16)
for t in [9.75,14.75,18.25]: add(whoosh(),t,.4)
add(kick(),20.5,.8)
for j,f in enumerate([523.3,659.3,784,1046.5]): add(ding(f),20.55+j*.08,.15)
y=np.stack([L,X],1); y[-int(.7*R):]*=np.linspace(1,0,int(.7*R))[:,None]; y=np.tanh(y*1.15); y*=.89/np.abs(y).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((y*32767).astype('<i2').tobytes())
