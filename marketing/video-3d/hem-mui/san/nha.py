"""Nhà ống Việt Nam và rào tôn quanh sân: có ban công, mái hiên, bồn nước, cục nóng, ăng-ten, cửa sổ lùi vào tường"""
import bpy,bmesh,math,random
from mathutils import Vector,Matrix
from van import V,lin,xong
import san as S
MAU=['#c98a5c','#8a73a8','#c97a80','#6b9a96','#d3ab68','#7f8fb8','#b86f58']
def _vl_tuong(ten,h):
    v=V(ten);o=v.toado('Object');k=v.on(.9,9,o,.65);r=v.dai(v.on(1.6,8,v.toado('Object',(2.6,2.6,.12)),.65),.5,.74,0,.7);c=v.tron(v.dai(k,.35,.7,0,.45),lin(h),lin('#b9a79a'));c=v.tron(r,c,lin('#4a3f46'),'MULTIPLY');t=v.dai(v.on(2.2,9,o,.7),.62,.65);c=v.tron(t,c,lin('#8d8078'));return v.dat(Base_Color=c,Roughness=.85,Normal=v.bump(v.toan('SUBTRACT',v.on(16,7,o,.7),t),.35,.015))
def _bo():
    g=bpy.data.materials.get
    if g('nha-khung'):return {k:g('nha-'+k)for k in('khung','kinh','den','ton','sat','inox','la','vai0','vai1','vai2')}
    n=S.vl_nhua;B=dict(khung=n('nha-khung','#e6dcc8',.7),kinh=n('nha-kinh','#232a44',.12,.1),sat=n('nha-sat','#2c3440',.5),ton=n('nha-ton','#8a5348',.55),inox=n('nha-inox','#aeb6bd',.25,.2),la=n('nha-la','#2f6b3f',.6),vai0=n('nha-vai0','#e8455a',.9),vai1=n('nha-vai1','#f0e6d2',.9),vai2=n('nha-vai2','#2fa59a',.9),den=S.vl_sang('nha-den','#ffc777',2.4));return B
class Gom:
    """một lưới nhiều chất liệu"""
    def __init__(s):s.bm=bmesh.new();s.m=[]
    def _g(s,F,m):
        if m not in s.m:s.m.append(m)
        for f in F:f.material_index=s.m.index(m)
    def hop(s,x,y,z,w,d,h,m,r=None):
        q=bmesh.ops.create_cube(s.bm,size=1,matrix=Matrix.Translation((x,y,z))@(r or Matrix.Identity(4))@Matrix.Diagonal((w,d,h,1)));s._g({f for v in q['verts']for f in v.link_faces},m)
    def tru(s,p,q,r,m,n=10,r2=None):
        p,q=Vector(p),Vector(q);d=q-p;o=bmesh.ops.create_cone(s.bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=d.length,matrix=Matrix.Translation((p+q)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4());F={f for v in o['verts']for f in v.link_faces};s._g(F,m)
        for f in F:f.smooth=len(f.verts)==4
    def xong(s,ten):
        me=bpy.data.meshes.new(ten);s.bm.normal_update();s.bm.to_mesh(me);s.bm.free();[me.materials.append(m)for m in s.m];o=bpy.data.objects.new(ten,me);S.col().link(o);return o
def nha(x,y,h,rong=2.,sau=3.,quay=0,hat=0,sang=.4):
    """mặt tiền ở -y (trước khi quay), chân ở z=0"""
    R=random.Random(hat);B=_bo();mau=MAU[hat%len(MAU)];t=bpy.data.materials.get('nha-t'+mau)or _vl_tuong('nha-t'+mau,mau);g=Gom();w=rong;f=-sau/2;g.hop(0,0,h/2,w-.02,sau,h,t);T=max(2,round(h/2.9));ht=h/T
    for i in range(T):
        z=i*ht;g.hop(0,f-.03,z+ht-.06,w+.02,.10,.12,B['khung'])
        if i==0:continue
        ban=R.random()<.6;n=1 if ban else 2
        for k in range(n):
            cx=0 if n==1 else(-w*.24,w*.24)[k];cw=w*.56 if n==1 else w*.32;ch=ht*.62 if n==1 else ht*.42;cz=z+ch/2+(.08 if n==1 else ht*.28);on=R.random()<sang
            g.hop(cx,f-.02,cz,cw+.12,.06,ch+.12,B['khung']);g.hop(cx,f-.045,cz,cw,.03,ch,B['den']if on else B['kinh']);g.hop(cx,f-.07,cz,.035,.03,ch,B['khung']);g.hop(cx,f-.07,cz+ch*.22,cw,.03,.03,B['khung'])
            if R.random()<.4:
                for q in range(5):g.tru((cx-cw/2+q*cw/4,f-.12,cz-ch/2),(cx-cw/2+q*cw/4,f-.12,cz+ch/2),.009,B['sat'],5)
            if R.random()<.55:g.hop(cx,f-.32,cz+ch/2+.12,cw+.26,.62,.03,B[f'vai{R.randrange(3)}']if R.random()<.6 else B['ton'],Matrix.Rotation(.42,4,'X'))
        if ban:
            g.hop(0,f-.42,z+.04,w-.04,.84,.10,B['khung']);[g.tru((a,f-.80,z+.08),(b,f-.80,z+.08),.016,B['sat'],6)for a,b in((-w/2+.05,w/2-.05),)];g.tru((-w/2+.05,f-.80,z+.88),(w/2-.05,f-.80,z+.88),.022,B['sat'],6)
            for q in range(13):a=-w/2+.05+q*(w-.1)/12;g.tru((a,f-.80,z+.08),(a,f-.80,z+.88),.009,B['sat'],5)
            for s in(-1,1):g.tru((s*(w/2-.05),f-.80,z+.88),(s*(w/2-.05),f,z+.88),.018,B['sat'],6)
            for q in range(R.randrange(2,5)):
                a=R.uniform(-w*.4,w*.4);g.tru((a,f-.62,z+.09),(a,f-.62,z+.28),.09,B['ton'],10,.12)
                for _ in range(9):b=R.random()*6.28;g.hop(a+math.cos(b)*.12,f-.62+math.sin(b)*.12,z+.42+R.random()*.22,.05,.02,.30,B['la'],Matrix.Rotation(b,4,'Z')@Matrix.Rotation(R.uniform(.3,1.),4,'Y'))
            if R.random()<.7:
                g.tru((-w/2+.1,f-.7,z+1.75),(w/2-.1,f-.7,z+1.75),.010,B['inox'],6);a=-w*.4
                while a<w*.34:q=R.uniform(.22,.36);g.hop(a+q/2,f-.7,z+1.75-R.uniform(.24,.34),q,.02,.55,B[f'vai{R.randrange(3)}'],Matrix.Rotation(R.uniform(-.08,.08),4,'Y'));a+=q+.05
        elif R.random()<.7:a=R.choice((-1,1))*w*.3;g.hop(a,f-.18,z+.28,.62,.28,.46,B['khung']);g.tru((a,f-.325,z+.28),(a,f-.33,z+.28),.17,B['sat'],20)
    g.hop(0,f+.06,h+.22,w,.12,.44,t);g.hop(0,f+.06,h+.46,w+.08,.2,.06,B['khung'])      # tường chắn mái
    k=hat%3
    if k==0:g.tru((.3,.1,h+.95),(-.5,.1,h+.95),.32,B['inox'],20);[g.tru((a,b,h),(a,b,h+.7),.02,B['sat'],6)for a in(-.4,.2)for b in(-.15,.35)]
    elif k==1:g.hop(0,.3,h+1.0,w*.8,1.5,.05,B['ton'],Matrix.Rotation(-.16,4,'X'));[g.tru((a,-.3,h),(a,-.3,h+.95),.03,B['sat'],6)for a in(-w*.35,w*.35)]
    else:g.hop(.2,.4,h+.7,w*.55,1.2,1.4,t);g.tru((-.6,0,h),(-.6,0,h+1.9),.014,B['sat'],5);[g.tru((-.6-.5+q*.1,0,h+1.3+q*.1),(-.6+.5-q*.1,0,h+1.3+q*.1),.008,B['sat'],5)for q in range(5)]
    return S.vat(g.xong('nha'),(x,y,0),(0,0,quay))
def rao(x,y0,y1,cao=2.5,mat=1):
    """rào tôn sóng có tranh phun, cọc sắt, mép răng cưa vì các tấm lệch nhau. mat: +1 mặt trước quay về -x"""
    son=S.vl_son('son-rao','hong.jpg','#7d8a92',.56,.42,.12);sat=_bo()['sat'];R=random.Random(int(x*10)+3);y=y0;i=0
    while y<y1-.1:
        w=min(1.05,y1-y);h=cao+R.uniform(-.10,.14);ng=R.uniform(-.02,.02);n=60;P=[];U=[]
        for a in range(n+1):
            v=a/n;dx=.018*math.sin(v*w/.076*math.tau);P.append([(x-mat*(dx+ng),y+v*w,z)for z in(.03,h)]);U.append([(((y-y0)+v*w)/4.4*1.3+.1,z/2.6)for z in(.03,h)])
        import tap2;tap2.luoi('rao-ton',P,U,son);S.ong('coc-rao',[(x+mat*.06,y,0),(x+mat*.06,y,cao+.25)],.028,sat);y+=1.0;i+=1
    for z in(.5,cao-.35):S.ong('coc-rao',[(x+mat*.05,y0,z),(x+mat*.05,y1,z)],.02,sat)
def quanh():
    """hai bên hông và sau lưng máy, khung 'toan' không thấy"""
    rao(7.6,-9,5.1,2.5,1);rao(-7.6,-9,5.1,2.4,-1);R=random.Random(8)
    for s in(-1,1):
        for i in range(8):nha(s*(11.2+R.random()*1.2),-10+i*2.25,R.choice((5.6,6.4,7.6,8.8)),2.15,3.2,-90*s,hat=i*3+(s>0)*5+1,sang=.45)
    sat=_bo()['sat'];bt=S.vl_bt('be-tong-cot');R=random.Random(4)          # cột điện và bó dây hai bên
    for s in(-1,1):
        Y=(-11.5,-3.6,3.9,11.);X=s*8.7
        for y in Y:
            g=Gom();g.tru((0,0,0),(0,0,7.6),.15,bt,14,.10)
            for z in(7.2,6.6):g.hop(0,0,z,1.3,.09,.09,sat);[g.tru((a,0,z+.04),(a,0,z+.20),.035,_bo()['khung'],10,.02)for a in(-.55,-.2,.2,.55)]
            g.hop(-s*.02,-.24,2.6,.42,.24,.6,_bo()['khung']);g.tru((0,-.16,5.6),(0,-.16,5.9),.16,sat,14);S.vat(g.xong('cot-dien'),(X,y,0),(0,0,R.uniform(-4,4)))
        for a,b in zip(Y,Y[1:]):
            for k in range(11):dx=(-.55,-.2,.2,.55)[k%4]if k<8 else R.uniform(-.1,.1);z=7.4 if k<4 else 6.8 if k<8 else 5.7-.12*(k-8);S.ong('day-dien',S.vong((X+dx,a,z),(X+dx,b,z+R.uniform(-.05,.05)),R.uniform(.25,.75),18),.011 if k<8 else .02,bpy.data.materials['nhua-den'])
            S.ong('day-dien',S.vong((X,b,5.8),(s*4.6,b+R.uniform(-2,2),7.3),.6,18),.014,bpy.data.materials['nhua-den'])
