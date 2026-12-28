# python3 nhac-de-5phut.py nhip du-an/nhip-5phut.json      viết nhịp cho hình bám theo (nhạc có trước, hình có sau)
# python3 nhac-de-5phut.py su-kien.json ra.wav [danh-sach.md]   Tập 5 "5 phút nữa": 120 nhịp/phút, Fa trưởng, 80 nhịp = 40 giây
# Đèn bàn = trống nền, dép = vỗ, ngăn tủ = trống lẫy, gà cao su và ấm nước = giai điệu, đồng hồ huýt sáo = câu gọi. Tất cả vào từng món, tắt cái rụp, một cái chân gõ, thả nhạc, đĩa đứt vì CHỦ NHẬT, hộp nhạc ru, rồi RENG
import json,sys,wave; from tieng_hoat_hinh import *
B=.5; D=40; N=R*D; NN=N+3*R
# ---------- mốc và nhịp (đơn vị: nhịp, 2 nhịp = 1 giây)
DAP=2; MAY=6.5; BANG=8; GOI_HOI=10; VAO=dict(den=12,dep=16,ngan=20,ga=24,am=26); GOI4=[15,19,23,27]; TAT=28; THA=32; VIEC=dict(bay=32,rang=34,luoc=36,ao=38,day=40,giay=42,balo=44,hoi=46); DI=52; DANG=54; NAM=56; LICH=58; NHINLICH=59; NHINMAY=60; BICH=62; LEN=64; VAN=67; DO=70; NGA=72; CHUI=[73,73.5,74,74.5]; MO=76; RENG=80
CAU=[[(0,72),(.5,72),(.75,74),(1.25,72),(1.5,69),(2.5,65),(2.75,67),(3.25,69)],[(0,72),(.5,72),(.75,74),(1.25,77),(1.5,74),(2.5,72),(2.75,69),(3.25,67)],[(0,74),(.5,74),(.75,77),(1.25,74),(1.5,70),(2.5,72),(2.75,74),(3.25,77)],[(0,79),(.75,77),(1.25,76),(1.5,72),(2.5,72),(2.75,74),(3.25,76)]]
HOA=[(41,[57,60,64,69]),(38,[57,60,65,69]),(34,[58,62,65,69]),(36,[58,62,64,67])]
nh=lambda b,x,y:x<=b<y
CHAY=[(12,28),(32,58)]                                                                      # khoảng có ban nhạc
den=[b+r for a,z in CHAY for b in range(a,z,4) for r in(0,1,2,3) if b+r<z]
dep_=[b+r for a,z in CHAY for b in range(a,z,4) for r in(1,3,3.5) if max(a,16)<=b+r<z and not(r==3.5 and b%8==4)]
ngan=[(b+r,m) for a,z in CHAY for b in range(a,z,4) for r,m in((.5,0),(1.25,3),(1.75,5),(2.5,0),(2.75,3),(3.25,7),(3.75,5)) if max(a,20)<=b+r<z]
ga_=[];am_=[];sao_=[]
for b0,c in((14,1),(18,2),(22,3)):                                                          # cuối mỗi món, đồng hồ huýt nửa câu trả lời
    for r,m in CAU[c]:
        if r>=2: sao_.append((b0+r-2,m+12,.2))
ga_+=[(24+r,m) for r,m in CAU[2] if r<2]                                                       # gà hỏi, ấm nước đáp
am_+=[(26+r,m+12,.4 if r==0 else .3) for r,m in CAU[3] if r<2]
for bar in range(5):
    b0=32+4*bar; c=CAU[bar%4] if bar<4 else CAU[0]
    for r,m in c:
        if bar!=2: ga_.append((b0+r,m))
        if bar in(2,4) or (bar in(1,3) and r>=2): am_.append((b0+r,m+12,.24))
        if bar in(2,4): sao_.append((b0+r,m+12,.2))
for i,(r,m) in enumerate(((52,70),(52.5,70),(52.75,72),(53.25,74),(53.5,77),(54.5,72),(54.75,74),(55.25,76),(55.5,79),(56,79),(56.5,79),(56.75,81),(57.25,82),(57.5,84))): ga_.append((r,m)); am_.append((r,m+12 if m<80 else m,.22))
NGUNG=(23,23.7); TRA=[11,11.5]; GO=[10,10.5]; CU=23.75                              # nhạc trưởng gõ, dép đáp; sau món thứ ba ngưng nửa nhịp, ngăn tủ gõ đúng một cú
im=lambda b:23<=b<24
den=[b for b in den if not im(b)]; dep_=[b for b in dep_ if not im(b)]; ngan=[(b,m) for b,m in ngan if not im(b) or b==CU]; sao_=[x for x in sao_ if not im(x[0])]
NHIP=dict(UON=[[0,30,32,64,70,80,99],[0,30,34,66,70,80,99]],TRA=TRA,GO=GO,CU=CU,den=den,dep=dep_,ngan=[[b,m] for b,m in ngan],ga=sorted([b,m] for b,m in ga_),am=sorted([b,m,d] for b,m,d in am_),sao=sorted([b,m,d] for b,m,d in sao_),chan=[28.5,29,29.25],BAT=29.45,HOP=30,NUTH=[30.5,30.75,31,31.25],THU=31.5,goi=GOI4,DAP=DAP,MAY=MAY,BANG=BANG,GOI_HOI=GOI_HOI,VAO=VAO,TAT=TAT,THA=THA,VIEC=VIEC,DI=DI,DANG=DANG,NAM=NAM,LICH=LICH,NHINLICH=NHINLICH,NHINMAY=NHINMAY,BICH=BICH,LEN=LEN,VAN=VAN,DO=DO,NGA=NGA,CHUI=CHUI,MO=MO)
if sys.argv[1]=='nhip': json.dump(NHIP,open(sys.argv[2],'w')); print('đã viết nhịp'); sys.exit()
BUS={k:np.zeros((2,NN)) for k in('nhac','tram','trong','do_','le')}; SO={}
# uốn giờ: b là nhịp trong kịch bản, T(b) là nhịp thật trên phim. Đoạn hộp bấm nhạc (30-32) giãn gấp đôi, đoạn rón rén (64-70) rút còn bốn nhịp, tổng vẫn 80
UON=([0,30,32,64,70,80,99],[0,30,34,66,70,80,99]); T=lambda b:float(np.interp(b,*UON)) if b>=0 else b; Wn=lambda r:np.interp(r,UON[1],UON[0])
def add(s,b,g=1,pan=0,bus='le',lac=0):
    if lac and round(b*4)%2: b=b+.05                                                          # lắc nhẹ phách móc kép
    i=int(round(T(b)*B*R)); i+=N if i<0 else 0; s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
def k(ten,s,b,g=1,pan=0,bus='le',lac=0): SO.setdefault(ten,[]).append(round(T(b)*B,2)); add(s,b,g,pan,bus,lac)
nl=lambda *x:tron(*[np.concatenate([np.zeros(int(R*t)),s]) for t,s in x])                     # nối nhiều tiếng theo giây
E8=lambda x,m=1:x/np.abs(x).max()*m
tha=lambda b:32<=b<52
# ---------- đồ vật làm nhạc cụ
for i,b in enumerate(den):
    k('Đèn bàn bật tắt: trống nền',bup(50 if i%4==0 else 53),b,.95 if tha(b) else .68,0,'trong'); add(cong_tac(1),b,.30 if b<16 else .18,.35,'do_'); add(cong_tac(0),b+.5,.20 if b<16 else .10,.35,'do_')
for i,b in enumerate(dep_): k('Đôi dép giậm: vỗ tay',dep(i%3),b,(.62 if b%1==0 else .34)*(1.1 if tha(b) else 1),-.12,'do_',1)
for i,(b,m) in enumerate(ngan): k('Ngăn tủ thò thụt: trống lẫy',ngan_vo(m),b,(.68 if b<28 else .40)*(1 if i%7 in(0,3,5) else .7),.25,'do_',1); add(ngan_ra(),b-.17,.22 if b<28 else .10,.25,'do_')
for b,m in ga_: k('Gà cao su: hát chính',ga(m,.2 if b%1==0 else .15),b,.40 if b<52 else .34,-.22,'do_',1)
for b,m,d in am_: k('Ấm nước rít: hát đáp',am(m,d),b,.24 if b<28 else .15,.3,'do_',1)
for b,m,d in sao_: k('Đồng hồ huýt sáo gọi hội',miu(m,d),b,.24 if b<32 else .12,.15,'do_',1)
# ---------- tíc tắc và lớp nhạc nền
for q in range(160):
    b=float(Wn(q/2))
    if nh(b,2,12) or nh(b,28,32) or nh(b,64,79.6): add(tic(q%2),b,(.10 if b<28 or b>=64 else .16),(-.3,.3)[q%2],'nhac')
for a,z in CHAY:
    for q in range((z-a)*4):
        b=a+q/4
        if im(b): continue
        to=.5 if b<16 else .8 if b<32 else 1
        add(tron(tic(q%2)*.7,hat()*.9) if b>=32 else tic(q%2)*.7,b,(.07,.035,.12,.045)[q%4]*to,(-.35,.35)[q%2],'nhac',1)
for bar in range(5):                                                                          # thả nhạc: trầm nảy, phím đánh lệch phách, vỗ dày
    b0=32+4*bar; lo,hop=HOA[bar%4]
    for r,iv,g,d in((0,0,1,.24),(.75,0,.7,.14),(1.5,12,.75,.14),(2,7,.8,.16),(2.75,0,.9,.18),(3.25,10 if bar%4!=0 else 9,.6,.12),(3.5,12,.7,.16)): add(bas(lo+iv if lo+iv>=33 else lo+iv+12,d),b0+r,.50*g,0,'tram',1)
    for r in(.75,1.5,2.5,3.25): add(dan_([m+12 for m in hop],.16),b0+r,.20,.0,'nhac',1); add(dan_(hop,.16),b0+r,.10,-.3,'nhac',1)
    for r in(1,3): add(vo(),b0+r,.40,.1,'trong')
    add(tron(choe(1.0)),b0,.34 if bar in(0,4) else .12,.2,'trong')
for q in range(8): add(vo(),46+q/4,.05+.035*q,(-1)**q*.35,'trong')
for i,m in enumerate((72,76,79,84,88,91,96,100)): add(hop_(m,.4),47+i/8,.10,(i-4)*.15,'nhac')
for q in range(4): add(vo(),51+q/4,.10+.08*q,(-1)**q*.35,'trong')
# dáng siêu sao: hòa âm giữ lại, trống dồn, đòi về nhà mà không cho về
for b0,lo,hop in((52,34,[58,62,65,69,74]),(54,36,[60,64,67,70,76]),(56,36,[60,65,67,72,77])):
    for r in range(8): add(bas(lo+(12 if r%2 else 0)+(12 if lo<33 else 0),.13),b0+r/4,.40,0,'tram')
    add(sum(phim(m,1.5) for m in hop)/3,b0,.20,0,'nhac'); add(choe(.8),b0,.22,-.2,'trong')
for q in range(16): add(vo(),54+q/4,.06+.022*q,(-1)**q*.3,'trong')
for q in range(16): add(vo(),56+q/8,.05+.02*q,(-1)**q*.4,'trong')
add(sao(300,1500,2.0,.01),54,.10); add(on(1.9,-1.1,700,9000),54.2,.05,0,'nhac')
# ---------- 0 tới 6 giây: réo, đập, ngủ, đồng hồ gỡ mình
k('RENG buổi sáng',rengc(.93,1,0),0,.62,.2); add(bup(60),0,.3,0,'trong')
k('Móng quờ quạng',nl((0,giay_(.12)),(.16,giay_(.14))),1.05,.3,-.2); k('Lấy đà',hut(.16),1.62,.35)
k('Đập trúng đồng hồ',nl((0,bep(1.1)),(0,moc(150)),(.01,E8(cat(rengc(.12,1,-3),900,6000),.4))),DAP,1.0,.2); add(kick(44,6),DAP,.9,0,'trong'); k('Đồng hồ rên bẹp',sao(520,180,.4,.05),DAP+.18,.20,.3)
k('Bé Dê ngáy',ngay_(.85),3.1,.34,-.2); k('Bong bóng mũi phồng xẹp',nl((0,sao(420,700,.42)),(.5,sao(700,420,.42))),4.7,.07,-.2); k('Mỉm cười ngủ tiếp',tone(1568,.3,10,(1,.2)),4,.10)
k('Gỡ mình khỏi mặt tủ',nl((0,rit(300,700,.2)),(.22,nut(420)),(.26,loxo(260,.4,17))),MAY-.3,.5,.3); k('Dán băng cá nhân',nl((0,cat(on(.10,18,1500,9000),1500)),(.13,phich(.5)),(.13,nut(900))),BANG,.5,.3); k('Mắt liếc sang khán giả',nl((0,tone(1318,.1,30,(1,.3))),(.11,tone(1760,.16,20,(1,.3)))),9,.24,.2); k('Chỉ tay cái vút',vut(.12,600,5000),GOI_HOI-.45,.25,.2)
for b in GO: k('Nhạc trưởng gõ nhịp',nl((0,go_(1150)),(0,tone(2300,.05,70,(1,.4)))),b,.5,.25)
for i,b in enumerate(TRA): k('Đôi dép đáp lại',dep(i),b,.6,.05)
k('Bé Dê thở phào',tron(tho(.3,1),.25*cat(be(330,.22,7),80,900)),23.2,.5,-.2); k('Ngăn tủ gõ một cú trả lời',nl((0,ngan_vo(-5)*1.4),(0,moc(150)*.7)),CU,.85,.1)
# ---------- chồng gối, mỗi cái một nốt lên cao
for i,b in enumerate(GOI4): k('Chồng gối lên đầu',nl((0,phich(1.1)),(.0,sao(300+80*i,420+110*i,.1))),b,.5,-.35); add(vut(.16,300,2500),b-.35,.22,-.35); k('Bé Dê càu nhàu trong gối',cat(be((300,280,260,240)[i],.24,7),80,1100-150*i),b+.35,.36,-.3)
for t,(n,s) in dict(den=('Đèn duỗi cổ kẽo kẹt',rit(500,1100,.16)),dep=('Dép nhảy vào chỗ',nl((0,phich(.6)),(.09,phich(.6)))),ngan=('Ngăn tủ khục khặc',rung_(.2,110)),ga=('Gà bị bóp thử',ga(60,.12,.5)),am=('Ấm nước sôi lục bục',nl(*[(.03*i,bong_(260+40*(i%3))*.5) for i in range(6)]))).items(): k(n,s,VAO[t]-.55,.34,.2)
# ---------- tắt cái rụp, cái chân
k('Nhạc tắt cái rụp',nl((0,cong_tac(0)*1.4),(0,moc(130)*.8)),TAT,.8); add(kick(46,7),TAT,.7,0,'trong')
for i,b in enumerate((28.5,29,29.25)): k('Cái chân gõ nhịp một mình',nl((0,go_(520)),(0,.6*phich(.6))),b,.55,.05)
k('Cả bọn quay lại nhìn',rit(700,1000,.10),29.35,.16,.3); k('Cái chân sững lại',tone(1046,.18,22,(1,.3)),29.45,.14); k('Rụt móng',giay_(.10),29.8,.22)
# hộp bấm nhạc: lôi ra, bốn nút sáng bằng tiếng của bốn món, bấm nút thu đỏ, im nửa nhịp
k('Móng lôi hộp dưới gối ra',nl((0,giay_(.2)),(.17,phich(.9)),(.17,moc(190)*.5)),30.05,.5)
for i,(n,x) in enumerate((('đèn',cong_tac(1)),('dép',dep(1)),('ngăn tủ',ngan_vo(5)),('gà',ga(77,.10)))): k('Nút '+n+' sáng lên',nl((0,x),(0,.35*tone(hz(77+[0,4,7,12][i]),.16,18,(1,.3)))),30.5+.25*i,.52,(-.2,.2,-.2,.2)[i])
k('Bấm nút thu đỏ',nl((0,go_(420)*1.2),(0,moc(150)*.6),(.03,tone(1760,.10,14,(1,.25)))),31.5,.75); k('Hít trước khi thả',hut(.17),31.65,.4)
k('Đèn thu còn nháy dưới gối',tone(1760,.07,20,(1,.25)),78,.07,.2)
# ---------- thả nhạc: mỗi việc hai nhịp
k('Núi gối nổ tung',nl((0,phich(1.6)),(0,moc(80)),(0,on(.6,6,500,7000)*.7)),THA,1.0); k('Bé Dê bay ra',sao(320,1500,.5),THA+.1,.18); k('Đáp xuống sàn',nl((0,phich(1.3)),(0,moc(110))),34,.7)
for i in range(6): k('Đánh răng sột soạt đúng phách',ban_chai(i%2),34.25+i*.25,.40*(1 if i%2 else .75),.15,'le',1)
k('Bọt phồng thành râu',nl((0,buphoi(.2)),(.02,nut(500))),35.75,.5)
for i,b in enumerate((36.5,37)): k('Lược chải rẹt rẹt',luoc(9+i*2,.20),b,.36,(-.3,.3)[i])
k('Lông xù bung ra',nl((0,loxo(300,.3,20)),(0,buphoi(.12))),36.02,.42); k('Vuốt lông bóng loáng',nl((0,vut(.14,900,8000)),(.12,tone(2637,.3,12,(1,.3)))),37.5,.4)
k('Xoay thay áo',nl((0,vut(.42,400,7000)),(0,.35*sao(400,1700,.42))),38.05,.6); k('Áo GOAT bung nếp',nl((0,vo8()),(0,phich(.9))),39,.6); k('Đổi đồ lấp lánh',nl(*[(.04*i,tone(hz(84+[0,4,7,12,16][i]),.25,12,(1,.2))) for i in range(5)]),39.05,.14)
k('Dây chuyền rơi vào cổ',nl((0,sao(1800,900,.24)*.5),(.25,day_(.5))),40.5,.46); k('Chuông cổ kêu keng',tone(hz(96),.6,6,(1,.4,.2)),41.02,.22)
k('Nhún rồi nhảy vào giày',nl((0,loxo(180,.25,16)),(.05,sao(300,900,.3)*.4)),42.45,.42); k('Hai chiếc giày ngoạm chân',nl((0,moc(170)),(0,phich(1.1)),(.05,moc(210)*.6)),43.5,.7)
k('Ba lô bay tới',vut(.35,250,5000),44.3,.5,.4); k('Ba lô đập vào lưng',nl((0,phich(1.4)),(0,moc(120)*.6)),45,.75); k('Kéo khóa ba lô',khoa(.26),45.4,.34)
for b in(48,49,50,51): k('Cả phòng giậm một nhịp',nl((0,phich(1.1)),(0,.5*moc(140))),b,.38)
k('Bé Dê hú theo nhạc',be(523,.32,8),49.5,.24); k('Bé Dê hú theo nhạc',be(587,.32,8),51.5,.24)
for b in(52.5,53,53.5,54): k('Giày bước ra cửa',nl((0,go_(700)),(0,phich(.5))),b,.32)
k('Tay nắm cửa sáng lên',nl((0,tone(hz(91),1.0,3.5,(1,.4,.2))),(.12,tone(hz(98),.9,4,(1,.3))),(.05,thuy()*.3)),NAM,.26,.3)
# ---------- CHỦ NHẬT
k('Đĩa nhạc rê đứt',nl((0,dia(.34,1.5)*1.2),(.30,cao(rit(1700,300,.22),-5)*.7),(.52,nut(260))),LICH-.05,.95); k('Chớp mắt',nl((0,tone(1450,.05,60)),(.0,.3*on(.02,120,2000,9000))),NHINMAY-.4,.18)
x=loc(rng.standard_normal(int(6*B*R)),90,700); x*=np.minimum(1,np.arange(len(x))/R/.2)*np.minimum(1,(len(x)-np.arange(len(x)))/R/.3); k('Phòng im phăng phắc',E8(x),LICH+1.2,.02); k('Chim ngoài cửa sổ',nl((0,slide(3100,3900,.08,12)),(.13,slide(3500,4300,.07,12))),61.1,.05,-.6)
k('Ba lô rơi cái bịch',nl((0,phich(1.6)),(0,moc(95)),(.03,.4*day_(.3))),BICH,.95); add(kick(42,6),BICH,.8,0,'trong'); k('Gà lỡ miệng',ga(65,.09,.8),63.1,.22,-.4)
# ---------- rón rén về chỗ: câu nhạc cũ, gảy rất khẽ, chậm gấp đôi
for r,m in CAU[0]: add(pizz(hz(m-12)),float(Wn(66+r)),.36,.1,'nhac')
for i,(b,n,s,p) in enumerate(((64.75,'Dép nhón chân',phich(.35),-.3),(65.5,'Dép nhón chân',phich(.35),-.2),(66.25,'Ngăn tủ khép khẽ',ngan_vo(-4)*.6,.3),(67,'Đèn cúi đầu',cat(rit(900,500,.14),400,4000)*.6,.4),(67.75,'Gà nuốt tiếng',ga(57,.06,.9)*.5,-.4))): k(n,s,b,.36,p)
for i in range(9): k('Đồng hồ tự vặn kim',go_(1500-60*i),VAN+i*.16,.17,.35)
k('Mồ hôi nhỏ giọt',nl((0,sao(1500,800,.07)),(.09,nut(1500)*.5)),66.8,.22,.35); k('Đồng hồ huýt sáo giả vờ',nl((0,miu(79,.16)),(.22,miu(77,.16)),(.44,miu(76,.3))),68.6,.10,.3)
# ---------- đổ vào giường, hộp nhạc ru
k('Thở dài',tho(.5,1),69.6,.25,-.1); k('Đổ kềnh ra',sao(700,240,.6),NGA-1.25,.16); k('Đổ vào giường',nl((0,phich(1.5)),(.02,loxo(95,.7,8)*.7)),NGA,.8); add(kick(42,6),NGA,.6,0,'trong')
for i,b in enumerate(CHUI): k('Từng món chui vào chăn',nl((0,phich(.6)),(.02,sao(380+70*i,520+90*i,.1)*.4)),b,.36,(-1)**i*.3)
for i,(r,m) in enumerate(((72.5,72),(73.5,72),(74,74),(75,72),(75.5,69),(76.5,65),(77,67),(78,69))): add(hop_(m+12,1.6),r,.20,.12,'nhac'); add(hop_(m,1.6),r,.07,-.2,'nhac')
for b,m in((72.5,53),(74.5,50),(76.5,46),(78.2,48)): add(phim(m,1.8),b,.10,0,'nhac')
for b in(74.8,76.8,78.5): k('Cả bọn thở cùng nhịp',tho(.55),b,.13); add(tho(.6,1),b+1.0,.11)
for i,b in enumerate((76.2,76.7,77.2,77.7,78.2)): k('Nhảy về chỗ trong mơ',nl((0,sao(600+110*i,900+150*i,.12)*.5),(.12,tone(hz(84+[0,2,4,7,9][i]),.25,14,(1,.2)))),b,.13,(i-2)*.25)
k('Kim nhích tới 6:00',nl((0,go_(1300)),(.02,tone(2100,.05,70,(1,.5)))),79.2,.34,.2); k('Búa chuông lấy đà',hut(.18),79.6,.28,.2)
# ---------- trộn
d=np.ones(NN)
for b0 in den: i=int(T(b0)*B*R); m=int(.24*R); d[i:i+m]=np.minimum(d[i:i+m],1-(.50 if tha(b0) else .25)*np.exp(-np.arange(m)/R*13))
BUS['nhac']*=d; BUS['tram']*=.25+.75*d
bt=Wn(np.arange(NN)/R/B)
# ban nhạc bị cắt thật: tắt hẳn đuôi vang ở nhịp 28 và 58
cat_=lambda b0,b1:np.interp(bt,[b0-.02,b0+.02,b1-.02,b1],[1,0,0,1]); 
for q in('nhac','tram','do_'): BUS[q]*=cat_(28,28.4)*cat_(58,58.6)
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),300,7000)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
kho=np.interp(bt,[0,27.9,28,31.9,32,57.9,58,63,64,NN],[1,1,.0,.0,1,1,.0,.0,1,1])                 # lúc im thì phòng khô rang
def tron_vang(x,s,w): v=vang(x,s,w)-x; return x+v*kho
y=tron_vang(BUS['nhac']*1.3,.8,.16)+BUS['tram']*.72+BUS['trong']*.80+tron_vang(BUS['do_']*1.4,.35,.12)+tron_vang(BUS['le']*.95,.45,.12)
y+=.25*np.stack([loc(np.tanh(3*c),170,900) for c in(BUS['tram']+BUS['trong']*.6)]); y+=.40*np.stack([loc(c,1400,9000) for c in y])
z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=np.stack([loc(c,22,14500) for c in z]).T; z/=np.percentile(np.abs(z),99.7); z=np.tanh(z*1.15); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())
if len(sys.argv)>3: open(sys.argv[3],'w').write('# Danh sách tiếng tập 5 "5 phút nữa"\n\n'+f'{len(SO)} kiểu tiếng, tự tổng hợp hết bằng code. Năm món đầu chính là ban nhạc.\n\n| # | Tiếng | Giây (tối đa 12 lần đầu) |\n|---|---|---|\n'+'\n'.join(f"| {i+1} | {n} | {', '.join('%.1f'%(x%D) for x in v[:12])}{' ...' if len(v)>12 else ''} |" for i,(n,v) in enumerate(SO.items()))+'\n')
print(len(SO),'kiểu tiếng')
# các bus riêng để soi cân bằng
if len(sys.argv)>4: np.savez(sys.argv[4],**{q:v.mean(0)[:N] for q,v in BUS.items()})
