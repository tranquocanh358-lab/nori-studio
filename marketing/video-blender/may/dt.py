# Điện thoại thật, tách được từng lớp. Đơn vị: cm. z hướng lên = phía lưng máy. Mỗi lớp treo vào một Empty tên LOP_<tên>
import bpy,math,random
from math import pi,cos,sin,hypot
import os
PI=pi;PH=os.path.dirname(os.path.abspath(__file__))+'/../../video-3d/src/phong/bevietnam-900.ttf'
def don():
    bpy.ops.wm.read_factory_settings(use_empty=True)
class CL: pass
def chat(ten,mau=(.8,.8,.8),kl=0,nham=.4,**k):
    m=bpy.data.materials.new(ten);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=(*mau,1);b.inputs['Metallic'].default_value=kl;b.inputs['Roughness'].default_value=nham
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
def noi(m,a,b):m.node_tree.links.new(a,b)
def bsdf(m):return m.node_tree.nodes['Principled BSDF']
def hat(m,co=900,manh=.02,nham=None):  # hạt li ti cho kim loại phun cát, kính mờ
    N=m.node_tree.nodes;t=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=co;n.inputs['Detail'].default_value=2;noi(m,t.outputs['Object'],n.inputs['Vector']);p=N.new('ShaderNodeBump');p.inputs['Strength'].default_value=manh;p.inputs['Distance'].default_value=.002;noi(m,n.outputs['Fac'] if 'Fac' in n.outputs else n.outputs[0],p.inputs['Height']);noi(m,p.outputs[0],bsdf(m).inputs['Normal']);return m
def xuoc(m,tx=(2,260,1),lo=.18,hi=.42): # vệt chải kim loại
    N=m.node_tree.nodes;t=N.new('ShaderNodeTexCoord');q=N.new('ShaderNodeMapping');q.inputs['Scale'].default_value=tx;n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=4;r=N.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=lo;r.inputs['To Max'].default_value=hi;noi(m,t.outputs['Object'],q.inputs[0]);noi(m,q.outputs[0],n.inputs['Vector']);noi(m,n.outputs[0],r.inputs[0]);noi(m,r.outputs[0],bsdf(m).inputs['Roughness']);return m
def dan(m,f,w,h,cx=0,cy=0,cao=None,manh=.3):  # dán hình theo toạ độ vật
    N=m.node_tree.nodes;t=N.new('ShaderNodeTexCoord');q=N.new('ShaderNodeMapping');q.inputs['Location'].default_value=(.5-cx/w,.5-cy/h,0);q.inputs['Scale'].default_value=(1/w,1/h,1);noi(m,t.outputs['Object'],q.inputs[0])
    i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f);noi(m,q.outputs[0],i.inputs[0]);noi(m,i.outputs[0],bsdf(m).inputs['Base Color'])
    if cao:
        j=N.new('ShaderNodeTexImage');j.image=bpy.data.images.load(cao);j.image.colorspace_settings.name='Non-Color';noi(m,q.outputs[0],j.inputs[0]);p=N.new('ShaderNodeBump');p.inputs['Strength'].default_value=manh;p.inputs['Distance'].default_value=.01;noi(m,j.outputs[0],p.inputs['Height']);noi(m,p.outputs[0],bsdf(m).inputs['Normal'])
    return m
def them(o,cha,m=None):
    bpy.context.scene.collection.objects.link(o)
    if cha:o.parent=cha
    if m:
        o.data.materials.clear()
        for x in(m if isinstance(m,(list,tuple)) else [m]):o.data.materials.append(x)
    return o
def bo(w,h,r,cx=0,cy=0,n=14,mu=2.5):  # chữ nhật bo góc cong liên tục
    P=[];r=min(r,w/2-1e-4,h/2-1e-4)
    for sx,sy,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)):
        for i in range(n+1):
            a=a0+pi/2*i/n;c,s=cos(a),sin(a);P.append((cx+sx*(w/2-r)+r*math.copysign(abs(c)**(2/mu),c),cy+sy*(h/2-r)+r*math.copysign(abs(s)**(2/mu),s)))
    return P
def tron(r,cx=0,cy=0,n=64):return[(cx+r*cos(2*pi*i/n),cy+r*sin(2*pi*i/n)) for i in range(n)]
def tam(cha,vien,z0,z1,m,vat=.01,lo=(),ten='tam'):  # tấm phẳng có lỗ, cạnh vát
    c=bpy.data.curves.new(ten,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';v=min(vat,(z1-z0)/2-1e-4);c.extrude=(z1-z0)/2-v;c.bevel_depth=v;c.bevel_resolution=3;c.offset=-v
    for P in[vien,*lo]:
        s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
        for p,(x,y) in zip(s.points,P):p.co=(x,y,0,1)
    o=bpy.data.objects.new(ten,c);o.location.z=(z0+z1)/2;return them(o,cha,m)
def day(cha,P,r,m,z=None,ten='day',dep=None):  # dây, ống theo đường cong
    c=bpy.data.curves.new(ten,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;c.fill_mode='FULL';s=c.splines.new('POLY');s.points.add(len(P)-1)
    for p,q in zip(s.points,P):p.co=(*q,1) if len(q)==3 else (q[0],q[1],z,1)
    o=bpy.data.objects.new(ten,c);
    if dep:o.scale.z=dep
    return them(o,cha,m)
def xoay(cha,P,cx,cy,z,m,n=72,ten='xoay'):  # tiện tròn: P=[(r,z)...]
    V=[];F=[];k=len(P)
    for i in range(n):
        a=2*pi*i/n
        for r,zz in P:V.append((r*cos(a),r*sin(a),zz))
    for i in range(n):
        for j in range(k-1):a=i*k+j;b=((i+1)%n)*k+j;F.append((a,b,b+1,a+1))
    d=bpy.data.meshes.new(ten);d.from_pydata(V,[],F);d.validate();d.shade_smooth()
    d.set_sharp_from_angle(angle=.6);o=bpy.data.objects.new(ten,d);o.location=(cx,cy,z);return them(o,cha,m)
def hop(cha,x,y,z0,w,h,d,m,vat=.02,ten='hop',r=.03):return tam(cha,bo(w,h,r,x,y,5,2),z0,z0+d,m,vat,ten=ten)
def oc(cha,x,y,z,m,r=.085):  # ốc vít 5 cạnh
    xoay(cha,[(r*.45,-.02),(r*.45,.012),(r*.55,.028),(r*.92,.028),(r,.015),(r,-.03)],x,y,z,m['thep'],32,'oc');xoay(cha,[(0,-.012),(r*.46,-.012)],x,y,z,m['den'],5,'oc2')
def chatlieu(A):
    m={};m['kinh_lung']=hat(chat('kinh_lung',(.012,.115,.085),.35,.3,Coat_Weight=.35,Coat_Roughness=.2),700,.05)
    m['kinh_bong']=chat('kinh_bong',(.010,.10,.074),.3,.16,Coat_Weight=1,Coat_Roughness=.03)
    m['thep']=chat('thep',(.72,.73,.75),1,.16);m['khung']=xuoc(chat('khung',(.66,.52,.36),1,.24),(1,1,90),.15,.27);m['thepx']=xuoc(chat('thepx',(.62,.63,.65),1,.3),(4,220,1),.2,.42)
    m['vang']=chat('vang',(1,.68,.28),1,.22);m['dong']=chat('dong',(.93,.40,.18),1,.26);m['dongvien']=chat('dongvien',(.95,.62,.30),1,.2);m['luoimic']=hat(chat('luoimic',(.25,.14,.07),1,.4),60,1);m['den']=chat('den',(.006,.006,.007),0,.45);m['nhua_den']=hat(chat('nhua_den',(.012,.012,.014),0,.5),500,.15)
    m['chip']=hat(chat('chip',(.016,.016,.018),0,.42),900,.1);m['graphit']=hat(chat('graphit',(.03,.031,.034),.6,.5),300,.12);m['su_trang']=chat('su_trang',(.72,.66,.56),0,.35);m['su_nau']=chat('su_nau',(.3,.17,.09),0,.35);m['thiec']=chat('thiec',(.8,.8,.82),1,.28)
    m['bo']=dan(chat('bo',(.02,.06,.05),0,.38,Coat_Weight=.5,Coat_Roughness=.18),A+'bo.png',2.45,7.6,1.95,2.75,A+'bo-cao.png',.5);m['canhbo']=chat('canhbo',(.10,.09,.05),0,.6)
    m['cap']=dan(chat('cap',(.2,.1,.03),0,.35,Coat_Weight=.4,Coat_Roughness=.2),A+'cap.png',1.1,1.1,0,0,A+'cap-cao.png',.25)
    m['pin']=dan(chat('pin',(.01,.01,.012),0,.34,Coat_Weight=.5,Coat_Roughness=.25),A+'pin.png',6.4,8.4,-.02,-1,None);m['pinv']=chat('pinv',(.012,.012,.014),0,.42)
    k=chat('kinh',(1,1,1),0,.0,Transmission_Weight=1,IOR=1.5);m['kinh']=k;m['kinh_mat']=chat('kinh_mat',(1,1,1),0,.0,Transmission_Weight=1,IOR=1.16)
    l=chat('thaukinh',(1,1,1),0,.0,Transmission_Weight=1,IOR=1.6);b=bsdf(l)
    for a in('Thin Film Thickness',):
        if a in b.inputs:b.inputs[a].default_value=330
    if 'Thin Film IOR' in b.inputs:b.inputs['Thin Film IOR'].default_value=1.38
    m['thaukinh']=l;m['cambien']=chat('cambien',(.05,.12,.11),.9,.12);m['den_led']=chat('den_led',(1,.78,.2),0,.25,Coat_Weight=1);m['cao']=chat('cao',(.35,.35,.36),0,.8);m['oled']=chat('oled',(.004,.004,.005),0,.03,Coat_Weight=1,Coat_Roughness=.0)
    q=chat('trang_phu',(.012,.004,.03),0,.04,Specular_IOR_Level=1,Coat_Weight=1,Coat_Roughness=.01,Coat_IOR=1.9);bq=bsdf(q);bq.inputs['Coat Tint'].default_value=(.75,.6,1,1)
    if 'Thin Film Thickness' in bq.inputs:bq.inputs['Thin Film Thickness'].default_value=430;bq.inputs['Thin Film IOR'].default_value=1.9
    m['trang_phu']=q;e=chat('man_sang',(0,0,0),0,.2,Emission_Strength=3.2);dan(e,A+'man.png',6.6,14.1);N=e.node_tree;t=[n for n in N.nodes if n.type=='TEX_IMAGE'][0];noi(e,t.outputs[0],bsdf(e).inputs['Emission Color']);m['man_sang']=e;m['bang']=hat(chat('bang',(.02,.02,.022),0,.6),300,.2);m['xanh']=chat('xanh',(.02,.12,.35),0,.35)
    m['ongkinh']=hat(chat('ongkinh',(.16,.15,.15),1,.3),90,.25)
    g=chat('mat',(.006,.006,.012),0,.02,Coat_Weight=1,Coat_Roughness=.0);N=g.node_tree.nodes;w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.45;r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements  # lớp phủ chống lóa: giữa xanh lơ, rìa tím rồi hổ phách
    e[0].position=.02;e[0].color=(.01,.16,.22,1);e[1].position=.85;e[1].color=(.75,.22,.03,1)
    for q,c in((.22,(.03,.06,.42,1)),(.48,(.42,.05,.5,1))):e.new(q).color=c
    noi(g,w.outputs['Facing'],r.inputs[0]);noi(g,r.outputs[0],bsdf(g).inputs['Emission Color']);bsdf(g).inputs['Emission Strength'].default_value=.32;m['mat']=g
    N=m['kinh_mat'].node_tree.nodes;x=N.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(.86,.9,1,1);noi(m['kinh_mat'],x.outputs[0],N['Material Output'].inputs[0])  # mặt kính phẳng hắt nguyên tấm đèn, nhìn như miếng giấy trắng
    for g in(m['kinh'],m['thaukinh']):  # cho ánh sáng lọt qua kính, không thì trong ống kính đen thui
        N=g.node_tree.nodes;o=N['Material Output'];p=N.new('ShaderNodeLightPath');x=N.new('ShaderNodeBsdfTransparent');y=N.new('ShaderNodeMixShader');noi(g,p.outputs['Is Shadow Ray'],y.inputs[0]);noi(g,bsdf(g).outputs[0],y.inputs[1]);noi(g,x.outputs[0],y.inputs[2]);noi(g,y.outputs[0],o.inputs[0])
    m['nam']=chat('nam',(.5,.5,.52),1,.3);m['luoi']=chat('luoi',(.05,.05,.055),.8,.35);m['anten']=chat('anten',(.16,.2,.25),0,.4);return m
LENS=((-2.5,5.95),(-.68,5.95));DEN=(-2.5,4.88);MIC=(-1.2,4.86)  # cụm camera kiểu riêng: hai ống kính ngang, lỗ mic nằm dưới
BC=(3.95,2.95,-1.59,5.55)
def dienthoai(A,seed=3):
    random.seed(seed);m=chatlieu(A);L={}
    def lop(n):
        e=bpy.data.objects.new('LOP_'+n,None);bpy.context.scene.collection.objects.link(e);L[n]=e;return e
    W,H,R=7.15,14.67,1.12
    # 1. kính lưng + cụm viền camera
    c=lop('lung');tam(c,bo(W-.16,H-.16,R-.08),0,.075,m['kinh_lung'],.03,[tron(.56,*p) for p in LENS]+[tron(.24,*DEN),tron(.095,*MIC)],'kinhlung')
    tam(c,bo(BC[0],BC[1],.85,BC[2],BC[3]),.06,.2,m['kinh_bong'],.05,[tron(.56,*p) for p in LENS]+[tron(.24,*DEN),tron(.1,*MIC)],'buou')
    for x,y in LENS:
        xoay(c,[(.57,.0),(.57,.325),(.578,.345),(.60,.352),(.632,.35),(.645,.335),(.65,.31),(.65,.17)],x,y,0,m['dongvien'],96,'vongkinh');xoay(c,[(0,.37),(.57,.37),(.575,.35),(.57,.33),(0,.33)],x,y,0,m['kinh_mat'],96,'matkinh');xoay(c,[(.31,.15)]+[(.31*q,.15+.09*(1-q*q)) for q in(.9,.75,.6,.45,.3,.15,0)],x,y,0,m['mat'],72,'con_nguoi');xoay(c,[(.57,.325),(.51,.322),(.505,.29),(.46,.285),(.455,.25),(.40,.245),(.395,.205),(.33,.2),(.325,.16),(.26,.155),(.255,.1)],x,y,0,m['ongkinh'],96,'ong_trong');xoay(c,[(.335,.17)]+[(.335*q,.17+.085*(1-q*q)) for q in(.9,.75,.6,.45,.3,.15,0)],x,y,0,m['trang_phu'],72,'trangphu');xoay(c,[(.50,.291),(.485,.297),(.47,.291)],x,y,0,m['thiec'],72)
    xoay(c,[(0,.205),(.25,.205),(.26,.19),(.26,.1)],*DEN,0,m['kinh'],48,'kinhden');xoay(c,[(0,.09),(.235,.09)],*DEN,0,m['den_led'],40);xoay(c,[(.095,-.01),(.095,.19),(.1,.2),(.11,.205),(.122,.204),(.128,.196)],*MIC,0,m['dongvien'],56,'lomic');xoay(c,[(0,.1),(.094,.1)],*MIC,0,m['den'],40);xoay(c,[(.0935,.1),(.0935,.18)],*MIC,0,m['den'],48)
    for i in range(-4,5):  # lưới chắn bụi trong lỗ mic
        k=.019*i;e=(.0088-k*k)**.5
        for A_,B_ in(((MIC[0]+k,MIC[1]-e,.128),(MIC[0]+k,MIC[1]+e,.128)),((MIC[0]-e,MIC[1]+k,.131),(MIC[0]+e,MIC[1]+k,.131))):day(c,[A_,B_],.0036,m['thepx'])

    # 2. cuộn sạc không dây
    c=lop('sac');cy=-.6;tam(c,tron(2.95,0,cy,128),0,.03,m['graphit'],.008,ten='tamsac');tam(c,bo(1.1,2.2,.2,0,cy-3.6),0,.022,m['graphit'],.006)
    for k in range(3):
        P=[];n=9*96
        for i in range(n+1):a=2*pi*i/96+k*.06;r=1.02+(i/96)*.148+k*.046;P.append((r*cos(a),cy+r*sin(a),.055))
        day(c,P,.021,m['dong'],ten='cuon')
    for i in range(20):
        if i in(14,15):continue
        a=2*pi*i/20;P=[(cos(b)*q,cy+sin(b)*q) for q,bb in((2.58,range(0,7)),(2.84,range(6,-1,-1))) for b in[a+.285*j/6 for j in bb]];tam(c,P,.03,.085,m['nam'],.012,ten='namcham')
    tam(c,tron(.62,0,cy),.03,.05,m['vang'],.006);tam(c,bo(.5,1.9,.08,.25,cy-4.2),.02,.045,m['cap'],.005);hop(c,.25,cy-5.2,.02,.75,.42,.09,m['nhua_den'])
    # 3. cụm camera, đèn, mic sau
    c=lop('camera');tam(c,bo(3.7,2.7,.5,BC[2],BC[3]),0,.1,m['thepx'],.02,ten='gia')
    for i,(x,y) in enumerate(LENS):
        tam(c,bo(1.5,1.5,.18,x,y),.08,.36,m['nhua_den'],.03,[tron(.6,x,y)]);tam(c,bo(1.38,1.38,.16,x,y),.34,.4,m['thep'],.015,[tron(.56,x,y)])
        xoay(c,[(.55,.1),(.55,.56),(.535,.585),(.47,.585),(.45,.56),(.44,.5),(.36,.47),(.345,.44),(.345,.40),(.26,.36),(.25,.3),(.25,.12)],x,y,0,m['nhua_den'],96,'ong')
        for r,z in((.44,.535),(.345,.43)):xoay(c,[(r,z-.05),(r*.98,z)]+[(r*.98*q,z+.05*(1-q*q)) for q in(.85,.7,.5,.3,.12,0)]+[(0,z-.06),(r*.5,z-.055),(r,z-.05)],x,y,0,m['thaukinh'],72,'thau')
        xoay(c,[(0,.13),(.25,.13)],x,y,0,m['cambien'],48)
        for s in(-1,1):oc(c,x+s*.62,y-s*.62,.405,m,.055)
    tam(c,bo(2.1,.62,.12,-1.75,4.84),.095,.12,m['cap'],.005);hop(c,*DEN,.12,.5,.5,.1,m['su_trang']);xoay(c,[(0,.25),(.17,.24),(.19,.2)],*DEN,0,m['den_led'],32)
    hop(c,*MIC,.12,.72,.54,.2,m['vang'],.03,'mic_sau',.07);xoay(c,[(0,.322),(.09,.322)],*MIC,0,m['den'],24);xoay(c,[(.09,.32),(.13,.335),(.15,.32)],*MIC,0,m['thep'],32)
    for k,(x0,dx) in enumerate(((-2.9,.0),(-1.5,.35))):tam(c,[(x0,4.3),(x0+.6,4.3),(x0+.6+dx,3.9),(x0+.6+dx,3.3),(x0+dx,3.3),(x0+dx,3.9)],.03+k*.02,.05+k*.02,m['cap'],.004);hop(c,x0+.3+dx,3.2,.03+k*.02,.78,.36,.08,m['nhua_den'])
    # 4. bo mạch
    c=lop('mach');V=bo(2.45,7.6,.18,1.95,2.75);tam(c,V,0,.07,m['bo'],.006,[tron(.11,.95,6.3),tron(.11,2.95,6.35),tron(.11,2.95,-.8),tron(.11,.95,-.8)],'bomach')
    C=[(1.75,4.9,1.45,1.45,.11,'chip'),(2.05,2.85,1.5,1.2,.1,'thep'),(1.6,1.35,1.0,1.1,.09,'chip'),(2.7,1.35,.7,.9,.09,'chip'),(1.5,.05,.8,.8,.08,'chip'),(2.5,.0,.9,.75,.1,'thep'),(2.85,4.25,.42,.7,.08,'chip'),(2.8,5.35,.5,.8,.08,'chip')]
    for x,y,w,h,d,t in C:
        hop(c,x,y,.07,w,h,d,m['thepx' if t=='thep' else 'chip'],.014,'chip',.05)
        if t=='chip':xoay(c,[(0,.0005),(.03,.0005)],x-w/2+.1,y+h/2-.1,.07+d,m['cao'],16)
    chu(c,'A-358',1.75,4.8,.182,.2,m['cao']);chu(c,'BE DE SILICON',1.75,5.06,.182,.115,m['cao']);chu(c,'RAM 8G',1.6,1.35,.162,.14,m['cao'])
    for x,y in((.95,6.3),(2.95,6.35),(2.95,-.8),(.95,-.8)):oc(c,x,y,.08,m)
    linhkien(c,V,C,.07,360,m,(.78,3.12,-1,6.5))
    for x,y,w,h in((1.25,6.15,.95,.5),(2.35,-.72,1.1,.34)):
        hop(c,x,y,.1,w,h,.1,m['thepx'],.02,'nap',.08);oc(c,x-w/2+.12,y,.2,m,.07);oc(c,x+w/2-.12,y,.2,m,.07)
    for x,y,w in((1.1,3.6,.3),(1.0,2.4,.3)):
        hop(c,x,y,.07,w,1.0,.07,m['nhua_den'])
        for i in range(9):hop(c,x,y-.4+i*.1,.14,w*.6,.045,.012,m['vang'],.003)
    # 5. pin
    c=lop('pin');P=[(-3.2,-5.15),(3.15,-5.15),(3.15,-1.6),(.72,-1.6),(.72,3.2),(-3.2,3.2)];tam(c,gocbo(P,.28),0,.34,m['pin'],.09,ten='pin');tam(c,bo(.5,1.5,.06,.95,-1.0),.1,.125,m['cap'],.004);hop(c,1.1,-.2,.1,.8,.34,.09,m['nhua_den'])
    tam(c,bo(3.9,.34,.03,-1.25,3.33),.06,.2,m['vang'],.01);hop(c,-1.6,3.33,.2,1.2,.26,.05,m['chip'])
    for x0,x1,y in((-3.0,.5,3.02),(-3.0,2.95,-4.98)):tam(c,bo(x1-x0,.2,.05,(x0+x1)/2,y),.335,.35,m['bang'],.004)
    for x in(-2.3,-.9,1.9):tam(c,bo(.5,.62,.08,x,-5.18),.345,.362,m['su_trang'],.004)
    tam(c,bo(.34,4.4,.06,.98,-.6),.36,.385,m['cap'],.004);hop(c,1.0,1.7,.36,.7,.34,.07,m['nhua_den']);hop(c,1.0,-2.75,.36,.62,.3,.07,m['nhua_den'])
    # 6. loa, mô tơ rung, cổng sạc, mic dưới
    c=lop('loa');tam(c,gocbo([(.95,-6.95),(3.15,-6.95),(3.15,-5.4),(1.5,-5.4),(1.5,-5.75),(.95,-5.75)],.14),0,.42,m['nhua_den'],.04,ten='loa');tam(c,bo(1.3,.9,.2,2.35,-6.1),.4,.44,m['thepx'],.012)
    for i in range(8):xoay(c,[(0,.443),(.035,.443)],1.95+i*.115,-6.1,0,m['den'],16)
    hop(c,-2.05,-6.15,0,2.2,1.05,.4,m['thepx'],.03,'rung',.12);chu(c,'RUNG',-2.05,-6.2,.402,.26,m['den'])
    for s in(-1,1):oc(c,-2.05+s*1.22,-6.15,.2,m)
    tam(c,bo(6.0,.55,.1,0,-6.78),-.03,0,m['cap'],.004);hop(c,0,-6.72,0,.98,.8,.36,m['thep'],.08,'cong',.15);hop(c,0,-7.12,.1,.66,.05,.16,m['den'],.02)
    for x in(-.95,.82):hop(c,x,-6.9,0,.34,.26,.12,m['vang'],.02,'mic_duoi',.04);xoay(c,[(0,.122),(.04,.122)],x,-6.9,0,m['den'],20)
    linhkien(c,None,[],0,40,m,(-1.3,1.0,-6.98,-6.6),[(0,-6.72,1.1,.9),(-.95,-6.9,.4,.3),(.82,-6.9,.4,.3)])
    tam(c,bo(1.5,.34,.06,-.2,-5.42),.1,.125,m['cap'],.004);hop(c,2.35,6.78,0,1.3,.42,.3,m['thepx'],.03,'loatren2',.1);tam(c,bo(.95,.16,.05,2.35,6.78),.3,.306,m['luoi'],.002)
    # 7. khung máy
    c=lop('khung');tam(c,bo(W,H,R),-.34,.34,m['khung'],.1,[bo(W-.24,H-.24,R-.1)],'khung');tam(c,bo(W-.42,H-.42,R-.2),-.2,-.14,m['thepx'],.01,[bo(3.6,2.6,.5,BC[2],BC[3]),bo(1.6,2.2,.3,2.1,4.9),bo(2.6,.9,.2,0,-6.3)],'nen')
    for y,l,s in((3.4,1.0,-1),(2.0,1.0,-1),(4.7,.55,-1),(2.9,1.7,1)):
        o=tam(c,bo(l,.26,.13),-.04,.04,m['khung'],.03);o.rotation_euler=(pi/2,0,pi/2);o.location=(s*(W/2+.0),y,0)
    for x,y,a in((-W/2,6.0,0),(W/2,6.0,0),(-W/2,-6.0,0),(W/2,-6.0,0),(2.2,H/2,1),(-2.2,-H/2,1)):hop(c,x*(1 if a else .9662),y*(.9835 if a else 1),-.3415,.10 if a else .245,.245 if a else .10,.683,m['anten'],.003)
    for i in range(6):
        for s in(-1,1):
            o=xoay(c,[(0,0),(.075,0)],s*(1.0+i*.24),-H/2-.002,0,m['den'],24);o.rotation_euler=(pi/2,0,0)
    o=tam(c,bo(.92,.32,.16),-.01,.01,m['den'],.002);o.rotation_euler=(pi/2,0,0);o.location=(0,-H/2-.0,0)
    for x in(-3.0,3.0):
        for y in(-6.2,-3,0,3.3,6.3):
            if x<0 and y>3:continue
            hop(c,x,y,-.14,.42,.42,.16,m['thepx'],.03,'tai',.1);oc(c,x,y,.03,m)
    for x in(-2.75,-1.7):  # keo dán pin màu trắng, có tai kéo
        tam(c,bo(.62,6.6,.06,x,-1.2),-.14,-.118,m['su_trang'],.004);tam(c,bo(.3,.7,.06,x,2.35),-.14,-.112,m['bang'],.004)
    tam(c,bo(2.1,4.6,.16,1.9,1.2),-.14,-.126,m['graphit'],.005);tam(c,bo(3.0,2.2,.2,1.6,-3.6),-.14,-.126,m['bang'],.005)
    for i in range(6):
        for j in range(3):xoay(c,[(0,.004),(.07,.004),(.085,-.004)],1.2+i*.26,-.4+j*.5,-.124,m['vang'],20)
    for x,y,w,h in((-2.2,7.0,1.2,.14),(2.0,7.0,1.5,.14)):hop(c,x,y,-.14,w,h,.3,m['vang'],.02)
    V2=tam(c,bo(3.9,2.9,.6,BC[2],BC[3]),-.14,.06,m['thep'],.03,[bo(3.6,2.6,.5,BC[2],BC[3])],'vanhcam')
    for k in(0,1):hop(c,-3.18,3.4-k*1.4,-.14,.16,.9,.26,m['cap'],.01)
    linhkien(c,None,[],-.126,26,m,(-2.9,-.6,-6.6,-5.9))
    for i in range(7):hop(c,-2.6+i*.62,-4.2,-.139,.3,2.4,.012,m['graphit'],.002)
    # 8. màn hình (nhìn từ lưng), mặt dưới đang sáng
    c=lop('man');o=tam(c,bo(W-.42,H-.42,R-.22),-.094,-.0905,m['man_sang'],.0005,ten='hinh');tam(c,bo(W-.18,H-.18,R-.1),-.09,0,m['oled'],.03,ten='kinhtruoc');tam(c,bo(W-.5,H-.5,R-.25),0,.03,m['graphit'],.006,ten='lungman');tam(c,bo(W-1.3,H-4.6,.3,0,.2),.03,.042,m['graphit'],.004,ten='ladong')
    tam(c,bo(4.2,1.5,.15,0,-5.6),.03,.06,m['cap'],.004);hop(c,-.6,-5.4,.06,1.5,.55,.07,m['chip']);tam(c,bo(1.1,2.0,.1,1.9,-4.4),.045,.07,m['cap'],.004);hop(c,1.9,-3.3,.045,1.2,.4,.09,m['nhua_den']);linhkien(c,None,[],.06,60,m,(-1.9,1.9,-6.25,-4.95),[(-.6,-5.4,1.6,.6)])
    hop(c,0,6.55,.03,1.7,.3,.14,m['thepx'],.02,'loatren',.1);
    for e in L.values():e.scale.z=MONG  # chủ kênh chê dày: ép mỏng mọi lớp
    return L,m
def gocbo(P,r,n=8):
    Q=[];k=len(P)
    for i in range(k):
        a,b,c=P[i-1],P[i],P[(i+1)%k];u=(a[0]-b[0],a[1]-b[1]);v=(c[0]-b[0],c[1]-b[1]);lu=hypot(*u);lv=hypot(*v);p=(b[0]+u[0]/lu*r,b[1]+u[1]/lu*r);q=(b[0]+v[0]/lv*r,b[1]+v[1]/lv*r)
        for j in range(n+1):
            t=j/n;Q.append(((1-t)**2*p[0]+2*t*(1-t)*b[0]+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*b[1]+t*t*q[1]))
    return Q
def chu(cha,s,x,y,z,co,m):
    t=bpy.data.curves.new('chu','FONT');t.body=s;t.size=co;t.align_x='CENTER';t.align_y='CENTER';o=bpy.data.objects.new('chu',t);o.location=(x,y,z);o.rotation_euler.z=pi;return them(o,cha,m)
def linhkien(cha,V,C,z,n,m,khung,tranh=()):  # rải tụ, trở, cuộn dây li ti, không đè nhau
    K={}
    def mau(w,h,d,a,b):
        k=(w,h,d,a)
        if k in K:return K[k]
        V=[];F=[];M=[]
        for x0,x1,e,mt in((-w/2,-w*.28,0,1),(-w*.28,w*.28,.004,0),(w*.28,w/2,0,1)):
            i=len(V);y=h/2-e;zz=d-e;V+=[(x0,-y,0),(x1,-y,0),(x1,y,0),(x0,y,0),(x0,-y,zz),(x1,-y,zz),(x1,y,zz),(x0,y,zz)];F+=[tuple(i+j for j in f) for f in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))];M+=[mt]*5
        g=bpy.data.meshes.new('lk');g.from_pydata(V,[],F);g.materials.append(m[a]);g.materials.append(m[b])
        for p,q in zip(g.polygons,M):p.material_index=q
        K[k]=g;return g
    dat=[(x,y,w+.08,h+.08) for x,y,w,h,*_ in C]+list(tranh);x0,x1,y0,y1=khung;dem=0
    for _ in range(n*30):
        if dem>=n:break
        w,h,d,a=random.choice([(.1,.05,.05,'su_nau'),(.1,.05,.05,'su_nau'),(.1,.05,.05,'su_trang'),(.16,.08,.08,'su_nau'),(.1,.05,.035,'chip'),(.2,.16,.1,'chip'),(.06,.03,.03,'su_nau')]);x=random.uniform(x0,x1);y=random.uniform(y0,y1);x=round(x/.07)*.07;y=round(y/.07)*.07;q=random.random()<.5;ww,hh=(h,w) if q else(w,h)
        if any(abs(x-X)<(ww+W_)/2+.02 and abs(y-Y)<(hh+H_)/2+.02 for X,Y,W_,H_ in dat):continue
        dat.append((x,y,ww,hh));o=bpy.data.objects.new('lk',mau(w,h,d,a,'thiec'));o.location=(x,y,z);o.rotation_euler.z=pi/2 if q else 0;them(o,cha);dem+=1
THU=['man','khung','loa','pin','mach','camera','sac','lung']
MONG=.56
Z0={'man':-.34,'khung':0,'loa':-.13,'pin':-.13,'mach':-.13,'camera':-.13,'sac':.27,'lung':.30}   # lúc ráp kín
Z0={k:v*MONG for k,v in Z0.items()}
def studio(w=1080,h=1920,mau=96):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=mau;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=8;s.cycles.transmission_bounces=6;s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False;s.cycles.sample_clamp_indirect=6
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception:pass
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.05,.07,.1,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.35;return s
def den(ten,vt,nham,cong,kx,ky,mau=(1,1,1)):
    l=bpy.data.lights.new(ten,'AREA');l.shape='RECTANGLE';l.size=kx;l.size_y=ky;l.energy=cong;l.color=mau;o=bpy.data.objects.new(ten,l);o.location=vt;bpy.context.scene.collection.objects.link(o);nhin(o,nham);return o
def nhin(o,p):
    from mathutils import Vector
    o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def mayquay(vt,nham,f=70,net=None,mo=5.6):
    c=bpy.data.cameras.new('cam');c.lens=f;c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new('cam',c);o.location=vt;bpy.context.scene.collection.objects.link(o);nhin(o,nham);bpy.context.scene.camera=o
    if net is not None:c.dof.use_dof=True;c.dof.focus_distance=net;c.dof.aperture_fstop=mo
    return o
