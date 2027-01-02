# python3 lo-mic2-nhac.py <thoai.wav> <ra.wav>   nhạc và tiếng động tự làm cho tập "lỗ mic" bản 2, bám giờ trong lo-mic2/thoai.js, nhạc tự nhường khi có thoại, nối vòng
import sys,os,json,re
G=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,G+'/../video-3d/src')
from scipy.io import wavfile
from tieng_hoat_hinh import *
s=open(G+'/lo-mic2/thoai.js').read();D=float(re.match(r'const DAI=([\d.]+)',s).group(1));TH=json.loads(s[s.index('TH=')+3:s.rindex(';')]);N=int(round(R*D))
M=[x['t'] for x in TH];Z=[x['t']+x['d'] for x in TH];tu=lambda k,c:next(w[1] for w in TH[k]['tu'] if w[0].lower().startswith(c))
nhac=np.zeros((N,2));le=np.zeros((N,2))
def dat(o,s,t,g=1.,pan=0.):
    i=(np.arange(len(s))+int(round(t*R)))%N;np.add.at(o[:,0],i,s*g*min(1,1-pan));np.add.at(o[:,1],i,s*g*min(1,1+pan))
add=lambda s,t,g=1.,pan=0.:dat(le,s,t,g,pan);nh=lambda s,t,g=1.,pan=0.:dat(nhac,s,t,g,pan)
tD=M[1]-.3;tJ=Z[4]+.12;tc=M[5]-.1;cuoi=D-.42
nP=round(D*104/60/4)*4;b=D/nP;print('phách',nP,'nhịp/phút',round(60/b,1))
# mỗi phách một ô: 0 rình, 1 ngơ ngác, 2 hip hop, 3 trong máy, 4 đường phố, 5 Chíp, 6 bếp má, 7 im, 8 karaoke
def doan(t):
    for a,l in((cuoi,0),(M[17]-.1,2),(M[16]-.15,7),(M[15]-.25,8),(M[14]-.15,6),(M[13]-.15,8),(M[12]-.3,6),(M[11]-.2,1),(M[9]-.24,5),(M[7]-.16,4),(M[6]-.14,2),(tc+.1,3),(tJ,7),(M[4]-.28,2),(tD+.55,1),(tD,7)):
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
    if l==8:  # phòng karaoke: trống dập, kèn hát lệch tông
        nh(bup(50),t,.5);k%2 and nh(vo(),t,.4);nh(hat(),t+b/2,.2,.3);nh(bas(g+12,.3),t,.36);nh(bas(g+12,.18),t+b/2,.26);nh(dan_([n+12 for n in h],.16),t+b/2,.18,-.25)
        nh(keo_((69,72,76,74,72,71,69,64)[k%8]+(.35 if k%3==2 else 0),.5),t,.2,.15)
    if l==6:
        k%2==0 and nh(bas(g+12,.3),t,.3);nh(dan_([n+12 for n in h],.2),t+b/2,.15);nh(dan((76,79,81,79)[k%4],.3),t,.16,.3)
# ---------- tiếng động theo hình
add(rit(900,2600,.9),.5,.035);add(tone(3200,.5,7,(1,.6,.3)),.02,.05,.3)
add(tron(kick(60,9,1.2),bep()),tD,.75);add(nut(420),tD+.01,.55);add(rung_(.5,80),tD+.04,.3);add(loxo(340,.5),tD+.06,.20,-.3);add(movit(620,.16),tD+.02,.12,.3)
for i,q in enumerate([M[3]-.14,M[4]-.28,M[6]-.14,M[7]-.16,M[9]-.24,M[11]-.16,M[12]-.3,M[17]-.16]):add(vut(.32,300,5200),q-.14,.5,(-.4,.4)[i%2])
add(nut(700),tu(3,'lỗ'),.4,-.1);add(nut(880),tu(3,'để')+.05,.35,.2)
add(thuy(),M[4]-.15,.2,.3);add(tron(slide(260,720,.16,8)),tJ,.35);add(vut(.35,400,6000),tJ,.5);add(thuy(),tJ+.3,.14,.3)
add(sao(1500,240,max(.3,tc-tJ-.5)),tJ+.45,.2);add(tron(kick(44,7,1.1),phich()),tc,.75);add(buphoi(.3),tc+.02,.25);add(nut(640),M[5]-.02,.35,.3)
for i in range(4):add(bop(1,320+60*i),M[5]+.25+i*.3,.18,.2)
for i in range(3):add(movit(900+150*i,.07),tu(5,'hóng')+i*.08,.10,(-.5,.5)[i%2])
ph=tu(6,'hủ')-.08;ha=tu(6,'hành')-.08;add(thuy(),ph,.3,-.4);add(nut(560),ph,.45,-.4);add(nut(760),ha,.45,.4);add(rit(700,420,.16),ha+.03,.05,.4)
ngay=Z[7]-M[7]
for i in range(7):add(tron(slide(300+40*(i%3),520,.1,10)),M[7]+.05+i*ngay/7,.12,-.3)
for i in range(4):add(movit(415,.1),M[7]+.3+i*.34,.08,.5)
for i in range(8):add(bop(1,520+70*(i%4)),M[8]+.15+i*(Z[8]-M[8])/9,.2,.3)
add(slide(520,180,.5,3),tu(8,'khổ'),.14,.2);add(thuy(),tu(8,'khổ')+.3,.14,.2)
v=tu(9,'vớt')-.1;add(vut(.25,500,7000),v-.1,.55,.2);add(tron(thuy(),buphoi(.3)),v+.1,.4);[add(bop(1,500+hash(i*7)%400),v+.3+i*.07,.16,.6*(-1)**i) for i in range(8)]
for i,m in enumerate((76,79,84,88)):add(hop_(m,1.1),v+.55+.07*i,.16)
add(nut(620),M[10]-.15,.35,.4);add(bop(1,380),tu(10,'dở'),.35);add(nut(880),tu(10,'rõ'),.4);add(movit(620,.12),M[11]-.1,.14,.2)
add(rung_(.34,90),M[12]-.45,.3,.2);[add(bell(hz(m))*.9,M[12]-.45+.12*i,.1,.2) for i,m in enumerate((84,88,84))]
for q in(13,15):
    for i in range(4):add(tron(slide(300+50*(i%3),540,.1,10)),M[q]+.05+i*.22,.11,-.3)
add(hop_(88,1.2),M[14]-.05,.16,.3);add(vut(.2,400,4000),M[15]-.26,.45,.5);add(movit(820,.1),M[15]-.1,.12,.5)
e=M[16]-.12;add(rit(2600,500,.2),e-.14,.09);add(tron(kick(50,8,1.1),phich()),e+.1,.7);add(dia(.34,2.),e+.02,.28)
for i in range(7):add(tone(1750+hash((i*7)%5)*130,.16,26,(1,.6,.5,.2)),e+.12+i*.08,.17,.35*(-1)**i)
add(rit(420,700,.2),Z[16]+.06,.05);d=tu(17,'đổi');add(tic(0),d-.05,.3);add(tic(1),d+.1,.3);add(vut(.2,600,4000),d-.12,.35,-.4);add(tone(2900,.7,6,(1,.7,.4)),d+.02,.12,-.4)
add(hut(.42),cuoi-.02,.5);add(slide(600,140,.4,3),cuoi,.18)
# ---------- trộn: nhạc nhường thoại
w=wavfile.read(sys.argv[1])[1].astype(float)/32768;w=np.pad(w,(0,max(0,N-len(w))))[:N]
e=np.abs(w);h=R//100;v=np.array([e[i*h:(i+1)*h].max() for i in range(N//h)]);co=np.convolve((v>.03).astype(float),np.ones(22)/22,'same');duck=np.interp(np.arange(N),np.arange(len(co))*h,1-.50*np.minimum(1,co*1.6))
nhac=nhac/np.percentile(np.abs(nhac),99.3)*.37*duck[:,None];le=np.stack([loc(c,45,14500) for c in le.T]).T*.55*(.55+.45*duck[:,None])
gi=loc(w,75,16000);gi=gi/np.percentile(np.abs(gi),99.7)*.78
y=nhac+le+gi[:,None];y=np.tanh(y*1.1);y*=.72/np.abs(y).max();wavfile.write(sys.argv[2],R,(y*32767).astype('<i2'))
r=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9);k=np.repeat(v>.03,h);k=np.pad(k,(0,N-len(k)));print('thoại %.1f, nền lúc có thoại %.1f dB, mối nối %.3f'%(r(gi[k]),r((nhac+le)[k]),np.abs(y[0]-y[-1]).max()))
