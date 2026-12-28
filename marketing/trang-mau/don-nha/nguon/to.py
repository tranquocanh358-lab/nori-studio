# Tờ nghiệm thu kẹp trên bìa. python to.py <rộng> <số mẫu>. Các dòng việc lấy thẳng từ index.html để không bao giờ lệch nhau
import sys,re,random,math,os; from PIL import Image,ImageDraw,ImageFont
G=os.path.dirname(os.path.abspath(__file__)); H=open(sys.argv[3] if len(sys.argv)>3 else G+'/../index.html',encoding='utf8').read().replace('&nbsp;',' ')
khu=[(re.sub(r', \d+ việc','',t),re.findall(r'<li><i></i>(.*?)</li>',u)) for t,u in re.findall(r'<h3>([^<]*?\d+ việc)</h3></div>\s*<ul class="viec"[^>]*>(.*?)</ul>',H,re.S)]
tong=sum(len(u) for _,u in khu); print(tong,[len(u) for _,u in khu]); assert tong==25
W,Q=1500,2120; f=lambda n,s:ImageFont.truetype(f'{G}/phong/{n}.ttf',s); im=Image.new('RGB',(W,Q),'#FFFDFB'); d=ImageDraw.Draw(im); C='#2B1916'; R=random.Random(3); but='#1F3F8F'
d.text((100,190),'Tờ nghiệm thu',font=f('pt',92),fill=C,anchor='ls'); d.text((1400,190),f'{tong} việc',font=f('pt',62),fill='#CF2338',anchor='rs')
def net(P,w): 
    for a,b in zip(P,P[1:]): d.line([a,b],fill=but,width=w); d.ellipse([b[0]-w/2,b[1]-w/2,b[0]+w/2,b[1]+w/2],fill=but)
y=250; k=0
for (t,u),m in zip(khu,('#E09A10','#CF2338','#17706A','#17706A')):
    d.rounded_rectangle([100,y,1400,y+56],10,fill=m); d.text((124,y+29),t,font=f('rsb',36),fill='white' if m!='#E09A10' else C,anchor='lm'); d.text((1360,y+29),'Đạt',font=f('rsb',32),fill='white' if m!='#E09A10' else C,anchor='rm'); y+=66
    for s in u:
        d.text((124,y+27),s,font=f('rs',36),fill=C,anchor='lm'); d.rounded_rectangle([1316,y+8,1354,y+46],7,outline=m,width=4)
        if k!=9:
            x=1318+R.uniform(-4,6); v=y+24+R.uniform(-4,4); net([(x,v),(x+7,v+9),(x+14,v+18),(x+28,v-6),(x+50+R.uniform(0,14),v-32-R.uniform(0,8))],7)
        else:
            w=d.textlength(s,font=f('rs',36)); net([(124+w/2+(w/2+44)*math.cos(q)*(1+.012*q),y+28+(33+1.2*q)*math.sin(q+.12)) for q in [i/60*6.9-2.4 for i in range(61)]],5); d.text((124+w+90,y+26),'làm lại chỗ này',font=f('ph',50),fill=but,anchor='lm')
        d.line([(100,y+56),(1400,y+56)],fill='#E4DDDA',width=2); y+=58; k+=1
    y+=16
print('cuối',y); im.save(G+'/tx/to.png')
if RONG:=int(sys.argv[1]):
    from doc_dung import *; import do
    moi(); g=vl('#8A5230',.45,phu=.35,van=.2); w,h_=.21,.297
    hop((-.122,-.172,0),(.122,.172,.004),g,bo=.0018)
    vai(1,1,vl('#fff',.8,anh='to',uv=True,van=0),lambda u,v:((u-.5)*w,(v-.5)*h_-.008,.0052+.004*max(0,(u-.72)/.28)**2*max(0,1-v*2.2)+.0012*math.sin(v*5+u*2)**2),50,60,day=.0004,phan=1)
    i=inox(.16); hop((-.06,.137,.004),(.06,.168,.0075),i,bo=.0015); hop((-.05,.126,.0085),(.05,.15,.0115),i,bo=.0014); ong([(-.05,.152,.012),(-.03,.166,.017),(.03,.166,.017),(.05,.152,.012)],.0032,i,cong=True)
    def bt():
        n=vl('#1F3F8F',.25,phu=.5); tru((0,0,0),.0042,.118,n,xoay=(math.pi/2,0,0),bo=.0006,n=32); tru((0,-.066,0),.0042,.016,i,r2=.0012,xoay=(math.pi/2,0,0),bo=.0002,n=32); tru((0,.063,0),.0043,.012,i,xoay=(math.pi/2,0,0),bo=.001,n=32); hop((-.0012,.03,.0042),(.0012,.066,.0062),i,bo=.0006)
    e=nhom((.098,-.118,.0115),-.42,f=bt); bongdat(0,3)
    den((-.35,.55,.75),(0,0,0),7,.25,'#FFF3E6'); den((.6,-.2,.5),(0,0,0),1.6,.5,'#FFE4E4')
    chup(G+'/ra/to.png',(.10,-.50,.70),(.004,-.006,0),66,RONG,int(RONG*1.28),int(sys.argv[2]),nen=(1,.97,.96),sang=.62,look='High Contrast',phoi=.32)
