# python3 audio.py <nhạc.mp3> <ra.wav>   Nhạc: "Cat Walk", Arulo (Mixkit). Hiệu ứng tự tổng hợp.
import numpy as np, wave, sys, subprocess
R=48000; B=60/129.95; D=64*B; N=int(R*D); START=29.51-8*B
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(START),'-t',str(D),'-i',sys.argv[1],'-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout
M=np.frombuffer(raw,'<f4').reshape(-1,2).astype(float); M=np.vstack([M,np.zeros((max(0,N-len(M)),2))])[:N]
S=np.zeros((N,2)); rng=np.random.default_rng(3); tt=lambda d:np.arange(int(R*d))/R
def add(s,b,g=1,pan=0):
    i=int(b*B*R)
    if i<0: s=s[-i:]; i=0
    s=s[:max(0,N-i)]*g; S[i:i+len(s),0]+=s*(1-max(0,pan)); S[i:i+len(s),1]+=s*(1+min(0,pan))
def band(n,lo,hi):
    F=np.fft.rfft(n); f=np.fft.rfftfreq(len(n),1/R); F*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4); return np.fft.irfft(F,len(n))
def noise(d,lo,hi): n=band(rng.standard_normal(int(R*d)),lo,hi); return n/np.abs(n).max()
def whoosh(d,peak=.7,lo=250,hi=3800):
    t=tt(d)/d; e=np.where(t<peak,(t/peak)**3,np.exp(-(t-peak)*9)); n=noise(d,lo,hi)*(1-t*.3)+noise(d,120,900)*.5; return n*e*.8
def hit(d=1.1): t=tt(d); return (np.sin(2*np.pi*(42*t+11*(1-np.exp(-t*22))))*np.exp(-t*4.5)+noise(d,60,2600)*np.exp(-t*26)*.7)*np.minimum(1,t/.001)
def pop(f): t=tt(.12); return np.sin(2*np.pi*(f*t+f*.012*(1-np.exp(-t*70))))*np.exp(-t*42)*np.minimum(1,t/.002)
def tick(): t=tt(.035); return noise(.035,1500,7500)*np.exp(-t*170)
def click(): t=tt(.09); return noise(.09,900,6000)*np.exp(-t*120)+.6*np.sin(2*np.pi*210*t)*np.exp(-t*60)
def bell(f,d=1.4): t=tt(d); return sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*k) for h,a,k in((1,1,4),(2.01,.4,7),(3.9,.15,12)))*np.minimum(1,t/.002)
def riser(d): t=tt(d)/d; return noise(d,500,7000)*t**2.6*.6
def land(b,f=1): add(hit(.5),b,.42*f); add(click(),b,.35*f)
W=lambda T:T if T<=36.6 else T+2 if T>=41.4 else next(x for x in np.arange(36.6,43.4,.01) if x-2*(lambda k:k*k*(3-2*k))(min(1,(x-36.6)/6.8))>=T)
for i,b in enumerate([.55,1.5,2.4,3.2,3.9,4.5,5,5.35]): add(pop(520+i*45),b,.3,(-.4,.4)[i%2])
for i,b in enumerate(np.geomspace(1,3.4,16)-1): add(tick(),3.4+b,.16)
add(riser(2.6*B),4.6,.5); add(whoosh(.55),7.12-.55*.7/B,.8); add(hit(1.6),7.1,.8); add(hit(1.8),8,.9)
add(whoosh(.5),9.5-.5*.7/B,.5)
for b in (10.3,11.7,12.7): add(tick(),b,.4)
add(whoosh(.5),13.8-.5*.7/B,.8)
for i in range(50): add(tick(),14.6+3.5*(i+1)/50,.13+.05*rng.random(),rng.random()*.6-.3)
add(click(),19.2,.7); add(whoosh(.6),20-.6*.7/B,.9); add(hit(.9),20,.5)
for b in (21,23,25,27): add(whoosh(.4),b-.4*.72/B,.5,(-.5,.5)[int(b/2)%2]); land(b)
add(whoosh(.5),28.7-.5*.6/B,.5); add(click(),31,.45); add(click(),31.75,.6)
add(whoosh(.4),32.3-.4*.7/B,.4)
for i,f in enumerate((880,1174.7,1568)): add(bell(f),32.25+i*.16,.17)
add(whoosh(.7),34-.7*.7/B,.8)
for i in range(46): add(click(),33.6+i*.055+rng.random()*.03,.1+.06*rng.random(),rng.random()*1.2-.6)
add(bell(1318.5),W(39.7),.18); add(whoosh(.5),W(40.1)-.5*.7/B,.35); add(riser(3.4*B),40.55,.75); add(whoosh(.5),44-.5*.7/B,.8)
add(hit(2),44,1.1); add(whoosh(.5),47.75-.5*.7/B,.75); add(whoosh(.35),49-.35*.7/B,.6); add(hit(1.8),49.05,1.05)
for b in (50.3,50.8): add(whoosh(.3),b-.05-.3*.7/B,.35); add(click(),b+.25,.4)
add(whoosh(.55),55.9-.55*.7/B,.85); add(hit(2),55.95,.9)
for i,f in enumerate((659.3,784,1046.5,1318.5)): add(bell(f,2),56+i*.2,.13)
add(click(),58.05,.4)
# nhạc né xuống khi có cú đập, tắt dần ở cuối
duck=np.ones(N)
for b in (7.1,8,20,44,49.05,55.95): i=int(b*B*R); n=int(.35*R); duck[i:i+n]=np.minimum(duck[i:i+n],1-.45*np.exp(-np.arange(n)/R*9)[:len(duck[i:i+n])])
g=.74*duck; g[:int(.02*R)]*=np.linspace(0,1,int(.02*R))
y=M*g[:,None]+S*.62; f=int(1.6*R); y[-f:]*=(np.linspace(1,0,f)**1.4)[:,None]
y=np.tanh(y*1.05); y*=.89/np.abs(y).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((y*32767).astype('<i2').tobytes())
