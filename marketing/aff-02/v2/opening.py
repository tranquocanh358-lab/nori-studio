from common import *
p=write('opening');v=reader(os.environ['V'],0)
for i in range(144):
 ok,a=v.read();assert ok;p.stdin.write(a.data)
v.release()
for i in range(144):
 a=c.imread(str(D/f'{i:03}.png'))
 t=i/60;u=ease((i-47)/23);w=ease((i-61)/11)
 # Track the gold print through the shoulder shrug and gaze shift.
 y=np.interp(i,[0,24,36,48,60,66,72,84,96,108,120,132,143],[1292,1286,1284,1268,1247,1244,1249,1240,1236,1239,1243,1245,1245])
 x=np.interp(i,[0,24,48,72,108,143],[541,548,536,540,534,542])
 z=1.07+1.02*ease(t/.42)+.21*t+.39*ease((t-1.05)/.24)
 cy=y-200+40*w
 for j,(dx,dy) in enumerate([(-117,-102),(98,-106),(-67,-85),(38,-86),(-24,-93),(75,-129),(-145,-74)]):
  lint(a,x+dx*(1+.06*u),y+dy*(1-.29*u),1.35-.18*u,seed=j)
 a=crop(a,z,x,cy)
 # Pull focus from face into the plane of the shirt.
 if t>.30:
  mask=ease((t-.30)/.38)
  q=c.resize(c.GaussianBlur(c.resize(a[:1090],(270,272)),(9,9),2.5),(1080,1090))
  alpha=(np.clip((1090-np.arange(1090))/350,0,1)*mask*.89).astype('float32')[:,None,None]
  a[:1090]=q*alpha+a[:1090]*(1-alpha)
 fy=960+z*(y-96*(1-.29*u)-cy)
 focus(a,540,fy,346+24*w,137-20*w)
 label(a,'Máy lấy nét…' if i<72 else 'vào xơ vải.',257,76,ink,gold,t%1.2)
 tags(a);a=flash(a,i)
 if i in [29,67,94,127]:debug(a,i+144)
 p.stdin.write(a.data)
v=reader(os.environ['V'],288)
for i in range(72):
 ok,a=v.read();assert ok;p.stdin.write(a.data)
close(p)
