# python3 lo-mic-nhac.py <thoai.wav> <ra.wav>   nhạc và tiếng động tự làm cho tập "lỗ mic", bám giờ trong lo-mic/thoai.js, nhạc tự nhường khi có thoại, nối vòng
import sys,os,json,re
G=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,G+'/../video-3d/src')
from scipy.io import wavfile
from tieng_hoat_hinh import *
s=open(G+'/lo-mic/thoai.js').read();D=float(re.match(r'const DAI=([\d.]+)',s).group(1));TH=json.loads(s[s.index('TH=')+3:s.rindex(';')]);N=int(round(R*D))
M=[x['t'] for x in TH];Z=[x['t']+x['d'] for x in TH];tu=lambda k,c:next(w[1] for w in TH[k]['tu'] if w[0].lower().startswith(c))
nhac=np.zeros((N,2));le=np.zeros((N,2))
def dat(o,s,t,g=1.,pan=0.):
    i=(np.arange(len(s))+int(round(t*R)))%N;np.add.at(o[:,0],i,s*g*min(1,1-pan));np.add.at(o[:,1],i,s*g*min(1,1+pan))
add=lambda s,t,g=1.,pan=0.:dat(le,s,t,g,pan);nh=lambda s,t,g=1.,pan=0.:dat(nhac,s,t,g,pan)
tD=M[1]-.3;tJ=Z[5]+.12;tL=tJ+.5;tc=M[6]-.1;rc=tu(13,'rửa');tx=tu(9,'xe')-.15;tk=tu(9,'karaoke')-.1;x=tu(11,'xóa');cuoi=D-.42
nP=round(D*104/60/4)*4;b=D/nP;print('phách',nP,'nhịp/phút',round(60/b,1))
# mỗi phách một ô: 0 rình, 1 ngơ ngác, 2 hip hop của Bé Dê, 3 trong máy, 4 đường phố, 5 Chíp, 6 má gọi, 7 im
def doan(t):
    for a,l in((cuoi,0),(M[16]-.1,1),(M[15]-.1,2),(rc-.02,7),(M[13]-.35,6),(M[11]-.3,5),(M[9]-.2,4),(tc-.05,3),(tJ,7),(M[5]-.35,2),(tD+.55,1),(tD,7)):
        if t>=a-.02:return l
    return 0
HA=[(57,60,64),(53,57,60),(55,59,62),(52,56,59)]
for k in range(nP):
    t=k*b;l=doan(t);h=HA[(k//4)%4];g=h[0]-24
    if l==0:nh(dan(h[0]+12,.3),t,.3);nh(dan(h[0]+13,.3),t+b/2,.22);nh(bup(44),t,.25)
    if l==1:
        nh(pizz(hz(h[0])),t,.34,-.2);nh(pizz(hz(h[1+(k%2)]+12)),t+b/2,.26,.25);k%2==0 and nh(bas(g+12,.2),t,.3);nh(tic(k%2),t+b/2,.07,.4)
    if l in(2,4):
        nh(bup(50),t,.5 if k%2==0 else .0);k%2 and nh(vo(),t,.34);nh(hat(),t+b/2,.16,.3);nh(hat(),t,.09,-.3);k%4==3 and nh(hat(),t+b*.75,.12,.3)
        nh(bas(g+12,.3),t,.36);k%2 and nh(bas(g+19,.18),t+b/2,.26);nh(dan_([n+12 for n in h],.16),t+b/2,.14,-.25)
        if l==4:nh(dan(h[k%3]+24,.25),t,.16,.3);nh(dan(h[(k+1)%3]+24,.25),t+b/2,.13,.3)
    if l==3:
        for j,n in enumerate((0,1,2,1)):nh(hop_(h[n]+24,.9),t+j*b/4,.10,.5*(-1)**j)
        nh(bas(g+12,.4),t,.28);k%2 and nh(vo8(),t,.14);k%2==0 and nh(bup(44),t,.3)
    if l==5:
        nh(pizz(hz(h[0]+12)),t,.26,-.3);nh(pizz(hz(h[2]+12)),t+b/2,.22,.3);nh(tic(0),t,.10,.3);nh(tic(1),t+b/2,.08,-.3);k%2==0 and nh(bup(46),t,.34);k%2 and nh(go_(780),t,.14);nh(bas(g+12,.22),t,.28)
    if l==6:
        k%2==0 and nh(bas(g+12,.3),t,.3);nh(dan_([n+12 for n in h],.2),t+b/2,.15);nh(dan((76,79,81,79)[k%4],.3),t,.16,.3)
# ---------- tiếng động theo hình
add(rit(900,2600,.9),.55,.035);add(tone(3200,.5,7,(1,.6,.3)),.02,.05,.3)
add(tron(kick(60,9,1.2),bep()),tD,.75);add(nut(420),tD+.01,.55);add(rung_(.5,80),tD+.04,.3);add(loxo(340,.5),tD+.06,.20,-.3);add(movit(620,.16),tD+.02,.12,.3)
add(vut(.2,500,3000),M[3]-.08,.3,.3);[add(tic(i%2),M[3]+.15+i*.2,.10,-.2) for i in range(6)]
QU=[M[4]-.15,M[5]-.3,M[9]-.2,M[11]-.3,M[13]-.3];[add(vut(.34,300,5200),q-.17,.55,(-.4,.4)[i%2]) for i,q in enumerate(QU)]
add(nut(560),M[4]+.2,.4);add(nut(700),tu(4,'lỗ'),.4,-.1);add(nut(880),tu(4,'để')+.05,.35,.2)
add(thuy(),M[5]-.15,.22,.3);add(tron(slide(260,720,.16,8)),tJ,.35);add(vut(.35,400,6000),tJ,.5);add(thuy(),tJ+.3,.14,.3)
add(sao(500,1500,.4,.02),tL-.1,.20);add(sao(1500,240,max(.3,tc-tL-.3)),tL+.3,.20);add(hut(.5),M[6]-1.05,.4);add(tron(kick(44,7,1.1),phich()),tc,.75);add(buphoi(.3),tc+.02,.25)
add(nut(640),tu(6,'mic'),.4,.3);add(bing(300,.4),M[7]-.02,.16,.3);[add(bop(1,300+60*i),M[7]+.5+i*.4,.2,.2) for i in range(3)]
add(bop(1,420),M[8]-.28,.35);add(rit(420,700,.2),M[8]-.22,.04)
add(nut(520),tu(9,'tiếng')-.25,.3,-.4);add(vut(.3,300,1800),tu(9,'tiếng')-.4,.2);[add(movit(415,.13),tx+.05+d,.30,.5) for d in(0,.19)];add(vut(.3,200,1500),tx-.05,.3,.5)
for i,(m,d) in enumerate(((72,.16),(76,.16),(79,.3),(77,.14),(76,.34))):add(keo_(m,d+.1),tk+(0,.17,.34,.66,.82)[i],.17,.4)
add(nut(620),M[10]-.15,.3,.4);[add(bop(1,500+80*i),tu(10,'ồn')-.5+i*.2,.2,.4) for i in range(2)]
add(vo_(),M[11]-.1,.12);add(tic(0),tu(11,'giống'),.3,-.1);add(tic(1),tu(11,'giống')+.12,.3,.2)
for i in range(2):add(ban_chai(i),x-.05+i*.16,.5);add(ban_chai(1-i),x+.03+i*.16,.4);add(tron(phich(),buphoi(.3)),x+.16+i*.16,.5,-.1+.3*i)
add(vut(.25,400,3000),M[12]-.3,.3,.3);add(thuy(),M[12]+.25,.3);[add(hop_(m,1.1),M[12]+.3+.07*i,.18) for i,m in enumerate((76,79,84,88))];add(nut(760),tu(12,'đúng'),.4)
add(rung_(.34,90),M[13]-.5,.3,.2);[add(bell(hz(m))*.9,M[13]-.5+.12*i,.10,.2) for i,m in enumerate((84,88,84))];add(nut(600),M[13]-.26,.35,.3)
add(dia(.34,2.4),rc-.02,.34)
for i in range(9):add(tron(tone(1750+hash((i*7)%5)*130,.16,26,(1,.6,.5,.2)),on(.03,110,1500,9000)*.6),rc+.14+i*.06,.20+.012*i,.35*(-1)**i)
add(tron(tone(1400,.5,8,(1,.5,.4)),vo_()*.5),rc+.72,.14,.3)
add(bup(50),M[14]-.02,.5);add(loxo(260,.4),M[14]+.34,.14);add(bop(1,380),M[15]-.3,.4,.3);add(phich(),M[15]+.1,.4,.3);add(movit(760,.1),tu(15,'nó')+.12,.10,.5);add(movit(820,.1),tu(15,'nó')+.3,.08,.5)
add(tone(2900,.7,6,(1,.7,.4)),M[16]-.18,.12,-.4);add(vut(.2,600,4000),M[16]-.25,.3,-.4);add(hut(.42),cuoi-.02,.5);add(slide(600,140,.4,3),cuoi,.18)
# ---------- trộn: nhạc nhường thoại
w=wavfile.read(sys.argv[1])[1].astype(float)/32768;w=np.pad(w,(0,max(0,N-len(w))))[:N]
e=np.abs(w);h=R//100;v=np.array([e[i*h:(i+1)*h].max() for i in range(N//h)]);co=np.convolve((v>.03).astype(float),np.ones(22)/22,'same');duck=np.interp(np.arange(N),np.arange(len(co))*h,1-.50*np.minimum(1,co*1.6))
nhac=nhac/np.percentile(np.abs(nhac),99.3)*.37*duck[:,None];le=np.stack([loc(c,45,14500) for c in le.T]).T*.55*(.55+.45*duck[:,None])
gi=np.sign(w)*np.abs(w)**.86;gi=loc(gi,90,15000);gi=gi/np.percentile(np.abs(gi),99.7)*.78
y=nhac+le+gi[:,None];y=np.tanh(y*1.1);y*=.72/np.abs(y).max();wavfile.write(sys.argv[2],R,(y*32767).astype('<i2'))
r=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9);k=np.repeat(v>.03,h);k=np.pad(k,(0,N-len(k)));print('thoại %.1f, nền lúc có thoại %.1f dB, mối nối %.3f'%(r(gi[k]),r((nhac+le)[k]),np.abs(y[0]-y[-1]).max()))
