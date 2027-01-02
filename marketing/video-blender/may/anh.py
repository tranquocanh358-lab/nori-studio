# Vẽ các tấm hình dán lên linh kiện (bo mạch, nhãn pin, lưng màn hình). python anh.py <thư mục ra>
import sys,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
O=sys.argv[1]+'/';F='/home/user/nori-studio/marketing/video-3d/src/phong/bevietnam-900.ttf' if len(sys.argv)<3 else sys.argv[2]
fo=lambda s:ImageFont.truetype(F,s);random.seed(7)
def mach(ten,w,h,nen,day,n,khe=18):
    im=Image.new('RGB',(w,h),nen);bp=Image.new('L',(w,h),90);d=ImageDraw.Draw(im);b=ImageDraw.Draw(bp)
    for _ in range(n):  # bó dây chạy song song, bẻ 45 độ
        x=random.randrange(0,w,khe);y=random.randrange(0,h,khe);k=random.randint(2,7);di=random.choice([(1,0),(0,1),(-1,0),(0,-1)]);P=[(x,y)]
        for s in range(random.randint(2,5)):
            L=random.randrange(40,260,khe);x+=di[0]*L;y+=di[1]*L;P.append((x,y));q=random.choice([1,-1]);e=random.randrange(khe,90,khe)
            nx=(di[1] or di[0]) ;cheo=(di[0]+(di[1] and q),di[1]+(di[0] and q));x+=cheo[0]*e;y+=cheo[1]*e;P.append((x,y))
        for j in range(k):
            o=j*9;Q=[(a+o*(1 if di[1] else 0),c+o*(1 if di[0] else 0)) for a,c in P];d.line(Q,fill=day,width=4,joint='curve');b.line(Q,fill=150,width=4,joint='curve')
            for a,c in(Q[0],Q[-1]):d.ellipse((a-6,c-6,a+6,c+6),fill='#c9a24a');d.ellipse((a-2,c-2,a+2,c+2),fill='#111');b.ellipse((a-6,c-6,a+6,c+6),fill=190);b.ellipse((a-2,c-2,a+2,c+2),fill=20)
    for _ in range(n*7):
        a,c=random.randrange(w),random.randrange(h);d.ellipse((a-4,c-4,a+4,c+4),fill='#b9933f');d.ellipse((a-1.5,c-1.5,a+1.5,c+1.5),fill='#0a0a0a')
    for _ in range(n//3):
        a,c=random.randrange(w),random.randrange(h);d.text((a,c),random.choice('RCLUQ')+str(random.randint(10,4999)),font=fo(15),fill='#cfd6d2')
    im.save(O+ten+'.png');bp.filter(ImageFilter.GaussianBlur(.8)).save(O+ten+'-cao.png')
mach('bo',1200,3600,'#10231f','#1d3b34',210)
# cáp dẻo: đường đồng song song, rìa phủ
im=Image.new('RGB',(1024,1024),'#4a2a0c');bp=Image.new('L',(1024,1024),80);d=ImageDraw.Draw(im);b=ImageDraw.Draw(bp);x=10
while x<1014:
    q=random.choice([7,7,7,7,16]);d.rectangle((x,0,x+q,1024),fill='#a5651c');b.rectangle((x,0,x+q,1024),fill=170);x+=q+random.choice([7,7,8,12])
im.save(O+'cap.png');bp.filter(ImageFilter.GaussianBlur(1)).save(O+'cap-cao.png')
# nhãn pin (ảnh phủ cả cục pin 6,4 x 8,4 cm, xoay 180 độ vì đầu camera quay về phía người xem)
w,h=2400,3150;im=Image.new('RGB',(w,h),'#0e0f11');d=ImageDraw.Draw(im)
d.rectangle((0,190,w,520),fill='#f2b705');d.text((150,215),'3095',font=fo(250),fill='#111');d.text((850,235),'mAh',font=fo(130),fill='#111');d.text((850,385),'Li-ion 3.83 V  11.9 Wh',font=fo(62),fill='#111')
d.text((1750,235),'PIN',font=fo(230),fill='#111')
y=600
for t in('PIN SẠC LITHIUM-ION','Không đâm thủng, bẻ cong, đốt','Giữ xa nguồn nhiệt trên 60°C','Thu gom tái chế, không bỏ thùng rác'):d.text((150,y),t,font=fo(58),fill='#c9cdd3');y+=92
def bt(x,y,f):d.rounded_rectangle((x,y,x+190,y+190),26,outline='#e7e9ec',width=9);f(x,y);d.line((x+18,y+18,x+172,y+172),fill='#e5484d',width=12)
bt(150,1010,lambda x,y:d.polygon([(x+95,y+35),(x+145,y+120),(x+95,y+160),(x+45,y+120)],fill='#e7e9ec'))
bt(380,1010,lambda x,y:(d.rectangle((x+60,y+60,x+130,y+155),fill='#e7e9ec'),d.rectangle((x+45,y+42,x+145,y+54),fill='#e7e9ec')))
bt(610,1010,lambda x,y:d.polygon([(x+110,y+30),(x+55,y+105),(x+90,y+105),(x+78,y+162),(x+138,y+82),(x+102,y+82)],fill='#e7e9ec'))
for i in range(26):
    for j in range(26):
        if random.random()<.5 or i in(0,25) and j%2==0 or j in(0,25):d.rectangle((1780+i*15,620+j*15,1794+i*15,634+j*15),fill='#e7e9ec')
x=1300
while x<2200:
    q=random.choice([5,5,9,14]);d.rectangle((x,1700,x+q,1850),fill='#e7e9ec');x+=q+random.choice([6,9,12])
d.text((1300,1870),'MA-2701-0102  LOT 358',font=fo(48),fill='#9aa0a8')
im.rotate(180).save(O+'pin.png')
# hình đang sáng trên màn hình
w,h=900,1900;im=Image.new('RGB',(w,h));q=im.load()
import math
for yy in range(h):
    for xx in range(w):
        a=math.sin(xx/260+yy/420)+math.sin(yy/310-xx/380);k=(a+2)/4;q[xx,yy]=(int(255*(.35+.65*k)),int(255*(.08+.5*k*k)),int(255*(.45-.35*k)))
d=ImageDraw.Draw(im);d.text((w/2,330),'20:27',font=fo(230),fill='white',anchor='mm');im.save(O+'man.png')
