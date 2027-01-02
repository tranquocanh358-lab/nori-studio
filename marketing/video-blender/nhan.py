# gắn tên lớp lên ảnh: python3 nhan.py <ảnh.png> <ra.jpg>
import sys,json
from PIL import Image,ImageDraw,ImageFont
import os
G=os.path.dirname(os.path.abspath(__file__))+'/../video-3d/src/phong/';f=lambda n,s:ImageFont.truetype(G+f'bevietnam-{n}.ttf',s)
im=Image.open(sys.argv[1]).convert('RGB').resize((1080,1920),Image.LANCZOS);P=json.load(open(sys.argv[1][:-3]+'json'));d=ImageDraw.Draw(im,'RGBA')
N=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/nhan.json'))
for k,(x,y,a,b,mau,*diem) in N.items():
    px,py=diem[0] if diem else P[k];B=f(900,42);T=f(700,30) if os.path.exists(G+'bevietnam-700.ttf') else f(900,28);w=max(d.textlength(a,B),d.textlength(b,T));phai=x>540;X=x-w if phai else x
    cx=X-14 if phai else X+w+14
    d.line([(cx,y+46),(px,py)],fill=(255,255,255,210),width=3);d.ellipse((px-9,py-9,px+9,py+9),fill=mau,outline=(255,255,255,255),width=3)
    for o in((0,3),(2,2)):d.text((X+o[0],y+o[1]),a,font=B,fill=(0,0,0,150));d.text((X+o[0],y+52+o[1]),b,font=T,fill=(0,0,0,150))
    d.text((X,y),a,font=B,fill=mau);d.text((X,y+52),b,font=T,fill='#ffffff')
im.save(sys.argv[2],quality=95)
