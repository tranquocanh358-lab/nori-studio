# Nhạc và tiếng cho clip "23:40", tự tổng hợp hết. python nhac.py <ra.wav>
import numpy as np,wave,sys
R=48000;D=22.6;N=int(R*D);O=8.2;L=np.zeros((N,2));V=np.zeros((N,2));g=np.random.default_rng(7);tt=lambda d:np.arange(int(R*d))/R
def add(s,t,a=1,pan=0,vang=.0):
    i=int(t*R);s=s[:max(0,N-i)]*a;x=np.stack([s*np.sqrt(.5*(1-pan)),s*np.sqrt(.5*(1+pan))],1)*1.2;L[i:i+len(s)]+=x;V[i:i+len(s)]+=x*vang
def loc(x,f,hi=False):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);k=1/(1+(q/f)**4);return np.fft.irfft(X*(1-k if hi else k),len(x))
def ep(f,d=2.6,k=1.6):     # đàn điện êm: âm cơ bản, chuông nhỏ tắt nhanh
    t=tt(d);return (np.sin(2*np.pi*f*t+1.3*np.exp(-t*7)*np.sin(2*np.pi*f*t))+.12*np.sin(2*np.pi*f*7*t)*np.exp(-t*16))*np.exp(-t*k)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.05)
def on(d,k):return g.standard_normal(int(R*d))*np.exp(-tt(d)*k)
m=lambda n:440*2**((n-69)/12)
# đêm: gió rất nhẹ và dế
t=tt(5.2);e=np.minimum(1,t/.05)*np.clip((4.6-t)/1.4,0,1);add(loc(g.standard_normal(len(t)),260)*e,0,.35)
for a,p,f in((0.05,-.6,4300),(.4,.55,4720)):
    x=np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*17*t)>0)*(np.sin(2*np.pi*(1.15+a)*t+a*5)>.25);add(loc(x,6500)*e,0,.016,p,.5)
# tin nhắn: máy rung trên mặt gỗ rồi tiếng ting cao dần
for i,a in enumerate((.3,.75,1.25,1.65,1.95,2.2)):
    d=tt(.24);b=np.sign(np.sin(2*np.pi*158*d))*(.6+.4*np.sin(2*np.pi*24*d))*np.minimum(1,d/.01)*np.minimum(1,(.24-d)/.03);add(loc(b,520),a,.13,.1,.15)
    n=(76,79,81,84,86,88)[i];add(ep(m(n),.9,5),a+.02,.14+.012*i,(-.3,.3)[i%2],.5)
add(ep(m(41),3.4,.6),.0,.16,0,.4)
# đèn bật: tách một cái, mỗi phòng thêm một nốt của hợp âm
for i,(a,n) in enumerate(((3.55,(41,60)),(3.95,(64,)),(4.4,(67,)),(4.8,(72,)),(5.1,(76,79)))):
    add(loc(on(.03,240),2200,True),a,.5,0,.3);add(loc(on(.09,60),900),a+.03,.35,0,.2)
    for k in n:add(ep(m(k),5.2,.55),a+.02,.2 if k>50 else .34,(-.35,.35,-.2,.2,0)[i],.7)
# dâng lên tới lúc sáng hẳn
d=tt(2.9);add(loc(g.standard_normal(len(d)),2600)*(d/2.9)**3*np.minimum(1,(2.9-d)/.12),5.7,.10,0,.6)
for k in(53,57,60,64):
    d=tt(3.2);add(np.sin(2*np.pi*m(k)*d+.4*np.sin(2*np.pi*m(k)*2*d))*(d/3.2)**2*np.minimum(1,(3.2-d)/.25),5.8,.055,(k%3-1)*.5,.6)
# trang web: nhịp lơi, 100 nhịp/phút, phách đầu ở 9.3
B=.6;P0=O+1.1;H=[(41,(57,60,64,67)),(43,(59,62,65,69)),(40,(55,59,62,67)),(45,(57,60,64,67)),(41,(57,60,64,69)),(36,(55,60,64,67))]
def kick():d=tt(.3);return np.sin(2*np.pi*(48*d+7*(1-np.exp(-d*34))))*np.exp(-d*11)
for i in range(0,20):
    a=P0+i*B
    if a>D-2.4:break
    q=i%4
    if q in(0,2):add(kick(),a,.62)
    if q==2 and i%8>4:add(kick(),a+.45,.34)
    if q in(1,3):add(loc(on(.16,26),1500,True)+.5*np.sin(2*np.pi*190*tt(.16))*np.exp(-tt(.16)*34),a,.17,0,.25)
    for h in(0,.5+.06):add(loc(on(.05,95),7000,True),a+h*B,.10 if h else .06,.35)
    if q==0:
        ba,ch=H[(i//4)%6];x=tt(1.1);add((np.sin(2*np.pi*m(ba)*x)+.3*np.sin(4*np.pi*m(ba)*x))*np.exp(-x*1.7)*np.minimum(1,x/.01),a,.36);add(np.sin(2*np.pi*m(ba)*tt(.5))*np.exp(-tt(.5)*4)*np.minimum(1,tt(.5)/.01),a+2.5*B,.28)
        for j,k in enumerate(ch):add(ep(m(k),2.3,1.5),a+j*.012,.11,(-.4,-.1,.15,.4)[j],.5);add(ep(m(k),.7,5),a+1.5*B,.05,(.4,.1,-.15,-.4)[j],.5)
add(kick(),P0-.02,.3)
for a in(1.7,5.58,5.98,6.38,6.85,11.55):add(loc(on(.02,330),1800,True),O+a,.42,0,.15);add(np.sin(2*np.pi*620*tt(.05))*np.exp(-tt(.05)*90),O+a,.18)
for a in(4.1,7.1,9.5):
    d=tt(.5);add(loc(g.standard_normal(len(d)),3200)*np.sin(np.pi*d/.5)**2,O+a-.32,.09,.2,.4)
add(ep(m(84),1.4,3),O+7.35,.2,-.2,.6);add(ep(m(88),1.6,3),O+7.47,.2,.2,.6)
for j,k in enumerate((41,57,60,64,67,72)):add(ep(m(k),2.6,.9),D-2.35+j*.03,.15,(j%3-1)*.35,.8)
n=int(R*1.9);ir=np.stack([loc(g.standard_normal(n),5200)*np.exp(-np.arange(n)/R*3.4) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));M=N+n
w=np.stack([np.fft.irfft(np.fft.rfft(V[:,c],M)*np.fft.rfft(ir[:,c],M),M)[:N] for c in(0,1)],1);y=L+.42*w
y[-int(.7*R):]*=np.linspace(1,0,int(.7*R))[:,None];y=np.tanh(y*1.1);y*=.7/np.abs(y).max()
f=wave.open(sys.argv[1],'wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(R);f.writeframes((y*32767).astype('<i2').tobytes())
