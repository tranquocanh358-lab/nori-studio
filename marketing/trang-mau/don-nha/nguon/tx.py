# Vẽ các tấm hoa văn dùng trong căn nhà: gạch bông, gạch men, chăn hoa, lịch bloc, chiếu. Tất cả tự vẽ bằng mã.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random, os
O=os.path.dirname(os.path.abspath(__file__))+'/tx/'; os.makedirs(O,exist_ok=True)
def h(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def gach_bong(ten,nen,a,b,c,n=1024):
    # một viên 1024, vẽ một góc phần tư rồi lật bốn phía cho đối xứng
    S=2; N=n*S; im=Image.new('RGB',(N,N),h(nen)); d=ImageDraw.Draw(im); m=N//2
    def tron(x,y,r,f): d.ellipse([x-r,y-r,x+r,y+r],fill=h(f))
    for x in (0,N):
        for y in (0,N):
            tron(x,y,N*.40,a); tron(x,y,N*.345,nen); tron(x,y,N*.30,b); tron(x,y,N*.13,nen); tron(x,y,N*.085,a)
    # hoa tám cánh ở giữa
    for k in range(8):
        t=k*math.pi/4; L=N*(.235 if k%2==0 else .20); w=N*(.068 if k%2==0 else .05); P=[]
        for i in range(41):
            u=i/40; r=u*L; s=w*math.sin(math.pi*u**.8); P.append((m+r*math.cos(t)-s*math.sin(t),m+r*math.sin(t)+s*math.cos(t)))
        for i in range(40,-1,-1):
            u=i/40; r=u*L; s=-w*math.sin(math.pi*u**.8); P.append((m+r*math.cos(t)-s*math.sin(t),m+r*math.sin(t)+s*math.cos(t)))
        d.polygon(P,fill=h(c if k%2==0 else a))
    tron(m,m,N*.055,nen); tron(m,m,N*.034,c)
    for x,y in((m,N*.055),(m,N*.945),(N*.055,m),(N*.945,m)): d.polygon([(x,y-N*.05),(x+N*.05,y),(x,y+N*.05),(x-N*.05,y)],fill=h(c))
    im=im.resize((n,n),Image.LANCZOS); d=ImageDraw.Draw(im); d.rectangle([0,0,n-1,n-1],outline=h('#8d8580'),width=5); im.save(O+ten+'.png')
gach_bong('bong1','#F3E7DA','#2F7F7A','#D98E8A','#7E2338')
gach_bong('bong2','#F2EAE2','#C9685F','#E7C9BE','#5B6E78')
def gach(ten,mau,mach,cot,hang,lech=0,n=1024,sai=6,g=7):
    random.seed(4); im=Image.new('RGB',(n,n),h(mach)); d=ImageDraw.Draw(im); w=n/cot; k=n/hang
    for j in range(hang):
        for i in range(-1,cot+1):
            c=h(random.choice(mau)) if isinstance(mau,list) else h(mau); e=random.randint(-sai,sai); c=tuple(max(0,min(255,v+e)) for v in c)
            x=i*w+(lech*w if j%2 else 0); d.rounded_rectangle([x+g/2,j*k+g/2,x+w-g/2,(j+1)*k-g/2],radius=4,fill=c)
    im.save(O+ten+'.png')
gach('men-trang',['#F4F1EC','#F1EDE6'],'#CFC6BD',4,8,.5)       # gạch thẻ ốp bếp
gach('men-tam',['#EFB9B6','#F2C4C0','#EBB0AE'],'#F7EFEA',5,5)    # gạch vuông ốp phòng tắm
gach('san-tam',['#6B2A3C','#73303F','#632536'],'#C9B4AE',8,8,g=9)   # gạch nhỏ lát sàn phòng tắm
gach('san-bep',['#C9745C','#CF7D64','#C06C55'],'#E0C9BA',3,3,g=10)   # gạch tàu
gach('via-he',['#B9B0AA','#AFA6A0','#C2B9B2'],'#8F8781',4,4,g=10)
# ván gỗ
random.seed(7); im=Image.new('RGB',(1024,1024)); d=ImageDraw.Draw(im)
for j in range(8):
    x=0
    while x<1024:
        w=random.randint(300,620); e=random.randint(-10,10); d.rectangle([x,j*128,x+w,j*128+127],fill=(186+e,134+e,92+e)); 
        for _ in range(26):
            y=j*128+random.randint(2,124); q=random.randint(-9,5)+e; d.line([(x,y),(x+w,y+random.randint(-3,3))],fill=(180+q,127+q,86+q),width=random.randint(1,3))
        d.line([(x,j*128),(x,j*128+127)],fill=(110,72,48),width=2); x+=w
    d.line([(0,j*128),(1024,j*128)],fill=(110,72,48),width=2)
im.filter(ImageFilter.GaussianBlur(.6)).save(O+'van.png')
# chăn hoa kiểu bà ngoại
random.seed(12); N=1400; im=Image.new('RGB',(N,N),h('#F6E9E4')); d=ImageDraw.Draw(im)
def hoa(x,y,r,c1,c2,g0):
    for l in range(3):
        t=g0+l*2.1; P=[(x+math.cos(t)*r*1.75,y+math.sin(t)*r*1.75),(x+math.cos(t+.45)*r*1.15,y+math.sin(t+.45)*r*1.15),(x,y),(x+math.cos(t-.45)*r*1.15,y+math.sin(t-.45)*r*1.15)]; d.polygon(P,fill=h('#3F8C84'))
    for k in range(7):
        t=g0+k*math.tau/7; X=x+math.cos(t)*r*.62; Y=y+math.sin(t)*r*.62; d.ellipse([X-r*.46,Y-r*.46,X+r*.46,Y+r*.46],fill=h(c1))
    for k in range(5):
        t=g0+.3+k*math.tau/5; X=x+math.cos(t)*r*.3; Y=y+math.sin(t)*r*.3; d.ellipse([X-r*.3,Y-r*.3,X+r*.3,Y+r*.3],fill=h(c2))
    d.ellipse([x-r*.17,y-r*.17,x+r*.17,y+r*.17],fill=h('#F0A81C'))
P=[]
for _ in range(5000):
    x,y=random.random()*N,random.random()*N; r=random.choice([62,62,44,28])
    if all(min(abs(x-a),N-abs(x-a))**2+min(abs(y-b),N-abs(y-b))**2>(r+q)**2*2.0 for a,b,q in P): P.append((x,y,r))
for x,y,r in P:
    c=random.choice([('#D7263D','#A31A30'),('#E77C86','#D7263D'),('#E77C86','#F6C2C4')]); g0=random.random()*6
    for ax in(-N,0,N):
        for ay in(-N,0,N): 
            if -120<x+ax<N+120 and -120<y+ay<N+120: hoa(x+ax,y+ay,r,*c,g0)
im.resize((1024,1024),Image.LANCZOS).save(O+'chan.png')
# lịch bloc: tờ ngày 6 tháng 2 năm 2027, thứ bảy, mùng 1 Tết
import os; F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../video-3d/src/phong/bevietnam-900.ttf')
im=Image.new('RGB',(640,900),h('#FBF7F1')); d=ImageDraw.Draw(im); R=h('#D7263D')
d.rectangle([0,0,640,120],fill=R); f=lambda s:ImageFont.truetype(F,s)
d.text((320,60),'THÁNG 2',font=f(64),fill='white',anchor='mm'); d.text((320,430),'6',font=f(520),fill=R,anchor='mm')
d.text((320,735),'THỨ BẢY',font=f(70),fill=R,anchor='mm'); d.text((320,825),'Mùng 1 Tết Đinh Mùi',font=f(42),fill=h('#4B1028'),anchor='mm'); im.save(O+'lich.png')
# tranh treo: núi, mặt trời, thuyền thúng
im=Image.new('RGB',(900,640),h('#F6D9CF')); d=ImageDraw.Draw(im); d.ellipse([560,90,740,270],fill=h('#D7263D'))
d.polygon([(0,400),(180,210),(330,360),(520,170),(760,400),(900,330),(900,640),(0,640)],fill=h('#7FB0A8')); d.rectangle([0,430,900,640],fill=h('#2F7F7A'))
for i in range(9): d.line([(40+i*97%800,470+i*17),(160+i*97%800,470+i*17)],fill=h('#CFE3DD'),width=5)
d.chord([330,440,560,580],0,180,fill=h('#7A3B22')); im.save(O+'tranh.png')
