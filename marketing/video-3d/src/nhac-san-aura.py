# python3 nhac-san-aura.py su-kien.json ra.wav    "Đi săn aura": 120 nhịp/phút, 48 nhịp = 24 giây, La thứ. MỘT câu nhạc, mỗi thế giới chơi bằng nhạc cụ khác
import json,sys,wave; from tieng_hoat_hinh import *
E=json.load(open(sys.argv[1])); B=E['B']; M=E['M']; D=E['dai']; N=int(R*D); NN=N+3*R; BUS={q:np.zeros((2,NN)) for q in('nhac','tram','trong','le')}
def add(s,b,g=1,pan=0,bus='le'):
    i=int(round(b*B*R)); i=max(0,i) if b>-.5 else i+N; s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
nl=lambda *x:tron(*[np.concatenate([np.zeros(int(R*t)),s]) for t,s in x])
def vg(m,d=.2,duty=.25,tr=0): t=tt(d); f=hz(m)*(2**(tr*(t>.045)/12)); p=np.cumsum(np.broadcast_to(f,t.shape))/R; return loc(np.where(p%1<duty,1.,-1.)-(2*duty-1),60,9000)*env(d,.002,5)*.5      # sóng vuông máy game
def tg(m,d=.2): t=tt(d); p=(hz(m)*t)%1; return (4*np.abs(p-.5)-1)*env(d,.002,3)
def day(ms,d=2.2): t=tt(d); return sum(np.sin(2*np.pi*hz(m)*(1+.002*i)*t+.5*np.sin(2*np.pi*.5*t+i)) +.3*np.sin(4*np.pi*hz(m)*t) for i,m in enumerate(ms))/len(ms)*np.sin(np.pi*np.minimum(1,t/d))**.7
# câu nhạc: hai ô nhịp, (phách, nốt)
CAU=[(0,69),(.5,72),(.75,74),(1.25,76),(1.75,74),(2,72),(2.5,69),(3,67),(3.5,69),(4,69),(4.5,72),(4.75,74),(5.25,79),(5.75,76),(6,74),(6.5,72),(7,74),(7.5,76)]
HOA=[[57,60,64,69],[53,57,60,69],[55,59,62,67],[52,56,59,64]]; TR=[45,41,43,40]
# 1. hẻm: dây gảy rón rén, búng tay
for r,m in CAU:
    if r<3.3: add(pizz(hz(m-12)),r,.55,-.15,'nhac')
for b in(0,.75,1.5,2,2.75,3): add(bas(45 if b<2 else 41,.2),b,.55,0,'tram')
for b in(1,3): add(ngan_vo(5),b,.35,.25,'trong')
for b in np.arange(0,3.2,.5): add(hat(),b+.25,.10,.3,'trong')
add(movit(620,.12),.45,.22,-.3); add(movit(520,.12),1.25,.22,.3); add(tone(1600,.05,60),1.8,.18)                       # liếc mắt, chớp
add(nl((0,movit(700,.09)),(.11,movit(830,.13))),2.1,.35,.1)                                                       # aura thò xuống nhìn
add(vut(.3,500,6000),3.55,.8); add(nl((0,loxo(210,.7)),(0,phich(1.2)),(0,dep())),M['chup'],.95)
add(cuoi_(1050,5),4.55,.5,-.5); add(nut(520),4.28,.5,-.3); add(cuoi2(640,4),5.05,.28,-.4)
for i,b in enumerate((4.5,5,5.5)): add(pizz(hz([57,60,62][i])),b,.5,.1,'nhac'); add(bas([45,45,43][i],.2),b,.5,0,'tram')
add(sao(500,1300,.16),5.65,.35,-.2); add(tron(on(.5,9,500,9000),.8*slide(520,110,.25,12),thuy()),M['auNuoc'],.8)
add(hut(.5),6.1,.5); add(bing(110,.5),M['nhay'],.8); add(sao(260,980,.45,.02),7,.5); add(tron(on(.9,5,250,7000)*1.1,kick(40,6,.5),thuy()),M['nuoc'],1.0)
add(loc(on(.9,3,80,600),60,420),8.25,.9); add(hut(.55),8.0,.6); add(nl((.0,thuy()),(.12,choe(1.6)*.5)),8.6,.7)
# 2. biển mây: đàn hạc, đệm mây, rồi hộp nhạc ru
for i,b in enumerate(np.arange(8.7,11.9,.25)): add(hop_([69,72,76,79,81,84,88,84,81,79,76,72,69][i%13],1.2),b,.26,.5*np.sin(i),'nhac')
add(day([57,64,69,72],2.1),8.6,.34,0,'nhac'); add(day([53,60,65,72],2.3),12,.30,0,'nhac'); add(day([55,62,67,71],1.4),14.6,.26,0,'nhac')
add(loc(on(1.7,1.4,300,2400),300,2000),9.2,.30); add(vut(.3),10.05,.5,.3); add(cuoi_(1200,3),10.4,.4,-.4)
add(nl((0,bing(95,.6)),(0,buphoi(.4)),(.05,loc(on(.5,7,100,900),80,700))),M['dap'],.95)
for r,m in CAU[:9]: add(hop_(m+12,1.0),12.25+r,.30,.2,'nhac')
add(nut(300),M['mo'],.45,-.2); add(nut(360),13.55,.4,.2); add(to_(330,1)*.6,14.05,.5); add(sao(420,700,.3),14.5,.35,.3)
for i in range(6): add(movit(760+60*(i%2),.07),15.05+i*.16,.25,.2)
for i,b in enumerate((15.35,15.95)): add(hut(.3),b,.45+.3*i); add(ngap_(.35),b,.35)
add(hut(.6)*1.2,16.15,.8); add(slide(140,420,.42,0,(1,.5,.3)),16.15,.28)
add(tron(khit(.5)*1.4,on(1.3,4,250,8000),kick(36,5,.8)*1.2,o_(.45,300)*.8),M['xi'],1.15)
# 3. bay lên trăng: chuỗi nốt leo, rồi nhạc nghe từ đĩa cũ, mở dần ra
for i,b in enumerate(np.arange(17.25,19.7,.125)): add(fm(hz([57,60,64,67,69][i%5]+12*(i//5)*.5//1+12*(i//10)),.16,12,2,1.2),b,.20+.008*i,.4*(-1)**i,'nhac')
add(sao(240,1500,1.15,.02),17.2,.42); add(vut(1.1,300,5000),17.1,.7); add(tron(kick(44,7,.6),phich()),M['trang']-.05,.9)
rr=np.random.default_rng(4)
for i in range(90): add(on(.006,500,1800,12000),19.7+rr.random()*8.6,.07+.10*rr.random(),rr.random()-.5)           # lạo xạo mặt đĩa
DO=[b for b in np.arange(20,26.5,1)]
for b in DO: add(bup(50),b,.95,0,'trong')
for b in np.arange(21,26.5,2): add(dep(),b,.75,.05,'trong')
for b in np.arange(20,26.5,.5): add(hat(),b+.25,.24,.3,'trong'); add(hat(),b,.10,-.3,'trong')
for b in np.arange(20,26.5,.5):
    q=int((b-20)//2)%4
    for r,o in((0,0),(.25,12)): add(bas(TR[q]-(0 if TR[q]<48 else 12)+o,.19),b+r,.62 if o==0 else .42,0,'tram')
for b in np.arange(20,26.5,2):
    for r in(.5,1.25,1.5): add(dan_(HOA[int((b-20)//2)%4],.22),b+r,.30,-.3,'nhac')
for r,m in CAU:
    if 1.9<r<=6.1 : add(tron(fm(hz(m+12),.24,8,1,1.8,9),.35*ga(m,.16)),20+r,.44,.15,'nhac')
add(vut(.5),21.3,.7); add(nl((0,bep()),(0,bing(140,.3)),(.02,choe(1.2)*.6)),M['dia'],.95)
for i,b in enumerate(np.arange(22.1,25,.5)): add(go_(700+130*(i%2)),b,.22,-.3)
for i,b in enumerate(np.arange(26,26.6,.25)): add(go_(700+130*(i%2)),b,.22,-.3)
for b in(22.7,23.5): add(cuoi_(1150,4),b,.36,.45)
add(vut(.25,600,7000),23.2,.55); add(vut(.5,200,3500),24.95,1.0,.4); add(bing(150,.35),25.05,.6); add(sao(420,1100,.22),25.1,.35); add(phich(),25.9,.7); add(nut(560),26.12,.4,-.4); add(bop(),26.5,.5,.3)
for i,b in enumerate(M['xoet']): add(tron(dia(.26,3.2,i%2)*1.2,rit(900 if i%2 else 1700,1900 if i%2 else 800,.22)*.7),b,.95,.3*(-1)**i)
add(slide(300,60,.5,3,(1,.4,.2)),28.2,.5)
# im. rồi cửa dưới chân mở
add(nl((0,moc(120)),(.03,nut(240))),M['lo'],.9); add(nut(700),28.98,.4,.1); add(go_(1500),29.12,.25); add(movit(300,.14),29.3,.35)
for i in range(5): add(go_(500+40*i),29.45+i*.08,.18)
add(sao(1250,210,.62,.02),M['roi'],.7); add(vut(.9,300,6000),30.1,.75)
for i,b in enumerate(np.arange(30.6,31.35,.125)): add(vg(57+[0,3,7,12,15,19][i%6],.1),b,.35,.3*(-1)**i)
add(nl(*[(.035*i,vg(69+x,.09,.5)) for i,x in enumerate((0,7,12,19,24,31))]),M['khoi'],.55)
# 4. máy game: cùng câu nhạc, sóng vuông
for r,m in CAU:
    if r<6.3: add(vg(m+12,.2,.25),32+r-.0,.42,.12,'nhac'); add(vg(m+12,.1,.5),32+r+.375,.10,-.5,'nhac')
def game(b0,b1,g=1):
    for b in np.arange(b0,b1,.5):
        q=int((b-32)//2)%4; add(tg(TR[q]+(12 if (b*2)%2 else 0),.2),b,.62*g,0,'tram'); add(vg(HOA[q][int(b*2)%4]+12,.09,.125),b+.25,.24*g,-.3,'nhac')
        add(on(.05,60,5000,15000),b+.25,.16*g,0,'trong')
    for b in np.arange(b0,b1,1): add(slide(180,45,.1,16,(1,.3)),b,.62*g,0,'trong')
    for b in np.arange(b0+1,b1,2): add(on(.12,26,1200,9000),b,.42*g,0,'trong')
game(32,36.9); add(tron(slide(160,50,.16,12,(1,.4)),on(.12,26,300,4000)),M['dat'],.8)
for b in(33.35,34.45,35.45,36.5): t=.22; add(vg(64,t,.5)*0+loc(np.sign(np.sin(2*np.pi*np.cumsum(300*(3.0**(tt(t)/t)))/R)),100,7000)*env(t,.002,6)*.35,b,.55)
for b in(34,35,36): add(tron(slide(220,90,.08,20,(1,.4)),.4*on(.05,50,800,5000)),b,.6)
for b in E['xu']: add(nl((0,vg(83,.07,.5)),(.07,vg(88,.34,.5))),b,.42,.15)
add(nl(*[(.07*i,vg(x,.16 if i<5 else .5,.25)) for i,x in enumerate((72,76,79,84,88,91))]),M['bat'],.55); add(vut(.25,700,7000),37.15,.6)
add(tron(nut(820),vg(96,.1,.5,-7)),M['thoat'],.7); add(cuoi_(1250,5),38.45,.4,.3); add(loc(np.sign(np.sin(2*np.pi*np.cumsum(900*(.18**(tt(.28)/.28)))/R)),100,6000)*env(.28,.004,2)*.3,38.4,.5); add(tron(slide(160,50,.16,12,(1,.4)),on(.12,26,300,4000)),38.95,.8)
add(nl((0,vg(64,.12,.5)),(.14,vg(60,.22,.5))),39.15,.35)
# lùi ra khỏi màn hình: nhạc game chỉ còn bằng cái loa máy cầm tay
nho=np.zeros(NN); 
def n2(s,b,g): i=int(b*B*R); nho[i:i+len(s)]+=s*g
for r,m in CAU:
    if r<4.6: n2(vg(m+12,.2,.25),39.5+r-.0,.5)
for b in np.arange(39.5,43.9,.5): n2(tg(57+(7 if (b*2)%2 else 0),.18),b,.5); n2(on(.05,60,4000,12000),b+.25,.25)
nho=loc(nho,650,3800)*1.1; BUS['le'][0]+=nho*.45; BUS['le'][1]+=nho*.75
add(vut(.7,250,3500),39.5,.55)
for i,b in enumerate((40.35,40.6,40.95,41.2,41.45,41.7)): add(cong_tac(i%2),b,.25,.2)
for b in M['go']: add(tron(ngan_vo(7),tone(1900,.06,60)*.5),b,.85,.3)
add(cuoi_(1000,6),42.42,.6,-.2); add(cuoi2(600,4),42.95,.35,-.2)
for i in range(6): add(tron(moc(260+30*i)*.5,day_(.2)*.35),43+i*.165,.55,.3*(-1)**i)
add(hut(.4),43.25,.6); add(tron(nut(360)*1.2,kick(46,7,1),nl(*[(.03*i,vg(72+x,.1,.5)*.5) for i,x in enumerate((0,4,7,12,16,19,24))]),choe(1)*.5),M['vang'],1.0)
add(sao(380,1100,.5,.02),44.1,.45,.1); add(nl((0,bing(120,.5)),(0,phich(1.1))),M['ve'],.95); add(sao(900,1500,.3),44.9,.3,-.2); add(nl((0,nut(700)),(.04,movit(780,.1))),M['dau'],.5)
for b,m in((45.5,57),(46,60),(46.5,62),(47,64),(47.5,67)): add(pizz(hz(m)),b,.5,-.1,'nhac')
for b,m in((46,45),(47,43),(47.5,43)): add(bas(m,.2),b,.5,0,'tram')
add(movit(700,.1),46.6,.2,.3); add(ngan_vo(5),47,.35,.25,'trong')
# ---------- trộn
bt=np.arange(NN)/R/B; mo=lambda *p:np.interp(bt,[x for x,_ in p],[y for _,y in p])
d=np.ones(NN)
for b in DO: i=int(b*B*R); m=int(.24*R); d[i:i+m]=np.minimum(d[i:i+m],1-.5*np.exp(-np.arange(m)/R*13))
BUS['nhac']*=d; BUS['tram']*=.3+.7*d
w=mo((0,0),(19.6,0),(19.8,1),(20.6,.9),(21.85,0),(NN,0))                                            # nhạc trong đĩa: lọc hẹp rồi mở bung lúc chạm đất
for q in('nhac','tram','trong'): BUS[q]=BUS[q]*(1-w)+np.stack([loc(c,260,1900) for c in BUS[q]])*w*1.5
im=mo((0,1),(3.35,1),(3.5,0),(3.9,0),(3.95,1),(16.3,1),(16.6,0),(16.95,0),(17,1),(26.55,1),(26.62,0),(31.9,0),(31.97,1),(NN,1)); 
for q in('nhac','tram','trong'): BUS[q]*=im
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=np.zeros_like(x)
    for c in(0,1): r=loc(rng.standard_normal(n),300,7000)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
rong=mo((0,.5),(8.2,.5),(8.7,2.2),(16.9,1.8),(19.7,1.8),(20,.7),(28.4,.8),(28.5,1.8),(31,1.2),(32,.12),(39.4,.12),(40,.5),(NN,.5))    # độ vang của từng thế giới
y=BUS['nhac']*1.25+BUS['tram']*.72+BUS['trong']*.82+BUS['le']*.92+(vang(BUS['nhac'],.9,.20)+vang(BUS['le'],.7,.16))*rong
y+=.25*np.stack([loc(np.tanh(3*c),170,900) for c in(BUS['tram']+BUS['trong']*.6)]); y+=.35*np.stack([loc(c,1400,9000) for c in y])
z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=np.stack([loc(c,22,14500) for c in z]).T; z/=np.percentile(np.abs(z),99.7); z=np.tanh(z*1.15); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
e=[float(20*np.log10(np.sqrt((z[int(i*R):int((i+.5)*R)]**2).mean())+1e-6)) for i in np.arange(0,D,.5)]; print('độ to nửa giây:',' '.join('%.0f'%v for v in e))
