"""Nhạc và Foley X2. Không đọc bất kỳ tệp âm thanh nào."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, oaconvolve
from tieng import RATE as sr, STEP, timeline

D=Path(sys.argv[1])
D.mkdir(exist_ok=True, parents=True)
plan=json.loads(subprocess.check_output(['node','canh.js']))
n,cues=timeline(plan)
assert (n,len(cues))==(26*sr,37)
rng=np.random.default_rng(22129)
rnd=rng.uniform
pi=np.pi
tau=2*pi
sin,ex=np.sin,np.exp
T=lambda sec: np.arange(round(sr*sec))/sr
hz=lambda note: 440*2**((note-69)/12)
def noise(t,lo,hi):
    x=sosfilt(butter(2,[lo,hi],fs=sr,btype='bandpass',output='sos'),rng.normal(size=len(t)))
    return x/x.std()
def env(t,a,r):
    return np.minimum(1,t/a)*np.minimum(1,(t[-1]-t)/r)
def put(track,start,clip,level=1,pan=0):
    i=round(start*sr)
    x=clip[:n-i]*level
    track[i:i+len(x)]+=x[:,None]*np.sqrt([1-pan,1+pan])
def bus():
    return np.zeros((n,2))
drums,bass,keys,pad,fx=map(lambda _:bus(),range(5))
pump=np.ones(n)
# 120 BPM, 13 ô nhịp, mỗi bước 1/16. Đổi thế hợp âm ở lần trở lại.
voicings=[
 (30,[57,61,64,68]),(26,[54,57,61,64]),(35,[54,57,62,66]),(28,[56,59,61,66]),
 (30,[52,57,61,68]),(33,[52,56,59,64]),(26,[54,57,61,64]),(35,[54,57,61,62]),
 (28,[52,56,61,66]),(26,[54,57,61,68]),(28,[56,59,61,66]),(30,[57,61,64,68]),(30,[54,57,61,68])]
phrases=[
 [(0,73),(3,76),(5,69),(8,68),(11,73),(14,66)],
 [(1,69),(4,73),(7,76),(10,78),(13,73)],
 [(0,74),(6,69),(11,73)],[(2,71),(7,68),(12,64),(14,66)],
 [(0,73),(3,76),(5,69),(10,68)],[(2,71),(6,73),(9,76),(13,68)],
 [(0,69),(3,73),(6,76),(8,78),(11,81),(14,76)],
 [(0,78),(5,74),(7,73),(12,69)],[(1,71),(4,76),(7,68),(11,73),(14,71)],
 [(0,69),(3,73),(6,76),(9,78),(12,73)],[(0,71),(5,68),(8,64),(12,68),(14,73)],
 [(0,73),(3,76),(5,69),(11,68)],[(0,66),(6,73),(9,66)]]
patterns=[[0,3,7,10,14],[0,6,9,12],[0,5,11],[0,7,10,15]]
for bar,(root,chord) in enumerate(voicings):
    start=bar*2
    energy=[1,.91,.78,.84,.8,.96,1.13,1,1.04,1.02,1.05,.75,.57][bar]
    def at(i):
        return start+i/8+(.009 if i%2==1 else 0)
    for j,note in enumerate(chord):
        t=T(2.3)
        p=tau*hz(note)*t
        x=(sin(p)+.35*sin(2*p+.3)+.21*sin(p*1.004)+.11*sin(3*p))*env(t,.097,.48)*ex(-t*.57)
        put(pad,start+j*.009,x,.051,[-.52,.33,-.21,.56][j])
    for idx,(i,note) in enumerate(phrases[bar]):
        # Đàn gõ ấm, họa âm tắt dần, tiếng gảy nhẹ đầu nốt.
        t=T(1.1)
        p=tau*hz(note)*(t+.00007*(1-ex(-t/.006)))
        x=sin(p+.56*ex(-t/.05)*sin(2*p))+.36*sin(2*p)*ex(-t/.16)+.14*sin(3.002*p)*ex(-t/.067)
        x+=.082*noise(t,900,4900)*ex(-t/.009)
        put(keys,at(i),x*env(t,.002,.2)*ex(-t/(.28 if idx==0 else .19)),(.208 if idx==0 else .159)*energy,(-1)**idx*.17)
    hits=patterns[bar%4] if bar<11 else ([0,7,12] if bar==11 else [0])
    for j,i in enumerate(hits):
        t=T(.228)
        x=sin(tau*(55*t+2.74*(1-ex(-t/.016))))*ex(-t/.067)
        x+=.18*noise(t,950,4200)*ex(-t/.0045)
        put(drums,at(i),np.tanh(1.56*x)*env(t,.0006,.03),.44*energy)
        k=round(at(i)*sr)
        pump[k:k+len(t)]=1-.79*ex(-t/.048)
        dur=((hits+[16])[j+1]-i)/8
        t=T(min(dur,1.36 if bar==12 else .94))
        note=root+(12 if i>=14 else 0)
        p=tau*hz(note)*(t+.004*(1-ex(-t/.019)))
        sub=np.tanh(1.05*sin(p)+.37*sin(2*p-.55))+.224*sin(3*p)+.121*sin(4*p)
        put(bass,at(i),sub*env(t,.006,.072)*ex(-t*.94),.244*energy)
    if bar!=12:
        for j in range(4):
            t=T(.186)
            x=noise(t,680,6450)*ex(-t/(.038 if j==3 else .008))
            put(drums,at(8)+[0,.009,.017,.024][j],x*env(t,.0006,.024),.079*energy,rnd(-.4,.4))
        t=T(.17)
        put(drums,at(8),sin(tau*(179*t+.39*(1-ex(-t/.01))))*ex(-t/.036)*env(t,.0007,.03),.196*energy)
    hats=[0,2,4,6,8,10,12,14] if bar<11 else [2,6,10]
    if bar in (1,5,7,10):hats+=[13,14.5,15,15.5]
    if bar in (0,3,6,9):hats+=[5,11,11.5]
    for i in hats:
        opened=i==6 and bar in (0,5,6,8,10)
        t=T(.19 if opened else .066)
        x=noise(t,5600,10800)*ex(-t/(.048 if opened else rnd(.009,.019)))
        put(drums,at(i),x*env(t,.0005,.012),energy*(.043 if i%4==2 else .024)*rnd(.8,1.08),rnd(-.39,.39))
# Hai lần lặp lệch nhịp, không đảo pha. Giữ bass ở giữa.
music=drums+bass*pump[:,None]+pad+keys
for lag,gain in [(.375,.205),(.75,.092)]:
    d=round(lag*sr)
    music[d:]+=keys[:-d,::-1]*gain
for j in range(2):
    t=T(.8)
    ir=noise(t,370,5300)*ex(-t/.16)*(t>.024)
    music[:,j]+=oaconvolve(keys[:,j]+pad[:,j],ir)[:n]*.19/np.linalg.norm(ir)
# Các thao tác của X1. Hai va chạm ngắn của cơ cấu và tiếng thân bằng nhiễu lọc.
markers=[]
for idx,((pos,kind),e) in enumerate(zip(cues,plan['events'])):
    mouse=kind=='click'
    style=3 if mouse else idx%3
    t=T(rnd(.043,.058) if mouse else rnd(.028,.042))
    bright=[2300,3100,1850,3700][style]*rnd(.9,1.06)
    x=noise(t,bright*.38,bright)*ex(-t/.0044)*.72
    x+=noise(t,310,1180)*ex(-t/[.009,.006,.011,.008][style])
    delay=rnd(.016,.022) if mouse else rnd(.011,.016)
    u=t-delay
    x+=.52*noise(t,650,bright)*ex(-np.maximum(u,0)/.004)*(u>=0)
    x=np.tanh(x*.91)*env(t,.00036,.008)
    put(fx,pos/sr,x,(.317 if mouse else .152)*rnd(.93,1.07),rnd(-.12,.12))
    if mouse:
        a,b=round(.052*sr),round(.183*sr)
        gain=3.7 if e['target'] in ('doi','b4','ket') else 2.6
        music[pos-a:pos+b]*=10**(-np.r_[np.linspace(0,gain,a),np.linspace(gain,0,b)][:,None]/20)
    markers.append(dict(**e,sample=pos,texture=style,ms=round(len(t)*1000/sr,2),duck_db=gain if mouse else 0))
for f,end,level in [(143,180,.052),(710,769,.092),(849,900,.068),(1035,1088,.05),(1284,1320,.079)]:
    t=T((end-f)/60)
    u=t/t[-1]
    x=(.84*noise(t,94,345)+.47*noise(t,350,1240)*u+.12*noise(t,1300,5100)*u**2)*sin(pi*u)**2
    for j in [0,1]:fx[f*STEP:f*STEP+len(t),j]+=level*x*(.8+(-1)**j*(u-.5))
for f in [0,762,1035,1320]:
    t=T(.6)
    x=sin(tau*(64*t+2.4*(1-ex(-t/.024))))*ex(-t/.116)+.31*noise(t,180,1400)*ex(-t/.057)
    put(fx,f/60,x*env(t,.001,.03),.21)
music[22*sr:]*=np.linspace(.89,.73,4*sr)[:,None]
music[-sr//2:]*=np.linspace(1,0,sr//2)[:,None]
for name,x in [('music',music),('sfx',fx)]:
    assert np.max(abs(x))<2
    wavfile.write(D/(name+'.wav'),sr,np.rint(x*16000).astype('int16'))
(D/'moc.json').write_text(json.dumps(markers,indent=2,ensure_ascii=False)+'\n')
master=np.tanh((music+fx)*1.47)*.76
wavfile.write(D/'mix.wav',sr,np.rint(master*32767).astype('int16'))
