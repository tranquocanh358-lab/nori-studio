"""Nhạc gốc cho phim W1. Run with PYTHONPATH=. from src."""
from tieng import *
import wave,json,sys
from pathlib import Path
e=json.loads(Path('w1/events.json').read_text())
N=e['seconds']*R
dry=np.zeros((N,2));score=dry.copy()
def add(t,s,g,p=0,m=False):
 i=round(t*R);n=min(len(s),N-i);bus=score if m else dry
 bus[i:i+n]+=s[:n,None]*g*np.array([1-p,1+p])
def pad(t,notes,d,v):
 for i,n in enumerate(notes):
  f=440*2**((n-69)/12)
  a=tt(d);z=np.sin(np.pi*a/d)**.8
  add(t+i*.018,z*(np.sin(2*np.pi*f*a)+.36*np.sin(2*np.pi*(f*2+.64)*a)),v,(i%3-1)*.25,True)
def chime(t,f,g,p=0):
 s=tron(fm(f,1.22,4.9,2.02,.51),.24*tone(f*2.99,.47,8),.15*on(.032,110,3400,9000))
 for dt,gain,pan in [(0,1,p),(.137,.24,-.6),(.283,.12,.57)]:add(t+dt,s,g*gain,pan)
# Air, gust and cloth moving from camera left to right.
for p in [-.54,.54]:
 add(0,on(8,.01,88,650,.18),.117,p)
add(0,vut(1.33,150,1900),.36,-.41);add(.27,vut(1.05,310,1550),.28,.51)
for i in range(34):
 t=i*.043
 add(t,on(.091,41,400+i*44,6000),(.048+.019*rng.random())*(1-i/39),-.53+t*.65)
for t,n,g in [(.5,880,.19),(.83,1108.73,.15),(1.03,1318.51,.105)]:
 add(t,bop(.5,442),g*.65,t-.76);chime(t,n,g,t-.76)
add(1.54,tron(on(.143,22,300,5300),.46*bop(.4,146)),.3)
add(1.92,vut(.39,220,2300),.25,-.23)
# Sparse half-time pulse, minor ninth resolving to major sixth.
pad(0,[45,52,60,64,71],2.32,.064);pad(1.73,[41,48,57,64,67],1.7,.055)
pad(3.06,[43,50,57,62,71],2.35,.052);pad(4.58,[38,45,53,60,64],1.51,.063)
for i in [0,2,3.5,5,9,10.5,13,15]:
 add(i/2,kick(51,12,.34),.31,0,True)
for i in [1,2.5,5.5,7.5]:
 add(i,tron(on(.11,33,1150,10000),tone(197,.082,33)),.138,-.18,True)
for j,f in enumerate([330,493.88,587.33,440,392,329.63,293.66,392]):
 add([.012,.746,1.25,1.75,2.38,3.75,4.52,5.25][j],fm(f,.81,5,2,.88),.11,.17*(-1)**j,True)
# Contact, water bloom and glassy arpeggio crossing the mirror.
t=e['touch'];add(t-.36,vut(.36,150,1900),.24)
add(t,tron(slide(670,1310,.104,12),.45*on(.014,173,1200,6700)),.28);add(t+.02,slide(121,48,.64,5),.36)
for i in range(14):
 add(t+.035+i*.046,slide(490+93*i,880+140*i,.088,31),.08,(-1)**i*.51)
for j,f in enumerate([659.26,987.77,1174.66,1479.98]):chime(t+.25+j*.126,f,.103-.012*j,-.43+.27*j)
add(e['match']-.54,vut(.59,80,3200),.39,-.28);add(e['match'],kick(42,6,.32),.48)
chime(e['match'],523.25,.17)
add(e['release']-.16,vut(.61,490,5100),.42,.24)
add(e['release'],slide(480,1920,.56,3),.084,.22)
# Drop accompaniment before lamp relay, filament shimmer, low body and warm chord.
t=e['on'];score[int((t-.5)*R):int(t*R)]*=np.linspace(1,0,int(.5*R))[:,None]**5
add(t,tron(on(.022,114,1350,11600),.62*bop(.6,221)),.45)
add(t+.025,slide(152,53,.63,5),.28);add(t+.14,on(.048,80,1000,6700),.24)
add(t+.045,tone(119,1.45,2,(1,.3,.1),.07),.065)
pad(t,[36,48,55,64,69,74],1.5,.092)
for j,f in enumerate([783.99,987.77,1318.51,1567.98]):chime(t+.03+.086*j,f,.16-.018*j,.35-j*.22)
add(e['land'],tron(.48*bop(1,141),on(.18,26,160,1900)),.29)
x=dry+score
x[:720]*=np.linspace(0,1,720)[:,None];x[-8100:]*=np.linspace(1,0,8100)[:,None]
with wave.open(sys.argv[1],'wb') as w:
 w.setparams((2,2,R,0,'NONE',''));w.writeframes((x/np.max(abs(x))*30700).astype('<i2').tobytes())
