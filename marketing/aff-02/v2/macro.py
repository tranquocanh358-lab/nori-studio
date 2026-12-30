from common import *
rng=np.random.default_rng(83)
def knit():
 y,x=np.ogrid[:H,:W]
 s=x+21*np.sin(y/205)+.04*y
 folds=10*np.cos(s/115+y/550)+5*np.sin(s/59)-6*np.cos(y/112+x/202)
 rib=y-(398+49*np.cos(x/314)+.07*x)
 d=folds+2.6*np.cos(s*1.1+np.sin(y*.71)*2)+rng.normal(0,2.2,(H,W))
 d+=np.where((rib<0)&(rib>-128),7+5*np.cos(.36*s),0)-12*np.exp(-(rib/7)**2)
 a=np.uint8(np.clip(d[:,:,None]+np.array([39,22,30])+np.array([12,2,1])*(x/W)[:,:,None],0,255))
 for j in [0,1]:
  pts=np.int32([[i,411+j*11+49*math.cos(i/314)+.07*i] for i in range(-10,1090,14)])
  for p,q in zip(pts,pts[1:]):c.line(a,p,p+(q-p)*2//3,(68,49,56),4,c.LINE_AA)
 label(a,'GOAT',1365,315,'#9b5428',None,x=530)
 label(a,'GOAT',1357,315,'#f4b545',None,x=530)
 a[1200:1500]=c.add(a[1200:1500],np.repeat(np.int16(d[1200:1500]*.8)[:,:,None],3,axis=2),dtype=c.CV_8U)
 return a
cloth=knit();dirty=cloth.copy()
flecks=[(int(x),int(y),rng.uniform(.65,2.1)) for x,y in rng.uniform([222,585],[848,1040],(45,2))]
for i,(x,y,k) in enumerate(flecks):lint(dirty,x,y,k,seed=i)
model=c.rotate(c.imread('/tmp/a2/grip.png',-1),c.ROTATE_180)
model[:,:,:3]=c.bilateralFilter(model[:,:,:3],5,18,4)
# The black sleeve covers the proximal end of the forearm up to the frame edge.
# Its cuff follows the same camera transform as the grip.
for d in range(420):
 pos=(int(825+.921*d),int(1344+.39*d))
 col=(45,28,35,255)
 if 5<d<13 or 32<d<38:col=(76,159,226,255)
 elif d<48:col=(63,43,47,255)
 c.ellipse(model,pos,(52,139),23,0,360,col,-1,c.LINE_AA)
shadow=c.resize(c.GaussianBlur(c.resize(model[:,:,3],(150,195)),(25,25),4),(1200,1560))
def draw(t):
 # Two physical passes. Lint remains on the fabric until the contact line reaches it.
 s=ease((t-.48)/1.29);b=ease((t-2.02)/1.32);lift=ease((t-3.39)/.75)
 X=182+733*s-385*b-39*lift+17*ease((t-4.21)/.48)
 Y=801+7*math.sin(4*t)-52*lift
 a=cloth.copy()
 if s<1:
  a[:,int(X):]=dirty[:,int(X):]
 # Shallow compression crease and warm contact shadow.
 l=max(0,int(X)-200);r=min(W,int(X)+200)
 u=np.arange(l,r)-X
 field=1-(.48*np.exp(-(u/91)**2)-.16*np.exp(-((u-150)/32)**2))*(1-lift)
 fade=np.clip(np.minimum(np.arange(601),600-np.arange(601))/68,0,1)
 a[511:1112,l:r]=a[511:1112,l:r]*(1+(field[None,:]-1)*fade[:,None])[:,:,None]
 plate=model.copy()
 # Camera elevation 12.2 degrees. Project adhered fibres onto the rotating cylinder.
 for i,(xx,yy,k) in enumerate(flecks):
  if xx>182+733*s:continue
  th=(X-xx)/143
  co=math.cos(th)
  if co<-.09:
   lint(plate,300-143*math.sin(th),614+(yy-801)-30*co,k*.82,(89,74,82,255),i)
 # seam at tangent. Keep the adhesive surface above the cloth.
 for j in range(2):
  th=X/143+j*math.pi
  if math.cos(th)<-.05:
   xx=int(300-142*math.sin(th));off=int(-30*math.cos(th))
   c.line(plate,(xx,326+off),(xx,899+off),(200,203,207,255),2,c.LINE_AA)
 z=1.0+.095*lift+.12*(1-ease(t/.46))
 M=c.getRotationMatrix2D((300,614),-10*(1-ease(t/.46))+12*lift,z)
 M[:,2]+=[X-300,Y-614-57*(1-ease(t/.46))]
 for j in [0,1]:
  A=M.copy()
  if j==0:A[:,2]+=[28+60*lift,34+45*lift]
  if not j:
   m=c.warpAffine(shadow,A,(W,H),flags=c.INTER_LINEAR)
   m=c.cvtColor(c.convertScaleAbs(m,alpha=.58-lift*.26),c.COLOR_GRAY2BGR)
   a=c.multiply(a,255-m,scale=1/255)
  else:
   B=c.warpAffine(plate,A,(W,H),flags=c.INTER_LINEAR)
   m=B[:,:,3].astype('float32')/255
   a=c.blendLinear(a,B[:,:,:3],1-m,m)
 if t>3.55:
  focus(a,493,751,236,368)
 label(a,'CÂY LĂN BỤI',221,70,ink,gold,t)
 label(a,'BINTHA.VNM',337,55,cream,ink,t)
 tags(a)
 return a
if 'preview' in sys.argv:
 for i in [19,67,110,228,274]:debug(draw(i/60),360+i)
else:
 p=write('macro')
 for i in range(288):
  a=draw(i/60)
  if i in [19,67,110,228,274]:debug(a,360+i)
  p.stdin.write(a.data)
 close(p)
