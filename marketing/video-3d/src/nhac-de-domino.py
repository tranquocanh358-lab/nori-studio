# python3 nhac-de-domino.py su-kien.json ra.wav   96 nhịp/phút, nhạc lén lút kiểu jazz phố đêm: trầm gảy, chổi quét, đàn kim loại, kèn bịt miệng.
# Dãy domino là bộ gõ chính: gạch gõ mộc cao dần, hộp sữa rỗng, tủ lạnh kim loại, nhà bánh ầm; mốc lấy từ suKien, đuôi cuộn về đầu để lặp.
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); B=P['B']; D=P['dai']; N=int(round(R*D)); NN=N+3*R; NHIP=P['N'] if 'N' in P else int(round(D/B))
globals().update({k:P[k] for k in('NUI','CHAM','CHINH','DI','SAP','DA','TACH','NGUNG','DIEM','LAT','SODO','RO','VUT','KEOB','CHERRY')}); BUS={k:np.zeros((2,NN)) for k in('nhac','tram','kick','sfx','to')}
def add(s,b,g=1,pan=0,bus='sfx'):
    i=int(round(b*B*R)); i+=N if i<0 else 0; s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
hz=lambda m:440*2**((m-69)/12)
rn=lambda i:np.random.default_rng(i).random(4)
nf=lambda x:x/np.abs(x).max()
# ---------- nhạc cụ
def gay(m,d=.55): f=hz(m); t=tt(d); return np.tanh(1.5*sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(3.2+2.6*k))/k**.9 for k in range(1,9)))*env(d,.003,1.2)+.12*on(d,60,700,3500)      # trầm gảy
def kim(m,d=1.9): f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t)*np.exp(-t*2)+.32*np.sin(2*np.pi*f*3.98*t)*np.exp(-t*9)+.1*np.sin(2*np.pi*f*9.6*t)*np.exp(-t*30))*(1+.22*np.sin(2*np.pi*4.6*t))*env(d,.002,.4)
def ken(m,d=.4,wa=1):                                                                          # kèn bịt miệng, há dần
    f=hz(m); t=tt(d); v=f*(1-.05*np.exp(-t*26))*(1+.007*np.sin(2*np.pi*5.6*t)*np.minimum(1,t/.25)); p=np.cumsum(v)/R; x=sum(np.sin(2*np.pi*p*k)/k**.75 for k in range(1,14)); k=np.clip(t/d*1.6,0,1) if wa else np.ones(len(t))*.5
    return (loc(x,500,1050)*(1-k)+1.25*loc(x,900,2300)*k)*np.minimum(1,t/.018)*np.minimum(1,(d-t)/.05)*np.exp(-t*1.1)
def choi(d=.17): return on(d,17,2400,9500,.03)
def rim(): return tron(tone(1650,.05,75,(1,.5)),on(.025,130,1200,7000)*.7)
def lac(): return on(.05,60,6000,15000,.003)
# ---------- va chạm: đầu sắc, thân, đuôi
def moc(m,v=1): f=hz(m); return tron(np.sin(2*np.pi*f*tt(.34))*env(.34,.001,15),.34*np.sin(2*np.pi*f*3.9*tt(.12))*env(.12,.001,48),.55*on(.03,110,1100,8000),.4*tone(230,.08,40))*v
def hopr(f=150): return tron(slide(f*1.5,f,.26,15,(1,.5,.2)),.6*on(.09,34,250,1900),.35*tone(f*2.7,.16,24),.25*on(.02,120,2000,8000))
def tuL(f=92): return tron(slide(f*1.6,f,.5,8,(1,.5,.3)),.55*on(.25,16,140,1300),.16*tone(417,.7,6,(1,.7,.5,.4)),.11*tone(683,.6,7,(1,.6,.5)),.4*on(.03,90,1500,8000))
def nhaD(f=58,d=1.1): return tron(1.1*slide(f*2,f,d,4.6,(1,.35,.15)),.75*on(d,6.5,60,620,.004),.5*on(.4,11,400,3200,.002),.4*on(.04,70,1500,9000))
def vo_(n,s,d,lo=380,hi=3400):                                                                 # kẹo rơi lách tách
    o=np.zeros(int(R*(d+.15)))
    for i in range(n): r=rn(s*100+i); q=tron(slide(lo+hi*r[1],(lo+hi*r[1])*.8,.045,55),.4*on(.02,130,2000,9000))*(.3+.7*r[2]); k=int(R*d*r[0]**.75); o[k:k+len(q)]+=q[:len(o)-k]*(1-.7*r[0])
    return o
def beee(f=430,d=.55,mu=0):
    t=tt(d); g=f*(1-.12*t/d)*(1+.035*np.sin(2*np.pi*10.5*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900))); y=y*(.55+.45*np.sin(2*np.pi*10.5*t+1))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.1)
    return loc(y,90,900) if mu else y
def ket(d=1.,f0=70,f1=120,s=1):                                                                # gỗ khổng lồ rên
    t=tt(d); f=np.linspace(f0,f1,len(t))*(1+.05*np.sin(2*np.pi*3.1*t)); p=np.cumsum(f)/R; return nf(loc(np.sign(np.sin(2*np.pi*p))*np.exp(-((p%1)*9)),120,1500))*np.sin(np.pi*np.clip(t/d,0,1))**.7
# ---------- nhạc: Mi thứ, 4 hợp âm, dày dần theo cỡ domino
CH=[(40,[62,66,67,71]),(36,[64,67,71,74]),(33,[60,64,67,71]),(35,[63,66,69,74])]
im=lambda b:45.4<=b<SAP or LAT[0]-.05<=b<72.4 or DA-.02<=b<TACH
sw=lambda q:.055 if q%4==2 else .03 if q%2 else 0
BA=[(0,0,1),(1,7,.8),(1.5,10,.65),(2,12,.85),(3,7,.8),(3.5,3,.7)]; BA2=[(0,0,1),(.75,12,.6),(1.5,7,.8),(2,10,.85),(2.75,12,.6),(3,7,.85),(3.5,-1,.75)]
for q in range(NHIP*4):
    b=q/4; bar=int(b//4); r=b%4; c=b+sw(q)
    if im(b): continue
    nhe=b<8 or b>=72; day=b>=24 and b<45 or SAP<=b<LAT[0]
    if q%4==0 and not nhe and r in(0,2): add(kick(50,8,.7),b,.8 if day else .6,0,'kick')
    if day and r in(1.5,2.75) and bar%2: add(kick(52,10,.4),c,.45,0,'kick')
    if q%4==0 and r in(1,3): add(rim() if b<16 or nhe else tron(snare()*.55,choi(.2)*.6),b,.2 if nhe else .3 if b<16 else .42,.1)
    if q%2==0: add(choi(.2 if q%4 else .12),c,(.10 if q%4 else .06)*(.8 if nhe else 1.15),.22,'nhac')
    if day: add(lac(),c,.05+.035*(q%4==2),-.3,'nhac')
for bar in range(NHIP//4):
    for r,iv,g in(BA2 if bar%2 and 4<=bar else BA):
        b=bar*4+r; q=int(round(r*4))
        if im(b): continue
        lo=CH[bar%4][0]+iv; lo-=12 if lo>50 else 0; add(gay(lo),b+sw(q),.5*g*(.72 if b<8 or b>=72 else 1),0,'tram')
    for j,m in enumerate(CH[bar%4][1]):
        for r,g in((.5,.6),(2.5,1),(3.25,.45)):
            b=bar*4+r
            if not im(b) and 11.9<=b<72: add(kim(m),b+.05,.075*g*(1.2 if b>=SAP else 1),(j-1.5)*.4,'nhac')
# câu kèn rình mò, lên tầng theo cỡ nhà; sau cú sập thì vênh váo
CAU=[(0,71,.35),(.5,74,.3),(1,76,.6),(2.5,79,.25),(2.75,78,.25),(3,76,.7),(4,74,.35),(4.5,71,.3),(5,72,.7),(6.5,69,.3),(7,71,.9)]
for b0,tr,g in((16,0,.08),(24,0,.13),(32,3,.14),(56,0,.17)):
    for r,m,d in CAU:
        b=b0+r
        if not im(b) and b<45: add(ken(m+(0 if tr==0 else 0),d*B*1.5),b+(.05 if r%1==.5 else 0),g,.18,'nhac'); (b0>=24) and add(ken(m-12 if b0<32 else m+12,d*B*1.3),b+(.05 if r%1==.5 else 0),g*.42,-.4,'nhac')
        if b0==56 and not im(b): add(ken(m,d*B*1.6),b+(.05 if r%1==.5 else 0),g,.18,'nhac'); add(ken(m-5,d*B*1.6),b+(.05 if r%1==.5 else 0),g*.5,-.35,'nhac')
for r,m in((0,83),(.5,81),(1,79),(1.5,78),(2,79),(2.5,76)): add(ken(m-12,.24),64+r+(.05 if r%1 else 0),.15,.1,'nhac')
for b in range(36,45):                                                                        # đuổi: gảy nửa phách cao dần
    for j in range(2): add(kim(76+[0,2,3,5,7,8,10,11,12][b-36]+(12 if j else 0),.5),b+j*.5+.05*j,.07,(-1)**j*.5,'nhac')
# ---------- bước chân
for i,b in enumerate(P['buoc']): add(tron(slide(210,95,.09,30),.5*on(.05,70,500,3600)),b,.26 if b<9 or b>71 else .17,(-1)**i*.15)
# ---------- mở đầu: vút, cộc, tê chân, rồi viên đầu tiên chịu đổ
add(vut(.34,400,4200),DA-.52,.5); add(moc(76,1.2),DA,1.); add(moc(52),DA,.7); add(beee(560,.2),DA+.14,.62)
for i in range(9): add(rim(),DA+.3+i*.075,.16*np.exp(-i*.22),(-1)**i*.2)
add(slide(900,1500,.4,4,(1,.1)),DA+.3,.05); add(ket(.32,190,120),TACH-.5,.12)
MG=[64,67,69,71,74,76,79,81,83,86,88]; MS=[67,71,64,69,66,71]; g_=s_=t_=n_=0
for d in P['day']:
    b,k=d['b'],d['k']; pan=.25
    if k=='gach': add(moc(MG[g_]),b,.62+.02*g_,.3-.05*g_); add(hopr(260-10*g_),b,.22); g_+=1
    elif k=='sua': add(hopr(172-9*s_),b,.72,pan); add(moc(MS[s_]),b,.3,-.2); add(slide(520,300,.12,18),b+.12,.09); add(vo_(7,s_+3,.35),b+.05,.10,.3); s_+=1
    elif k=='tu': add(tuL(98-6*t_),b,.85,.2,'to'); add(ket(.4,150-12*t_,95),b-.75,.15); add(vo_(14,t_+20,.6),b+.1,.14,-.3); t_+=1
    elif k=='nha': add(ket(.75,120-9*n_,64),b-1.3,.22+.02*n_); add(vut(.5,120,1500),b-.75,.32+.04*n_); add(nhaD(64-4*n_),b,.92+.06*n_,.12,'to'); add(kick(44-2*n_,4.5),b,.75,0,'kick'); add(vo_(34,n_+40,1.1),b+.12,.2,.3); add(vo_(30,n_+60,1.3),b+.25,.17,-.45); n_+=1
# ---------- ba món rơi trúng nón
add(slide(1900,900,.42,.5,(1,.1)),KEOB-.72,.06); add(bop(1,330),KEOB,.5); add(tone(hz(88),.25,16,(1,.3)),KEOB,.14); add(bop(1,250),KEOB+1.25,.2,.4)
add(slide(1500,480,.62,.4,(1,.15)),CHERRY-1.05,.11); add(tron(bop(1.3,150),slide(240,90,.35,8,(1,.4))),CHERRY,.95); add(slide(300,620,.22,9),CHERRY+.1,.2); add(beee(480,.24),CHERRY+.3,.36); add(hopr(110),CHERRY+1.62,.5,.4); add(hopr(125),CHERRY+2.3,.25,.6)
# ---------- núi ngả: cắt nhạc, gỗ rên, bóng trùm, chạm nón "tách"
add(nhaD(38,1.3),NUI,1.15,0,'to'); add(kick(34,3.4),NUI,1.,0,'kick'); add(vo_(40,90,1.2),NUI+.1,.2,.3); add(ket((CHAM-NUI-1.2)*B,60,31),NUI+1.,.36); add(ket(1.5,44,27),48.2,.26,.3)
w=on((CHAM-NUI)*B,-.25,45,190,a=.8); add(nf(w)*np.linspace(.15,1,len(w))**1.6*np.minimum(1,np.linspace(1,0,len(w))*18),NUI,.3); w=on((SAP-45.4)*B,.05,250,900,a=.5); add(nf(w),45.4,.035)                         # gió nền để khỏi tưởng hỏng tiếng
for i,b in enumerate((46.4,47.2,48,48.8,49.4,49.9,50.3,50.6,50.8)): add(kick(56,16,.1),b,.2+.025*i,0,'kick')                                                                                    # tim
add(moc(88,.9),CHAM,.8); add(bop(1,420),CHAM,.35); add(tone(hz(95),.9,5,(1,.2)),CHAM+.02,.09)
add(beee(620,.13),CHAM+.85,.22); add(tron(rim(),bop(1,520)*.5),CHINH,.4); add(slide(700,1150,.12,16),CHINH,.12)
for i,b in enumerate((55,)): add(ket(.6,50,38),b-.55,.25)
add(vut(.62,70,2400),SAP-1.0,.85)
add(nhaD(30,2.4),SAP,1.5,0,'to'); add(kick(30,2.4),SAP,1.35,0,'kick'); add(on(1.7,2.7,60,2600,.003),SAP,.85); add(vo_(120,200,2.6),SAP+.25,.34,.4); add(vo_(110,210,2.9),SAP+.35,.32,-.45)
for j,m in enumerate((40,52,59,64,67,71,78)): add(kim(m+12,2.6),SAP,.12,(j-3)*.25,'nhac')
add(slide(2300,1100,.5,.6,(1,.1)),SAP+.35,.07); add(tron(moc(83),bop(1,360)*.6),57.35,.45); add(kim(95,1.3),57.4,.16,.3); add(kim(100,1.3),57.6,.11,-.3)
# ---------- chấm điểm: 10 10 10, rồi lật thành tiền đền
for i,b in enumerate(DIEM): add(vut(.2,700,5000),b-.3,.18); add(kim([79,83,88][i],1.2),b,.3,.3); add(kim([83,88,91][i],1.2),b+.03,.16,-.1); add(beee(620+70*i,.26),b+.1,.17,.35)
add(vut(.24,300,3200),LAT[0]-.62,.3); add(tuL(120),LAT[0]-.18,.32)
t=tt(.5); add(np.sin(2*np.pi*np.cumsum(330*np.exp(-t*4.6))/R)*env(.5,.004,2.4)*(1+.5*np.sin(np.exp(-t*3)*90)),LAT[0]-.05,.34)                                                                        # đĩa hát tắt điện
for i,b in enumerate(LAT): add(vut(.16,600,4500),b-.25,.22); add(tron(moc([64,60,55][i]),hopr([150,120,92][i])),b,.75+.1*i,.3); add(ken([59,55,51][i],[.3,.3,.6][i],0),b+.05,.32+.04*i,0)
add(slide(480,300,.16,10),LAT[2]+.12,.16,-.3); add(beee(380,.3),LAT[2]+.35,.36,-.3)
MR=[88,86,83,81,79,76,74,71]
for i,b in enumerate(RO): add(moc(MR[i]),b+.42,.5,-.5+i*.13)
for i in range(8): add(slide(1300-90*i,500-30*i,.3,5),RO[7]+.4+i*.05,.05,-.5+i*.13)
for i in range(7): add(moc(95),RO[7]+.3+i*.16,.2*np.exp(-i*.3),.4)
add(kim(88,.9),RO[7]+1.3,.16); add(rim(),72.1,.2); add(vut(.42,500,6500),VUT-.1,.4,-.2); add(slide(700,2100,.36,4,(1,.1)),VUT,.10); add(vut(.5,300,2600),73.2,.24,.2); add(beee(430,.22),75.6,.2)
# ---------- nhạc né trống và cú đổ to, vang, cuộn đuôi
d=np.ones(NN)
for b,g,s in [(q,.32,.22) for q in range(8,68) if q%2==0 and not im(q)]+[(x['b'],.6,.5) for x in P['day'] if x['k'] in('nha','nui')]+[(SAP,.75,.9)]:
    i=int(b*B*R); m=int(s*R); d[i:i+m]=np.minimum(d[i:i+m],1-g*np.exp(-np.arange(m)/R*(3/s)))
BUS['nhac']*=d; BUS['tram']*=.3+.7*d
def vang(x,s,w,lo=300):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),lo,6500)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
y=1.65*vang(BUS['nhac'],1.2,.22)+BUS['tram']+BUS['kick']*.9+vang(BUS['to'],1.8,.2,120)*.95+vang(BUS['sfx'],.8,.16); z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=z.T; z/=np.percentile(np.abs(z),99.8); z=np.tanh(z*.95)
# cân độ to và chặn đỉnh theo vòng tròn, để mối nối không có mép (am.sh sau đó gần như không phải làm gì)
import subprocess,re; from scipy.ndimage import maximum_filter1d,gaussian_filter1d
def do_(x): p=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype('<f4').tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-[\d.]+)',p)[-1])
def chan(x,c=.7): e=maximum_filter1d(np.abs(x).max(1),481,mode='wrap'); k=np.minimum(1,c/np.maximum(e,1e-9)); return x*gaussian_filter1d(-maximum_filter1d(-k,481,mode='wrap'),110,mode='wrap')[:,None]
q=1.
for _ in range(5): o=chan(z*q); q*=10**((-14.5-do_(o))/20)
z=np.clip(o,-.72,.72)
if len(sys.argv)>3: [print(k,round(20*np.log10(np.sqrt((v**2).mean())+1e-9),1)) for k,v in BUS.items()]
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
