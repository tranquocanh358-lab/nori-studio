# Nhạc học bài tự soạn, 60 phút không lặp: python3 nhac-hoc-bai.py <ra.wav> [chỉ số bài để nghe thử]
# Mỗi bài một giọng, một nhịp, một vòng hợp âm, một mô-típ riêng. Tiếng đàn: FluidR3 GM (giấy phép MIT, apt: fluid-soundfont-gm).
# Giờ học 0-25 và 30-55 phút: êm, thưa. Giờ nghỉ 25-30 và 55-60: sáng hơn, có nhịp. Nền mưa ngoài cửa sổ. Chuông ở mốc đổi giờ.
import sys,struct,subprocess,os,tempfile
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from concurrent.futures import ThreadPoolExecutor
SR=44100;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
# hợp âm: bậc -> các nốt tính từ chủ âm (nửa cung), đã xếp giọng giữa đàn
HA={'I9':[0,4,7,11,14],'ii9':[2,5,9,12,16],'iii7':[4,7,11,14],'IV9':[5,9,12,16,19],'V13':[7,11,17,21],'vi9':[9,12,16,19,23],'iv6':[5,8,12,14],'bVII9':[10,14,17,20,24],'VI7':[9,13,16,19],'I6':[0,4,7,9,14],'IVm':[5,9,12,16],'V9s':[7,12,14,17,21],'II9':[2,6,9,12,16]}
VONG=[['ii9','V13','I9','vi9'],['IV9','iii7','ii9','I9'],['I9','vi9','ii9','V9s'],['IV9','iv6','I9','VI7'],['vi9','IV9','I9','V9s'],['ii9','iii7','IV9','bVII9'],['I6','iii7','IV9','iv6'],['IV9','V13','iii7','vi9'],['I9','II9','IV9','iv6'],['vi9','ii9','V13','I6']]
GAM=[0,2,4,7,9]   # năm cung, không chỏi
NE={'iv6':{9:8,4:5},'VI7':{0:1},'bVII9':{4:5},'II9':{7:6}}   # nốt hát phải né để không chỏi với hợp âm mượn
CHINH=[4,5,0,11,24,46,8,73]  # Rhodes, FM, piano, vibraphone, guitar dây nylon, harp, celesta, sáo

def midi(bai):
    """trả về danh sách sự kiện (giây, kênh, nốt, lực, dài) và độ dài"""
    r=np.random.default_rng(1000+bai['so']);ev=[];b=60/bai['bpm'];bar=4*b;G=bai['giong'];V1=VONG[bai['vong']];V2_=VONG[(bai['vong']+3+bai['so']%3)%len(VONG)];sw=bai['sw'];nghi=bai['nghi']
    def t_(o,ph):  # ô nhịp, phách (0..4), lệch đảo và hơi trễ tay
        ph8=ph*2;le=abs(ph8-round(ph8))<1e-6 and int(round(ph8))%2==1;return o*bar+(ph+(sw if le else 0))*b
    n=int(round(bai['dai']/bar));n-=n%4
    # mô-típ hai ô, biến tấu dần: danh sách (phách, bậc năm cung, dài)
    def motip():
        m=[];ph=float(r.choice([0,.5,1]));bac=int(r.integers(2,6))
        while ph<7:
            m.append([ph,bac,float(r.choice([.5,1,1,1.5,2]))]);ph+=float(r.choice([.5,1,1,1.5,2,2.5]));bac=int(np.clip(bac+r.choice([-2,-1,-1,1,1,2]),0,9))
        return m
    M1,M2=motip(),motip();cu=None
    for o in range(n):
        khoi=o//8;cau=khoi%4==2;v=(V2_ if cau else V1)[o%4];H=HA[v];goc=H[0];mo=o<4;ket=o>=n-4
        # bè đệm
        no=[G+12*5+x-(12 if x>12 else 0) for x in H[1:]];no=sorted(set(no))
        if cu is not None:   # dời quãng tám cho tay khỏi nhảy
            no=[x+12 if x<cu-9 else x-12 if x>cu+10 else x for x in no];no=sorted(set(no))
        cu=float(np.mean(no));kieu=(khoi+bai['so'])%3
        da=[(0,3.6)] if mo or ket else [[(0,1.8),(2.5,1.4)],[(0,1.4),(1.5,.9),(3,.9)],[(0,3.4)]][kieu]
        for j,(ph,d) in enumerate(da):
            for i,x in enumerate(no):ev.append((t_(o,ph)+.014*i+r.normal(0,.006),0,x,int(np.clip(r.normal(50 if j==0 else 40,4),25,70)),d*b))
        if kieu==2 and not mo and not ket:   # rải hợp âm
            for i,ph in enumerate([1,1.5,2,2.5,3,3.5]):ev.append((t_(o,ph)+r.normal(0,.008),0,no[i%len(no)]+(12 if i>=len(no) else 0),int(r.normal(34,4)),.9*b))
        # bass
        if not mo:
            g=G+12*3+goc;g-=12 if g>G+12*3+8 else 0;g+=12 if g<31 else 0
            ev.append((t_(o,0)+.008,1,g,int(r.normal(66,4)),1.5*b))
            if r.random()<.75:ev.append((t_(o,2.5),1,g+(7 if r.random()<.6 else 12 if g<40 else 0),int(r.normal(54,4)),1.0*b))
            if r.random()<.25:ev.append((t_(o,3.5),1,g+r.choice([-1,2,5]).item(),int(r.normal(46,3)),.45*b))
        # giai điệu: vào sau 8 ô, cứ hai ô hát thì hai ô nghỉ, đoạn cầu đổi mô-típ
        hat=o>=8 and not ket and (o%4<2) and (khoi%4!=3 or nghi)
        if hat:
            M=M2 if cau else M1
            for ph,bac,d in M:
                if int(ph//4)!=o%2 or r.random()<.14:continue
                bb=int(np.clip(bac+(r.choice([-1,1]) if r.random()<.16 else 0),0,9));x=G+12*6+NE.get(v,{}).get(GAM[bb%5],GAM[bb%5])+12*(bb//5)
                while x>86:x-=12
                ev.append((t_(o,ph%4)+r.normal(.012,.009),2,x,int(np.clip(r.normal(60 if nghi else 52,6),30,80)),d*b))
        # dàn dây lót rất nhỏ
        if khoi%2==1 and o%4==0 and not ket:
            for x in no[:3]:ev.append((t_(o,0),3,x,26,bar*3.9))
        # trống
        if not mo and not ket and (khoi>0):
            lot=o%8==7
            K=[0,2.5] if (o+bai['so'])%2 else [0,1.5,2.5]
            for ph in K:ev.append((t_(o,ph)+.004,9,36,int(r.normal(62,3)),.2))
            for ph in [1,3]:ev.append((t_(o,ph)+.012,9,37 if not nghi else 40,int(r.normal(44 if not nghi else 52,3)),.2))
            for i in range(8):
                if r.random()<.90:ev.append((t_(o,i*.5)+r.normal(0,.004),9,42,int(r.normal(34 if i%2==0 else 24,3)),.1))
            if lot:ev.append((t_(o,3.5),9,46,30,.3))
    return ev,n*bar

def vlq(n):
    o=[n&127];n>>=7
    while n:o.append(n&127|128);n>>=7
    return bytes(o[::-1])
def ghi(ev,bai,f):
    K=960;M=[]
    for k,ct in [(0,bai['dem']),(1,bai['bas']),(2,bai['hat']),(3,49)]:M.append((0,0,bytes([0xC0|k,ct])))
    for k,vl,pa,rv,ch in [(0,92,54,52,40),(1,92,64,10,0),(2,84,76,70,30),(3,52,64,80,40),(9,80,66,24,0)]:
        for cc,x in((7,vl),(10,pa),(91,rv),(93,ch)):M.append((0,0,bytes([0xB0|k,cc,x])))
    for t,k,n,v,d in ev:
        a=max(0,int(t*K));M.append((a,2,bytes([0x90|k,int(np.clip(n,12,108)),int(np.clip(v,8,110))])));M.append((a+max(8,int(d*K)),1,bytes([0x80|k,int(np.clip(n,12,108)),0])))
    M.sort(key=lambda x:(x[0],x[1]));s=b'\0\xff\x51\x03'+(1000000).to_bytes(3,'big');p=0
    for t,_,x in M:s+=vlq(t-p)+x;p=t
    s+=vlq(K*2)+b'\xff\x2f\0';open(f,'wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,K)+b'MTrk'+struct.pack('>I',len(s))+s)

def loc(x,f,k,n=2):return sosfilt(butter(n,f,k,fs=SR,output='sos'),x,axis=0)
def choi(bai):
    ev,dai=midi(bai)
    with tempfile.TemporaryDirectory() as d:
        ghi(ev,bai,d+'/a.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.55','-r',str(SR),'-F',d+'/a.wav','-T','wav',SF,d+'/a.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        raw=open(d+'/a.wav','rb').read();i=raw.index(b'data')+8;x=np.frombuffer(raw[i:i+(len(raw)-i)//4*4],'<i2').reshape(-1,2).astype(np.float32)/32768
    n=int((dai+3)*SR);x=np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n]
    # băng cũ: méo cao độ rất nhẹ, bớt chói, ấm phần trầm
    t=np.arange(n)/SR;le=(.0011*np.sin(2*np.pi*.55*t+bai['so'])+.00022*np.sin(2*np.pi*5.3*t))*SR;q=np.clip(np.arange(n)+le,0,n-1);x=np.stack([np.interp(q,np.arange(n),x[:,c]) for c in(0,1)],1)
    x=loc(x,7200 if bai['nghi'] else 5200,'low');x=loc(x,38,'high');x=np.tanh(x*1.7)/1.7
    am=np.sqrt(np.mean(x**2));x*=.075/am
    k=int(1.2*SR);x[:k]*=np.linspace(0,1,k)[:,None]**1.5;k=int(4*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**1.5
    return x.astype(np.float32)

def danhsach():
    """xếp bài cho vừa khít từng đoạn giờ"""
    L=[];so=0
    for dau,cuoi,nghi in((4,1500,0),(1500,1800,1),(1804,3300,0),(3300,3598,1)):
        con=cuoi-dau;m=max(1,round(con/(150 if nghi else 187)));t=dau
        for i in range(m):
            r=np.random.default_rng(77+so);bpm=float(r.integers(68,79) if not nghi else r.integers(84,93));D=(cuoi-t)/(m-i);bar=240/bpm
            n=max(16,int((D-1)/bar));n-=n%4;
            bpm=240*n/max(1,(D-1)) if abs(240*n/max(1,(D-1))-bpm)<9 else bpm
            L.append(dict(so=so,bat=t,dai=n*240/bpm,bpm=bpm,giong=[0,5,10,3,8,1,7,2,9,4,6,11][so%12]-(12 if so%12 in(2,8) else 0)*0,vong=(so*3+1)%len(VONG),sw=.10 if not nghi else .13,nghi=nghi,dem=[4,5,0,4,11,0][so%6],hat=CHINH[(so*5+2)%len(CHINH)],bas=[32,33,32,35][so%4]));
            if L[-1]['hat']==L[-1]['dem']:L[-1]['hat']=24
            t+=D;so+=1
    return L

def mua(n,r):
    def on(k):return r.standard_normal((k,2)).astype(np.float32)
    k=SR*47;x=on(k);a=loc(x,900,'low')*.7+loc(loc(x,1800,'high'),7500,'low')*.16
    for _ in range(2600):   # giọt lộp độp trên mái hiên
        i=r.integers(0,k-3000);f=r.uniform(900,3200);m=int(r.uniform(300,1400));t=np.arange(m)/SR;p=r.uniform(.2,.8);g=r.uniform(.02,.13)**1.2*np.sin(2*np.pi*f*t*(1+2*t))*np.exp(-t*r.uniform(150,420));a[i:i+m,0]+=g*(1-p);a[i:i+m,1]+=g*p
    h=SR*3;w=np.linspace(0,1,h)[:,None];a[:h]=a[:h]*np.sqrt(w)+a[-h:]*np.sqrt(1-w);a=a[:-h];a=np.tile(a,(n//len(a)+1,1))[:n]
    t=np.arange(n)/SR;return a*(.8+.2*np.sin(2*np.pi*t/97))[:,None].astype(np.float32)
def chuong(no,g=.16):
    n=int(4*SR);t=np.arange(n)/SR;x=np.zeros(n)
    for j,(f,d) in enumerate(no):
        i=int(d*SR);u=t[:n-i];x[i:]+=sum(a*np.sin(2*np.pi*f*h*u)*np.exp(-u*q) for h,a,q in((1,1,1.6),(2.0,.35,2.6),(2.76,.22,4),(5.4,.07,8)))*np.minimum(1,u/.004)
    return np.stack([x,x],1).astype(np.float32)*g

if __name__=='__main__':
    L=danhsach()
    if len(sys.argv)>2:L=[L[int(sys.argv[2])]];L[0]['bat']=0;N=int((L[0]['dai']+4)*SR)
    else:N=3600*SR
    for b in L:print('%2d %6.1f +%5.1fs %4.1f bpm giọng %2d vòng %d đệm %d hát %d'%(b['so'],b['bat'],b['dai'],b['bpm'],b['giong'],b['vong'],b['dem'],b['hat']))
    Y=mua(N,np.random.default_rng(5))*.040/.6
    with ThreadPoolExecutor(4) as ex:
        for b,x in zip(L,ex.map(choi,L)):i=int(b['bat']*SR);m=min(len(x),N-i);Y[i:i+m]+=x[:m]
    if len(sys.argv)<3:
        A=[(523.25,0),(659.25,.22),(783.99,.44)];B=A[::-1]
        for t,c in((.5,A),(1500,A+[(1046.5,.66)]),(1800,B),(3300,A+[(1046.5,.66),(1318.5,.88)])):
            x=chuong(c);i=int(t*SR);Y[i:i+len(x)]+=x
        # hút gọn nhạc quanh tiếng chuông đã có khoảng nghỉ giữa bài; hai đầu vào ra êm
        k=int(1.5*SR);Y[-k:]*=np.linspace(1,0,k)[:,None]
    import wave
    pk=np.abs(Y).max();Y=Y*min(1,.80/pk) if pk>.8 else Y
    w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(Y,-1,1)*32767).astype('<i2').tobytes());w.close();print('đỉnh',round(float(pk),3))
