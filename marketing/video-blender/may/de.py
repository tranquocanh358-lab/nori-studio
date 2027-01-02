# Bé Dê 3D bằng nhựa dẻo, mặt quay về -y, chân ở z=0, cao chừng 6 cm
import bpy,bmesh,math,random
from math import pi,sin,cos
from dt import chat,hat,them,day,xoay,chu,bsdf,noi,PH
def be_de(cha,tayp=(1.5,-.5,4.6),tayt=(-1.35,-.35,1.55),nhin=(0,0),mi=.35):
    random.seed(5)
    nh=lambda t,c,r=.34,**k:chat(t,c,0,r,Subsurface_Weight=.12,Subsurface_Radius=(.3,.15,.08),Coat_Weight=.25,Coat_Roughness=.25,**k)
    kem=nh('kem',(.86,.66,.44));cam=(.56,.19,.035,1)
    N=kem.node_tree.nodes;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.1;mt=N.new('ShaderNodeMath');mt.operation='MULTIPLY_ADD';mt.inputs[1].default_value=.5;r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.49;r.inputs['From Max'].default_value=.53;mx=N.new('ShaderNodeMix');mx.data_type='RGBA'
    noi(kem,tc.outputs['Object'],sx.inputs[0]);noi(kem,tc.outputs['Object'],nz.inputs['Vector']);noi(kem,nz.outputs[0],mt.inputs[0]);noi(kem,sx.outputs['X'],mt.inputs[2]);noi(kem,mt.outputs[0],r.inputs[0]);noi(kem,r.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=(.86,.66,.44,1);mx.inputs[7].default_value=cam;noi(kem,mx.outputs[2],bsdf(kem).inputs['Base Color'])
    k2=nh('kem2',(.86,.66,.44));nau=nh('nau',(.16,.055,.025));hong=nh('hong',(.85,.32,.32));trang=chat('matt',(.9,.9,.9),0,.08,Coat_Weight=1,Coat_Roughness=.02);moi=chat('moi',(.10,.035,.012),0,.1,Coat_Weight=1);den=chat('dend',(.004,.003,.004),0,.06,Coat_Weight=1);ao=hat(chat('ao',(.012,.012,.016),0,.75,Sheen_Weight=.4),160,.5);quan=hat(chat('quan',(.035,.085,.24),0,.8,Sheen_Weight=.3),120,.6);vg=chat('vgd',(1,.62,.18),1,.18);chg=chat('chg',(1,.55,.08),.2,.35,Emission_Strength=.55);bsdf(chg).inputs['Emission Color'].default_value=(1,.5,.06,1);sung=nh('sung',(.9,.5,.08),.3);len_=hat(nh('len',(.88,.82,.72),.7),9,.9);do=nh('do',(.7,.04,.03));gt=nh('gt',(.85,.85,.86));chum=nh('luoi',(.75,.12,.12));cammoi=nh('camt',(.56,.19,.035))
    def cau(p,s,m,r=(0,0,0),n=40):
        b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=n,v_segments=n//2,radius=1);d=bpy.data.meshes.new('cau');b.to_mesh(d);b.free();d.shade_smooth()
        for v in d.vertices:v.co=(v.co.x*s[0],v.co.y*s[1],v.co.z*s[2])
        o=bpy.data.objects.new('cau',d);o.location=p;o.rotation_euler=r;return them(o,cha,m)
    def ong(P,R,m):  # ống thuôn qua nhiều điểm
        c=bpy.data.curves.new('ong','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True;s.order_u=3;s.resolution_u=12
        for q,p,r in zip(s.points,P,R):q.co=(*p,1);q.radius=r
        return them(bpy.data.objects.new('ong',c),cha,m)
    # chân, giày
    for s in(-1,1):
        ong([(s*.42,0,1.55),(s*.48,0,1.0),(s*.5,0,.42)],[.42,.36,.38],quan);ong([(s*.5,0,.5),(s*.5,0,.4)],[.43,.43],quan);cau((s*.52,-.18,.24),(.4,.62,.26),gt);cau((s*.52,-.17,.1),(.43,.66,.11),do)
        for i in range(3):day(cha,[(s*.52-.17,-.42+i*.14,.4+i*.05),(s*.52+.17,-.42+i*.14,.4+i*.05)],.022,den)
    # áo, dây chuyền
    xoay(cha,[(0,1.2),(.93,1.2),(.98,1.26),(.97,1.5),(.86,2.0),(.7,2.45),(.45,2.72),(0,2.8)],0,0,0,ao,64,'ao')
    t=chu(cha,'GOAT',0,-1.0,1.72,.56,chg);t.data.font=bpy.data.fonts.load(PH);t.data.extrude=.012;t.rotation_euler=(pi/2-.12,0,0)
    for i in range(40):
        a=pi*i/39;x=-.62*cos(a);z=2.6-.34*sin(a);cau((x,-.5-.34*sin(a)+.05,z),(.058,.058,.058),vg,n=12)
    xoay(cha,[(0,.03),(.17,.03),(.19,.05),(.21,.03),(.21,-.03)],0,0,0,vg,40).matrix_basis=__import__('mathutils').Matrix.Translation((0,-.9,2.16))@__import__('mathutils').Matrix.Rotation(pi/2-.15,4,'X')
    # tay
    for s,(x,y,z) in((1,tayp),(-1,tayt)):
        vx,vz=s*.66,2.34;mxx,mz=(vx+x)/2+s*.16,(vz+z)/2-.12;ong([(vx,0,vz),(vx*.5+mxx*.5,y*.25,vz*.5+mz*.5)],[.34,.4],ao);ong([(vx,0,vz),(mxx,y*.5,mz),(x,y,z)],[.24,.22,.2],k2 if s<0 else cammoi);cau((x,y,z),(.31,.27,.31),nau)
        for q in(-.12,.12):cau((x+q+s*.05,y-.06,z+.2),(.13,.15,.2),nau)
    # đầu
    zd=4.05;cau((0,0,zd),(1.38,1.18,1.16),kem,n=64);cau((0,-.86,zd-.42),(.62,.42,.42),k2)
    for s in(-1,1):
        o=cau((s*1.75,.05,zd-.02),(.68,.16,.36),cammoi if s>0 else k2,(0,s*.38,s*.15));cau((s*1.77,-.09,zd-.03),(.5,.09,.24),hong,(0,s*.38,s*.15))
        cau((s*.48,-.86,zd+.17),(.47,.36,.52),trang);ix,iz=nhin;cau((s*.45+ix*.14,-1.1,zd+.13+iz*.13),(.225,.13,.25),moi);cau((s*.45+ix*.16,-1.17,zd+.13+iz*.15),(.145,.085,.17),den);cau((s*.45+ix*.16-.08,-1.245,zd+.24+iz*.15),(.055,.02,.06),trang)
        cau((s*.48,-.845,zd+.2),(.49,.375,.54),cammoi if s>0 else k2).data.transform(__import__('mathutils').Matrix.Identity(4))
        o=cha.children[-1];b=bmesh.new();b.from_mesh(o.data);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,.47*(1-2*mi)),plane_no=(s*.12,0,1),clear_inner=True);b.to_mesh(o.data);b.free()
        ong([(s*.2,-1.02,zd+.72),(s*.5,-1.0,zd+.84+(.1 if s>0 else 0)),(s*.82,-.82,zd+.72)],[.05,.075,.04],nau)
        ong([(s*.52,0,zd+.95),(s*.72,.02,zd+1.45),(s*1.12,.05,zd+1.72)],[.25,.17,.035],sung)
        for i in range(4):xoay(cha,[(.235-i*.028,-.03),(.262-i*.03,0),(.235-i*.028,.03)],s*(.56+i*.075),.01,zd+1.12+i*.14,sung,28)
        cau((s*.98,-.72,zd-.3),(.2,.1,.12),hong)
    cau((0,-1.27,zd-.12),(.17,.1,.11),hong)
    for q,(sz,m_) in enumerate((((.36,.1,.30),den),((.22,.09,.15),chum))):  # miệng cười há, phẳng ở trên
        o=cau((0,-1.2-q*.035,zd-.4-q*.1),sz,m_);b=bmesh.new();b.from_mesh(o.data)
        if not q:bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,.02),plane_no=(0,0,1),clear_outer=True);bmesh.ops.holes_fill(b,edges=b.edges[:])
        b.to_mesh(o.data);b.free()
    cau((0,-1.235,zd-.43),(.25,.07,.05),trang)
    for i in range(26):
        a=i*2.4;q=math.sqrt(i/26)*.72;cau((cos(a)*q,-.25+sin(a)*q*.75,zd+1.16-q*q*.42+random.uniform(-.04,.08)),(.27,)*3,len_,n=20)
