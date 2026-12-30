from common import *
v=reader('../video-3d/goi-ten/nen-do.mp4',312)
p=write('joke')
for i in range(288):
 ok,f=v.read();assert ok
 if i==144:
  close(p);out=[write('FB'),write('Shorts')]
 a=crop(f,1.20,464,800)
 label(a,'Xơ thì lăn.',550,99,cream,None,i/60,590)
 if i>=72:label(a,'Đời thì kệ.',748,107,gold,None,(i-72)/60,590)
 if i<144:
  label(a,'Hoạt hình minh họa  •  Tiếp thị liên kết',993,36)
  p.stdin.write(flash(a,i).data)
 else:
  t=(i-144)/60
  label(a,'Hoạt hình minh họa  •  Tiếp thị liên kết',1125,35,x=556)
  for k,(s,size) in enumerate([('Link Shopee ở mô tả',61),('Shopee • tìm BINTHA.VNM',49)]):
   a1=a.copy()
   label(a1,s,947,size,ink,gold,t,554)
   if i in (182,278):debug(a1,1000+i+300*k)
   out[k].stdin.write(a1.data)
for p in out:close(p)
