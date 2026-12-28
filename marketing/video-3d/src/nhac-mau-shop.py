# python3 nhac-mau-shop.py su-kien.json ra.wav   120 nhịp/phút, 24 nhịp = 12 giây: trap gõ bằng trống Tết (tùng, cắc, chập chõa), dây gảy tự viết trên thang 5 nốt Mi; đuôi tiếng cuộn về đầu
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); B=P['B']; D=P['dai']; N=int(round(R*D)); NN=N+3*R; G=globals(); G.update({k:P[k] for k in('GO','LAC','CUONG','NIN','BUNG','CHUP','DOI','CAN','LUI','NHAY','HOPVE','VAO','DONG','CUA')}); BUS={k:np.zeros((2,NN)) for k in('nhac','tram','kick','trong','sfx')}
def add(s,b,g=1,pan=0,bus='sfx'):
    i=int(round(b*B*R))
    if i<0: i+=N
    s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
hz=lambda m:440*2**((m-69)/12)
# ---------- nhạc cụ
def tam8(m,d=.9,g=0): f=hz(m); t=tt(d); p=2*np.pi*np.cumsum(f*2**(g/12*np.clip((t-.18)/.16,0,1))*(1+1.5*np.exp(-t*46)))/R; return np.tanh(2.3*np.sin(p)+.25*np.sin(2*p))*env(d,.003,2.6/d)     # trầm trap, vuốt cao độ
def tung(v=1,f=74): t=tt(.75); return tron(np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-t*30)))/R)*np.exp(-t*7.5),.45*np.sin(2*np.pi*np.cumsum(f*1.59*(1+.3*np.exp(-t*26)))/R)*np.exp(-t*12),.3*np.sin(2*np.pi*f*2.3*t)*np.exp(-t*19),.6*on(.05,60,180,2600))*v      # mặt trống da
def cac(f=1): return tron(fm(930*f,.09,42,1.41,2.2,60),.55*fm(1720*f,.05,70,1.7,1.5,90),.45*on(.02,160,1500,9000))                    # gõ tang trống
def chap(d=1.1,mo=1): t=tt(d); x=sum(np.sin(2*np.pi*q*t+1.7*np.sin(2*np.pi*q*.713*t)) for q in(3170,4290,5630,7010,8450,3890)); return (x*.12+.8*on(d,0,3200,15000,.002))*env(d,.002,3.4 if mo else 17)     # chập chõa
def day(m,d=1.2,s=.5,rung=0):                                                                  # dây gảy: vòng trễ lọc dần
    f=hz(m); n=int(R*d); L=max(2,int(R/f)); r=np.random.default_rng(int(m*7)); x=loc(np.concatenate([r.standard_normal(L),np.zeros(64)]),60,2200+3800*s)[:L]; x-=x.mean(); o=np.zeros(n); o[:L]=x/np.abs(x).max()
    k=L
    while k<n:
        e=min(k+L,n); a=o[k-L:e-L]; b=np.concatenate([[o[k-L-1] if k>L else 0],a[:-1]]) if len(a) else a; o[k:e]=.996*(.5+s*.12)*a+.996*(.5-s*.12)*b; k=e
    t=tt(d)[:n]
    if rung: o=np.interp(np.arange(n)-R*rung*.0012*(1-np.cos(2*np.pi*6*t))*np.minimum(1,t/.12),np.arange(n),o)
    return o*env(d,.001,1.6)[:n]
def hat(m=0): return on(.045,62,6500,15500) if not m else on(.2,15,5800,15000,.004)
def vo(): return tron(on(.02,60,900,7000),np.concatenate([np.zeros(int(.011*R)),on(.16,24,900,8500)])*.9,.25*tone(188,.1,34))
def bung(f=150,d=.4): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*16)+.18*np.sin(2*np.pi*15*t)*np.exp(-t*5)))/R)*env(d,.004,8)
def beee(f=430,d=.55):
    t=tt(d); g=f*(1-.12*t/d)*(1+.035*np.sin(2*np.pi*10.5*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900)))
    return y*(.55+.45*np.sin(2*np.pi*10.5*t+1))*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.12)
def leng(m,d=1.3): f=hz(m); return tron(tone(f,d,4.2),.5*tone(f*2.76,d*.6,8),.22*tone(f*5.4,d*.35,15))                              # thủy tinh, chuông nhỏ
def loc_soc(): return tron(*[np.concatenate([np.zeros(int(R*(.012*i+.02*rng.random()))),on(.035,70,500+300*i,5200)*(.5+rng.random()*.5)]) for i in range(5)],.5*bung(180,.12))   # đồ lắc trong hộp giấy
def coc(f=210): return tron(bung(f,.16)*.9,on(.03,80,500,4200)*.6,.4*tone(f*3.1,.07,40))
# ---------- nhạc
im=lambda b:NIN-.02<=b<BUNG or GO[0]-.3<=b<CUONG-.05
MI=[(40,[64,67,71,74]),(36,[64,67,71,72]),(43,[62,67,71,74]),(38,[62,66,69,74])]                 # gốc và rải theo từng khúc 4 nhịp kể từ cú bung
khuc=lambda b:MI[int((b-BUNG)//4)%4]
for b in np.arange(0,GO[0]-.3,1): add(kick(46,8,.6),b,.42,0,'kick')
for q in range(24*4):
    b=q/4; r=b%1
    if im(b): continue
    if b<BUNG:
        if q%2==1: add(hat(),b,.10,.3*(-1)**q,'nhac')
    elif b<NHAY:
        em_=CAN<=b<LUI; add(hat(q%16==10),b,(.17,.08,.13,.09)[q%4]*(.55 if em_ else 1),(-.3,.25,-.1,.35)[q%4],'nhac')
        if q%16 in(7,13) and not em_: [add(hat(),b+k/12,.09+.025*k,.4-.3*k,'nhac') for k in(1,2)]
    else: add(hat(),b,.09,(-1)**q*.3,'nhac')
# trống lân: tùng tùng cắc tùng, cắc tùng cắc
for b0 in np.arange(BUNG,NHAY-.5,4):
    nhe=.55 if b0>=CAN-2 and b0<LUI-1 else 1
    for r,k,g in((0,'t',1),(.75,'t',.65),(1,'c',.7),(1.5,'t',.85),(2,'c',.6),(2.25,'c',.45),(2.5,'t',.7),(3,'t',.9),(3.25,'t',.55),(3.5,'c',.7),(3.75,'c',.5)):
        if b0+r<NHAY-.1: add(tung(1,74 if r in(0,3) else 88) if k=='t' else cac(1+.12*(r%1)),b0+r,(.44 if k=='t' else .2)*g*nhe,(.18 if k=='t' else -.3),'trong')
for b in(BUNG,BUNG+4,14,18): add(chap(1.3),b,.17,.3,'trong')
for b in np.arange(BUNG,NHAY,2): add(chap(.16,0),b+1.5,.08,-.35,'trong')
for b in np.arange(BUNG,NHAY-.2,4):
    add(kick(44,6.5),b,.8,0,'kick'); add(kick(44,7),b+1.5,.62,0,'kick'); add(kick(44,7),b+2.75,.5,0,'kick'); add(vo(),b+2,.42,0,'trong')
    m=khuc(b)[0]; add(tam8(m-12 if m>42 else m,.85),b,.62,0,'tram'); add(tam8(m-12 if m>42 else m,.5),b+1.5,.5,0,'tram'); add(tam8(m-12 if m>42 else m,.62,[7,5,-5,2][int((b-BUNG)//4)%4]),b+2.75,.55,0,'tram')
# câu gảy của Bé Dê: nhảy quãng, nghỉ nhiều, trả lời nhau hai bên tai
CAU=[(0,76,1),(.5,79,.7),(.75,81,.8),(1.5,76,.8),(2.25,74,.7),(2.5,71,.9),(3.25,74,.6),(3.5,76,.8)]; CAU2=[(0,83,1),(.75,81,.8),(1.25,79,.7),(1.5,81,.9),(2.5,76,.9),(3,79,.7),(3.5,74,.8)]
for i,b0 in enumerate((BUNG,BUNG+4,BUNG+8,BUNG+12)):
    for r,m,g in(CAU2 if i%2 else CAU):
        b=b0+r
        if b<NHAY: add(day(m,1.0,.75,r%1==.5),b,.24*g,.28,'nhac'); add(day(m-12,.8,.35),b,.12*g,-.1,'nhac'); add(day(m,.5,.4),b+.75,.05*g,-.6,'nhac')
    for r in(0,1.5,2.75): [add(day(n-12,.9,.3),b0+r+j*.03,.09,-.35+.2*j,'nhac') for j,n in enumerate(khuc(b0)[1]) if b0+r<NHAY]
for b,m in((0,64),(.75,67),(1.5,71),(2.25,67),(NHAY+.6,79),(NHAY+1.1,76),(22.5,74),(22.75,71),(23,64),(23.5,67)): add(day(m,.8,.45,1),b,.17,.2,'nhac')
for b in np.arange(NHAY+.1,24,.5): add(tung(1,82),b,.2,.1,'trong')
# ---------- tiếng theo hình
add(coc(170),CUA,.38,.1); add(loc_soc(),CUA+.02,.2)
for i,c in enumerate(LAC): add(loc_soc(),c,.62,(-1)**i*.35); add(vut(.16,500,3500),c-.25,.15,(-1)**i*.4); add(leng(88+i*3,.5),c+.1,.05,.3)
add(beee(520,.2),.55,.16)
for i,c in enumerate(GO): add(coc(230-20*i),c,1.0,.1); add(coc(150),c+.01,.45)
add(beee(610,.22),GO[1]+.42,.24,-.1)                                                                                                     # "ủa?"
for i in range(16): x=i/16; add(coc(150+120*x),CUONG+(NIN-CUONG)*(1-(1-x)**1.0),.28+.3*x,(-1)**i*.35); add(loc_soc(),CUONG+x,.2+.2*x,(-1)**i*.3)
for i in range(8): add(tung(1,70+6*i),CUONG+i/8,.18+.05*i,0,'trong')
add(slide(180,900,(NIN-CUONG)*B,-1.6,(1,.3,.15)),CUONG,.10); add(vut(.5,400,8000),CUONG,.3); add(on(.02,90,800,6000),NIN,.3)
add(slide(1200,1900,.09,20,(1,.1)),NIN+.42,.07)
add(slide(90,230,(BUNG-NIN)*B,-3,(1,.4)),NIN,.05)
# cú bung
add(kick(36,3.4),BUNG,1.15,0,'kick'); add(on(1.2,3.6,150,10000),BUNG,.4); add(tung(1,58),BUNG,1.0,0,'trong'); add(slide(260,2100,.28,6,(1,.2)),BUNG,.32); add(coc(120),BUNG,.7); add(beee(400,.6),BUNG+.12,.4)
for i in range(26): r=np.random.default_rng(i+40).random(3); add(leng(88+[0,3,5,7,10,12,15][int(r[0]*7)],.35),BUNG+.15+2.4*r[1],.03,r[2]*1.6-.8)
add(vut(.55,250,3200),BUNG+1.05,.32,.4); add(vut(.4,300,5200),7.2,.45,-.4)
add(bung(118,.4),BUNG+1.25,.35,-.6)                                                                                                       # hộp đáp xuống bục
add(kick(48,7),CHUP,.6,0,'kick'); add(tron(on(.05,55,600,6000),bung(210,.2)),CHUP,.75,.3); [add(leng(m,.9),CHUP+.03*i,.09,.4) for i,m in enumerate((83,88,95))]; add(cac(1.3),CHUP,.4,.2)
# đá lạnh lắc trong ly
for i,c in enumerate((8.5,9,9.5)): [add(leng(98+k*2.3+i,.16),c+k*.05,.05,.4) for k in range(3)]
for i,c in enumerate(DOI): add(vut(.24,500,6000),c-.42,.4,(-1)**i*.4); add(slide(500,1500,.11,14),c-.02,.26); add(bop(1,240+30*i),c,.6); add(on(.12,30,2500,12000),c,.25); [add(leng(m,.7),c+.03+.04*j,.07,(-1)**i*.3) for j,m in enumerate(((79,83,88),(76,81,88),(83,90,95))[i])]
[add(on(.03,70,900,5200),c+.02*k,.16,0) for c in(10.4,11,11.5) for k in range(4)]                                                         # kẹo lạo xạo
add(beee(560,.34),10.35,.20); add(beee(760,.4),DOI[1]+.12,.40); add(vut(.14,250,2600),12.5,.4,.3); add(vut(.14,250,2600),13.02,.34,-.3); add(vut(.14,250,2600),13.5,.3,.3)
add(slide(900,420,.18,9),DOI[2]+.35,.12); add(tone(1650,.1,30,(1,.5)),DOI[2]+.62,.13,.2)                                                   # kính râm rơi xuống mũi
for i,(c,m) in enumerate(((16.45,95),(16.95,100),(17.5,98),(18.05,103),(18.9,95),(20.05,100),(20.9,103))): add(leng(m,1.2),c,.075,(-1)**i*.45); add(leng(m+7,.6),c+.12,.03,-(-1)**i*.45)
w=vut(1.3,900,9000); add(w,15.9,.22,0); add(vut(.3,400,4000),15.3,.3)
for c in(19,20,21): add(bop(1,150),c,.12); add(beee(470,.16),c+.04,.10)
add(slide(330,980,.2,8,(1,.2)),NHAY,.3); add(vut(.4,300,4800),NHAY,.38,-.3); add(tron(bung(130,.3),on(.05,50,500,4500)*.5),HOPVE,.6); add(slide(1300,420,.24,5,(1,.1)),VAO-.45,.13); add(bop(1,190),VAO,.5); add(leng(91,.5),VAO+.02,.10)
add(vut(.34,350,5200),DONG-.66,.42); add(kick(50,8),DONG,.72,0,'kick'); add(coc(135),DONG,.9); add(on(.14,26,200,3500),DONG,.4); add(cac(.9),DONG,.3)
# ---------- né trống, vang phòng, cuộn đuôi về đầu
d=np.ones(NN)
for b0 in np.arange(BUNG,NHAY-.2,4):
    for r in(0,1.5,2.75): i=int((b0+r)*B*R); m=int(.26*R); d[i:i+m]=np.minimum(d[i:i+m],1-.55*np.exp(-np.arange(m)/R*12))
BUS['tram']*=.4+.6*d; BUS['nhac']*=d
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),300,7000)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
y=vang(BUS['nhac'],1.2,.24)*1.15+BUS['tram']*.95+BUS['kick']*.9+vang(BUS['trong'],.6,.16)*1.1+vang(BUS['sfx'],.8,.15); z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=z.T; z/=np.percentile(np.abs(z),99.9); z=np.tanh(z*.95); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
