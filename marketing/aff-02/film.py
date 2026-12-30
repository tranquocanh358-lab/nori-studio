import os,sys,subprocess as sp,math
import cv2 as c,numpy as np
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
c.setNumThreads(1)
W,H=1080,1920
font='../trang-mau/don-nha/nguon/be-vietnam-pro-bold.ttf'
cream='#fff8e4'; gold='#ffdb58'; ink='#25152f'
def ease(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
@lru_cache(None)
def title(s,size,color,bg):
 f=ImageFont.truetype(font,size)
 x,y,r,b=f.getbbox(s); w=r-x+52;h=b-y+34
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
 if bg:d.rounded_rectangle((0,0,w-1,h-1),h//3,bg)
 d.text((26-x,15-y),s,font=f,fill=color,stroke_width=0 if bg else 3,stroke_fill='#64172d')
 return c.cvtColor(np.array(im),c.COLOR_RGBA2BGRA)
def paste(a,b,x,y):
 x,y=int(x-b.shape[1]/2),int(y-b.shape[0]/2)
 u,v=max(0,x),max(0,y);r,s=min(W,x+b.shape[1]),min(H,y+b.shape[0])
 if u>=r or v>=s:return
 m=b[v-y:s-y,u-x:r-x]; alpha=m[:,:,3:]/255.
 a[v:s,u:r]=m[:,:,:3]*alpha+a[v:s,u:r]*(1-alpha)
def label(a,s,y,size=70,color=cream,bg=ink,t=1,x=516):
 b=title(s,size,color,bg)
 if t<.24:
  z=1-.21*math.exp(-15*t)*math.cos(23*t); b=c.resize(b,None,fx=z,fy=z)
 paste(a,b,x,y)
def crop(a,z,x,y):
 w=round(W/z);h=round(H/z);l=int(np.clip(x-w/2,0,W-w));k=int(np.clip(y-h/2,0,H-h))
 return c.resize(a[k:k+h,l:l+w],(W,H))
def focus(a,x,y,w,h):
 for i in [-1,1]:
  for j in [-1,1]:
   p=int(x+i*w);q=int(y+j*h)
   c.polylines(a,[np.int32([[p-49*i,q],[p,q],[p,q-49*j]])],False,(68,236,255),7,c.LINE_AA)
def lint(a,x,y,k,col=(239,242,255),seed=0):
 rng=np.random.default_rng(seed)
 for i in range(19):
  p=np.cumsum(rng.normal(size=(7,2))*[2,1.45],axis=0)+rng.normal(size=2)*[5,3]
  c.polylines(a,[np.int32(p*k+[x,y])],False,col,max(1,round(k*.68)),c.LINE_AA)
rng=np.random.default_rng(26)
flecks=[(int(x),int(y),rng.uniform(.6,2.1)) for x,y in rng.uniform([170,610],[859,1150],(46,2))]
def cloth():
 y,x=np.ogrid[:H,:W];s=x+18*np.sin(y/215)
 g=10*np.cos(s/95+y/460)+6*np.sin(s/41)+4*np.cos(s*.85+np.sin(y*.7)*2)+rng.normal(0,3,(H,W))
 a=np.uint8(np.clip(g[:,:,None]+np.array([42,21,30])+np.array([17,1,0])*(x/W)[:,:,None],0,255))
 label(a,'GOAT',1450,322,'#e2a347',None,x=540)
 for j in [0,1]:
  pts=np.int32([[i,500+j*12+21*math.cos(i/190)] for i in range(-10,1090,14)])
  for p,q in zip(pts,pts[1:]):c.line(a,p,p+(q-p)*2//3,(78,48,55),4,c.LINE_AA)
 return a
fabric=cloth()
dirty=fabric.copy()
for i,(x,y,k) in enumerate(flecks):lint(dirty,x,y,k,seed=i)
def roller(a,X):
 # Vertical cylinder, projected adhesive surface and tapered grip
 x=int(X)
 def oval(y,w,h,col):c.ellipse(a,(x,y),(w,h),0,0,360,col,-1,c.LINE_AA)
 l=max(0,x-208);r=min(W,x+208)
 if l>=r:return
 u=np.arange(l,r)-x
 shadow=np.exp(-((u-36)/111)**2)
 a[590:1250,l:r]=(a[590:1250,l:r]*(1-.69*shadow[None,:,None])).astype('uint8')
 def tube(top,bot,w,col):
  z=np.arange(-w,w+1)/w
  shade=.58+.38*np.sqrt(1-z*z)-.115*z+.1*np.exp(-((z+.44)*8)**2)
  s=np.clip(shade[:,None]*col,0,255).astype('uint8')
  left=max(0,x-w);right=min(W,x+w+1)
  if right>left:a[top:bot,left:right]=s[left-x+w:right-x+w]
 mint=[198,205,48]
 oval(1680,65,26,(105,104,9));tube(1280,1680,65,mint)
 for y in range(1480,1630,16):c.ellipse(a,(x,y),(63,13),0,0,180,(124,139,32),3,c.LINE_AA)
 tube(1210,1320,43,[148,155,25]);oval(1320,65,15,(205,226,85))
 oval(1207,130,35,(133,147,22));tube(1180,1210,130,mint)
 oval(1180,126,34,(201,211,211));tube(560,1180,126,[255,252,250])
 oval(560,126,31,(244,249,252));oval(560,77,21,(205,212,216));oval(559,65,17,(137,145,28));oval(554,49,14,(177,200,62))
 for i,(xx,yy,k) in enumerate(flecks):
  if xx>X:continue
  th=(X-xx)/126
  if math.cos(th)<0:lint(a,x+126*math.sin(th),yy,k*.8,(113,94,93),i)
 for y in (703,998):
  c.ellipse(a,(x,y),(125,27),0,0,180,(208,205,201),2,c.LINE_AA)
def macro(t):
 x=-150+1390*ease((t-.48)/1.29)-700*ease((t-2.02)/1.32)+10*math.sin(6*t)*ease((t-3.34)/.3)
 a=dirty.copy() if t<1.78 else fabric.copy()
 if t<1.78:a[:,:max(0,int(x))]=fabric[:,:max(0,int(x))]
 roller(a,x)
 label(a,'CÂY LĂN BỤI',234,73,ink,gold,t)
 label(a,'BINTHA.VNM',356,56,cream,ink,t)
 if t>3.05:label(a,'Tìm trên Shopee',1330,62,ink,gold,t-3.05)
 return a
def shot(a,t):
 if t<2.4:
  label(a,'Quay outfit Tết',268,79,ink,gold,t)
  u=ease((t-1.55)/.6)
  focus(a,540,919+264*u,239-105*u,230-159*u)
  if t>1.5:
   for i,(x,y) in enumerate([(421,1186),(637,1183),(474,1201),(575,1212)]):lint(a,x,y,ease((t-1.5)*5)*1.4,seed=i)
 elif t<4.8:
  u=t-2.4
  for i,(x,y) in enumerate([(421,1186),(637,1183),(474,1201),(575,1212),(509,1195),(602,1160),(395,1222)]):lint(a,x,y,1.6,seed=i)
  a=crop(a,1.1+.085*u+1.29*ease(u/.33)+.36*ease((u-1.14)/.26),533,1070)
  focus(a,540,960+113*(1.1+.085*u+1.29*ease(u/.33)+.36*ease((u-1.14)/.26)),359,151)
  label(a,'Máy lấy nét…' if u<1.2 else 'vào xơ vải.',257,76,ink,gold,u%1.2)
 elif t<6:
  a=crop(a,1.63+.11*ease((t-4.8)/1.2),540,850)
  label(a,'Tụt aura.',260,83,cream,'#a22145',t-4.8)
 elif t<10.8:a=macro(t-6)
 elif t<13.2:
  focus(a,540,915,255,240)
  label(a,'Nét lại rồi.',262,78,ink,gold,t-10.8)
 elif t<16.8:
  a=crop(a,1.20,464,800)
  label(a,'Xơ thì lăn.',550,99,cream,None,t-13.2,590)
  if t>=14.4:label(a,'Đời thì kệ.',748,107,gold,None,t-14.4,590)
 else:a=crop(a,1.95-.95*ease((t-17.16)/.84),540,1270-310*ease((t-16.8)/1.2))
 if t<13.2 or t>=16.8:
  c.circle(a,(143,406),16,(57,54,255),-1,c.LINE_AA)
  label(a,'REC',406,31,cream,None,x=207)
 label(a,'Hoạt hình minh họa  •  Tiếp thị liên kết',993 if 13.2<=t<16.8 else 1532,36,cream,ink)
 for b in (2.4,4.8,10.8,13.2,16.8):
  if 0<=t-b<.112:a=c.addWeighted(a,1-(1-(t-b)/.112)**2*.76,a,0,191*(1-(t-b)/.112)**2)
 return a
parts=[(0,144,35.6),(144,288,38),(288,360,38),(360,648,None),(648,792,38),(792,1008,5.35),(1008,1080,34.4)]
preview='test' in sys.argv
if not preview:
 p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-i',sys.argv[1],'-c:v','libx264','-preset','superfast','-threads','2','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',os.environ['O']+'/AFF-02.mp4'],stdin=sp.PIPE)
for start,end,src in parts:
 print(start,flush=True)
 if src!=None and start!=144:
  v=c.VideoCapture('../video-3d/'+('goi-ten/nen-do' if start==792 else 'de-giaothua')+'.mp4',c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2])
  v.set(1,round(src*60))
 for i in range(start,end):
  if preview and i not in (0,272,307,428,595,690,917,1009):continue
  if src!=None and (i==start or start!=144 or preview):
   ok,frame=v.read();assert ok
  a=shot(frame.copy() if src!=None else None,i/60)
  if preview:c.imwrite('/tmp/q%d.jpg'%i,c.resize(a,(270,480)))
  else:p.stdin.write(a.data)
 if src!=None and start!=0:v.release()
if not preview:p.stdin.close(); assert p.wait()==0
