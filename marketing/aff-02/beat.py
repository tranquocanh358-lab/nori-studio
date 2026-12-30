from tieng import *
import wave,sys
mix=np.zeros((R*18,2))
def put(t,s,g,p=0):
 k=int(t*R); n=min(len(s),len(mix)-k)
 mix[k:k+n]+=s[:n,None]*g*np.array([1-p,1+p])
for i in range(30):
 t=.6*i
 if i in [4,9,17,23]: continue
 g=.46 if 10<=i<=16 else .72
 for j in range(4):
  put(t+.15*j+.018*(j%2),on(.07,60,7100),g*(.24 if j%2==0 else .11),(-1)**j*.28)
 if i%2:put(t,snare(),g*.72)
 if i%2==0 or i%4==3:
  f=[55,65.406,49,73.416,55][i//6]
  put(t,kick(),g)
  put(t+.04,tone(f,.52,4,(1,.42,.22)),g*.62)
 if i%4==2: put(t+.44,kick(60),g*.58)
 if i%4 in [0,3]:
  for k,f in enumerate([220,261.63,329.63,493.88]):
   put(t+.028*k,fm(f*(1 if i%8==0 else .89),.5,7,2,.55),g*.17,.18*(-1)**k)
for t,f in [(0.12,660),(.31,784),(.57,988),(10.8,988),(11.1,1318),(11.4,1568),(14.4,392),(14.58,330),(14.74,220)]:put(t,pizz(f),.34)
for t in [.02,2.4,4.8,12,16.8]:
 put(t,on(.026,75,500,13000),.69)
 put(t+.04,bop(1,310),.43)
 put(t+.105,on(.08,39,1500,8000),.44)
for t in [2.4,4.8,6,10.8,13.2,16.8]:put(t-.28,vut(.28),.51)
put(2.48,slide(920,110,.54,3),.4)
put(3.6,slide(370,64,.42,4),.43)
put(5.44,tone(1050,.08,14),.19)
put(6,bop(),.6)
for t,d,p in [(6.48,1.29,-.22),(8.02,1.32,.22)]:
 u=tt(d); r=np.sin(np.pi*u/d)**.55
 put(t,loc(rng.normal(size=len(u)),250,3900)*r*(.31+.12*np.sin(115*u)),.94,p)
 for k in range(170):
  put(t+rng.random()*d,on(.015,190,1800,9000),rng.uniform(.08,.55),p)
 put(t+d,bop(1,245),.49,p)
put(9.6,slide(550,1250,.14,8),.22)
put(10.8,kick(49,6),.69)
put(13.2,tron(bop(),on(.42,9,270,4000)),.61)
for k in range(19):put(16.8+.05*k,pizz(660*2**(rng.integers(1,13)/12)),.09,rng.uniform(-.65,.65))
mix[-960:]*=np.linspace(1,0,960)[:,None]
with wave.open(sys.argv[1],'wb') as w:
 w.setparams((2,2,R,0,'NONE','')); w.writeframes((mix/abs(mix).max()*31000).astype('<i2').tobytes())
