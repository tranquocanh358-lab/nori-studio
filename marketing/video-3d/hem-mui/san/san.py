# Sân hip hop dưới gầm cầu vượt, cuối hẻm Mùi. Đơn vị mét. x ngang, y sâu (tường ở y=5), z lên.
import bpy,bmesh,math,os,sys,random
from mathutils import Vector,Matrix
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'../do-vat/van'))
import van;from van import V,lin,xong,hop,tron_xoay
rd=random.Random(4);col=lambda:bpy.context.scene.collection.objects
def vat(o,loc=(0,0,0),rot=(0,0,0),s=1,cha=None):
    o.location=loc;o.rotation_euler=[math.radians(a)for a in rot];o.scale=(s,s,s)if not hasattr(s,'__len__')else s
    if cha:o.parent=cha
    return o
def ban_sao(o): q=o.copy();col().link(q);return q
def nhom(ten,loc=(0,0,0),rot=(0,0,0),s=1): e=bpy.data.objects.new(ten,None);col().link(e);return vat(e,loc,rot,s)
def anh(v,f,vec=None): return v.n('TexImage',{'Vector':vec or v.n('TexCoord').outputs['UV']},image=bpy.data.images.load(os.path.join(D,'tx',f),check_existing=True)).outputs[0]
def vl_son(ten,f,nen='#8f877d',troc=.62,nh=.55,xam=.14):
    """Tranh phun trên bê tông: tróc lộ nền, bẩn chân tường, sần"""
    v=V(ten);o=v.toado('Object');A=v.n('HueSaturation',{'Saturation':1.25,'Value':1.,'Color':anh(v,f)}).outputs[0];k=v.on(1.6,10,o,.68);h=v.dai(k,troc,troc+.03);c=v.tron(xam,A,lin(nen));c=v.tron(h,c,v.tron(v.dai(v.on(4,8,o),.3,.7),lin(nen),lin('#6d665f')))
    c=v.tron(v.dai(v.on(.7,7,o,.6),.4,.75,0,.4),c,lin('#463b3a'),'MULTIPLY');b=v.on(14,8,o,.7)
    return v.dat(Base_Color=c,Roughness=v.dai(k,.3,.7,nh,nh+.3),Normal=v.bump(v.toan('SUBTRACT',v.toan('MULTIPLY',b,.5),v.toan('MULTIPLY',h,.8)),.5,.02))
def vl_san():
    v=V('san-son');o=v.toado('Object');A=v.n('HueSaturation',{'Saturation':1.25,'Value':.55,'Color':anh(v,'san.jpg')}).outputs[0];k=v.on(.55,9,o,.6);uot=v.dai(k,.53,.6);mon=v.dai(v.on(2.4,10,o,.7),.5,.62,0,.55);c=v.tron(mon,A,lin('#4a454f'));c=v.tron(v.dai(v.on(.9,8,o,.65),.35,.7,0,.45),c,lin('#5b5058'),'MULTIPLY')
    nut=v.dai(v.n('TexVoronoi',{'Vector':v.tron(.32,o,v.n('TexNoise',{'Vector':o,'Scale':1.1,'Detail':9.}).outputs[1]),'Scale':.55},feature='DISTANCE_TO_EDGE').outputs[0],0,.006,1,0);c=v.tron(v.toan('MULTIPLY',nut,.45),c,lin('#241d24'));c=v.tron(v.toan('MULTIPLY',uot,.5),c,lin('#1b1622'))
    return v.dat(Base_Color=c,Roughness=v.dai(uot,0,1,.5,.05),Normal=v.bump(v.toan('MULTIPLY',v.toan('SUBTRACT',v.on(16,8,o,.7),nut),v.dai(uot,0,1,1,.04)),.35,.015))
def vl_bt(ten='be-tong',a='#7c7681',b='#a09aa0'):
    v=V(ten);o=v.toado('Object');k=v.on(1.1,10,o,.65);vet=v.dai(v.on(2.2,8,v.toado('Object',(3,3,.18)),.6),.5,.75,0,.55);c=v.tron(vet,v.tron(v.dai(k,.3,.7),lin(a),lin(b)),lin('#3a343d'));return v.dat(Base_Color=c,Roughness=.85,Normal=v.bump(v.on(12,9,o,.7),.4,.02))
def vl_go(ten,a,b,doc=(.8,9,9)):
    v=V(ten);k=v.on(3,8,v.toado('Object',doc),.65);o=v.toado('Object');c=v.tron(v.dai(k,.3,.7),lin(a),lin(b));c=v.tron(v.dai(v.on(3,8,o,.7),.5,.75,0,.6),c,lin('#3a2a22'));return v.dat(Base_Color=c,Roughness=v.dai(k,.3,.7,.4,.75),Normal=v.bump(k,.3,.01))
def vl_nhua(ten,h,nh=.4,ban=.35):
    v=V(ten);o=v.toado('Object');k=v.on(5,8,o,.7);return v.dat(Base_Color=v.tron(v.dai(k,.5,.8,0,ban),lin(h),lin('#4a4048')),Roughness=v.dai(k,.3,.7,nh,nh+.3),Normal=v.bump(v.on(40,5,o),.12,.004))
def vl_sang(ten,h,luc): v=V(ten);return v.dat(Base_Color=(0,0,0,1),Emission_Color=lin(h),Emission_Strength=luc)
def tam(ten,p,m,uv=((0,0),(1,0),(1,1),(0,1))):
    bm=bmesh.new();l=bm.loops.layers.uv.new();f=bm.faces.new([bm.verts.new(x)for x in p])
    for q,u in zip(f.loops,uv):q[l].uv=u
    return xong(ten,bm,m,False)
def ong(ten,pts,r,m,kin=False,cyc=False):
    cu=bpy.data.curves.new(ten,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;s=cu.splines.new('POLY');s.points.add(len(pts)-1);s.use_cyclic_u=cyc
    for p,q in zip(s.points,pts):p.co=(*q,1)
    cu.materials.append(m);o=bpy.data.objects.new(ten,cu);col().link(o);return o
def vong(a,b,trung,n=24): return[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t-trung*4*t*(1-t))for t in(i/n for i in range(n+1))]
def dung(gio='chieu',tap=None):
    """gio: chieu | dem | cup_dien. tap=2: thêm đồ và chỗ diễn của tập 2 (xem tap2.py, duong.py)"""
    import duong as DG,tap2
    t2=tap==2;cup=gio=='cup_dien';gio='dem'if cup else gio;by0,by1=(DG.BE['y0'],DG.BE['y1'])if t2 else(-2.2,.4)
    bt=vl_bt();den=vl_nhua('nhua-den','#1d1a24',.45);tim=vl_nhua('mang-tim','#7a35d8',.35);thep=van.vl_kl('thep-ong','#b4b6c0',.25);go=vl_go('go-dan','#a9753f','#d9ab6c');gd=vl_go('go-thung','#4a2c1d','#84532f');vang=van.vl_kl('kl-vang','#e8b13a',.25);bia=vl_nhua('bia-cung','#b98a5a',.85,.6)
    H_=vl_sang('neon-hong','#ff2f86',16);N_=vl_sang('neon-ngoc','#19e6cc',12);B_=vl_sang('bong-den','#ffb45a',26)
    tam('san',[(-7,-7,0),(7,-7,0),(7,13,0),(-7,13,0)],vl_san());tam('san-xa',[(-30,-20,-.01),(30,-20,-.01),(30,30,-.01),(-30,30,-.01)],bt)
    tam('tuong',[(-8,5,0),(8,5,0),(8,5,5),(-8,5,5)],vl_son('tranh-tuong','tuong.jpg',troc=.66,xam=.05));hop('mu-tuong',16.2,.4,.16,bt,.02,(0,5.1,5.05))
    # ----- cầu vượt
    hop('mat-cau',9.6,30,.5,bt,.05,(0,0,8.1))
    for x in(-3.4,-1.15,1.15,3.4):hop('dam',.62,30,.95,bt,.06,(x,0,7.4))
    for y in(1.4,-7.5):
        hop('xa-mu',9.4,1.3,.85,bt,.12,(0,y,6.5))
        for x in(-3.45,3.45):
            o=tron_xoay('cot',[(.62,0),(.62,6.1)],vl_son('son-cot','cot.jpg','#8d8792',.68,xam=.06)if x<0 and y>0 else bpy.data.materials['son-cot'],64,'z');me=o.data;u=me.uv_layers.new()
            for p in me.polygons:
                if len(p.vertices)!=4:continue
                a=[(math.atan2(me.vertices[me.loops[i].vertex_index].co.y,me.vertices[me.loops[i].vertex_index].co.x)/math.tau+(.4 if x<0 else .62))%1 for i in p.loop_indices]
                if max(a)-min(a)>.5:a=[q+1 if q<.5 else q for q in a]
                for i,q in zip(p.loop_indices,a):u.data[i].uv=(q*1.4,me.vertices[me.loops[i].vertex_index].co.z/6.1)
            vat(o,(x,y,0))
    # nhà ống sau tường
    for i in range(9):
        h=5.6+rd.random()*3.4;x=-9+i*2.2;hop('nha',2.0,3,h,vl_nhua(f'nha{i}',['#d98a5a','#8a6bb0','#d9707f','#5f9a96','#e0b060'][i%5],.8),.02,(x,9.5+rd.random()*3,h/2))
        for k in range(2):
            if rd.random()<.75:hop('cua-so',.5,.05,.7,vl_sang(f'cs{i}{k}','#ffcf80',2.2),.0,(x-.45+k*.9,7.95,h-1.1))
    # ----- dốc cong bên trái
    R=2.1;n=26;y0,y1=-2.9,.7;xt=-1.2;pr=[(xt-R*math.sin(a),R-R*math.cos(a))for a in(i/n*1.33 for i in range(n+1))];xc,zc=pr[-1];bm=bmesh.new();l=bm.loops.layers.uv.new();A=[bm.verts.new((x,y0,z+.012))for x,z in pr];B=[bm.verts.new((x,y1,z+.012))for x,z in pr]
    for i in range(n):
        f=bm.faces.new((A[i],B[i],B[i+1],A[i+1]))
        for q,u in zip(f.loops,((0,i/n),(1,i/n),(1,(i+1)/n),(0,(i+1)/n))):q[l].uv=u
    v=V('mat-doc');o=v.toado('Object',(3,.35,3));k=v.on(5,8,o,.65);c=v.tron(v.dai(k,.3,.7),lin('#b88248'),lin('#e2b878'));A_=anh(v,'hong.jpg');c=v.tron(v.dai(v.on(1.3,8,v.toado('Object'),.7),.42,.6,.82,.15),c,A_);r=v.dai(v.on(5,7,v.toado('Object',(.35,7,.35)),.7),.55,.64,0,.75);c=v.tron(r,c,lin('#2b2230'));v.dat(Base_Color=c,Roughness=.5,Normal=v.bump(k,.25,.01));xong('doc',bm,v.m)
    bm=bmesh.new();l=bm.loops.layers.uv.new();P=[(xt,0)]+pr[1:]+[(xc-1.1,zc),(xc-1.1,0)];f=bm.faces.new([bm.verts.new((x,y0+.005,z))for x,z in P])
    for q in f.loops:q[l].uv=((q.vert.co.x-xc+1.1)/3.1,q.vert.co.z/1.9)
    xong('hong-doc',bm,vl_son('son-hong','hong.jpg','#b98a55',.67,xam=.03),False);hop('san-doc',1.1,y1-y0,.07,go,.01,(xc-.55,(y0+y1)/2,zc-.02));ong('vien-doc',[(xc,y0-.02,zc+.02),(xc,y1,zc+.02)],.035,thep)
    ong('mep-doc',[(x,y0-.01,z+.004)for x,z in pr],.016,thep)
    for yy in(y0+.1,(y0+y1)/2,y1-.1):ong('lan-can',[(xc-1.05,yy,zc),(xc-1.05,yy,zc+.85)],.024,thep)
    ong('lan-can',[(xc-1.05,y0+.1,zc+.85),(xc-1.05,y1-.1,zc+.85)],.024,thep)
    # ----- bệ mài và thanh trượt bên phải
    sb=vl_son('son-be','hong.jpg','#8f8890',.6);o=hop('be-mai',.62,by1-by0,.42,sb,.015);u=o.data.uv_layers.new()
    for p in o.data.polygons:
        for i in p.loop_indices:c=o.data.vertices[o.data.loops[i].vertex_index].co;u.data[i].uv=((c.y+1.3)/2.6 if abs(p.normal.x)>.5 else(c.x+c.y)/2.6+.4,(c.z+.21)/.9+(.2))
    vat(o,(2.35,(by0+by1)/2,.21))
    for x in(-.31,.31):vat(hop('nep-thep',.05,by1-by0,.05,thep,.006),(2.35+x,(by0+by1)/2,.405))
    ong('thanh-truot',[(1.42,-3.4,0),(1.42,-3.4,.36),(1.42,-3.3,.42),(1.42,-.3,.42),(1.42,-.2,.36),(1.42,-.2,0)],.03,van.vl_kl('ong-vang','#f0b21c',.35,1.5,.35))
    # ----- bục DJ
    for i,x in enumerate((-1.2,0,1.2)):
        for j,y in enumerate((2.6,3.5)):
            for k in range(5):hop('pa-let',1.16,.16,.025,gd,.004,(x,y-.36+k*.18,.62))
            for k in range(3):hop('pa-let',.09,.86,.12,gd,.004,(x-.5+k*.5,y,.55));hop('pa-let',1.16,.09,.025,gd,.004,(x,y-.38+k*.38,.48))
    ke=[vl_nhua(f'ket{i}',h,.45)for i,h in enumerate(('#ff3f7f','#12b5a4','#ffb41f','#6a35c9'))]
    for i in range(8):   # két nước ngọt kê bục
        g=nhom('ket',(-1.55+i*.445,2.32,.23),(0,0,rd.uniform(-3,3)));m=ke[(i*3+i//3)%4];vat(hop('k',.4,.3,.04,m,.01),(0,0,-.2),cha=g)
        for z in(-.1,.04,.18):vat(hop('k',.41,.31,.07,m,.012),(0,0,z),cha=g)
        for x in(-.19,-.06,.07,.19):vat(hop('k',.03,.312,.42,m,.006),(x,0,0),cha=g)
    hop('ban-dj',2.05,.62,.05,den,.01,(0,2.75,1.52));o=tam('mat-ban',[(-1.02,2.42,.68),(1.02,2.42,.68),(1.02,2.42,1.5),(-1.02,2.42,1.5)],vl_son('son-ban','tuong.jpg',xam=.02),((.27,.42),(.67,.42),(.67,.98),(.27,.98)));hop('vien-ban',2.1,.03,.03,vang,.004,(0,2.415,1.5));hop('vien-ban',2.1,.03,.03,vang,.004,(0,2.415,.68))
    for s in(-1,1):
        g=nhom('mam-dia',(s*.64,2.72,1.545),(0,0,0));vat(hop('m',.5,.42,.09,den,.015),(0,0,.045),cha=g);vat(tron_xoay('m',[(.19,.09),(.19,.115),(.185,.12)],thep,48,'z'),cha=g);vat(tron_xoay('m',[(.178,.12),(.178,.126)],vl_nhua('dia-than','#0c0a10',.18,.05),48,'z'),cha=g);vat(tron_xoay('m',[(.058,.127),(.058,.129)],ke[0 if s<0 else 1],30,'z'),cha=g);ong('can-kim',[(.2,.15,.1),(.2,.15,.17),(.19,.0,.165),(.13,-.1,.135)],.008,thep).parent=g
    hop('ban-tron',.36,.42,.1,den,.012,(0,2.72,1.6))
    for i in range(4):
        for j in range(3):vat(tron_xoay('num',[(.016,0),(.013,.03)],thep if j else ke[i],14,'z'),(-.12+i*.08,2.6+j*.08,1.65))
        for j in range(5):hop('led',.012,.004,.012,H_ if j>3 else N_,.0,(-.12+i*.08,2.508,1.565+j*.018))
    # ----- tường loa
    mg=[]
    def loa(w,h,kieu):
        g=nhom('loa',(0,0,-99));vat(hop('thung',w,.5,h,gd if kieu%2 else den,.02),cha=g);t=.5*min(w,h)*.82
        cs=[(0,0,t)]if kieu<2 else[(0,-h*.18,w*.36),(0,h*.3,w*.16)]
        for x,z,r in cs:
            for p,m in(([(r,.0),(r,.03),(r*.9,.035),(r*.86,.015)],thep),([(r*.88,.015),(r*.8,.03),(r*.74,.02)],den),([(r*.75,.018),(r*.3,-.05),(r*.28,-.05)],tim if kieu!=1 else ke[1]),([(r*.3,-.05),(r*.24,-.015),(r*.1,.004),(.001,.006)],vang if kieu==2 else den)):
                q=vat(tron_xoay('mang',p,m,40,'z'),(x,-.25,z),(90,0,0),cha=g)
            for a in range(6):vat(tron_xoay('oc',[(.012,.034),(.01,.042)],thep,8,'z'),(x+math.cos(a*1.047)*r*.95,-.25,z+math.sin(a*1.047)*r*.95),(90,0,0),cha=g)
        return g
    mau_=[loa(.86,.86,0),loa(.86,.86,1),loa(.6,1.0,2),loa(.86,.5,0)]
    def dat_loa(k,x,y,z,r=0):
        g=mau_[k];e=nhom('loa-dat',(x,y,z),(0,0,r))
        for c in g.children:q=ban_sao(c);q.parent=e
    for s in(-1,1):
        z=0
        for k,h in((0,.86),(1 if s<0 else 0,.86),(3,.5)):dat_loa(k,s*2.35,3.7,z+h/2+.01,s*-9+rd.uniform(-2,2));z+=h
        dat_loa(2,s*1.6,4.35,1.2,0);dat_loa(1 if s>0 else 0,s*1.55,4.4,.44)
    for x in(-.75,.75):dat_loa(1 if x<0 else 0,x,4.5,1.13);dat_loa(3,x,4.5,1.82)
    # ----- neon đầu dê trên bàn DJ
    g=nhom('neon-de',(0,.72,6.5),(0,0,0),.72)
    for s in(-1,1):ong('sung',[(s*(.12+.42*math.sin(a)*(.6+a*.22)),0,.32+.5*(1-math.cos(a))-.1*a*(a>2))for a in(i/20*3.9 for i in range(21))],.022,vl_sang('neon-vang','#ffb020',18)if s<0 else bpy.data.materials['neon-vang']).parent=g
    ong('mat-neon',[(.0,0,.36),(.3,0,.3),(.36,0,.05),(.2,0,-.35),(0,0,-.46),(-.2,0,-.35),(-.36,0,.05),(-.3,0,.3)],.022,H_,cyc=True).parent=g
    for s in(-1,1):ong('mat-lim',[(s*.24,0,.04),(s*.07,0,.04)],.022,N_).parent=g;ong('tai',[(s*.34,0,.22),(s*.62,0,.16),(s*.36,0,.04)],.02,H_).parent=g
    # đèn viền bục, vòng đèn cột, luồng sáng
    ong('vien-buc',[(-1.8,2.14,.66),(1.8,2.14,.66)],.018,H_);ong('vien-buc',[(-1.8,2.14,.03),(1.8,2.14,.03)],.016,N_)
    for x,m in((-3.45,H_),(3.45,N_)):
        for z in(3.95,4.1):ong('vong-cot',[(x+.645*math.cos(a),1.4+.645*math.sin(a),z)for a in(i/40*math.tau for i in range(40))],.018,m,cyc=True)
    def luong(a,b,r,h,luc):
        v=V('luong'+h);L=(Vector(b)-Vector(a)).length;z=v.n('SeparateXYZ',{0:v.toado('Object')}).outputs[2];mo=v.toan('POWER',v.dai(z,0,L,1,0),1.6);fw=v.toan('POWER',v.toan('SUBTRACT',1.,v.n('LayerWeight',{'Blend':.5}).outputs[1]),2.2)
        e=v.n('Emission',{'Color':lin(h),'Strength':luc});tr=v.n('BsdfTransparent');ad=v.n('AddShader');v.t.links.new(e.outputs[0],ad.inputs[0]);v.t.links.new(tr.outputs[0],ad.inputs[1]);v.noi(v.toan('MULTIPLY',v.toan('MULTIPLY',mo,fw),luc),e.inputs[1]);v.t.links.new(ad.outputs[0],v.t.nodes['Material Output'].inputs[0])
        bm=bmesh.new();n=48;A=[bm.verts.new((.06*math.cos(i/n*math.tau),.06*math.sin(i/n*math.tau),0))for i in range(n)];B=[bm.verts.new((r*math.cos(i/n*math.tau),r*math.sin(i/n*math.tau),L))for i in range(n)]
        for i in range(n):bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i]))
        o=xong('luong',bm,v.m);o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('Z','Y').to_euler();o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
    k_=.1 if gio=='chieu'else .3
    for a,b,r_,h in(((-2.7,2.4,5.0),(.6,-1.2,0),1.7,'#ff2f86'),((2.7,2.4,5.0),(-.7,-1,0),1.7,'#19e6cc'),((0,.9,5.7),(0,2.8,1.2),.95,'#b58aff'),((-1.4,4.4,2.5),(-3.6,-1,6.2),.9,'#ff8a3a'),((1.4,4.4,2.5),(3.4,-1,6.2),.9,'#ff2f86')):
        luong(a,b,r_,h,k_);vat(tron_xoay('den-san',[(.001,-.2),(.1,-.19),(.12,-.02),(.13,.0),(.1,.01)],den,24,'z'),a);bpy.context.scene.collection.objects[-1].rotation_euler=(Vector(b)-Vector(a)).to_track_quat('Z','Y').to_euler()
    # ----- mic đứng, đèn rọi
    ong('chan-mic',[(.0,1.35,.03),(0,1.35,1.2),(0,1.2,1.32)],.013,thep);vat(tron_xoay('de-mic',[(.15,0),(.15,.02),(.03,.035)],den,40,'z'),(0,1.35,0));o=vat(tron_xoay('mic',[(.018,-.16),(.026,0),(.045,.02),(.05,.055),(.038,.09),(.01,.105)],thep,28,'z'),(0,1.12,1.37),(62,0,0));ong('day-mic',[(.0,1.33,1.15),(.05,1.33,.6),(.1,1.25,.05),(.35,1.0,.012),(.15,.7,.012),(.6,.75,.012),(.9,1.5,.012),(1.0,2.2,.012)],.009,den)
    # bìa cứng nhảy breakdance, dán băng keo
    for x,y,r in(DG.BIA if t2 else((-.45,-1.35,8),(.5,-1.75,-11),(.1,-2.35,30))):hop_=vat(hop('bia',1.15,.85,.012,bia,.003),(x,y,.012+abs(r)*.0006),(0,0,r));[vat(hop('keo',.3,.07,.003,ke[3],.0),(sx*.55,sy*.3,.008),cha=hop_)for sx in(-1,1)for sy in(-1,1)]
    # cát-sét
    g=nhom('cat-set',(-1.05,-3.75,.2),(0,0,24));vat(hop('c',.62,.2,.32,den,.03),cha=g)
    for x in(-.19,.19):
        for p,m in(([(.115,0),(.115,.015),(.1,.018)],thep),([(.1,.012),(.04,-.02),(.001,-.005)],tim)):vat(tron_xoay('c',p,m,36,'z'),(x,-.1,-.02),(90,0,0),cha=g)
    vat(hop('c',.13,.02,.09,ke[0],.008),(0,-.1,-.02),cha=g);vat(hop('c',.46,.015,.03,N_,.0),(0,-.103,.115),cha=g);ong('quai',[(-.27,0,.15),(-.27,0,.24),(.27,0,.24),(.27,0,.15)],.012,thep).parent=g
    # ----- xe trà đá bà Rùa, ghế nhựa
    def ghe(x,y,r,m,z=0):
        g=nhom('ghe',(x,y,z),(0,0,r));vat(hop('g',.29,.29,.035,m,.012),(0,0,.40),cha=g);vat(hop('g',.27,.27,.07,m,.01),(0,0,.36),cha=g);vat(tron_xoay('g',[(.03,0),(.03,.003)],den,20,'z'),(0,0,.417),cha=g)
        for a in(-1,1):
            for b in(-1,1):q=hop('g',.05,.05,.37,m,.01);vat(q,(a*.135,b*.135,.185),(b*4,-a*4,0),cha=g)
            vat(hop('g',.03,.26,.03,m,.006),(a*.145,0,.13),cha=g);vat(hop('g',.26,.03,.03,m,.006),(0,a*.145,.17),cha=g)
    do=vl_nhua('ghe-do','#e8323c',.35,.5);xanh=vl_nhua('ghe-xanh','#3a55d8',.35,.5);ghe(-1.62,-4.75,18,do);ghe(*(DG.GHE_XANH if t2 else(2.55,.95,-15)),xanh);ghe(*(DG.GHE_DO if t2 else(2.95,1.9,30)),do)
    vat(tron_xoay('ly',[(.028,0),(.036,.1),(.034,.1),(.027,.01)],vl_nhua('tra','#c4621a',.08,.05),28,'z'),(-1.62,-4.76,.42));ong('ong-hut',[(-1.62,-4.76,.44),(-1.59,-4.74,.6)],.004,ke[0])
    # ----- chổi của Bé Dê, ván, đống bụi
    g=nhom('choi',(1.98,-3.05,0),(0,0,0));ong('can',[(0,0,.34),(-.1,.3,1.5)],.014,go).parent=g
    for i in range(110):a=rd.uniform(-1,1);b=rd.uniform(-1,1);ong('soi',[(a*.02,b*.02,.42),(a*.09,b*.04-.03,.2),(a*.2,b*.06-.08,.005)],.0032,bia).parent=g
    vat(hop('dai',.075,.075,.05,ke[0],.01),(0,0,.4),cha=g)
    k=van.dung();k.rotation_mode='XYZ';k.matrix_world=Matrix.Translation((1.98,-2.32,.425))@Matrix.Rotation(math.radians(68),4,'Z')@Matrix.Rotation(math.radians(0),4,'Y')@Matrix.Rotation(math.radians(-72),4,'X')@Matrix.Scale(.101,4)
    k.matrix_world=Matrix.Translation((1.79,-2.7,.2))@Matrix.Rotation(math.radians(-18),4,'Z')@Matrix.Rotation(math.radians(-14),4,'X')@Matrix(((0,1,0,0),(0,0,1,0),(1,0,0,0),(0,0,0,1)))@Matrix.Scale(.101,4);k.location.z=.42
    for i in range(26):vat(tron_xoay('chai-son',[(.031,0),(.033,.01),(.033,.15),(.026,.17),(.012,.175),(.013,.2),(.001,.2)],ke[i%4]if i%5 else thep,18,'z'),((-2.9+rd.random()*.9,2.1+rd.random()*.6,0)if i<12 else(2.0+rd.random()*.7,-1.9+rd.random()*(1.88 if t2 else 2),.435)if i<17 else(rd.uniform(-1.9,1.9),rd.uniform(1.4,2.0),.033)),(0,0,0)if i<17 else(90,0,rd.random()*360))
    for i in range(90):x,y=rd.uniform(-3.5,3.5),rd.uniform(-6,4.5);la=tam('la',[(-.035,0,0),(0,-.018,.008),(.035,0,.002),(0,.018,.01)],ke[2]if i%3 else gd);vat(la,(x,y,.012),(0,0,rd.random()*360),rd.uniform(.7,1.4))
    # ----- dây đèn, dây vắt giày
    for a,b,t in(((-2.9,1.2,5.4),(2.9,1.2,5.4),.75),((-2.9,1.2,5.5),(.6,4.9,5.0),.5),((2.9,1.2,5.5),(-.8,4.9,5.0),.5),((-3.2,-6.8,5.7),(2.9,1.2,5.6),.9)):
        p=vong(a,b,t,30);ong('day-den',p,.008,den)
        for q in p[2::3]:vat(tron_xoay('duoi',[(.018,0),(.018,-.05)],den,12,'z'),q);vat(tron_xoay('bong',[(.014,-.05),(.036,-.085),(.036,-.11),(.018,-.135),(.001,-.14)],B_,16,'z'),q)
    p=vong((-3,-1.2,6.0),(3.2,.2,6.2),.5,30);ong('day-giay',p,.006,den);trang=vl_nhua('de-trang','#eee6da',.5)
    for i,m in((11,ke[1]),(17,ke[0]),(21,ke[2])):
        for s in(-1,1):
            x,y,z=p[i];g=nhom('giay',(x+s*.07,y,z-.5-.08*s),(s*8,58,s*25),1.25);ong('day',[(0,0,.42),(0,0,.1)],.004,trang);bpy.context.view_layer.update();col().unlink(bpy.context.scene.collection.objects[-1]) if False else None
            bm=bmesh.new();V_=[]
            for t,w,h in((-.13,.03,.13),(-.11,.042,.17),(-.05,.043,.17),(0,.042,.12),(.06,.047,.085),(.12,.045,.065),(.15,.025,.045)):V_.append([bm.verts.new((t,w*math.cos(a),.025+h*.5*(1+math.sin(a))))for a in(k/14*math.tau for k in range(14))])
            for A,B in zip(V_,V_[1:]):[bm.faces.new((A[k],A[(k+1)%14],B[(k+1)%14],B[k]))for k in range(14)]
            bm.faces.new(V_[0]);bm.faces.new(V_[-1]);xong('mu-giay',bm,m).parent=g;vat(hop('de',.31,.1,.035,trang,.014),(.01,0,.02),cha=g);ong('day-buoc',[(x,y,z),(x+s*.07,y,z-.42)],.004,trang)
    # ----- đèn
    def dien(ten,k,loc,den_,e,mau,co=.3,goc=50,mo=.5):
        l=bpy.data.lights.new(ten,k);l.energy=e;l.color=lin(mau)[:3]
        if k=='SPOT':l.spot_size=math.radians(goc);l.spot_blend=mo;l.shadow_soft_size=co
        elif k=='AREA':l.size=co
        elif k=='SUN':l.angle=co
        else:l.shadow_soft_size=co
        o=bpy.data.objects.new(ten,l);col().link(o);o.location=loc;o.rotation_euler=(Vector(den_)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    W=bpy.data.worlds.new('troi');bpy.context.scene.world=W;W.use_nodes=True;t=W.node_tree;b=t.nodes['Background'];g=t.nodes.new('ShaderNodeTexGradient');mp=t.nodes.new('ShaderNodeMapping');tc=t.nodes.new('ShaderNodeTexCoord');r=t.nodes.new('ShaderNodeValToRGB');mp.inputs['Rotation'].default_value=(0,math.radians(90),0);t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],g.inputs[0]);t.links.new(g.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs[0]);e=r.color_ramp
    ch=gio=='chieu';M=['#ff8a4a','#ff6f7d','#8a5cc0','#3d3a86']if ch else['#5a2f7a','#33226a','#171440','#0b0a24'];e.elements[0].color=lin(M[0]);e.elements[1].color=lin(M[3]);e.elements[1].position=.75
    for p,h in((.12,M[1]),(.35,M[2])):e.elements.new(p).color=lin(h)
    b.inputs[1].default_value=.95 if ch else .5
    if ch:dien('nang','SUN',(-9,-5.5,5.2),(0,1.5,0),15,'#ffb06a',.012)
    dien('tran-am','AREA',(0,-1.5,5.6),(0,-1,0),150 if ch else 60,'#ffc58a',3.5);q=1. if ch else 1.5;dien('hong','SPOT',(-2.7,2.4,4.9),(.6,-1.2,0),820*q,'#ff2f86',.12,58);dien('ngoc','SPOT',(2.7,2.4,4.9),(-.7,-1.0,0),820*q,'#19e6cc',.12,58);dien('roi-tranh','AREA',(0,2.6,5.4),(0,5,3.2),230 if ch else 190,'#ffe2b8',2.6);dien('dj','SPOT',(0,.6,5.6),(0,2.8,1.4),420,'#c9a0ff',.1,34);dien('sau','AREA',(0,-8.5,3),(0,0,1.2),110 if ch else 60,'#9a86ff',4);dien('neon','POINT',(0,3.9,2.4),(0,0,0),18,'#ff5fa0',.2)
    if t2:tap2.them(gd,thep)
    if cup:tap2.dung_cup()
