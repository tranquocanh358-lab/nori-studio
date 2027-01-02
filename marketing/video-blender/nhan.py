# gắn tên lớp lên ảnh: python3 nhan.py <ảnh.png> <ra.jpg> <nhãn.json>   x âm là canh mép phải; mục cuối = 1 là nhãn vàng
import sys,json,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
G=os.path.dirname(os.path.abspath(__file__));K=2
def f(s,w):
    a=ImageFont.truetype(G+'/../video-3d/src/phong/brico.ttf',s*K)
    try:
        ax=a.get_variation_axes();a.set_variation_by_axes([w if b'eight' in x['name'] else min(max(s,x['minimum']),x['maximum']) if b'ptical' in x['name'] else x['default'] for x in ax])
    except OSError:pass
    return a
im=Image.open(sys.argv[1]).convert('RGB').resize((1080*K,1920*K),Image.LANCZOS);B,T=f(46,800),f(30,500);bo=Image.new('RGBA',im.size);sh=Image.new('L',im.size);d=ImageDraw.Draw(bo);e=ImageDraw.Draw(sh)
for a,b,x,y,(px,py),*v in json.load(open(sys.argv[3])):
    w=max(d.textlength(a,B),d.textlength(b,T))/K+44;h=122;X=x if x>0 else 1080+x-w;nen=(255,214,10,255) if v else (255,255,255,240);R=[c*K for c in(X,y,X+w,y+h)]
    cx=min(max(px,X+30),X+w-30);cy=y if py<y else y+h if py>y+h else y+h/2
    if y<=py<=y+h:cx=X if px<X else X+w
    d.line([(cx*K,cy*K),(px*K,py*K)],fill=nen,width=3*K);e.line([(cx*K,cy*K),(px*K,py*K)],fill=90,width=7*K)
    d.ellipse([(px-15)*K,(py-15)*K,(px+15)*K,(py+15)*K],outline=nen,width=3*K);d.ellipse([(px-7)*K,(py-7)*K,(px+7)*K,(py+7)*K],fill=nen)
    d.rounded_rectangle(R,26*K,fill=nen);e.rounded_rectangle([R[0],R[1]+6*K,R[2],R[3]+6*K],26*K,fill=110)
    d.text(((X+22)*K,(y+10)*K),a,font=B,fill='#14171c');d.text(((X+22)*K,(y+70)*K),b,font=T,fill='#3c424b')
im=im.convert('RGBA');im.paste(Image.new('RGBA',im.size,(10,14,22,255)),(0,0),sh.filter(ImageFilter.GaussianBlur(9*K)));im.alpha_composite(bo);im.convert('RGB').resize((1080,1920),Image.LANCZOS).save(sys.argv[2],quality=95)
