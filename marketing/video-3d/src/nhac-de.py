# python3 nhac-de.py su-kien.json ra.wav   Hip hop 120 nhịp/phút, mỗi lần chân chạm bậc là một nốt; đuôi tiếng cuộn về đầu để lặp không nghe mối nối
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); B=P['B']; D=P['dai']; N=int(R*D); NN=N+3*R; HUT,ROI,LUN,PHONG,VANG=(P[k] for k in('HUT','ROI','LUN','PHONG','VANG')); BUS={k:np.zeros((2,NN)) for k in('nhac','bass','kick','sfx')}
def add(s,b,g=1,pan=0,bus='sfx'):
    i=int(b*B*R)
    if i<0: i+=N
    s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
hz=lambda m:440*2**((m-69)/12)
def moc(f): return tron(tone(f,.7,7,(1,.05,.02),.002),.45*tone(f*3.93,.12,34),.12*on(.012,240,800,6000))          # gõ gỗ
def dan(m,d=1.3): f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t+.9*np.exp(-t*5)*np.sin(2*np.pi*f*t))+.25*np.exp(-t*14)*np.sin(2*np.pi*f*7*t))*env(d,.006,2.3)*(1+.12*np.sin(2*np.pi*4.6*t))
def tam(m,d): f=hz(m); t=tt(d); p=2*np.pi*(f*t+(f*.9)*.02*(1-np.exp(-t*28))*1.6); return np.tanh(1.9*np.sin(p))*env(d,.004,1.3)
def hat(o=0): return on(.22 if o else .035,14 if o else 110,7500)
def vo(): return tron(on(.18,20,1000,9000)*.9,.5*tone(185,.16,30,(1,.5)),*[np.r_[np.zeros(int(R*.011*k)),on(.03,120,900,7000)]*.5 for k in(1,2)])
def beee(f=430,d=.62):   # tiếng dê kêu tổng hợp
    t=tt(d); g=f*(1-.12*t/d)*(1+.035*np.sin(2*np.pi*10.5*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900)))
    return y*(.55+.45*np.sin(2*np.pi*10.5*t+1))*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.12)
def bung(f=150,d=.3): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*16)+.16*np.sin(2*np.pi*17*t)*np.exp(-t*5)))/R)*env(d,.004,9)
# giai điệu: La thứ ngũ cung, 16 nốt lặp, đổi quãng theo đoạn
MEL=[69,72,74,76,79,76,74,72,69,72,76,79,81,79,76,74]; n=0; cham=sorted(P['cham'],key=lambda c:c['b'])
def cong(b,v,k,m,g,pan):
    f=hz(m); add(moc(f),b,.42*g,pan)
    if k=='thach'or k=='': add(slide(260+f*.18,120,.13,20,(1,.3)),b,.3*g,pan); add(on(.05,70,300,2600),b,.13*g,pan)
    elif k=='trong': add(tron(slide(190,82,.3,11,(1,.35)),.4*on(.05,60,400,5000)),b,.62*g,pan)
    elif k=='nam': add(bung(170),b,.42*g,pan)
    elif k=='flan': add(slide(330,95,.2,13,(1,.4)),b,.4*g,pan); add(on(.12,34,200,1500),b,.22*g,pan)
    elif k=='vang': add(fm(f*2,.8,5,3.5,1.1,9),b,.15*g,pan)
for c in cham:
    b=c['b']
    if not c['v'] or b>=96: continue
    if b==LUN: add(bung(74,.9),b,.95); add(kick(40,5),b,.8); add(on(.4,9,60,900),b,.35); continue
    m=MEL[n%16]+(12 if 32<=b<40.4 or 80<=b<84.6 else 0); n+=1; cong(b,1,c['k'],m,1,0)
    for i in(1,2,3):
        if 8+i<=b+i<91+i and not HUT-3<b+i<HUT+.1 and not(b<HUT<=b+i): cong(b+i,1,c['k'],m+12,.26,(-.5,.5,-.25)[i-1])
for c in P['quay']: add(vut(.42,400,6500),c+.15,.2,-.3)
# trống và trầm
CH=[(45,[60,64,67,71]),(41,[60,64,69,72]),(48,[59,64,67,72]),(43,[59,62,67,69])]
for q in range(96*4):
    b=q/4; bar=int(b//4); r=b%4; im=HUT-.01<=b<VANG
    if im: continue
    nhe=b<8 or b>=92; no=b>=64 and b<92; sw=.035 if q%2 else 0
    if r in((0,2.5) if nhe else (0,.75,2.5) if bar%2 else (0,1.75,2.5)): add(kick(46,7),b+sw,.95,0,'kick')
    if r in(1,3): add(vo(),b,.24 if nhe else .42)
    if q%2==0 or(no or 32<=b<48): add(hat(),b+sw,(.1,.055,.08,.055)[q%4],.2)
    if r==3.5 and not nhe: add(hat(1),b,.1,.25)
    if b%8==7.75 and not nhe:
        for j in range(3): add(hat(),b+j/12,.07+.02*j,.2)
    if r==0:
        lo,ch=CH[bar%4]
        for j,m in enumerate(ch): add(dan(m),b,.075,(j-1.5)*.35,'nhac'); add(dan(m,.5),b+2.5,.045,(1.5-j)*.35,'nhac')
    if not nhe and r in(0,1.75,2.5): lo=CH[bar%4][0]; add(tam(lo-12 if lo>43 else lo,.62 if r else .8),b+sw,.4 if r else .46,0,'bass')
add(loc(rng.standard_normal(NN),1500,9000)*(rng.random(NN)>.9994)*6,0,.05,.1,'nhac')
# hụt chân: đĩa xước, im lặng, dế, dê kêu, rơi
sc=tt(.34); add(loc(rng.standard_normal(len(sc)),500,5000)*np.abs(np.sin(2*np.pi*(5*sc+9*sc**2)))*np.minimum(1,(.34-sc)/.05),HUT-.1,.55)
for b in(HUT+.75,HUT+1.75):
    for j in range(3): add(tone(4300,.05,36)*(1+np.sin(2*np.pi*64*tt(.05))),b+j*.17,.05,.45)
for b in(1.3,1.62,1.94): add(fm(950,.045,75,1.5,1),HUT+b,.12)
add(slide(700,240,.16,9),HUT+1.2,.3); add(beee(),ROI-.25,.5)
L=(LUN-ROI)*B; add(slide(1500,170,L)*np.linspace(1,.6,int(R*L)),ROI,.12); add(vut(L,300,4000),ROI,.4)
for i in(1,2,3): add(beee(560+i*70,.45),ROI+i-.15,.2,(-.5,.5,-.2)[i-1]); add(bung(110+i*20,.5),LUN+i,.3,(-.5,.5,-.2)[i-1])
# phóng lên, sao, kính râm, đáp vàng
add(slide(90,900,.5,3,(1,.3)),PHONG,.42); add(kick(44,5),PHONG,.8); L=(VANG-PHONG)*B; w=on(L,-.5,400,9000,a=.3); add(w/np.abs(w).max()*np.linspace(.15,1,len(w))**1.6,PHONG,.42)
for j in range(26): add(fm(hz([81,84,86,88,91,93,96][j%7]),.5,8,3,.7),55.6+j/26*6.2,.15,np.sin(j*1.7)*.7)
for k,(b,ch) in enumerate(((55.5,[57,64,69,72]),(57.5,[60,67,72,76]),(59.5,[62,69,74,77]),(61,[64,71,76,80]))):
    for j,m in enumerate(ch): add(dan(m+12,1.6)*np.minimum(1,tt(1.6)/.12),b,.12+.02*k,(j-1.5)*.4,'nhac')
for q in range(24): add(kick(60+q*2,16),VANG-6+q*.25,.1+.018*q,0,'kick')
for j in range(12): add(on(.05,40,1200,8000),VANG-1.5+j/8,.05+.018*j)
add(fm(2637,.9,5,2.76,1.2,5),58.5,.13); add(tone(5274,.6,7),58.55,.05)
add(kick(38,3.6),VANG,1.1,0,'kick'); add(on(1.6,2.6,3000,14000),VANG,.2); add(vo(),VANG,.5)
for j,m in enumerate([57,64,69,72,76,81]): add(dan(m,2),VANG,.13,(j-2.5)*.25,'nhac')
add(tam(33,1.1),VANG,.6,0,'bass'); add(beee(470,.5),VANG+.95,.34)
for j in range(6): add(vo(),VANG+1.25+j/8,.12+.04*j)
for i,b in enumerate((8.4,9.4,10.4)): add(slide(500,1300,.12,12),b,.16); add(beee(620+60*i,.3),b+.3,.12)
for b in(91.3,92.3,93.3): add(slide(1200,300,.1,14),b,.15); add(on(.06,50,800,6000),b,.12)
# nhạc né tiếng trống, tiếng vang ngắn, cuộn đuôi
d=np.ones(NN)
for q in range(96):
    if not HUT<=q<VANG and q%4 in(0,2): i=int((q+(.5 if q%4==2 else 0))*B*R); m=int(.25*R); d[i:i+m]=np.minimum(d[i:i+m],1-.55*np.exp(-np.arange(m)/R*14))
BUS['bass']*=d; BUS['nhac']*=.4+.6*d
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),300,7000)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
y=vang(BUS['nhac'],1.3,.22)+BUS['bass']+BUS['kick']*.9+vang(BUS['sfx'],.8,.14); z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=z.T; z/=np.percentile(np.abs(z),99.9); z=np.tanh(z*.95); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
