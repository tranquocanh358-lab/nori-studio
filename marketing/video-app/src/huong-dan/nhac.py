# python3 nhac.py am.json ra.wav   nhạc và tiếng động tự tổng hợp, 120 nhịp/phút. Mỗi bóng đèn bật là thêm một lớp nhạc, mỗi chữ đáp lên biển là một nốt.
import sys,json,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.io import wavfile
J=json.load(open(sys.argv[1])); R=48000; N=int((J['DAI']+.0)*R); rg=np.random.default_rng(7)
nhac=np.zeros((N+R*4,2)); tieng=np.zeros((N+R*4,2)); vang=np.zeros((N+R*4,2)); day_=np.zeros((N+R*4,2))
def loc(x,a,b=None,k='band',o=2):
    w=[a,b] if k=='band' else a
    return sosfilt(butter(o,w,k,fs=R,output='sos'),x)
def dat(B,t,x,g=1,p=0,v=0):
    i=int(t*R); 
    if i<0 or i>=len(B): return
    x=x[:len(B)-i]; s=np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*g*1.2; B[i:i+len(x)]+=s
    if v: vang[i:i+len(x)]+=s*v
T=lambda d:np.arange(int(d*R))/R
hz=lambda m:440*2**((m-69)/12)
on=lambda d:rg.standard_normal(int(d*R))
def bao(n,a,r):
    e=np.ones(n); a=int(a*R); r=int(r*R); e[:a]*=np.linspace(0,1,a)**1.5 if a else 1; e[n-r:]*=np.linspace(1,0,r)**1.8; return e
# ---- tiếng động ----
def chuot(manh=1):
    t=T(.16); x=np.zeros(len(t))
    for d,g,f in ((0,1,1.),(.072,.55,1.22)):
        i=int(d*R); u=t[:len(t)-i]; n=on(len(u)/R)[:len(u)]
        x[i:]+=g*(loc(n,2600*f,7800,o=2)*np.exp(-u/.0022)*1.5+np.sin(2*np.pi*1850*f*u)*np.exp(-u/.0045)*.5+np.sin(2*np.pi*310*f*u)*np.exp(-u/.014)*.75+loc(n,700,1800)*np.exp(-u/.006)*.9)
    return x*manh
def phim(i,cach=False):
    t=T(.14); f=.86+.05*((i*7)%6); n=on(.14); b=170 if cach else 235*f
    x=loc(n,1900*f,6200)*np.exp(-t/.003)*1.1+loc(n,500,1500)*np.exp(-t/.009)*.9+np.sin(2*np.pi*b*t)*np.exp(-t/.018)*.7
    j=int(.055*R); u=t[:len(t)-j]; x[j:]+=(loc(n,3000,8000)[:len(u)]*np.exp(-u/.002))*.35
    return x
def congtac():
    t=T(.5); n=on(.5); return loc(n,900,5200)*np.exp(-t/.004)*1.6+np.sin(2*np.pi*(120+60*np.exp(-t/.02))*t)*np.exp(-t/.07)*1.1+loc(n,200,600)*np.exp(-t/.03)*.9
def gio(d,f0,f1,g=1):
    t=T(d); n=on(d); a=loc(n,f0*.6,f0*1.7); b=loc(n,f1*.6,f1*1.7); k=t/d; return (a*(1-k)+b*k)*np.sin(np.pi*k)**1.6*g
def chuong(m,d=1.5,sang=1.):
    t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t+1.5*sang*np.exp(-t/.12)*np.sin(2*np.pi*f*3.01*t))*np.exp(-t/.42)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/.2)+.12*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/.03))*np.minimum(1,t/.0015)
for b in J['BAM']: dat(tieng,b['t'],chuot(),1.15,.05,.05)
for i,p in enumerate(J['PHIM']): dat(tieng,p['t'],phim(i+p['i'],p['c']==' '),.62 if i%2 else .72,-.18+.36*((i*5)%7)/6,.04)
# biển hiệu: rè điện rồi sáng hẳn
D=J['DEN']; t0=D[0]['t']; t=T(2.6); re=np.sign(np.sin(2*np.pi*100*t))*.5+np.sin(2*np.pi*200*t)+.6*np.sin(2*np.pi*400*t+.5)+loc(on(2.6),2500,6000)*.5
g=np.zeros(len(t))
for a,b in ((0,.06),(.13,.2),(.31,.36),(.42,2.6)): g[int(a*R):int(b*R)]=1
g=sosfilt(butter(1,300,'low',fs=R,output='sos'),g)*np.where(t<.42,1,np.exp(-(t-.42)/.5)); dat(tieng,t0,loc(re*g,180,5000),.13,.3,.3)
for a in (0,.13,.31,.42): dat(tieng,t0+a,loc(on(.03),1500,9000)*np.exp(-T(.03)/.004),.5,.3,.3)
for i,x in enumerate(D[1:4]):
    dat(tieng,x['t']-.03,congtac(),.95,[-.25,.15,.3][i],.35)
    for j,m in enumerate(([50,57,62,66],[55,59,62,66,69],[57,61,64,69,73])[i]):
        tt=T(2.2); s=sum(np.sin(2*np.pi*hz(m+12)*k*tt*(1+.0015*q))/k**1.6 for k in range(1,7) for q in(-1,1)); dat(tieng,x['t']+.02+j*.018,loc(s,150,2600)*np.minimum(1,tt/.09)*np.exp(-tt/.6),.05,(-.6+.3*j),.8)
# gió theo tốc độ máy quay và con trỏ, đo thẳng từ kịch bản hình
def theo(v,mn,mx,f,g):
    v=np.interp(np.arange(N)/R,np.arange(len(v))*.005,v); k=np.clip((v-mn)/(mx-mn),0,1)**1.15; k=sosfiltfilt(butter(1,14,'low',fs=R,output='sos'),k); n=on(N/R)[:N]; out=0
    for a,b,lo,hi in f: out=out+loc(n,a,b)*np.clip((k-lo)/(hi-lo),0,1)*k
    return out*g
m=theo(J['mq'],160,3000,((160,520,0,.3),(420,1300,.1,.8),(1100,2600,.6,1.6)),.46)
q=np.sin(np.arange(N)/R*2.1)*.5; tieng[:N]+=np.stack([m*(1-q*.5),m*(1+q*.5)],1); vang[:N]+=np.stack([m,m],1)*.18
c=theo(J['tr'],500,5200,((1500,5200,0,1),),.24); tieng[:N]+=np.stack([c,c],1)
# lăn chuột khi cuộn trang
cu=np.array(J['cu']); buoc=np.floor(cu/46)
for i in np.nonzero(np.diff(buoc))[0][::1]: dat(tieng,i*.005,loc(on(.02),2400,7000)*np.exp(-T(.02)/.0016)+np.sin(2*np.pi*520*T(.02))*np.exp(-T(.02)/.004)*.6,.55,.1)
# ---- nhạc ----
GD=[66,71,74,69, 0,76,78,74,78, 0,81,78, 0,83,81,78,86][:17]   # Nhà_Thơm_Cô_Hạnh
no=[p for p in J['PHIM'] if p['o']=='ten']; giai=iter([66,71,74, 69,76,78,74, 81,78, 78,81,83,86])
for p in no:
    if p['c']!=' ': dat(nhac,p['t']+.03+J['BAY'],chuong(next(giai,86)),.2,-.3+.05*p['i'],.55)
for o,L in (('khu',[74,78,81,83,0,86]),('g1',[69,73,76,81,76,81,85]),('g2',[73,76,81,85,81,85,88])):
    for p in [p for p in J['PHIM'] if p['o']==o]:
        m=L[p['i']]
        if m: dat(nhac,p['t'],chuong(m,1.1,.7),.13,-.25+.08*p['i'],.5)
def kick(sau=1): 
    t=T(.34); return np.sin(2*np.pi*(47*t+ (118/38)*(1-np.exp(-38*t))))*np.exp(-t/.115)+sau*loc(on(.34),1200,5000)*np.exp(-t/.0035)*.5
def vo():
    t=T(.3); n=on(.3); e=sum(np.where(t>=d,np.exp(-(t-d)/.006),0) for d in(0,.011,.021))+np.where(t>.028,np.exp(-(t-.028)/.075),0)*.8; return loc(n,950,3600)*e+loc(n,4000,9000)*e*.35
def hat(d=.03): t=T(d*5); return loc(on(d*5),7500,15000)*np.exp(-t/d)
def tram(m,d,cat):
    t=T(d); f=hz(m); s=sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-(k*f/cat)**2) for k in range(1,16)); return np.tanh(1.5*s+.9*np.sin(2*np.pi*f*t))*bao(len(t),.004,.05)
def nen(ms,d,cat,a=.3):
    t=T(d); L_=np.zeros((len(t),2))
    for m in ms:
        for q,p in((-.004,-.7),(0,0),(.0045,.7)):
            f=hz(m)*(1+q); ph=rg.random()*6.28; s=sum(np.sin(2*np.pi*f*k*t+ph*k)/k for k in range(1,int(min(18,cat*2.2/f))+1) if 1) if f*1<cat*2.2 else np.sin(2*np.pi*f*t)
            L_[:,0]+=s*np.cos((p+1)*np.pi/4); L_[:,1]+=s*np.sin((p+1)*np.pi/4)
    e=bao(len(t),a,min(.6,d*.4))[:,None]; return sosfilt(butter(2,cat,'low',fs=R,output='sos'),L_,axis=0)*e/len(ms)
def datS(B,t,x,g,v=0):
    i=int(t*R); x=x[:len(B)-i]; B[i:i+len(x)]+=x*g
    if v: vang[i:i+len(x)]+=x*g*v
HO=[[47,[59,62,66,69]],[43,[55,59,62,66]],[50,[57,62,66,69]],[45,[57,61,64,71]]]   # Bm7 G D A
# đêm: 0 tới 18, dày dần
for i in range(8):
    b,h=HO[i%4]; t=i*2.; lop=sum(t+.5>=x['t'] for x in D[:4]); datS(nhac,t,nen(h,2.5,[380,620,850,1100,1500][lop],.35 if i else .02),[.10,.13,.14,.15,.16][lop],.45)
datS(nhac,16,nen(HO[3][1],1.9,1900,.3),.16,.4)
for k in range(35*1):                                      # nhịp theo .5 giây, tới 17.5
    t=k*.5; bar=int(t//2)%4; b=HO[bar][0]
    if t<1: continue
    lop=sum(t>=x['t']-.01 for x in D[:4])
    if t<17.5:
        if lop>=2: dat(day_,t,kick(.5),.44)
        elif lop==1 and k%2==0: dat(day_,t,kick(0),.36)
        dat(nhac,t+.25,hat(.018),.05+.02*lop,.25)
        if lop>=3:
            for q in(0,.125,.375): dat(nhac,t+q,hat(.012),.045,-.3)
        if lop>=2: dat(nhac,t+.25,tram(b,.2,420+160*lop),.2)
        if lop>=2 and k%4==3: dat(nhac,t+.375,tram(b+12,.1,700),.13)
        if lop>=1 and lop<2: dat(nhac,t,tram(b,.42,260),.13)
        if lop>=4 and k%2==1: dat(nhac,t,vo(),.2,0,.25)
        if lop>=3:
            h=HO[bar][1]
            for q in range(4): dat(nhac,t+q*.125,chuong(h[(k*4+q*3)%4]+12,.4,.3),.045+.012*(lop-3),(.5 if q%2 else -.5),.4)
# mở màn: một cú trầm, hai nốt gọi, tim đập
t=T(2.); dat(tieng,.0,np.sin(2*np.pi*(41*t+6*(1-np.exp(-7*t))))*np.exp(-t/.5),.5); dat(tieng,.0,loc(on(2.),900,7000)*np.exp(-t/.16),.16,0,.7)
for a,m in ((.02,66),(.27,69),(.52,74),(1.02,71),(1.27,78)): dat(nhac,a,chuong(m,1.6,.7),.17,-.2+.3*(m%2),.6)
for a in (1,1.5): dat(day_,a,kick(0),.34)
# dồn trước lúc trời sáng: 16 tới 17.75, rồi im một nhịp
t=T(1.75); s=on(1.75); f=np.linspace(0,1,len(t)); up=loc(s,500,2500)*(1-f)+loc(s,2500,11000)*f; dat(tieng,16,up*f**2.4,.42,0,.3)
ph=2*np.pi*np.cumsum(180*2**(f*2.6))/R; dat(tieng,16,(np.sin(ph)+.4*np.sin(2*ph))*f**2.2,.10,0,.4)
for i,x in enumerate(list(np.arange(16.5,17,.25))+list(np.arange(17,17.5,.125))+list(np.arange(17.5,17.76,.0625))): dat(nhac,x,vo(),.06+.012*i,0,.15)
# 18: trời sáng
td=18.03; t=T(2.4); dat(tieng,td,np.sin(2*np.pi*(38*t+9*(1-np.exp(-6*t))))*np.exp(-t/.55),.62); dat(tieng,td,loc(on(2.4),3000,14000)*np.exp(-t/.5),.2,0,.6); dat(tieng,td,loc(on(2.4),200,1500)*np.exp(-t/.18),.5,0,.5)
for i,m in enumerate((62,66,69,74,78,81,86,90)): dat(nhac,td+i*.03,chuong(m,2,.8),.11,-.7+.2*i,.7)
HN=[[50,[62,66,69,74]],[45,[61,64,69,73]],[47,[62,66,71,74]],[43,[62,67,71,74]]]           # D A Bm G
GIAI=[(0,78),(.5,81),(.75,78),(1.25,76),(1.5,74), (2,76),(2.75,73),(3.25,76), (4,78),(4.5,83),(4.75,81),(5.25,78),(5.5,76), (6,74),(6.5,78),(7,81),(7.5,83)]
for i in range(4):
    b,h=HN[i]; t0=18+2*i
    datS(nhac,t0,nen(h,2.15,2300 if i<4 else 1200,.02),.13,.35)
    for k in range(4):
        t=t0+k*.5; nhe=t>=26
        dat(day_,t,kick(1),.86)
        if k%2==1: dat(nhac,t,vo(),.34,0,.22)
        dat(nhac,t+.25,hat(.05),.13,.2)
        for q in(0,.125,.375): dat(nhac,t+q,hat(.014),.065,-.35)
        for q,d,o in((.0,.1,0),(.25,.2,0),(.375,.1,12)): dat(nhac,t+q,tram(b+o if b>=45 else b+o,d,900),.23)
        for q in((0,.375) if k%2==0 else(.125,.25)):
            for j,m in enumerate(h): dat(nhac,t+q,loc(sum(np.sin(2*np.pi*hz(m)*n*T(.16))/n for n in range(1,12)),250,4200)*np.exp(-T(.16)/.06),.045,-.6+.4*j,.3)
for a,m in GIAI: dat(nhac,18+a,chuong(m,1.2,1),.15,.1,.45)
for i,x in enumerate(b for b in J['BAM'] if b['v'] in('hong','xanh','troi')): dat(tieng,x['t']+.02,gio(.34,500+200*i,3400),.3,(-.4,.1,.4)[i],.3); dat(nhac,x['t']+.02,chuong((85,88,93)[i],1.2,1.2),.14,0,.6)
dat(tieng,20.72,gio(.75,260,2600),.4,0,.3)
# 26: dịu lại. Bản gốc bấm ở 28, bản dài thêm một đoạn dẫn về Rê.
ket=next(b['t'] for b in J['BAM'] if b['v']=='ket')
datS(nhac,26,nen(HN[0][1],2.1,1300,.05),.15,.4); 
for k in range(4): dat(day_,26+k*.5,kick(.5),.6); dat(nhac,26.25+k*.5,hat(.02),.08,.2); dat(nhac,26+k*.5,tram((50,50,45,45)[k],.4,420),.17)
for i,m in enumerate((74,78,81,86)): dat(nhac,26.5+i*.375,chuong(m,1.4,.8),.13,-.3+.2*i,.5)
if ket>28:
    datS(nhac,28,nen(HN[1][1],ket-28+.1,1200,.12),.14,.45)
    for i,m in enumerate(HN[1][1]):
        if 28+i*.25 < ket-.25:
            dat(nhac,28+i*.25,chuong(m,1.1,.65),.105,.3-.2*i,.5)
    dat(nhac,28,tram(45,ket-28-.15,380),.15)
# Chừa 45 ms cho tiếng chuột trước khi trống và chuông đáp lại.
dap=ket+.045 if ket>28 else ket
datS(nhac,dap,nen([50,62,66,69,74],2.6,1700,.01),.24,.6); dat(day_,dap,kick(1),.8); dat(nhac,dap,tram(38,1.6,300),.24)
for i,m in enumerate((62,69,74,78,81,86)): dat(nhac,dap+i*.045,chuong(m,2.2,.7),.13,-.5+.2*i,.7)
# ---- trộn ----
t=T(1.9); ir=np.stack([loc(on(1.9),250,6500)*np.exp(-t/.42) for _ in range(2)],1); ir[:int(.012*R)]=0; ir/=np.sqrt((ir**2).sum(0))
ve=np.stack([fftconvolve(vang[:,c],ir[:,c])[:len(vang)] for c in range(2)],1)
# nhạc nhún theo trống
nh=np.ones(len(nhac)); kk=[k*.5 for k in range(56) if sum(k*.5>=x['t']-.01 for x in D[:4])>=2 and k*.5<17.5 or 18<=k*.5<28]
for x in kk: i=int(x*R); e=1-.42*np.exp(-T(.3)/.085); nh[i:i+len(e)]=np.minimum(nh[i:i+len(e)],e)
im=np.ones(len(nhac)); a,b=int(17.76*R),int(18.0*R); im[a:b]=.12; im=sosfiltfilt(butter(1,60,'low',fs=R,output='sos'),im)
x=(nhac*nh[:,None]*im[:,None]+day_+ve*.5*im[:,None]+tieng*.95)[:N]
x=sosfilt(butter(2,28,'high',fs=R,output='sos'),x,axis=0); x[-int(.7*R):]*=np.linspace(1,0,int(.7*R))[:,None]**1.4
x=np.tanh(x*.95)/.95; x/=np.abs(x).max(); wavfile.write(sys.argv[2],R,(x*.89*32767).astype(np.int16)); print('dài',len(x)/R)
if len(sys.argv)>3:
    db=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9)
    print('giây  nhạc trống tiếng vang'); 
    for s in range(30): i=slice(s*R,(s+1)*R); print(f'{s:3d} {db(nhac[i]):6.1f} {db(day_[i]):6.1f} {db(tieng[i]):6.1f} {db(ve[i]*.5):6.1f}')
    for b in J['BAM']: i=int((b['t']+.0)*R); a=slice(i,i+int(.02*R)); print('bấm',b['t'],'tiếng',round(np.abs(tieng[a]).max(),2),'nền',round(np.abs((nhac*nh[:,None]+day_)[a]).max(),2))
