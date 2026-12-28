# Vẽ hoa văn cho con hẻm bằng PIL: gạch vỉa, tường graffiti, vạch phấn, bảng chữ. Không lấy hình ở đâu. python tx_hem.py
import os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G=os.path.dirname(os.path.abspath(__file__)); TX=G+'/tx/'; PH=G+'/../../src/phong/'
def ph(n,c): return ImageFont.truetype(PH+n+'.ttf',c)
def gach():      # 4m x 4m, ô 40cm so le
    S=1600; im=Image.new('RGB',(S,S),'#6E5E57'); d=ImageDraw.Draw(im); o=S//10
    for j in range(10):
        for i in range(-1,11):
            x=i*o+(o//2 if j%2 else 0); k=random.Random(j*31+i%10).uniform(.88,1.08)
            d.rectangle((x+3,j*o+3,x+o-3,j*o+o-3),fill=tuple(int(c*k) for c in (200,174,152)))
    im.save(TX+'gach.png')
def tranh():     # 6.4m x 3.2m
    W,H=2560,1280; im=Image.new('RGB',(W,H),'#D9C3A6'); d=ImageDraw.Draw(im)
    def p(m,*q): d.polygon([(x*W,y*H) for x,y in q],fill=m)
    p('#F3A92B',(.06,.10),(.52,.02),(.60,.46),(.10,.62)); p('#7A4BB0',(.40,.0),(.78,.05),(.70,.60),(.46,.55))
    p('#E2468C',(.70,.10),(.97,.03),(.93,.55),(.62,.72)); p('#F0762E',(.03,.62),(.30,.46),(.26,.96),(.05,.97))
    p('#2FA79B',(.04,.20),(.20,.12),(.16,.34),(.30,.30),(.10,.66),(.13,.42),(.02,.46))
    p('#33265E',(.14,.98),(.34,.52),(.42,.70),(.62,.40),(.70,.66),(.97,.44),(.97,.62),(.68,.86),(.60,.64),(.42,.92),(.36,.76),(.24,.98))
    p('#F4E9DA',(.22,.98),(.36,.62),(.43,.80),(.61,.52),(.68,.76),(.97,.52),(.97,.58),(.68,.83),(.61,.60),(.43,.88),(.36,.71),(.27,.98))
    p('#2FA79B',(.42,.98),(.60,.66),(.70,.86),(.97,.64),(.97,.97))
    p('#F3A92B',(.72,.97),(.98,.72),(.98,.97))
    im.save(TX+'tranh.png')
def phan():      # tường vạch phấn 2.4m x 1.2m, nền trong; 47 vạch, mỗi cụm 5
    im=Image.new('RGBA',(1600,800),(255,255,255,0)); d=ImageDraw.Draw(im); R=random.Random(47); n=0; x=90; y=90
    for c in range(10):
        for i in range(5):
            if n==47: break
            if i<4: a=(x+i*26+R.uniform(-3,3),y+R.uniform(-8,8),x+i*26+R.uniform(-6,6),y+120+R.uniform(-8,8))
            else: a=(x-20,y+96,x+98,y+24)
            d.line(a,fill=(248,244,235,235),width=9); n+=1
        x+=165
        if x>800: x=90; y+=180
    assert n==47; im=im.filter(ImageFilter.GaussianBlur(1.2)); im.save(TX+'phan.png')
def bang(ten,s,w,h,nen,muc,co,f):
    im=Image.new('RGB',(w,h),nen); d=ImageDraw.Draw(im); d.text((w/2,h/2),s,font=ph(f,co),fill=muc,anchor='mm'); im.save(TX+ten+'.png')
def ve():
    os.makedirs(TX,exist_ok=True); gach(); tranh(); phan(); bang('trada','TRÀ ĐÁ',900,520,'#F1E4CB','#C62A2A',230,'bevietnam-900'); bang('hemmui','HẺM MÙI',1200,320,'#F1E4CB','#2A2130',210,'bevietnam-900')
if __name__=='__main__': ve()
