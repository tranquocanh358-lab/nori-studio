# bản nháp chuyện: tranh của Raphael chạy theo tiếng. python nhap47.py n5.jpg n4.jpg thu/ am.wav ra.mp4
import sys,json,math,subprocess as sp,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
a,b,T,am,ra=sys.argv[1:];A=Image.open(a).convert('RGB');Bn=Image.open(b).convert('RGB')
o5=lambda k:A.crop((7+331*((k-1)%6),48+(622 if k>6 else 0),331+331*((k-1)%6),622+(622 if k>6 else 0)))
o4=lambda k:Bn.crop((8+332*((k-1)%7),52+(584 if k>7 else 0),332+332*((k-1)%7),583+(584 if k>7 else 0)))
W,H,F=720,1280,30
def to(im):s=max(W*1.35/im.width,H*1.35/im.height);return im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2))
I={('5',k):to(o5(k))for k in range(1,13)};I.update({('4',k):to(o4(k))for k in(2,3,6)})
# (đầu, tranh, tâm x,y và cỡ lúc đầu -> lúc cuối, rung)
C=[(0,('5',1),.5,.52,1,.5,.42,.72,0),(1.5,('5',1),.52,.42,.68,.5,.5,.62,1),(2.5,('4',2),.5,.5,1,.52,.45,.85,0),(4,('4',3),.5,.5,1,.5,.48,.88,0),(7,('5',2),.5,.5,1,.45,.42,.8,0),(9.3,('5',3),.5,.55,1,.5,.68,.85,0),(12,('5',3),.5,.72,.8,.6,.75,.72,0),(14,('5',3),.75,.42,.62,.78,.42,.56,0),(15.4,('5',2),.42,.35,.6,.42,.33,.56,0),(16.5,('5',11),.2,.36,.5,.24,.34,.36,1),(18.2,('5',4),.5,.5,1,.45,.42,.85,1),(20.3,('5',4),.6,.42,.6,.62,.4,.55,0),(21.6,('5',5),.5,.55,1,.5,.42,.78,0),(24.5,('5',5),.5,.42,.75,.5,.42,.7,1),(25.4,('5',5),.45,.4,.6,.42,.38,.34,0),(27.45,('5',6),.5,.5,1,.5,.5,.93,0),(29,('5',7),.5,.5,1,.5,.42,.62,0),(33,('5',8),.4,.55,.95,.6,.4,.8,1),(35.2,('5',8),.7,.45,.6,.72,.32,.6,0),(38.3,('5',9),.5,.5,1,.5,.42,.8,1),(40.2,('5',9),.5,.36,.55,.52,.34,.45,0),(41.7,('5',10),.4,.6,.8,.6,.42,.7,1),(43.3,('5',10),.7,.36,.52,.68,.36,.48,0),(44.6,('5',10),.5,.5,1,.55,.5,.9,1),(46,('5',11),.5,.5,1,.5,.5,1,0),(48.5,('5',11),.6,.5,.9,.65,.5,.6,1),(51.9,('5',11),.22,.72,.5,.22,.7,.46,0),(53.5,('5',4),.4,.45,.85,.38,.42,.75,0),(57,('5',12),.5,.62,.75,.6,.35,.8,0),(60.6,('5',11),.22,.7,.55,.2,.68,.4,0)]
PH=json.load(open(T+'/phu-de.json'));TH={0:'Thôi, nghỉ! Cái ván này nó ghét tao.',1:'Nhấc chân lên. Quét.',2:'Mày toàn ngó cái ghế.',3:'Ngó đâu, tới đó.',4:'Ủa? Mày biết trượt hả?',5:'Biết quét.',6:'Tránh ra! Coi anh nè!',7:'Ui. Rớt.',8:'Ê, thắng sao? Thắng sao?!',9:'Ơ, tối thui.',19:'Khoan, khoan, khoan!',10:'Tao, tao làm được hả?',11:'Ờ. Có té đâu.',16:'Mâm sao vậy con?',17:'Con quét hơi mạnh.',21:'Ủa. Quét tới trên đó luôn hả?',15:'Không sao!'}
MAU=dict(de='#FFC926',vit='#7FD8FF',trau='#C9E08A',ga='#FF8A6A',rua='#B9F0B0');f=ImageFont.truetype('/home/user/nori-studio/marketing/video-3d/src/phong/bevietnam-900.ttf',44);fn=ImageFont.truetype('/home/user/nori-studio/marketing/video-3d/src/phong/bevietnam-900.ttf',20)
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',am,'-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',ra],stdin=sp.PIPE)
for n in range(int(63.6*F)):
    t=n/F;k=max(i for i,c in enumerate(C)if c[0]<=t);c=C[k];e=C[k+1][0]if k+1<len(C)else 63.6;q=(t-c[0])/(e-c[0]);q=q*q*(3-2*q)*.6+q*.4;im=I[c[1]]
    x,y,s=[c[2+i]+(c[5+i]-c[2+i])*q for i in range(3)];r=c[8]*math.exp(-(t-c[0])*7);w=min(im.width,im.height*W/H)*s;h=w*H/W;X=x*im.width+math.sin(t*71)*r*26;Y=y*im.height+math.cos(t*83)*r*26;X=min(max(X,w/2),im.width-w/2);Y=min(max(Y,h/2),im.height-h/2)
    g=im.resize((W,H),Image.BILINEAR,(X-w/2,Y-h/2,X+w/2,Y+h/2))
    if t<27.55 and t>27.45 or 45.97<t<46.05:g=ImageEnhance.Brightness(g).enhance(.1 if t<30 else 1.8)
    d=ImageDraw.Draw(g)
    if t<4:d.text((W/2,70),'BẢN NHÁP CHUYỆN',font=fn,fill='#ffffff',anchor='mm',stroke_width=3,stroke_fill='#1a1024')
    for i,ai,t0,t1 in PH:
        if t0<=t<max(t1,t0+.8)+.12:
            L=[TH[i]]if f.getlength(TH[i])<W-80 else None
            if not L:z=TH[i].split();m=min(range(1,len(z)),key=lambda j:abs(f.getlength(' '.join(z[:j]))-f.getlength(' '.join(z[j:]))));L=[' '.join(z[:m]),' '.join(z[m:])]
            for j,l in enumerate(L):d.text((W/2,985+j*56),l,font=f,fill=MAU[ai],anchor='mm',stroke_width=7,stroke_fill='#1a1024')
            break
    p.stdin.write(g.tobytes())
p.stdin.close();p.wait();print('xong')
