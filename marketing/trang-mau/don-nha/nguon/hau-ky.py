# Ghép phim căn nhà với phần trang web, chỉnh màu, quầng sáng, hạt phim, chữ. python hauky.py <thư mục phim> <thư mục web> <ra> [chỉ các khung a,b,c]
import sys,os,numpy as np;from PIL import Image,ImageDraw,ImageFont,ImageFilter
from multiprocessing import Pool
A,B,O=sys.argv[1:4];F=30;NP=255;OFF=246;W,H=1080,1920;os.makedirs(O,exist_ok=True)     # web khung 0 trùng phim khung 246 (8,2 giây)
G=os.path.dirname(os.path.abspath(__file__));ph=lambda c:ImageFont.truetype(G+'/paytone-one.ttf',c)
em=lambda x:(lambda k:k*k*(3-2*k))(max(0,min(1,x)));yy,xx=np.mgrid[0:H,0:W].astype('f4');VI=1-.30*np.clip((((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2),0,1.4)**1.5
CHU=[(.0,3.05,'23:40 vẫn có|người hỏi giá',120),(4.0,7.6,'Để trang|trả lời giùm',120)]
def chu(im,t):
    for a,b,s,c in CHU:
        k=min(em((t-a+(.4 if a==0 else 0))/.4),em((b-t)/.35))
        if k<=0:continue
        l=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(l);y=225+(1-em((t-a+(.4 if a==0 else 0))/.5))*24
        bo=Image.new('RGBA',(W,H),(0,0,0,0));e=ImageDraw.Draw(bo)
        for r in s.split('|'):e.text((70,y),r,font=ph(c),fill=(0,0,0,150));d.text((70,y),r,font=ph(c),fill=(255,255,255,255));y+=c*1.12
        l=Image.alpha_composite(bo.filter(ImageFilter.GaussianBlur(16)),l);l.putalpha(l.getchannel('A').point(lambda v:int(v*k)));im=Image.alpha_composite(im.convert('RGBA'),l).convert('RGB')
    d=ImageDraw.Draw(im);tr=t<9.0 or t>OFF/F+9.9;d.text((70,150),'Quảng cáo. Tiệm và tin nhắn trong clip là ví dụ',font=ph(30),fill=(255,255,255) if t<7.2 or t>OFF/F+9.9 else (43,25,22));return im
def phim(i):
    a=np.asarray(Image.open(f'{A}/{min(i,NP-1):04d}.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype('f4')/255;n=em((i/F-6)/2)
    s=Image.fromarray((np.clip(a-.62,0,1)*255/.38).astype('u1')).resize((W//4,H//4),Image.BILINEAR);q=sum(np.asarray(s.filter(ImageFilter.GaussianBlur(r)).resize((W,H),Image.BILINEAR)).astype('f4')/255*w for r,w in((5,.16),(18,.16)))
    a=1-(1-a)*(1-q*(1-.75*n))
    # nền giấy kéo về đúng vàng của trang khi trời sáng, đồ trong nhà giữ nguyên
    m=a.max(2,keepdims=True)+1e-4;r=a/m;d=((r[...,1:2]-.82)/.07)**2+((r[...,2:3]-.52)/.13)**2;w=np.exp(-d)*n;a=a*(1-w)+w*m*np.array([1.03,.835,.33],'f4')
    l=a.mean(2,keepdims=True);a=l+(a-l)*(1.08);return np.clip(a,0,1)
def web(j):return np.asarray(Image.open(f'{B}/{j:04d}.jpg').convert('RGB')).astype('f4')/255
def go(i):
    p=f'{O}/{i:04d}.jpg'
    if os.path.exists(p) and len(sys.argv)<5:return
    k=em((i-OFF)/9.)if i>=OFF else 0;x=0
    if k<1:x=phim(i)*(1-k)
    if k>0:x=x+web(i-OFF)*k
    vn=VI[...,None]*1.0;s=1-.55*em((i/F-6)/2)+.35*em((i/F-OFF/F-9.6)/1);x=x*(1-s*(1-vn))
    r=np.random.default_rng(i);h=r.standard_normal((H//2,W//2)).astype('f4');h=np.asarray(Image.fromarray(h).resize((W,H),Image.BICUBIC));x=x+h[...,None]*.013*(1-.5*x.mean(2,keepdims=True))
    chu(Image.fromarray((np.clip(x,0,1)*255+.5).astype('u1')),i/F).save(p,quality=96,subsampling=0)
if __name__=='__main__':
    n=OFF+len([f for f in os.listdir(B) if f.endswith('.jpg')]);L=[int(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else range(n)
    with Pool(int(os.environ.get('LUONG','4'))) as P:P.map(go,L,2)
    print(len(L),'khung')
