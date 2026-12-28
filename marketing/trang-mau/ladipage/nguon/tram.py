# Trạm có thanh chắn, xe chở đơn. python tram.py <nen|tay|xe|ve> <ra.png> <tỉ lệ> <số mẫu> [góc nâng thanh chắn]
# Máy ảnh song song nên đi 1 mét dọc đường luôn dời đúng một đoạn trên màn hình: xe và thanh chắn chụp rời, trang tự ghép và cho chạy.
import sys;from chung import *
lop,ra,ts,mau=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);goc=float(sys.argv[5]) if len(sys.argv)>5 else 0
S=moi();random.seed(4);RONG,W,H=17.,1700,1400;DOI=0
if lop=='noi':lop,RONG,W,DOI='nen',10.5,1050,-13.75 # đoạn đường nối dài về bên trái cho màn máy tính
def vlm(ten,mau,nham=.4,**k):return vl(ten,mau=mau,nham=nham,**k)[0]
def hop(ten,w,d,h,vi,m,bz=.05,q=(0,0,0)):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=Vector((v.co.x*w,v.co.y*d,(v.co.z+.5)*h))
    o=vat(ten,bm,m);them(o,'BEVEL',width=bz,segments=4,limit_method='ANGLE');them(o,'WEIGHTED_NORMAL');return dat(o,vi,q)
def lat(ten,P,rong,vi,m,bz=.06):
    """Khối đùn ngang từ đường bao nhìn bên hông (x,z)"""
    bm=bmesh.new();a=[bm.verts.new((x,-rong/2,z)) for x,z in P];b=[bm.verts.new((x,rong/2,z)) for x,z in P];n=len(P);bm.faces.new(a);bm.faces.new(b[::-1])
    for i in range(n):bm.faces.new([a[i],b[i],b[(i+1)%n],a[(i+1)%n]])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);o=vat(ten,bm,m);them(o,'BEVEL',width=bz,segments=4,limit_method='ANGLE',angle_limit=math.radians(35));them(o,'WEIGHTED_NORMAL');return dat(o,vi)
def phang(ten,P,z,m):
    bm=bmesh.new();bm.faces.new([bm.verts.new((x,y,z)) for x,y in P]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    for f in bm.faces:
        if f.normal.z<0:f.normal_flip()
    return vat(ten,bm,m,False)
def tru(ten,r,h,vi,m,q=(0,0,0),bz=.04):return dat(xoay(ten,bo([(0,0),(r,0,bz),(r,h,bz),(0,h)]),m,64),vi,q)
do=vlm('do','#E63A2B',.32,phu=.4,phun=.1);trang=vlm('trang','#F7F7F4',.4,phu=.2);vang=vlm('vang','#FFC91A',.3,phu=.5,phun=.08);den_=vlm('den','#1B2233',.45,phu=.2)
lop_=vlm('lop','#23262E',.8);xam=vlm('xam','#AEB6C2',.5);xi=vlm('xi','#D3D9E0',.85);kl=vl('kl',mau='#C9CDD4',nham=.25,kim=1.)[0]
def be_tong(m,tl,cao):
    b=m.node_tree.nodes['Principled BSDF'];san_sui(m.node_tree,b,tl,cao,.02,4)
be_tong(xi,14,.25)
kinh=vl('kinh',mau='#16324F',nham=.06,phu=.8,phun=.02)[0]
if lop=='nen':
    # mặt đường
    nh,b,nt=vl('nhua',nham=.88);tc=nut(nt,'ShaderNodeTexCoord');a=nut(nt,'ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':34,'Detail':4});c=nut(nt,'ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':.5,'Detail':3});x=nut(nt,'ShaderNodeMixRGB',{0:.45,1:a.outputs[0],2:c.outputs[0]});r=nut(nt,'ShaderNodeValToRGB',{0:x.outputs[0]});r.color_ramp.elements[0].position=.33;r.color_ramp.elements[0].color=(*lin('#2E3646'),1);r.color_ramp.elements[1].position=.68;r.color_ramp.elements[1].color=(*lin('#4B5466'),1);nt.links.new(r.outputs[0],b.inputs['Base Color']);u=nut(nt,'ShaderNodeBump',{'Height':a.outputs[0],'Strength':.35,'Distance':.02});nt.links.new(u.outputs[0],b.inputs['Normal'])
    hop('duong',60,8.6,.12,(0,0,-.12),nh,.03)
    son=vlm('son','#F2F3EE',.7);sv=vlm('sonv','#FFC91A',.7);be_tong(son,20,.3)
    for y in(-4.05,4.05):phang('mep',[(-30,y-.07),(30,y-.07),(30,y+.07),(-30,y+.07)],.004,son)
    for i in range(-9,10):phang('dut',[(i*2.6-.75,-.08),(i*2.6+.75,-.08),(i*2.6+.75,.08),(i*2.6-.75,.08)],.004,sv)
    phang('dung',[(-1.98,.35),(-1.62,.35),(-1.62,3.8),(-1.98,3.8)],.005,son)
    def ten(x,y,h,quay=False):
        if not quay:P=[(1.3,.13),(-.3,.13),(-.3,.42),(-1.3,0),(-.3,-.42),(-.3,-.13),(1.3,-.13)]
        phang('ten',[(x+a*h,y+b) for a,b in P],.005,son)
    ten(7.6,2.1,1);ten(-5.2,2.1,1);ten(-4.6,-2.1,-1);ten(8.2,-2.1,-1)
    # đảo trạm
    hop('dao',9.4,3.7,.24,(1.0,6.2,0),xi,.09)
    n=14
    for i in range(n):hop('vien',9.2/n-.004,.1,.17,(1.0-4.6+9.2/n*(i+.5),4.33,.03),do if i%2 else trang,.012)
    # cabin
    cx,cy=1.4,6.1
    hop('de',2.9,2.3,.16,(cx,cy,.24),den_,.04);hop('tuong',2.7,2.1,.95,(cx,cy,.4),trang,.05);hop('soc',2.74,2.14,.2,(cx,cy,.98),do,.03)
    tro=vlm('trong','#33506E',.7);hop('trong',2.5,1.9,1.25,(cx,cy,1.3),tro,.02)
    kv=vl('kinhv',mau='#BFE3F5',nham=.03,trong=.0,phu=1.,phun=.01)[0];kv.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.22
    hop('k1',2.56,1.96,1.25,(cx,cy,1.32),kv,.01)
    for x in(-1.28,-.02,1.28):
        for y in(-.98,.98):hop('cot',.12,.12,1.3,(cx+x,cy+y,1.3),trang,.02)
    for y in(0,.98):hop('cot',.12,.12,1.3,(cx-1.28,cy+y-0,1.3),trang,.02)
    # đồ trong cabin nhô sát kính: tấm rèm, chậu cây trên bệ
    hop('mai',3.3,2.7,.2,(cx,cy,2.6),do,.07);hop('mai2',2.9,2.3,.14,(cx,cy,2.79),trang,.05)
    hop('be',1.1,.34,.07,(cx-.6,cy-1.2,1.36),kl,.02)
    chau=vlm('chau','#E87C4A',.7);la=vlm('la','#3FA65B',.55)
    def cay(x,y,z,t):
        dat(xoay('chau',bo([(0,0),(.2,0,.02),(.27,.36,.02),(.3,.36,.01),(.3,.44,.01),(0,.4)]),chau,48),(x,y,z),tl=t)
        for k in range(26):
            g=k*2.4;h=.3+.55*random.random();P=[Vector((0,0,.38)),Vector((math.cos(g)*h*.35,math.sin(g)*h*.35,.38+h*.6)),Vector((math.cos(g)*h*.75,math.sin(g)*h*.75,.38+h*.85))]
            D_=[P[0]*(1-s)**2+P[1]*2*s*(1-s)+P[2]*s*s for s in(i/9 for i in range(10))]
            bm=bmesh.new();A=[];B=[];sd=Vector((-math.sin(g),math.cos(g),0))
            for i,p in enumerate(D_):
                w=.075*math.sin(math.pi*(.12+.88*i/9))**.8+.002;A.append(bm.verts.new(p+sd*w));B.append(bm.verts.new(p-sd*w))
            for i in range(9):bm.faces.new([A[i],A[i+1],B[i+1],B[i]])
            dat(vat('la',bm,la),(x,y,z),tl=t)
    cay(cx-.85,cy-1.2,1.43,.55);cay(4.7,5.2,.24,1.35);cay(4.3,6.9,.24,1.7)
    # bảng điện tử: chữ do trang ghép vào, ở đây chỉ có mặt bảng
    for x in(-2.3,2.3):tru('cotb',.09,4.0,(cx+x,cy+.7,.24),xam)
    hop('khung',7.0,.42,2.3,(cx,cy+.7,3.35),den_,.1);hop('mat',6.66,.06,1.96,(cx,cy+.47,3.52),vl('mat',mau='#0B1020',nham=.5)[0],.02)
    for i in range(3):hop('mui',7.0,.05,.06,(cx,cy+.42,5.6+i*.0),xam,.01)
    for x in(-2.4,0,2.4):hop('denr',.5,.22,.1,(cx+x,cy+.2,5.72),kl,.03);ong('cd',[Vector((cx+x,cy+.7,5.62)),Vector((cx+x,cy+.6,5.76)),Vector((cx+x,cy+.3,5.78))],.025,kl,12)
    # hộp máy của thanh chắn
    hop('may0',.62,.62,.1,(-2.6,5.0,.24),den_,.02);hop('may',.52,.52,1.05,(-2.6,5.0,.34),vang,.06);hop('mayn',.56,.56,.09,(-2.6,5.0,1.38),den_,.03)
    # cọc tiêu và trụ
    cam=vlm('cam','#FF5A1F',.45)
    def coc(x,y,z=0):
        hop('cd',.5,.5,.05,(x,y,z),den_,.02)
        dat(xoay('coc',bo([(0,.05),(.19,.05,.01),(.045,.72,.02),(0,.72)]),cam,48),(x,y,z));dat(xoay('cv',[(.152,.24),(.156,.24),(.113,.44),(.109,.44)],son,48,True),(x,y,z))
    coc(5.0,4.75,.24);coc(-3.35,4.75,.24);coc(-5.4,-4.9);coc(-4.2,-5.0);coc(-3.0,-4.9)
    # biển tròn quay đầu cạnh làn về
    tru('cb',.05,2.0,(-.6,-4.9,0),xam);xb=vlm('xb','#F7F7F4',.35,phu=.3)
    dat(xoay('bien',bo([(0,0),(.62,0,.02),(.62,.05,.02),(0,.05)]),xb,96),(-.6,-4.96,2.35),(90,0,-28))
    dat(xoay('bienx',bo([(0,0),(.55,0,.01),(.55,.012,.01),(0,.012)]),vlm('bx','#0F4DBE',.35,phu=.3),96),(-.6-.028,-4.96-.05,2.35),(90,0,-28))
    P=[Vector((.2,-.3,0)),Vector((.2,.08,0))]+[Vector((.2*math.cos(a),.08+.2*math.sin(a),0)) for a in(i/16*math.pi for i in range(1,17))]+[Vector((-.2,-.12,0))]
    o=ong('mt',P,.05,xb,10);dat(o,(-.6-.034,-4.96-.066,2.35),(90,0,-28));o.scale=(1,1,.3)
    bm=bmesh.new();bm.faces.new([bm.verts.new(p) for p in((-.37,-.1,0),(-.2,-.33,0),(-.03,-.1,0))]);dat(vat('mt2',bm,xb),(-.6-.045,-4.96-.085,2.35),(90,0,-28))
if lop=='tay':
    # thanh chắn quay quanh trục dọc đường, gốc ở hộp máy
    g=bpy.data.objects.new('g',None);S.collection.objects.link(g);g.location=(-2.98,5.0,1.12);L=4.9
    ds=[hop('t',.1,L/9-.002,.17,(0,-.2-L/9*(i+.5),-.085),do if i%2==0 else trang,.012) for i in range(9)]
    ds+=[hop('goc',.16,.62,.3,(0,.02,-.15),den_,.04),dat(xoay('truc',bo([(0,0),(.1,0,.02),(.1,.3,.02),(0,.3)]),kl,32),(0,0,0),(0,90,0))]
    ds.append(dat(xoay('dia',bo([(0,0),(.34,0,.02),(.34,.05,.02),(0,.05)]),do,72),(-.06,-2.75,0),(0,-90,0)));ds.append(hop('ng',.02,.42,.1,(-.125,-2.75,-.05),trang,.005))
    for o in ds:o.parent=g
    g.rotation_euler=(-math.radians(goc),0,0)
if lop in('xe','ve'):
    G=bpy.data.objects.new('G',None);S.collection.objects.link(G);T=[]
    def t(o):T.append(o);return o
    # đầu xe quay về -x. Gốc ở giữa xe, bánh chạm z=0
    t(lat('dau',[(-2.42,.5),(-2.42,1.1),(-2.34,1.24),(-1.98,2.12),(-1.86,2.2),(-.86,2.2),(-.78,2.12),(-.78,.5)],1.86,(0,0,0),vang,.09))
    t(lat('kc',[(-2.365,1.24),(-2.035,2.03),(-1.9,2.03),(-1.9,1.24)],1.6,(-.045,0,0),kinh,.03))
    for y in(-1,1):
        t(lat('kh',[(-2.08,1.26),(-1.8,1.98),(-1.02,1.98),(-1.02,1.26)],.05,(0,y*.925,0),kinh,.015))
        t(hop('tay_nam',.2,.04,.05,(-1.12,y*.95,1.08),den_,.01));t(hop('guong',.07,.2,.32,(-2.16,y*1.1,1.36),den_,.03))
        t(dat(xoay('den',bo([(0,0),(.15,0,.02),(.15,.06,.03),(0,.09)]),vl('dp',mau='#FFFDF0',nham=.1,phu=1.)[0],48),(-2.4,y*.66,.9),(0,-90,0)));t(hop('xn',.05,.16,.1,(-2.43,y*.66,.67),vlm('cm','#FF7A1A',.3),.015))
    t(hop('luoi',.06,.8,.2,(-2.42,0,.82),den_,.03))
    for z in(.86,.92,.98):t(hop('l',.03,.7,.02,(-2.46,0,z),kl,.004))
    t(hop('can',.2,1.96,.24,(-2.46,0,.36),trang,.06));t(hop('bs',.02,.46,.13,(-2.575,0,.42),xam,.01))
    t(hop('gam',4.6,1.2,.2,(-.05,0,.42),den_,.03))
    go=vlm('go','#C98B4E',.6);b=go.node_tree.nodes['Principled BSDF'];nt=go.node_tree;tc=nut(nt,'ShaderNodeTexCoord');mp=nut(nt,'ShaderNodeMapping',{0:tc.outputs['Object'],'Scale':(1.2,14,14)});nz=nut(nt,'ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':3,'Detail':4});rp=nut(nt,'ShaderNodeValToRGB',{0:nz.outputs[0]});rp.color_ramp.elements[0].position=.3;rp.color_ramp.elements[0].color=(*lin('#A9692F'),1);rp.color_ramp.elements[1].position=.7;rp.color_ramp.elements[1].color=(*lin('#DDA468'),1);nt.links.new(rp.outputs[0],b.inputs['Base Color'])
    t(hop('san',3.1,1.94,.12,(.87,0,.66),den_,.03))
    for y in(-.94,.94):
        for z in(.8,1.02):t(hop('v',3.1,.06,.18,(.87,y,z),go,.02))
        for x in(-.6,.35,1.3,2.3):t(hop('c',.09,.1,.52,(x,y,.72),den_,.015))
    for x in(-.66,2.4):
        for z in(.8,1.02):t(hop('v',.06,1.94,.18,(x,0,z),go,.02))
    for x in(-1.62,1.45):
        for y in(-.86,.86):
            t(dat(xoay('lop',bo([(0,0),(.34,0,.03),(.44,.03,.05),(.44,.27,.05),(.34,.3,.03),(0,.3)]),lop_,72),(x,y+.15,.44),(90,0,0)))
            t(dat(xoay('mam',bo([(0,0),(.25,0,.03),(.25,.04,.02),(.16,.02,.02),(.09,.06,.02),(0,.06)]),trang,48),(x,y+(-.15 if y<0 else .15),.44),(90 if y<0 else -90,0,0)))
        for y in(-1,1):t(lat('vb',[(x-.56+0*i,.0) for i in range(0)]+[(x+.6*math.cos(a),.44+.6*math.sin(a)) for a in(i/14*math.pi for i in range(15))]+[(x+.5*math.cos(a),.44+.5*math.sin(a)) for a in(math.pi-i/14*math.pi for i in range(15))],.2,(0,y*.9,0),den_ if x>0 else vang,.012))
    for y in(-.7,.7):t(hop('dh',.05,.3,.14,(2.42,y,.5),do,.02))
    # kiện hàng
    bia=[vlm('b%d'%i,c,.8) for i,c in enumerate(('#C99A63','#D8AC75','#BB8850'))];bang=vlm('bang','#EBD9B0',.35);nhan=vlm('nhan','#FAFAF6',.6)
    def kien(x,y,z,w,d,h,q=0):
        e=bpy.data.objects.new('k',None);S.collection.objects.link(e);e.location=(x,y,z);e.rotation_euler=(0,0,math.radians(q));m=random.choice(bia)
        for o in(hop('h',w,d,h,(0,0,0),m,.025),hop('bg',w+.008,.1,h+.006,(0,0,-.001),bang,.012),hop('n',.02,d*.36,h*.34,(-w/2-.002,d*.24,h*.42),nhan,.002),hop('n',w*.34,.02,h*.36,(w*.22,-d/2-.002,h*.4),nhan,.002)):o.parent=e
        t(e)
    for a in((-.22,-.45,.78,.8,.84,.74),(-.24,.46,.78,.74,.8,.62,3),(.62,-.48,.78,.78,.76,.6,-3),(.64,.42,.78,.8,.88,.8),(1.42,-.44,.78,.72,.82,.8,2),(1.42,.46,.78,.7,.74,.66),(2.04,-.4,.78,.46,.9,.56),(2.06,.45,.78,.44,.7,.86,4),
        (-.18,-.4,1.52,.62,.6,.5,8),(.6,.4,1.58,.7,.66,.52,-6),(.62,-.46,1.38,.6,.56,.46,5),(1.4,-.36,1.58,.56,.62,.42,-9),(-.2,.44,1.4,.56,.6,.42,-4),(1.42,.44,1.44,.52,.5,.36,10),(.35,-.05,2.1,.52,.54,.4,14)):kien(*a)
    for o in T:o.parent=G
    G.location=(0,2.1,0) if lop=='xe' else (0,-2.1,0);G.rotation_euler=(0,0,0 if lop=='xe' else math.pi)
if lop=='tay': # chỉ chụp vùng thanh chắn quét qua
    R=S.render;R.use_border=True;R.border_min_x,R.border_max_x=(8.5-6.5)/17,(8.5-.4)/17;R.border_min_y,R.border_max_y=(4.85-1.2)/14,(4.85+7)/14
bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=300);o=vat('dat',bm);o.is_shadow_catcher=True;o.hide_render=lop=='tay' and goc>45;o.location.z=-.122 if lop=='nen' else -.001
troi(lin('#DCE8FF'),lin('#9DB8E8'),.62)
den((-17,-15,20),(0,1,0),6,6,9500,(1,.96,.9));den((14,-20,16),(0,0,1),14,10,1700,(.86,.92,1))
el,th=math.radians(34),math.radians(52);n=Vector((math.cos(el)*math.cos(th),math.cos(el)*math.sin(th),-math.sin(el)));tam=Vector((0,0,2.6))
c=bpy.data.cameras.new('m');o=bpy.data.objects.new('m',c);S.collection.objects.link(o);S.camera=o;c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=RONG;o.location=tam-n*60+Vector((math.sin(th),-math.cos(th),0))*DOI;o.rotation_euler=n.to_track_quat('-Z','Y').to_euler();c.clip_end=300
chup(ra,W,H,mau,ts)
