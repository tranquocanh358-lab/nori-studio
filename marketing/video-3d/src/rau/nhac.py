"""Nhịp 120, 8 ô nhịp. Chạy từ src với PYTHONPATH=."""
from tieng_hoat_hinh import *
import wave,sys
N=R*16
bus=np.zeros((N,2))
def add(s,x,v,p=0):
 i=round(s*R)
 n=min(len(x),N-i)
 if n<=0:return
 a=x[:n]/(np.max(np.abs(x))+.00001)
 bus[i:i+n]+=v*a[:,None]*np.sqrt([[1-p,1+p]])
for bar,(base,keys) in enumerate([(41,[65,68,72,75]),(34,[62,65,68,72]),(39,[63,67,70,74]),(36,[63,67,70,74]),(41,[65,68,72,75]),(43,[65,68,71,74]),(36,[63,67,70,74]),(36,[63,67,70,72])]):
 s=bar*2
 for q in [0,3,6,10,13]:
  t=s+q*.125
  if 9.25<t<11.21 or 1.52<t<2: continue
  if q in [0,6,10]:
   add(t,kick(),.46)
   add(t,t808(base+(7 if q==10 else 0),.39),.28)
  else:
   for j,k in enumerate(keys):add(t,phim(k,.33),.068,j*.3-.5)
 for q in range(8):
  t=s+q*.25+.019*(q%2)
  if 9.25<t<11.21 or 1.52<t<2:continue
  add(t,hat(),.054 if q%2 else .032,(-1)**q*.37)
  if q in [2,6]:
   add(t,vo(),.16); add(t+.012,snare(),.16)
 for q,j in enumerate([1,2,3,2] if bar%2 else [3,2,0,1]):
  if bar in [0,5] or bar==4 and q>1:continue
  t=s+[0,.273,.76,1.38][q]
  add(t,banjo(keys[j]+(12 if bar==6 else 0),.27),.11,-.25)
  add(t+.18,dan(keys[j],.3),.035,.34)
for t in [.31,1.09]:
 add(t,on(.46,2,850,3900,.28),.24);add(t,slide(280,630,.42,3),.095)
 add(t+.42,nut(430),.12)
add(1.94,buphoi(.46),.61);add(2,phich(),.4)
for j in range(13):add(2.54+.041*j,bop(.48,210+j*27),.128,(j-6)*.11)
add(3.64,vut(.69),.26,.4);add(4.46,tic(),.17,.32);add(4.94,bep(),.38)
for j in range(47):
 t=j/47
 add(5+1.75*t,on(.087,24,320,3400,.006),.124*np.sin(np.pi*t),.58-1.16*t)
 if j%4==0:add(5+t*1.75,nut(558+j*6),.105,.5-t)
for t in [4.91,9.5,10.43]:
 add(t,loxo(290,.34),.2,.4);add(t+.17,sao(550,870,.17),.12,.28)
add(5.46,moc(370),.18,.43);add(7.09,dia(.29),.26,-.4);add(7.49,vut(.62),.22,-.4)
add(8.25,phich(),.2,-.73);add(10.18,bop(1,450),.19,.3)
add(11.2,bep(),.32)
for j in range(7):add(11.2+.073*j,go_(510+j*68),.19,(-1)**j*.18)
add(12.96,vut(.38),.27);add(13.34,bop(),.26);add(13.38,chieng(.89,880),.145)
add(15.42,hop_(84,.55),.17)
bus[-11520:]*=np.linspace(1,0,11520)[:,None]
bus=np.tanh(bus*1.36);bus*=.816/abs(bus).max()
with wave.open(sys.argv[1],'wb') as f:
 f.setparams((2,2,R,N,'NONE',''));f.writeframes((bus*32767).astype('<i2').tobytes())
