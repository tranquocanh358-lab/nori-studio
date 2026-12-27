# python3 nhac-de-trasua.py su-kien.json ra.wav   Funk nảy 112,5 nhịp/phút, trầm tròn, bong bóng và tiếng nước; mốc lấy từ suKien, đuôi cuộn về đầu để lặp
import json,sys,wave; from tieng import *
P=json.load(open(sys.argv[1])); B=P['B']; D=P['dai']; Q=P['VONG']; N=int(round(R*D)); NN=N+3*R
ROT,DUNG,DAU,CAM,CUOP,HUP,KET,BAN,BAT=(P[k] for k in('ROT','DUNG','DAU','CAM','CUOP','HUP','KET','BAN','BAT')); BUS={k:np.zeros((2,NN)) for k in('nhac','bass','kick','sfx','ong')}
def add(s,b,g=1,pan=0,bus='sfx'):
    b=b%Q; i=int(b*B*R); s=s[:max(0,NN-i)]*g; q=BUS[bus]; q[0,i:i+len(s)]+=s*min(1,1-pan); q[1,i:i+len(s)]+=s*min(1,1+pan)
hz=lambda m:440*2**((m-69)/12)
pan=lambda x:float(np.clip(x/5,-.6,.6))
def phong(f,d=.16,v=1): t=tt(d); p=2*np.pi*np.cumsum(f*(1+.9*(t/d)**1.5))/R; return (np.sin(p)+.18*np.sin(2*p))*env(d,.002,20)*v                    # bong bóng: cao độ vọt lên
def nuoc(d=.35,f=700,seed=1): # nước bắn: ồn mềm cộng nhiều bong bóng nhỏ
    r=np.random.default_rng(seed); o=on(d,9,350,5200)*.5; o=np.r_[o,np.zeros(int(.2*R))]
    for _ in range(9): s=phong(f*(.6+1.6*r.random()),.05+.05*r.random(),.35); i=int(r.random()*d*.8*R); o[i:i+len(s)]+=s
    return o
def tru(f,d=.9): t=tt(d); return np.tanh(1.5*(np.sin(2*np.pi*(f*t+f*.035*(1-np.exp(-t*30))))+.28*np.sin(4*np.pi*f*t)*np.exp(-t*9)))*np.exp(-t*2.2)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.03)  # trầm tròn
def cla(m,d=.16,w=1): # đàn gảy kiểu clavinet, miệng wah
    f=hz(m); t=tt(d); x=np.tanh(3*np.sin(2*np.pi*f*t+1.6*np.exp(-t*30)*np.sin(6*np.pi*f*t))); return loc(x,260,1500+1500*w)*env(d,.002,11)
def ken(ms,d=.3): # kèn ngắn
    t=tt(d); x=sum(2*((hz(m)*(1-.03*np.exp(-t*40))*t+k*.013)%1)-1 for m in ms for k in(0,1)); return loc(x,180,3400)*np.minimum(1,t/.02)*np.exp(-t*3)*np.minimum(1,(d-t)/.05)
def thoi(m,d=.3): # tiếng huýt cổ chai
    f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t*(1)+.12*np.sin(2*np.pi*5.5*t))+.12*np.sin(4*np.pi*f*t))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.06)+.05*loc(rng.standard_normal(len(t)),f*.8,f*1.3)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
def hat(o=0): return on(.2 if o else .03,16 if o else 120,8000)
def vo(): return tron(on(.15,22,1100,9000)*.9,*[np.r_[np.zeros(int(R*.012*k)),on(.03,110,1000,7000)]*.55 for k in(1,2)])
def tom(f): return tron(slide(f*1.9,f*.9,.26,11,(1,.25)),.2*on(.02,150,500,3000))
def beee(f=430,d=.62):
    t=tt(d); g=f*(1-.12*t/d)*(1+.035*np.sin(2*np.pi*10.5*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900)))
    return y*(.55+.45*np.sin(2*np.pi*10.5*t+1))*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.12)
def bung(f=150,d=.3): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*16)+.16*np.sin(2*np.pi*17*t)*np.exp(-t*5)))/R)*env(d,.004,9)
def hut(d=.24): # rột: hơi hút rung, cao dần
    t=tt(d); k=t/d; x=rng.standard_normal(len(t)); return (loc(x,500,1600)*(1-k)+loc(x,1400,4200)*k)*(.55+.45*np.sign(np.sin(2*np.pi*(26*t+40*t*t))))*k**1.2*np.minimum(1,(d-t)/.008)
# Rê dorian: Dm7 | G9 | Dm7 | Bbmaj7 A7
CH=[(38,[60,65,69,72]),(43,[59,65,69,74]),(38,[60,65,69,76]),(34,[62,65,69,72])]; GIAI=[62,65,67,69,72,74,77,79]
def nhip(b): return CH[int((b//4)%4)]
im=lambda b:b<ROT+4 or CAM<=b<44 or 51.9<=b<BAT-.05 or KET<=b<BAN or b>=85
# ---- Bé Dê đáp lên trân châu: trống trầm theo cỡ viên, thêm một nốt bong bóng
MEL=[0,3,2,4,5,3,4,1,2,4,6,5,7,5,4,3]; n=0
for c in P['roi']:
    b=c['b']; p=pan(c['x'])
    if b in(ROT,DUNG): continue
    f=hz(GIAI[MEL[n%16]]); n+=1; w=min(1,c['v']/8); add(tom(118/c['r']),b,.62+.3*w,p*.5); add(phong(f*2,.17),b,.4,p); add(fm(f*2,.5,8,2,1.2,14),b,.15,p); add(on(.05,60,300,2400),b,.14,p)
    if w>.9: add(nuoc(.4,600,n),b,.4,p); add(kick(44,6),b,.7)
for k,c in enumerate(P['nay']): f=hz(GIAI[(k*3+int(c['b']))%8]+12)*(1+.03*np.sin(k*2.3)); add(phong(f,.12),c['b'],.2,pan(c['x'])); add(bop(.6,230/c['r']),c['b'],.16,pan(c['x']))
sa=[c for c in P['cham'] if c['k']=='san']
for k,c in enumerate(sorted(sa,key=lambda c:-c['v'])[:26]): add(bop(1,150+4*((k*37)%10)),c['b'],.07+.012*min(c['v'],20),pan(c['x'])); add(phong(300+30*(k%7),.1),c['b'],.12,pan(c['x']))
# ---- dàn nhạc
for q in range(Q*4):
    b=q/4; bar=int(b//4); r=b%4; sw=.045 if q%2 else 0
    if im(b): continue
    trong_ong=BAT-.05<=b<KET; hut_=44<=b<51.9; no=24<=b<CAM or BAN<=b<85; bu='ong' if trong_ong else None; lo,ch=nhip(b); xiec=16<=b<22.7
    if 22.7<=b<24: continue
    if r in(0,2) or(r==1.75 and bar%2 and not hut_) or(r==3.5 and no): add(kick(47,8),b+sw,.95,0,bu or 'kick')
    if r in(1,3) and b>=8: add(vo(),b,.4 if no else .3,.05,bu or 'sfx'); add(snare(),b,.13,0,bu or 'sfx')
    if q%2==0 or no: add(hat(),b+sw,(.05,.045,.10,.045)[q%4],.25,bu or 'sfx')
    if r%1==.5 and no: add(hat(1),b,.055,-.2,bu or 'sfx')
    g={0:(0,.9),.75:(0,.3),1.5:(12,.35),1.75:(10,.3),2.5:(7,.5),3.25:(10,.35),3.5:(12,.35)}.get(r)
    if hut_: g={0:(0,.5),1:(0,.5),2:(3,.5),3:(5,.5)}.get(r)
    if g: add(tru(hz(lo+g[0]),g[1]),b+sw,.5 if r else .58,0,bu or 'bass')
    if not hut_ and r in((.5,1.25,1.75,2.75,3.5) if bar%2 else (.5,1.5,2.25,2.75,3.75)):
        for j,m in enumerate(ch[:3]): add(cla(m,.15,(np.sin(b*1.57)+1)/2),b+sw,.055 if b<24 else .07,.35-.3*j,bu or 'nhac')
    if xiec and r%1==.5: add(phong(hz(ch[int(b)%4]+12),.1),b,.1,.4*(-1)**int(b),'nhac')
    if no and r==0 and bar%2==0:
        for o in(0,.75): add(ken(ch,.2 if o==0 else .32),b+o,.055,(-.15,.15)[o>0],'nhac')
# câu huýt cổ chai ở đoạn vui (24-40) và sau cú bắn
CAU=[(0,74,.5),(.75,77,.25),(1.5,79,.5),(2.5,77,.25),(3,74,.5),(4.5,72,.25),(5,74,.75),(6.5,69,.5),(8,74,.5),(8.75,77,.25),(9.5,81,.5),(10.5,79,.25),(11,77,.5),(12.5,79,.25),(13,77,.25),(13.5,74,.75)]
for b0,g in((24,.13),(BAN+.0,.15)):
    for b,m,d in CAU:
        if b0+b<(39 if b0==24 else 85): add(thoi(m,d*B*1.5),b0+b,g,.12,'nhac')
# ---- mở đầu: rơi, bẹp, hai viên vào đầu
L=(ROT+4)*B; t=tt(L); gio=loc(rng.standard_normal(len(t)),300,2600)*(t/L)**1.6*np.minimum(1,(L-t)/.012); add(gio/np.abs(gio).max(),Q-4,.36)
L2=(ROT+2.5)*B; t=tt(L2); s=np.sin(2*np.pi*np.cumsum(1500*(330/1500)**(t/L2)*(1+.012*np.sin(2*np.pi*6*t)))/R)*np.minimum(1,t/.3)*np.minimum(1,(L2-t)/.02); add(s,Q-2.5,.075)
add(thoi(74,.3),Q-1.2,.09); add(thoi(77,.3),Q-.6,.09); add(fm(1318,.4,9,1.5,1.2,10),0,.09); add(beee(640,.62),.62,.5)
for i in range(7): add(phong(700+130*(i%4),.09),Q-3+i*.47,.14,.5*np.sin(i*2.3))
add(kick(38,4),ROT,1.0); add(bung(80,.8),ROT,.7); add(nuoc(.7,420,3),ROT,.95); add(on(.25,14,150,1400),ROT,.4)
add(slide(180,620,.3,5),ROT+.45,.28); add(vut(.5,300,4000),ROT+.5,.25); add(tom(96),DUNG,.9); add(nuoc(.4,600,4),DUNG,.5); add(kick(44,6),DUNG,.7)
for i,c in enumerate(c for c in P['cham'] if c['k']=='dau'): add(bop(1,(430,360)[i%2]),c['b'],.75); add(bung((330,280)[i%2],.35),c['b'],.42); add(beee((700,640)[i%2],.18),c['b']+.12,.22)
add(fm(1318,.5,8,1.5,1.2,10),6.7,.1); 
for j in range(4): add(tom((150,130,112,96)[j]),7+j*.25,.4+.1*j,(-.3,.3)[j%2])
# ---- chạy trên viên to: chân lạch bạch, suýt té, bắt lại
a,z=P['lan']
for q in range(int((z-a)*2)):
    b=a+q/2
    if b<21.5: add(bop(.6,300+25*(q%4)),b,.17,(-.2,.2)[q%2])
for q in range(9): add(bop(.6,330+30*q),21.6+q*.13,.16+.01*q,(-.25,.25)[q%2])
add(slide(500,1150,.5,1.5),21.7,.13); add(beee(590,.35),22.0,.26); add(vut(.55,300,6000),22.9,.42)
for j in range(5): add(tom(90+14*j),23+j*.2,.35+.08*j)
# ---- đường đen đổ xuống, viên đội đầu
add(slide(700,130,.42,3),23.25,.2); add(kick(40,4.5),24,.9); add(nuoc(.9,300,8),24,.6); w=loc(rng.standard_normal(int(R*4*B)),250,1500); add(w*np.sin(np.pi*np.linspace(0,1,len(w)))**.7,24,.09)
add(vut(.45,400,5000),DAU-1,.3); add(slide(420,1250,.4,3),DAU-.95,.13); add(bop(1,380),DAU,.55); add(fm(1760,.6,7,2,1.4,9),DAU,.16); add(fm(2217,.6,7,2,1.2,9),DAU+.25,.12)
# ---- ống cắm xuống
L=1.5*B; t=tt(L); add(np.sin(2*np.pi*np.cumsum(1900*(260/1900)**(t/L))/R)*(t/L)**.7,CAM-1.5,.17); add(vut(.7,300,3500),CAM-1.25,.6)
add(kick(34,3),CAM,1.25); add(on(.5,8,60,900),CAM,.55); add(nuoc(1,380,11),CAM,.95); add(tone(311,1.1,4.5,(1,.5,.3,.2)),CAM,.2); add(beee(700,.4),CAM+.35,.34)
for b in(41.6,42.6,43.1,43.5): add(kick(50,12),b,.4); 
add(hut(.5)*1.0,43.1,.16)
# ---- hút từng viên
for k,c in enumerate(P['hut']):
    b=c['b']; f=hz([62,62,65,67,69,72,69,72,74,77,79,81,86][k]); x=pan(-1.85) if k<12 else .15
    add(hut(.2 if k>4 else .3),b-(.2 if k>4 else .3)/B,.34,x); add(phong(f,.2),b,.85,x); add(tom(130/c['r']),b,.6,x); add(phong(f*2,.12),b+.12,.22,x); add(slide(300,1500,.42,5),b+.1,.13,x*.5); add(loc(on(.05,50,300,3000),200,3000),b,.25,x)
# ống mò tới đầu: tiếng nhựa cọ, rồi im
for b,f in((52.1,330),(52.8,420),(53.5,300)): t=tt(.34); add(loc(np.tanh(3*np.sin(2*np.pi*np.cumsum(f*(1+.5*t/.34+.04*np.sin(2*np.pi*31*t)))/R)),300,3000)*np.sin(np.pi*t/.34),b,.12,.1)
add(fm(1046,.05,70,1.5,1),56.12,.1); add(phong(900,.09),55.98,.3,.1); add(phong(1300,.07),56.06,.16,.1)          # chớp mắt, giọt rơi
add(loc(rng.standard_normal(int(2.6*B*R)),2500,9000)*(rng.random(int(2.6*B*R))>.9985)*4,54.6,.05)
# ---- húp
L=(BAT-HUP)*B; t=tt(L); x=rng.standard_normal(len(t)); y=loc(x,350,1500)*(.5+.5*np.sign(np.sin(2*np.pi*(19*t+16*t*t)))); add(y*np.minimum(1,t/.03)*np.linspace(.6,1,len(t)),HUP,.6); add(slide(130,420,L,.3,(1,.4)),HUP,.3); add(beee(640,.6),HUP+.15,.45); add(kick(44,6),HUP,.6)

for j,b in enumerate((HUP+.4,HUP+1.3)): t=tt(.32); add(loc(np.tanh(3*np.sin(2*np.pi*np.cumsum((210+70*j)*(1+.5*t/.32+.05*np.sin(2*np.pi*27*t)))/R)),250,2800)*np.sin(np.pi*t/.32)**.7,b-.35,.2)
add(phong(210,.3),BAT,1.0); add(kick(40,5),BAT,.9); L=(KET-BAT)*B; t=tt(L); k=t/L; w=rng.standard_normal(len(t)); y=loc(w,400,1500)*(.6+.4*np.sin(2*np.pi*(1.1*t+.12*t*t)))+loc(w,1800,5000)*k*.7; add(y*np.minimum(1,t/.1)*np.minimum(1,(L-t)/.02),BAT,.2)
for i,b in enumerate((60.2,63.1,66,68.6)): add(beee(560+50*i,.5),b,.24,(-.3,.3)[i%2])
for i in range(28): b=BAT+.2+(1-(1-i/28)**1.2)*(KET-BAT-.5); add(phong(260+46*i,.1),b,.2,.4*np.sin(i))
# ---- kẹt, dồn, im, BỤP
add(bung(120,.6),KET,.9); add(kick(42,5),KET,.95); add(on(.12,30,200,2500),KET,.4)
for j in range(5): add(bop(1,240+30*j),KET+.12+j*.09,.3-.04*j,.3)
for i,b in enumerate((72,73,74,75)):
    add(kick(50+5*i,8),b,.8); t=tt(.45); f=190*(1.19**i); add(loc(np.tanh(3*np.sin(2*np.pi*np.cumsum(f*(1+.35*(t/.45)**2+.06*np.sin(2*np.pi*23*t)))/R)),200,2600)*np.sin(np.pi*np.minimum(1,t/.45))**.6,b,.2+.03*i); add(bop(1,300+60*i),b,.3)
for q in range(28): b=72+q/8; add(on(.05,45,700,6000),b,.03+.0065*q); 
L=3.4*B; t=tt(L); add(np.sin(2*np.pi*np.cumsum(90*(4.2)**(t/L)*(1+.02*np.sin(2*np.pi*13*t)))/R)*(t/L)**1.3*np.minimum(1,(L-t)/.02),72,.22)
add(phong(150,.34),BAN,1.3); add(kick(36,3),BAN,1.3); add(on(.6,6,300,9000),BAN,.6); add(nuoc(1.2,520,21),BAN+.05,.9); add(on(1.6,2.8,4000,14000),BAN,.16); add(ken([50,57,62,65,69,72,76],.9),BAN,.10); add(vut(.9,400,7000),BAN+.05,.5); add(beee(560,.8),BAN+.45,.36)
for i in range(18): add(phong(330+rng.random()*700,.12),BAN+.12+i*.13,.26,.5*np.sin(i*2.1))
for j,m in enumerate((74,77,81,84,86,89)): add(fm(hz(m),.6,6,3,.8),BAN+3.4+j*.25,.1,.5*np.sin(j))
# ---- né trống, tiếng trong ống bị nghẹt, vang, cuộn đuôi
d=np.ones(NN)
for q in range(Q):
    if not im(q) and q%2==0: i=int(q*B*R); m=int(.22*R); d[i:i+m]=np.minimum(d[i:i+m],1-.5*np.exp(-np.arange(m)/R*15))
BUS['bass']*=d; BUS['nhac']*=.4+.6*d
def vang(x,s,w):
    n=int(R*s); m=1<<int(np.ceil(np.log2(NN+n))); o=x.copy()
    for c in(0,1): r=loc(rng.standard_normal(n),300,6500)*np.exp(-np.arange(n)/R*(6.9/s)); r/=np.sqrt((r**2).sum()); o[c]+=w*np.fft.irfft(np.fft.rfft(x[c],m)*np.fft.rfft(r,m),m)[:NN]
    return o
o=BUS['ong']; mo=np.clip((np.arange(NN)/R/B-BAT)/(KET-BAT),0,1)**2; tr=np.stack([loc(c,40,650) for c in o]); BUS['ong']=vang(tr*(1-mo)*1.25+o*mo,.5,.35)
y=vang(BUS['nhac'],1.0,.18)+BUS['bass']+BUS['kick']*.9+vang(BUS['sfx'],.7,.13)+BUS['ong']; z=y[:,:N].copy(); z[:,:NN-N]+=y[:,N:]; z=z.T; z/=np.percentile(np.abs(z),99.9); z=np.tanh(z*.95); z*=.7/np.abs(z).max()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z*32767).astype('<i2').tobytes())

# python3 nhac-de-trasua.py su-kien.json a.wav b.wav   chuẩn độ to trên bản đã đệm hai đầu, rồi cắt: bộ chặn đỉnh không để lại khe ở mối nối
if len(sys.argv)>3:
    import os,subprocess
    D=48000; q=(z*32767).astype('<i2'); t1,t2=sys.argv[3]+'.dem.wav',sys.argv[3]+'.to.wav'
    w=wave.open(t1,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.concatenate([q[-D:],q,q[:D]]).tobytes()); w.close()
    subprocess.run(['sh',os.path.join(os.path.dirname(os.path.abspath(__file__)),'am.sh'),t1,t2],check=True)
    w=wave.open(t2); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2); tre=96
    w=wave.open(sys.argv[3],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes(x[D+tre:D+tre+len(q)].tobytes()); w.close(); os.remove(t1); os.remove(t2)
