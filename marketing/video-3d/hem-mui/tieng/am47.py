# python am47.py <thư mục thu> <ra.wav>   Nhạc, tiếng động và thoại cho "Té lần thứ 47". Tự tổng hợp hết, 90 nhịp/phút.
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
R=48000;D=63.6;N=int(R*D);rg=np.random.default_rng(47);B=60/90
def loc(x,a,b=None,k='band'): return sosfilt(butter(2,[a,b]if k=='band'else a,k,fs=R,output='sos'),x)
tt=lambda d:np.arange(int(R*d))/R
nz=lambda d:rg.normal(0,1,int(R*d))
E=lambda d,a,r=.003:np.minimum(1,tt(d)/r)*np.exp(-tt(d)/a)
sw=lambda f0,f1,d,k=30:np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-tt(d)*k))/R)
kick=lambda:np.tanh(1.8*sw(160,48,.42)*E(.42,.14,.001))+.12*loc(nz(.42),3000,k='high')*E(.42,.004,.0005)
def snare():d=.3;return .55*sw(230,175,d)*E(d,.06)+.42*loc(nz(d),1300,7500)*E(d,.085,.001)
hat=lambda a=.03:loc(nz(.2),7500,k='high')*E(.2,a,.0005)*.35
def day(f,d=1.4,sang=.5,vang=.996):   # gảy dây kiểu đàn tranh, nhấn nhẹ
    p=int(R/f);b=loc(rg.uniform(-1,1,p),6000*sang+500,k='low');n=int(R*d);y=np.zeros(n+p);y[:p]=b
    for i in range(p,n,p):m=min(p,n-i);s=y[i-p:i];y[i:i+m]=(vang*(.5*s+.5*np.roll(s,1)))[:m]
    t=np.arange(n);j=t+12*np.sin(2*np.pi*5.5*t/R)*np.minimum(1,t/(.35*R));return np.interp(j,t,y[:n])*np.exp(-t/R/(.55*d))*np.minimum(1,t/60)
def phim(f,d=1.6):return(np.sin(2*np.pi*f*tt(d)+1.1*np.exp(-tt(d)*5)*np.sin(2*np.pi*2*f*tt(d)))+.18*np.sin(2*np.pi*14*f*tt(d))*np.exp(-tt(d)*18))*E(d,d*.42,.006)*(1+.12*np.sin(2*np.pi*4.6*tt(d)))
bas=lambda f,d:np.tanh(2.1*np.sin(2*np.pi*f*tt(d)))*np.minimum(1,tt(d)/.006)*np.minimum(1,(d-tt(d))/.03)
M=lambda m:440*2**((m-69)/12)
def ken(fs,d,am,tr=.002):return sum(np.sin(2*np.pi*f*tt(d)+i)*np.exp(-tt(d)/(am/(1+.35*i)))/(1+.5*i)for i,f in enumerate(fs))*np.minimum(1,tt(d)/tr)
mam=lambda g=1:ken([612,1370,2310,3480,4720],1.8*g,.45*g)*.3
rung=lambda x,k,s:x*(1+k*np.sin(2*np.pi*s*tt(len(x)/R)))
BUS={k:np.zeros((2,N+4*R))for k in('nhac','tieng','nen')}
def ad(b,x,t,g=1,p=0):
    i=int(t*R)
    if i<0 or i>=N:return
    x=x[:BUS[b].shape[1]-i];BUS[b][0,i:i+len(x)]+=x*g*min(1,1-p);BUS[b][1,i:i+len(x)]+=x*g*min(1,1+p)
# ===== NHẠC
CH=[(45,[57,60,64,67]),(41,[57,60,64,65]),(38,[57,60,62,65]),(40,[56,59,62,64])]
def vong(t0,n,muc,cho=None):
    for b in range(n):
        T=t0+b*4*B
        if cho and T>=cho:break
        r,h=CH[b%4]
        for q in(0,1.5,2.5)if b%2 else(0,1.75,2.5):
            if muc>0 and(not cho or T+q*B<cho):ad('nhac',kick(),T+q*B,.62*min(1,muc))
        for q in(1,3):
            if muc>0:ad('nhac',snare(),T+q*B+.012,.42*min(1,muc),.05)
        for q in range(8):
            if muc>.4:ad('nhac',hat(.09 if q==5 else .025),T+(q*.5+(.09 if q%2 else 0))*B,(.42,.22)[q%2]*min(1,muc),.25)
        for f in h:ad('nhac',phim(M(f),2.2),T+.02*(f%3),.055,(f-61)/14);ad('nhac',phim(M(f),1),T+2.55*B,.032,(61-f)/14)
        for q,d,k in((0,.8,0),(1.75,.4,0),(2.5,.6,7 if b%2 else 0),(3.5,.3,-2)):ad('nhac',bas(M(r-12+k),d*B),T+q*B,.2*min(1,.5+muc/2))
MEL=[(0,69),(.75,72),(1.5,74),(2,76),(3,74),(3.5,72),(4,69),(5.5,67),(6,64),(7,67)]
def gay(t0,g,moi=0,len_=8):
    for q,m in MEL:
        if q<len_:ad('nhac',day(M(m+moi),1.5),t0+(q+(.06 if q%1 else 0))*B,g,.22)
vong(2.5,7,.55,21.0);gay(2.5+0*B,.2);gay(2.5+8*B,.15,0,6);gay(2.5+16*B,.17)
# bay qua ghế: rút hết, kéo lên, đáp nổ
for i in range(16):ad('nhac',snare(),21.1+3.2*(1-(1-i/16)**1.5),.05+.018*i,.1)
x=loc(nz(3.4),400,6000)*(tt(3.4)/3.4)**2.4;ad('nhac',x,21.0,.17)
vong(24.55,1,1.0,27.4);gay(24.55,.24,12,3.5)
# cúp điện: băng tụt tốc độ
d=.75;w=np.sin(2*np.pi*np.cumsum(220*np.exp(-tt(d)*4.2))/R);ad('nhac',np.tanh(2*(w+.5*np.sin(2*np.pi*np.cumsum(330*np.exp(-tt(d)*4.2))/R)))*np.minimum(1,(d-tt(d))/.1),27.45,.2)
BUS['nhac'][:,int(27.45*R):int(27.45*R)]*=1
# tim đập, hơi thở
for t in(29.2,30.15,31.0,31.75,32.4):
    for o,g in((0,1),(.2,.6)):ad('tieng',sw(75,42,.3,18)*E(.3,.09),t+o,.5*g)
x=loc(nz(1.1),500,2600)*np.sin(np.pi*tt(1.1)/1.1)**2;ad('tieng',x,31.2,.075)
# ===== MÀN GIẤU NGHỀ 33.0 -> 46.0 : dựng từ mâm, thanh sắt, hơi thở
T0=33.0
for b in range(5):
    T=T0+b*4*B;r,h=CH[b%4]
    if T>=46:break
    for q in((0,.75,1.5,2.75)if b%2==0 else(0,1.25,2.5,2.75)):
        if T+q*B<45.6:ad('nhac',kick(),T+q*B,.95)
    for q in(1,3):
        if T+q*B<45.6:ad('nhac',snare(),T+q*B,.7,.04);ad('nhac',mam(.35),T+q*B,.32,-.2)
    for q in range(16):
        if T+q*.25*B<45.6:ad('nhac',hat(.018),T+(q*.25+(.03 if q%2 else 0))*B,(.5,.2,.36,.24)[q%4],.3*(-1)**q)
    for q,d,k in((0,.7,0),(.75,.6,0),(1.5,1.1,12),(2.75,.5,0),(3.25,.6,-2)):
        if T+q*B<45.5:ad('nhac',bas(M(r-12+k),d*B),T+q*B,.36)
    for f in h:ad('nhac',phim(M(f+12),.5),T+1.5*B,.05,(f-61)/12);ad('nhac',phim(M(f+12),.4),T+3.25*B,.045,(61-f)/12)
gay(T0,.34,12);gay(T0+8*B,.36,12);gay(T0+8*B,.2,0)
for q in(16,16.5,17,17.25,17.5,17.75):ad('nhac',day(M(81+[0,3,5,7,10,12][int((q-16)*3)%6]),1),T0+q*B,.3,-.2)
# ===== sáng đèn: im. Rồi cả sân nổ
vong(48.55,5,.85,61.0);gay(48.55,.27,12);gay(48.55+8*B,.18,0)
for q,m in((0,57),(0,64),(0,69),(.5,76)):ad('nhac',day(M(m),2),62.45+q*B,.3)
# ===== TIẾNG ĐỘNG
def lan(d,g0=1,g1=1):
    x=loc(nz(d),90,700)*.8+loc(nz(d),1800,4200)*.12;k=np.zeros(len(x));p=0
    while p<len(x):k[p:p+300]+=np.exp(-np.arange(min(300,len(x)-p))/60);p+=int(R*.075*(1+.12*rg.random()))
    return(x*.6+k*loc(nz(d),300,2500)*1.5)*np.linspace(g0,g1,len(x))*np.minimum(1,tt(d)/.05)
def ram(g=1):return(sw(110,38,.7,14)*E(.7,.2)+.7*loc(nz(.7),150,2800)*E(.7,.09)+.25*ken([210,340,515,780],.7,.12))*g
gio=lambda d,a=300,b=1800:loc(nz(d),a,b)*np.sin(np.pi*tt(d)/d)**2
def quet(d=.42):return loc(nz(d),1800,7500)*np.sin(np.pi*(tt(d)/d)**.7)**1.5
phan=lambda d=.22:loc(nz(d),2200,5200)*(1+.8*np.sign(np.sin(2*np.pi*95*tt(d))))*np.sin(np.pi*tt(d)/d)
def nghien(d):return(loc(nz(d),1500,9000)*.5+rung(ken([830,1910,3170,4450],d,99),.7,31)*.22)*(.7+.3*np.sin(2*np.pi*7*tt(d)))*np.minimum(1,tt(d)/.03)*np.minimum(1,(d-tt(d))/.08)
ad('tieng',lan(.95,.3,1),0,.5);ad('tieng',gio(.9),.75,.22);ad('tieng',ram(),1.5,.95)
for i,t in enumerate((1.95,2.12,2.24,2.32)):ad('tieng',ken([420,690,1130],.14,.03),t,.2*(1-.2*i),.3)
ad('tieng',phan(.3),2.95,.3,-.1);ad('tieng',phan(.12),3.4,.12)
for t in(5.7,6.35,7.0,8.55,8.95):ad('tieng',quet(),t,.12,.3*np.sin(t*3))
for t in(9.35,9.7,10.9,11.3,11.6,12.9,13.2):ad('tieng',phan(.25),t,.13,.15)
ad('tieng',lan(1.3,.7,.25),16.95,.4,.3);ad('tieng',ram(.85),18.2,.8,.5);ad('tieng',gio(.5,600,3000),18.75,.2,.3)
x=rung(mam(.8),.5,17);ad('tieng',x,19.0,.35);[ad('tieng',gio(.22,900,4000),19.05+.2*i,.1,(-1)**i*.4)for i in range(3)]
for i in range(10):ad('tieng',mam(.3),20.55+.13*i*(1-.045*i),.36*(1-i/12),.15)
ad('tieng',lan(1.5,.3,1),21.0,.45);ad('tieng',gio(2,250,1500),22.35,.2);ad('tieng',ram(.6),24.5,.6);ad('tieng',lan(2.9,.8,1.3),24.6,.42)
ad('tieng',ken([95,190,2600],.18,.03)+loc(nz(.18),2000,k='high')*E(.18,.01)*.5,27.4,.6,.3)
ad('tieng',lan(5.5,.35,.15),27.6,.16);ad('tieng',ken([310,520,930],.3,.06),32.75,.18)
ad('tieng',mam(1),33.0,.5);ad('tieng',lan(1.6,.6,1.2),33.1,.3);ad('tieng',gio(1.2,300,2600),33.4,.3)
ad('tieng',nghien(2.2),35.2,.13,.35);ad('tieng',gio(1,500,3500),37.2,.28,-.3);ad('tieng',mam(.6),38.33,.45);ad('tieng',nghien(3.0),38.35,.2)
for i in range(60):ad('tieng',loc(nz(.02),5000,k='high')*E(.02,.004,.0003),38.4+3*rg.random(),.14*rg.random(),rg.uniform(-.8,.8))
ad('tieng',ram(.4),41.7,.5);[ad('tieng',gio(.34,400,3000),42.2+.36*i,.24,(-1)**i*.6)for i in range(4)];ad('tieng',gio(.6,200,1200),43.0,.3)
ad('tieng',ram(.35),44.6,.5,.4);ad('tieng',gio(.5,900,5000),45.2,.2);ad('tieng',ken([95,190,2600],.18,.03)+loc(nz(.18),2000,k='high')*E(.18,.01)*.6,45.98,.75,-.2)
for t in(46.55,47.25,47.95):ad('tieng',quet(),t,.13,-.35)
def hoan(d):
    y=np.zeros(int(R*d))
    for _ in range(46):
        f=rg.uniform(170,520);t=tt(d);v=np.cumsum(f*(1+.05*np.sin(2*np.pi*rg.uniform(3,7)*t+rg.random()*6)+.12*np.exp(-t*2)))/R;s=((v%1)-.5);a=rg.choice([500,650,800]);s=loc(s,a*.75,a*1.3)+.6*loc(s,1000,1500);y+=s*np.minimum(1,t/rg.uniform(.05,.4))*np.exp(-t/rg.uniform(.6,2.2))
    return y/np.abs(y).max()
def vo(d):
    y=np.zeros(int(R*d))
    for _ in range(int(130*d)):i=rg.integers(0,len(y)-1500);y[i:i+1400]+=loc(rg.normal(0,1,1400),900,3200)*np.exp(-np.arange(1400)/170)*rg.uniform(.3,1)*(1-i/len(y))
    return y/np.abs(y).max()
ad('tieng',hoan(3.2),48.5,.26,-.2);ad('tieng',hoan(3),48.6,.2,.4);ad('tieng',vo(3.4),48.6,.3)
ad('tieng',mam(.35),53.35,.25);ad('tieng',loc(nz(1.6),3500,k='high')*np.exp(-tt(1.6)/.6),53.5,.03)
for t in(60.9,61.6):ad('tieng',quet(.5),t,.12)
ad('tieng',ram(.7),61.95,.35,.7)
# nền: phố xa, xe trên cầu, dế khi tối
n=loc(rg.normal(0,1,N),60,420);n/=np.abs(n).max();ad('nen',n,0,.05)
for t,g in((8,.05),(24,.05),(29.6,.12),(35,.08),(55,.05)):d=3.4;ad('nen',loc(nz(d),80,500)*np.exp(-((tt(d)-1.7)/.7)**2),t,g)
c=np.sin(2*np.pi*4300*tt(18))*(np.sin(2*np.pi*31*tt(18))>.2)*(np.sin(2*np.pi*1.7*tt(18))>.1);ad('nen',loc(c,3500,5200)*np.minimum(1,tt(18)/.6)*np.minimum(1,(18-tt(18))/.05),28,.02,.5)
# ===== THOẠI
TH=[(0,4.25),(1,7.35),(2,9.6),(3,12.0),(4,14.0),(5,15.45),(6,16.5),(7,20.35),(8,25.4),(9,28.0),(19,33.7),(10,50.1),(11,52.0),(16,53.75),(17,55.25),(21,57.7),(15,62.35)]
CHON=json.load(open(sys.argv[1]+'/chon.json'));import glob
V=np.zeros((2,N+4*R));PH=[];vang=np.exp(-tt(.35)/.07)*rg.normal(0,1,int(.35*R));vang/=np.sqrt((vang**2).sum())
for k,t in TH:
    f=sorted(glob.glob(f"{sys.argv[1]}/{k:02d}-*-{CHON[str(k)]}.*"))[0];a,r=sf.read(f);n_=f.split('-')[-2];a=a if a.ndim==1 else a[:,0]
    if r!=R:a=np.interp(np.arange(int(len(a)*R/r))*r/R,np.arange(len(a)),a)
    m=np.abs(a)>.012;i,j=m.argmax(),len(a)-m[::-1].argmax();a=a[max(0,i-900):j+2400];a=loc(a,85,k='high');a*=.115/np.sqrt((a[np.abs(a)>.02]**2).mean());xa=k in(15,19,9);w=fftconvolve(a,vang)
    g=.45 if xa else 1;q=int(t*R);p={'vit':.12,'de':-.05,'ga':.2,'trau':-.2,'rua':-.1}[n_]
    y=np.zeros(len(w));y[:len(a)]=a*g;y+=w*(.35 if xa else .07);V[0,q:q+len(y)]+=y*(1-p);V[1,q:q+len(y)]+=y*(1+p);PH.append([k,n_,round(t,2),round(t+len(a)/R,2)])
def bao(x,w=.12):e=np.sqrt(np.convolve(np.pad((x**2).sum(0)[::48],(0,0)),np.ones(int(w*1000))/int(w*1000),'same'));return np.repeat(np.clip(e/.05,0,1),48)[:x.shape[1]]
du=bao(V);du=np.pad(du,(0,V.shape[1]-len(du)));so={k:v for k,v in BUS.items()}
for t0,t1 in((27.45,29.0),(45.95,48.5)):pass
nh=so['nhac'];i0,i1=int(28.25*R),int(32.95*R);nh[:,i0:i1]*=0;i0,i1=int(46.0*R),int(48.5*R);ram_=np.ones(nh.shape[1]);ram_[i0:i1]=0;nh*=ram_
mix=nh*(1-.55*du)*.95+so['tieng']*(1-.35*du)+so['nen']+V*1.35
mix=mix[:,:N];mix[:,-int(.5*R):]*=np.linspace(1,0,int(.5*R));mix=np.tanh(mix*1.15)/1.05;mix*=.88/np.abs(mix).max()
sf.write(sys.argv[2],mix.T,R);json.dump(PH,open(sys.argv[1]+'/phu-de.json','w'));print('xong',np.abs(mix).max().round(2),len(PH))
