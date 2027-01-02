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
mach('bo',1200,3600,'#10231f','#1d3b34',210);mach('cap',1600,800,'#3a2413','#8a5a22',60,14)
# nhãn pin
w,h=1600,3400;im=Image.new('RGB',(w,h),'#141518');d=ImageDraw.Draw(im)
d.rounded_rectangle((70,90,w-70,h-90),40,outline='#26282c',width=5)
d.text((150,260),'3095 mAh',font=fo(150),fill='#e9ebee');d.text((150,440),'Li-ion  3.83 V  11.9 Wh',font=fo(64),fill='#aeb3ba')
y=620
for s in('PIN SẠC LITHIUM-ION','KHÔNG ĐÂM THỦNG, BẺ CONG, ĐỐT','GIỮ XA NGUỒN NHIỆT TRÊN 60°C','THU GOM TÁI CHẾ, KHÔNG BỎ THÙNG RÁC'):d.text((150,y),s,font=fo(44),fill='#8f959d');y+=72
x=150
for i in range(90):
    q=random.choice([4,4,8,12]);d.rectangle((x,y+60,x+q,y+210),fill='#d8dade');x+=q+random.choice([5,8,11])
    if x>980:break
d.text((150,y+230),'MA-2701-0102-LED358',font=fo(40),fill='#9aa0a8')
d.ellipse((w-430,y+40,w-250,y+220),outline='#d8dade',width=10);d.line((w-340,y+70,w-385,y+185),fill='#d8dade',width=10);d.line((w-340,y+70,w-295,y+185),fill='#d8dade',width=10);d.line((w-385,y+185,w-295,y+185),fill='#d8dade',width=10)
im.save(O+'pin.png')
