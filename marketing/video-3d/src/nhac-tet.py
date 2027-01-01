#!/usr/bin/env python3
"""Nhạc Tết tự soạn, tự tổng hợp: trống lân, chập chõa, pháo, đàn tranh, sáo trúc, bass, kick. 120 nhịp/phút, giọng Sol ngũ cung.
  python3 nhac-tet.py mo-va-nhac.wav            đoạn mở 7,2 giây (trúng đòn ở 1,2) + 48 giây nhạc
  python3 nhac-tet.py --lap nhac-lap.wav        riêng 48 giây, nối vòng liền
Giai điệu mới, không lấy câu nào của bài có sẵn."""
import sys,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
R=48000;B=.5;rg=np.random.default_rng(27);LAP='--lap' in sys.argv;ra=sys.argv[-1]
L=48.0;MO=7.2
loc=lambda x,f,k,n=2:sosfilt(butter(n,f,k,fs=R,output='sos'),x)
t_=lambda d:np.arange(int(d*R))/R
hz=lambda m:440*2**((m-69)/12)
class Ban:  # dải tiếng, có thể nối vòng
    def __init__(s,d,vong):s.n=int(round(d*R));s.x=np.zeros((s.n,2));s.v=vong
    def dat(s,y,t,g=1,pan=0):
        i=int(round(t*R));y=y*g;st=np.stack([y*np.cos((pan+1)*np.pi/4),y*np.sin((pan+1)*np.pi/4)],1)*1.3
        if s.v:
            k=(np.arange(len(y))+i)%s.n;np.add.at(s.x,k,st)
        else:
            a=max(0,i);e=min(s.n,i+len(y))
            if e>a:s.x[a:e]+=st[a-i:e-i]
# ---- nhạc cụ
def tung(v=1,f=78,d=.75):   # trống lân: mặt da to, tiếng ấm, có cú dùi
    t=t_(d);p=2*np.pi*np.cumsum(f*(1+.75*np.exp(-t*34)))/R;y=np.sin(p)*np.exp(-t*6.5)+.45*np.sin(p*1.59+1)*np.exp(-t*12)+.28*np.sin(p*2.14)*np.exp(-t*17)
    y+=loc(rg.standard_normal(len(t)),[180,1700],'band')*np.exp(-t*55)*1.1;return np.tanh(y*1.5*v)*.8
def cac(v=1):   # gõ tang trống
    t=t_(.12);return (np.sin(2*np.pi*1120*t)*np.exp(-t*70)+.7*np.sin(2*np.pi*1730*t)*np.exp(-t*90)+.5*loc(rg.standard_normal(len(t)),2500,'high')*np.exp(-t*130))*.55*v
FR=np.array([411,587,845,1123,1487,1931,2417,3011,3673,4421,5333,6421,7690,9120])
def cheng(d=.9,v=1,tat=5.):   # chập chõa
    t=t_(d);y=sum(np.sin(2*np.pi*f*(1+.002*rg.standard_normal())*t+rg.random()*6)*np.exp(-t*(tat+i*.35)) for i,f in enumerate(FR))/5;y+=loc(rg.standard_normal(len(t)),3800,'high')*np.exp(-t*(tat+5))*.8;return loc(y,500,'high')*.30*v*np.minimum(1,t/.002)
def tranh(m,d=1.4,v=1,nhan=0,rung=0,sang=.55):   # đàn tranh: dây gảy, có nhấn (kéo cao độ) và rung
    f0=hz(m);n=int(d*R);os=4;N=int(round(R*os/f0-.45));e=rg.uniform(-1,1,N);e=np.convolve(e,np.ones(3)/3,'same')-np.roll(e,int(N*.13))*.6
    tong=n*os;y=np.empty(tong+N);y[:N]=e;tt=.9962 if m<79 else .9945
    k=N
    while k<tong+N:   # tính theo khối một chu kỳ
        a=y[k-N:k];b=np.concatenate(([y[k-N-1] if k>N else 0],a[:-1]));c=tt*(sang*a+(1-sang)*b);l=min(N,tong+N-k);y[k:k+l]=c[:l];k+=N
    y=y[N:];t=t_(d);gio=1+((2**(nhan/12)-1)*(1-np.exp(-np.maximum(0,t)*26)) if nhan else 0)+(rung*.0075*np.sin(2*np.pi*5.8*t)*np.clip((t-.16)*5,0,1))
    if nhan:gio=gio/2**(nhan/12)
    vt=np.cumsum(gio)*os;y=np.interp(vt,np.arange(len(y)),y,right=0);y*=np.exp(-t*1.5)*np.minimum(1,(d-t)/.03).clip(0,1);y+=loc(rg.standard_normal(len(t)),[1800,6000],'band')*np.exp(-t*160)*.35
    return loc(y,130,'high')*.62*v
def sao(m,d,v=1,tu=None):   # sáo trúc: hơi, rung, luyến từ nốt trước
    t=t_(d+.08);f=hz(m)*np.ones(len(t));
    if tu is not None:f=f*2**((tu-m)/12*np.exp(-t*38))
    rv=np.clip((t-.14)*5,0,1);f=f*(1+.0085*rv*np.sin(2*np.pi*5.4*t));p=2*np.pi*np.cumsum(f)/R;env=np.minimum(1,t/.035)*np.clip((d+.07-t)/.07,0,1)*(1+.10*rv*np.sin(2*np.pi*5.4*t))
    y=np.sin(p)+.34*np.sin(2*p+.4)+.16*np.sin(3*p)+.05*np.sin(4*p);y+=loc(rg.standard_normal(len(t)),[hz(m)*.9,min(9000,hz(m)*3.2)],'band')*(.30+.9*np.exp(-t*30));return y*env*.27*v
def kick(v=1):t=t_(.32);return np.tanh(np.sin(2*np.pi*np.cumsum(50+130*np.exp(-t*42))/R)*np.exp(-t*9)*2.0)*.78*v
def vo(v=1):   # vỗ tay
    t=t_(.22);n=loc(rg.standard_normal(len(t)),[900,5200],'band');e=sum(np.exp(-np.maximum(0,t-q)*(190 if q<.022 else 26))*(t>=q) for q in(0,.011,.022));return n*e*.42*v
def xao(v=1):t=t_(.06);return loc(rg.standard_normal(len(t)),7500,'high')*np.exp(-t*75)*.22*v
def bas(m,d,v=1):t=t_(d);p=2*np.pi*hz(m)*t;y=np.tanh((np.sin(p)+.5*np.sin(2*p)*np.exp(-t*7)+.22*np.sin(3*p)*np.exp(-t*11))*1.25);return y*np.exp(-t*2.2)*np.minimum(1,t/.004)*np.clip((d-t)/.02,0,1)*.42*v
def dem(ms,d,v=1):   # dây đệm ấm
    t=t_(d+.25);y=0
    for m in ms:
        for dt in(-.06,.0,.07):
            f=hz(m+dt);p=rg.random();saw=sum(np.sin(2*np.pi*f*k*t+p*k*6)/k for k in range(1,9));y=y+saw
    e=np.minimum(1,t/.10)*np.clip((d+.25-t)/.25,0,1);return loc(y,1900,'low')*e*.030*v
def phao(d=1.6,day=46,v=1):   # tràng pháo
    y=np.zeros(int((d+.3)*R))
    for q in np.sort(d*rg.random(day)**1.15):
        t=t_(.11);a=loc(rg.standard_normal(len(t)),[700+900*rg.random(),9000],'band')*np.exp(-t*(60+50*rg.random()))+np.sin(2*np.pi*(150+120*rg.random())*t)*np.exp(-t*70)*.7;i=int(q*R);y[i:i+len(a)]+=a*(.35+.65*rg.random())
    return y*.55*v
def vuot(len_=.5,tu=62,den=91,v=1,nguoc=0):   # vuốt dây đàn tranh
    ng=[m for m in range(tu,den) if m%12 in(7,9,11,2,4)];ng=ng[::-1] if nguoc else ng;y=np.zeros(int((len_+1.2)*R))
    for i,m in enumerate(ng):a=tranh(m,.9,.42+.3*i/len(ng));k=int((i/len(ng))**.85*len_*R);y[k:k+len(a)]+=a[:len(y)-k]
    return y*v
# ---- bài: 24 ô nhịp 4/4 = 48 giây. Sol ngũ cung: Sol La Si Rê Mi
G,A,Si,D,E=67,69,71,74,76
# (nốt, số phách, kiểu) kiểu: ''=thường, n=nhấn lên, r=rung, l=láy nhanh nốt trên
GG,AA,BB,DD=G+12,A+12,Si+12,D+12
def cau(*o):return [n for x in o for n in x]
# câu chính: lượn lên, đảo phách, chạy móc đơn và móc kép
m1=[(D,.5,''),(E,.25,''),(D,.25,''),(Si,.5,''),(D,.5,''),(GG,.75,'r'),(E,.25,''),(D,.5,''),(E,.5,'')]
m2=[(GG,.5,''),(GG,.25,''),(AA,.25,''),(GG,.5,''),(E,.5,''),(D,.5,'n'),(Si,.5,''),(D,1,'r')]
m3=[(E,.5,''),(D,.25,''),(E,.25,''),(GG,.5,''),(E,.5,''),(D,.5,''),(Si,.25,''),(A,.25,''),(Si,.5,''),(D,.5,'')]
m4=[(A,.5,''),(Si,.25,''),(A,.25,''),(G,.5,''),(A,.5,''),(Si,.5,'n'),(D,.5,''),(A,1,'r')]
m8=[(D,.25,''),(E,.25,''),(D,.25,''),(Si,.25,''),(A,.5,''),(Si,.5,'n'),(G,.5,''),(G,.5,''),(GG,1,'r')]
A1=cau(m1,m2,m3,m4,m1,m2,m3,m8)
b1=[(BB,.75,'r'),(AA,.25,''),(GG,.5,''),(AA,.5,''),(BB,.5,''),(AA,.25,''),(GG,.25,''),(E,1,'r')]
b2=[(GG,.5,''),(AA,.5,''),(GG,.25,''),(E,.25,''),(D,.5,''),(E,.5,'n'),(GG,.5,''),(AA,1,'r')]
b3=[(BB,.5,''),(DD,.5,'r'),(BB,.25,''),(AA,.25,''),(GG,.5,''),(AA,.5,''),(GG,.25,''),(E,.25,''),(D,1,'r')]
b4=[(E,.25,''),(GG,.25,''),(E,.25,''),(D,.25,''),(Si,.5,''),(D,.5,''),(E,.5,''),(GG,.5,''),(GG,1,'r')]
B1=cau(b1,b2,b3,b4,b1,b2,b3,b4)
C1=cau([(D,.5,''),(D,.5,''),(E,.5,''),(D,.5,''),(GG,1,'r'),(E,1,'r')],[(D,.5,''),(D,.5,''),(E,.5,''),(D,.5,''),(AA,1,'r'),(GG,1,'r')],[(E,.5,''),(GG,.5,''),(AA,.5,''),(BB,.5,''),(AA,.5,''),(GG,.5,''),(E,.5,''),(D,.5,'')],[(D,.25,''),(D,.25,''),(E,.25,''),(E,.25,''),(GG,.25,''),(GG,.25,''),(AA,.25,''),(AA,.25,''),(BB,.25,''),(BB,.25,''),(DD,.25,''),(DD,.25,''),(DD,1,'r')])
for q,z in((A1,32),(B1,32),(C1,16)):assert abs(sum(x[1] for x in q)-z)<1e-6,sum(x[1] for x in q)
HA=[43,40,36,38,43,40,38,43];HB=[43,40,36,38,43,40,38,43]
HT={43:(55,59,62),40:(52,55,59),36:(48,52,55),38:(50,54,57)}
def giai(ban,bai,t0,ai,v=1,cao=0):
    t=t0;tr=None
    for m,d,k in bai:
        m+=cao;s=d*B
        if ai=='tranh':
            if k=='l':ban.dat(tranh(m+2,.22,.55),t-.07,v,-.12)
            ban.dat(tranh(m,min(2.2,s+.8),1,nhan=2 if k=='n' else 0,rung=1 if k=='r' else 0),t,v,-.12)
            if d>=1:ban.dat(tranh(m-12,1.2,.5),t+.012,v,.15)
            if d>=2:  # á dây nhỏ lấp chỗ ngân
                for i,z in enumerate((m+12,m+9 if (m+9)%12 in(7,9,11,2,4) else m+7,m+5 if (m+5)%12 in(7,9,11,2,4) else m+4)):ban.dat(tranh(z,.7,.38),t+(1+i*.25)*B,v,.3)
        else:
            if k=='l':ban.dat(sao(m+2,.05),t-.05,v,.18)
            ban.dat(sao(m,s*.96,1,tu=(m-2 if k=='n' else tr)),t,v,.18)
        tr=m;t+=s
def trong_lan(ban,t0,o,v=1,day=1):   # một ô nhịp trống lân: "tùng tùng tùng cắc, tùng cắc tùng"
    MAU=['T.T.TcT.c.T.TcT.','T.TcT.T.TcTcT.c.','T.T.TcT.T.c.TTTT','TcT.TcT.TTc.TcT.']
    for i,c in enumerate(MAU[o%4]):
        q=t0+i*B/4*(1)
        if c=='T':ban.dat(tung(.9 if i%4 else 1.1,80 if i%8 else 72),q,v*(.62 if i%4 else .9))
        elif c=='c':ban.dat(cac(),q,v*.7,.25)
    if day:
        for i in range(4):ban.dat(cheng(.28 if i%2 else .55,1,13 if i%2 else 7),t0+i*B+(B/2 if i%2 else 0),v*.55,-.3)
def he(v=1,cao=0):   # đám đông hô "Hê!"
    t=t_(.34);y=np.zeros(len(t))
    for i in range(9):
        f=(170 if i%2 else 285)*2**(cao/12)*(1+.05*rg.standard_normal())*(1+.10*np.exp(-t*22)-.25*t);p=np.cumsum(f)/R+rg.random();w=2*(p%1)-1;q=int(rg.random()*.018*R);y[q:]+=w[:len(y)-q]
    y+=rg.standard_normal(len(t))*1.1;z=sum(loc(y,[c*.88,c*1.13],'band')*g for c,g in((520,1.0),(1850,.75),(2600,.5),(3500,.22)))
    return z*np.minimum(1,t/.02)*np.exp(-np.maximum(0,t-.12)*17)*.16*v
def hopam(ms,d=.16,v=1):   # hợp âm chặt ngắn kiểu nhạc nhảy
    t=t_(d+.12);y=0
    for m in ms:
        for dt in(-.05,.05):p=hz(m+dt)*t+rg.random();y=y+(2*(p%1)-1)
    return loc(loc(y,3800,'low'),260,'high')*np.exp(-t*13)*np.minimum(1,t/.003)*.085*v
def mo_xao(v=1):t=t_(.2);return (loc(rg.standard_normal(len(t)),6500,'high')*np.exp(-t*17))*.26*v
def bassn(m,d,v=1):   # bass nhún: răng cưa lọc, có nhịp mổ
    t=t_(d);p=hz(m)*t;y=.6*(2*(p%1)-1)+.9*np.sin(2*np.pi*p);y=loc(y,900,'low')+.35*loc(y,2400,'low')*np.exp(-t*24);return np.tanh(y*1.5)*np.minimum(1,t/.003)*np.clip((d-t)/.02,0,1)*.40*v
def nhac(ban,o0=0.):
    """8 ô bung | 4 ô dồn | 8 ô bung hết cỡ có sáo | 4 ô câu chót và dồn về đầu"""
    tr,gd,nen,bs=(Ban(ban.n/R,ban.v) for _ in range(4))
    for o in range(24):
        t=o0+o*4*B;h=HA[o%8] if o<8 else HB[(o-12)%8] if 12<=o<20 else HA[(o-8)%4] if o<12 else HA[4+(o-20)%4];don=8<=o<12;cuoi=o in(7,19,23)
        if not don:
            trong_lan(tr,t,o if not cuoi else 2,.90)
            for i in range(4):
                nen.dat(kick(),t+i*B,1.0);nen.dat(mo_xao(),t+(i+.5)*B,.95,.25)
                for z in((h,.25,.25),(h+12,.5,.25),(h if i%2==0 else h+7,.75,.24)):bs.dat(bassn(z[0],z[2]*B*.96),t+(i+z[1])*B,1.0)   # bass lệch nhịp, chừa chỗ cho kick
                nen.dat(hopam([x+12 for x in HT[h]]+[HT[h][0]+24]),t+(i+.5)*B,1.05,-.2)
                if i in(1,3):nen.dat(hopam([x+12 for x in HT[h]]),t+(i+.75)*B,.7,.2)
            for i in(1,3):nen.dat(vo(1.25),t+i*B,1.0)
            for i in range(16):nen.dat(xao([.55,.35,.8,.45][i%4]),t+i*B/4,.9,.35)
            if o%4==3:
                for i in(0,1,1.5):tr.dat(he(1.0 if i<1.5 else 1.25,2 if i==1.5 else 0),t+(2+i)*B,1.0)
            elif o%2==1:tr.dat(he(.8),t+3*B,.8)
        else:   # dồn: vỗ tay, trống nhanh dần
            k=o-8
            for i in range(4):nen.dat(vo(1.2),t+i*B,.95);tr.dat(cheng(.3,1,12),t+i*B,.45,-.3)
            if k<2:
                for i in range(4):nen.dat(kick(),t+i*B,.9)
            n=[4,8,16,32][k]
            for i in range(n):
                if k==3 and i>=28:break
                tr.dat(tung(.8,80+k*6+10*i/n),t+i*4*B/n,(.35+.5*i/n)*(1,.8,.6,.5)[k])
            nen.dat(dem([x+12 for x in HT[h]],4*B*.97),t,1.2)
            tr.dat(he(.9),t+3*B,.75) if k<3 else tr.dat(he(1.4,3),t+3.5*B,1.1)
        if cuoi or o==11:gd.dat(vuot(.46,62,93,.8),t+3*B)
    u=t_(4*B*2);nen.dat(loc(rg.standard_normal(len(u)),[900,7000],'band')*(u/u[-1])**2.5,o0+10*4*B,.20)
    for o,g in((0,1.0),(12,1.25),(20,.8)):q=o0+o*4*B;tr.dat(cheng(2.2,1.3,2.2),q,1.0);tr.dat(tung(1.4,60,1.0),q,.9);tr.dat(phao(1.9,60),q,.42*g,.3)
    giai(gd,A1,o0,'tranh',1.35);giai(gd,A1,o0,'tranh',.45,12)
    giai(gd,C1,o0+32*B,'tranh',1.30);giai(gd,C1,o0+32*B,'sao',.34)
    giai(gd,B1,o0+48*B,'tranh',1.15);giai(gd,B1,o0+48*B,'sao',.52)
    giai(gd,A1[sum(len(x) for x in(m1,m2,m3,m4)):],o0+80*B,'tranh',1.35);giai(gd,A1[sum(len(x) for x in(m1,m2,m3,m4)):],o0+80*B,'sao',.40)
    # nhún theo kick
    k=1-.55*np.exp(-(((np.arange(ban.n)/R-o0)%B))*11);bs.x*=k[:,None];nen.x+=bs.x*1.15;return tr,gd,nen
def vang(x,vong,d=1.3,m=.16):   # phòng vang
    n=int(d*R);ir=np.stack([loc(rg.standard_normal(n),5200,'low')*np.exp(-np.arange(n)/R*4.2) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));w=np.stack([fftconvolve(x[:,i],ir[:,i]) for i in(0,1)],1);y=x.copy();y+=w[:len(x)]*m
    if vong:y[:n-1]+=w[len(x):len(x)+n-1]*m
    return y
def hoa(lop,vong):
    tr,gd,nen=lop;return vang(tr.x*.60,vong,.9,.11)+vang(gd.x*2.05,vong,1.2,.17)+vang(nen.x*.62,vong,.5,.05)
lap=Ban(L,True);x=hoa(nhac(lap),True)
if not LAP:
    m=Ban(MO+L,False);tr,gd,ef=Ban(MO+2,False),Ban(MO+2,False),Ban(MO+2,False)
    # năm cũ ngái ngủ: một dây đàn lười, tiếng mõ đếm
    for t,n in((.0,55),(.30,52),(.62,57)):gd.dat(tranh(n,1.0,.7,nhan=-1 if t<.5 else 2),t,.9)
    u=t_(.42);ef.dat(loc(rg.standard_normal(len(u)),[500,3800],'band')*(u/.42)**2.6,.79,.55,.5)   # gió lao tới
    f=t_(.38);ef.dat(np.sin(2*np.pi*np.cumsum(300+900*(f/.38)**2)/R)*(f/.38)**2*np.clip((.38-f)/.02,0,1),.82,.16,.5)
    # BỐP
    ef.dat(tung(1.5,58,1.1),1.2,1.25);ef.dat(kick(1.3),1.2,1.1);ef.dat(vo(1.6),1.2,1.2);ef.dat(cheng(2.6,1.7,1.8),1.2,1.2);ef.dat(phao(3.2,120,1.1),1.33,.62,.0)
    gd.dat(vuot(.45,55,93,1),1.33,.8)
    for d,g in((1.83+.0,1.0),(2.33-.12,.7)):tr.dat(tung(1.2,64),d,g)        # đáp đất, kính rơi
    ef.dat(cac(1.4),2.33,1.1);ef.dat(cheng(.5,1,8),2.33,.8)
    # trống dồn theo phách, kéo tấm chào mừng
    for i in range(12):
        q=1.2+i*B
        if i<2:continue
        v=.55+.45*i/12;tr.dat(tung(1,74),q,v);tr.dat(cac(),q+B/2,v*.8,.25)
        if i>=6:tr.dat(tung(.8,84),q+B*.75,v*.7)
        if i%2==0:tr.dat(cheng(.45,1,8),q,v*.7,-.3)
    for i in range(16):tr.dat(tung(.8,88),6.2+i*B/8,.30+.55*i/16)
    for i in range(8):ef.dat(kick(),3.2+i*B,.75);ef.dat(mo_xao(),3.45+i*B,.6,.25);ef.dat(vo(),3.2+i*B,.55) if i%2 else None
    c=0
    for m_,d,_ in cau(m1,m2):gd.dat(tranh(m_,1.3,1,rung=d>=.75),3.2+c*B,1.0,-.1);gd.dat(tranh(m_+12,1.0,.35),3.2+c*B,.8,.2);c+=d
    for q in(2.33,5.2,6.2,6.7):tr.dat(he(1.1),q,.85)
    gd.dat(vuot(.48,62,93,.9),6.7,.9)
    # ba tiếng "hự" khi kéo dây: bass vuốt lên
    for q in(3.9,4.95,6.0):w=t_(.5);ef.dat(np.sin(2*np.pi*np.cumsum(75+60*w/.5)/R)*np.sin(np.pi*w/.5),q,.28)
    a=np.zeros((m.n,2));a[:tr.n]+=vang(tr.x*.85,False,1.0,.15)+vang(gd.x*2.0,False,1.5,.24)+vang(ef.x*.9,False,1.6,.20);i0=int(MO*R);a[i0:i0+len(x)]+=x[:len(a)-i0];x=a
    x[-int(.05*R):]*=np.linspace(1,0,int(.05*R))[:,None]
# cân tiếng: lọc đục, ép nhẹ, chặn đỉnh
if LAP:x=np.concatenate([x,x,x])   # xử lý ba vòng, lấy vòng giữa để mối nối liền
x=np.stack([loc(x[:,i],34,'high') for i in(0,1)],1);e=np.sqrt(np.maximum(1e-9,np.convolve((x**2).mean(1),np.ones(2400)/2400,'same')));x/=np.percentile(e,90)/.20;e/=np.percentile(e,90)/.20
g=np.where(e>.16,(np.maximum(e,1e-6)/.16)**-.35,1)[:,None];x=np.tanh(x*g*1.25)*.86;x*=.70/np.abs(x).max()
if LAP:x=x[len(x)//3:2*len(x)//3]
wavfile.write(ra,R,(x*32767).astype(np.int16));print(ra,f'{len(x)/R:.2f} giây')
