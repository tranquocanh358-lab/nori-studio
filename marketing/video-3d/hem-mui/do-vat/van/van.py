# Ván trượt đường phố của hẻm Mùi. dung() trả về vật gốc; trục x = dọc ván (mũi +x), z lên = mặt nhám. 8 đơn vị = 81 cm
import bpy,bmesh,math,os
from mathutils import Vector
D=os.path.dirname(os.path.abspath(__file__))
def lin(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
class V:   # viết nút vật liệu cho gọn
    def __init__(s,ten): s.m=bpy.data.materials.new(ten);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes['Principled BSDF']
    def n(s,k,vao=None,**a):
        o=s.t.nodes.new('ShaderNode'+k)
        for q,v in a.items(): setattr(o,q,v)
        for q,v in(vao or{}).items(): s.noi(v,o.inputs[q])
        return o
    def noi(s,v,i):
        if hasattr(v,'is_output'): s.t.links.new(v,i)
        else: i.default_value=v
    def dat(s,**a):
        for q,v in a.items(): s.noi(v,s.b.inputs[q.replace('_',' ')])
        return s.m
    def toan(s,op,a,b=0.,c=0.,kep=False): o=s.n('Math',operation=op,use_clamp=kep);[s.noi(v,o.inputs[i]) for i,v in enumerate((a,b,c))];return o.outputs[0]
    def tron(s,f,a,b,kieu='MIX'):
        o=s.n('Mix',data_type='RGBA',blend_type=kieu);s.noi(f,o.inputs[0]);s.noi(a,o.inputs[6]);s.noi(b,o.inputs[7]);return o.outputs[2]
    def on(s,to,ct=6,v=None,mep=.5): return s.n('TexNoise',dict(Scale=to,Detail=ct,Roughness=mep,**({'Vector':v} if v else {}))).outputs[0]
    def dai(s,v,a,b,c=0.,d=1.): o=s.n('MapRange',clamp=True);[s.noi(x,o.inputs[i]) for i,x in enumerate((v,a,b,c,d))];return o.outputs[0]
    def toado(s,k='Object',ty=(1,1,1)):
        return s.n('Mapping',{'Vector':s.n('TexCoord').outputs[k],'Scale':ty}).outputs[0]
    def bump(s,h,luc=.3,xa=.02,n=None): return s.n('Bump',dict(Height=h,Strength=luc,Distance=xa,**({'Normal':n} if n else {}))).outputs[0]
def vl_tranh():
    v=V('mat-tranh');uv=v.n('TexCoord').outputs['UV'];an=lambda f,mau:v.n('TexImage',{'Vector':uv},image=bpy.data.images.load(os.path.join(D,f),check_existing=True))
    A=an('tranh.jpg',1).outputs[0];T=an('tray.jpg',0);T.image.colorspace_settings.name='Non-Color';sp=v.n('SeparateColor',{0:T.outputs[0]})
    o=v.toado('Object',(1.2,1.2,1.2));mang=v.dai(v.on(1.1,5,o),.42,.62)
    lo=v.dai(v.toan('MULTIPLY',sp.outputs[0],v.dai(mang,0,1,.45,1.25)),.62,.8);xuoc=v.toan('MULTIPLY',sp.outputs[1],.3)
    w=v.toado('Object',(.35,9,9));van=v.on(7,8,w,.65);go=v.tron(v.dai(van,.3,.7),lin('#b98850'),lin('#ecc896'));go=v.tron(v.toan('MULTIPLY',v.dai(v.on(3,6,o),.45,.75),.6),go,lin('#6f4d30'))
    ban=v.dai(v.on(2.2,8,o,.6),.5,.78,0,.42);phai=v.tron(.03,v.n('HueSaturation',{'Saturation':1.18,'Value':.92,'Color':A}).outputs[0],lin('#d8c8b0'));mau=v.tron(xuoc,phai,lin('#e9dcc6'));mau=v.tron(lo,mau,go);mau=v.tron(ban,mau,lin('#3c322b'),'MULTIPLY')
    h=v.toan('SUBTRACT',1.,v.toan('ADD',v.toan('MULTIPLY',lo,.8),v.toan('MULTIPLY',xuoc,.3)));h=v.toan('ADD',h,v.toan('MULTIPLY',v.toan('MULTIPLY',van,lo),.25))
    nh=v.toan('ADD',v.toan('MULTIPLY',lo,.45),v.toan('ADD',v.toan('MULTIPLY',xuoc,.5),v.dai(v.on(5,6,o),.3,.7,.17,.36)),kep=True)
    return v.dat(Base_Color=mau,Roughness=nh,Coat_Weight=v.toan('SUBTRACT',.5,lo,kep=True),Coat_Roughness=.12,Normal=v.bump(h,.55,.012))
def vl_nham():
    v=V('giay-nham');o=v.toado('Object');hat=v.n('TexVoronoi',{'Vector':o,'Scale':75.}).outputs[0];mon=v.dai(v.on(.9,6,o,.6),.5,.72);bui=v.dai(v.on(2.6,8,v.toado('Object',(.6,2.2,1)),.65),.52,.75)
    c=v.tron(v.dai(hat,.1,.5),lin('#3a3a40'),lin('#0d0d10'));c=v.tron(v.toan('MULTIPLY',mon,.5),c,lin('#77716b'));c=v.tron(v.toan('MULTIPLY',bui,.5),c,lin('#a59a8c'))
    lap=v.dai(hat,0,.14,1,0);return v.dat(Base_Color=c,Roughness=v.dai(lap,0,1,.95,.35),Normal=v.bump(hat,.9,.012))
def vl_ly():
    v=V('canh-7-lop');uv=v.n('SeparateXYZ',{0:v.n('TexCoord').outputs['UV']});r=v.n('ValToRGB',{0:uv.outputs[1]});e=r.color_ramp;e.interpolation='CONSTANT'
    L=['#e6c290','#ff4f86','#e9c899','#16a89a','#e0bb86','#ffb41f','#e9c899']
    for i,h in enumerate(L):
        q=e.elements[0] if i==0 else e.elements.new(i/7);q.position=i/7;q.color=lin(h)
    e.elements[-1].color=lin(L[-1]);o=v.toado('Object',(3,3,3));b=v.on(4,8,o,.65);sut=v.dai(v.on(2.4,7,o,.7),.56,.7)
    c=v.tron(v.dai(b,.35,.8,0,.6),r.outputs[0],lin('#4c3526'),'MULTIPLY');c=v.tron(v.toan('MULTIPLY',sut,.75),c,lin('#d8b888'))
    return v.dat(Base_Color=c,Roughness=.72,Normal=v.bump(v.on(26,6,o,.7),.5,.02))
def vl_kl(ten,h,nh=.3,xuoc=1.,kl=1.):
    v=V(ten);o=v.toado('Object',(1,1,1));k=v.on(3.2,8,o,.62);so=v.on(9,4,v.toado('Object',(26,1.3,26)),.6);c=v.tron(v.dai(k,.42,.75,0,.75),lin(h),lin('#4a3f36'))
    return v.dat(Base_Color=c,Metallic=v.dai(k,.5,.8,kl,kl*.7),Roughness=v.toan('ADD',v.dai(k,.3,.75,nh,nh+.35),v.dai(so,.4,.7,0,.18*xuoc)),Normal=v.bump(v.toan('ADD',v.toan('MULTIPLY',so,xuoc),v.on(60,3,o)),.22,.01))
def vl_pu(ten,h,h2,ban=.6):
    v=V(ten);o=v.toado('Object');k=v.on(4.5,9,o,.68);c=v.tron(v.dai(k,.4,.7),lin(h),lin(h2));c=v.tron(v.dai(v.on(11,8,o,.7),.5,.8,0,ban),c,lin('#3f3730'))
    return v.dat(Base_Color=c,Roughness=v.dai(k,.3,.7,.3,.62),Subsurface_Weight=.22,Subsurface_Radius=(.3,.2,.12),Subsurface_Scale=.12,Normal=v.bump(v.on(22,7,o,.7),.3,.012))
def tron_xoay(ten,pts,m,n=72,truc='y'):
    bm=bmesh.new();vs=[[bm.verts.new((r*math.cos(a),y,r*math.sin(a))if truc=='y'else(r*math.cos(a),r*math.sin(a),y)) for a in(i/n*math.tau for i in range(n))]for r,y in pts]
    for A,B in zip(vs,vs[1:]):
        for i in range(n): bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i]))
    bm.faces.new(vs[0]);bm.faces.new(vs[-1]);return xong(ten,bm,m)
def xong(ten,bm,m,min_=True,vat=0.):
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new(ten);bm.to_mesh(me);bm.free()
    for x in(m if isinstance(m,list)else[m]): me.materials.append(x)
    o=bpy.data.objects.new(ten,me);bpy.context.scene.collection.objects.link(o)
    if min_:
        for p in me.polygons:p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(38))
    if vat: b=o.modifiers.new('b','BEVEL');b.width=vat;b.segments=3;b.limit_method='ANGLE'
    return o
def hop(ten,a,b,c,m,vat=.02,lech=(0,0,0)):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=Vector((v.co.x*a+lech[0],v.co.y*b+lech[1],v.co.z*c+lech[2]))
    return xong(ten,bm,m,True,vat)
def luc_giac(ten,r,h,m,z=0): return tron_xoay(ten,[(r*.86,z),(r,z+h*.18),(r,z+h*.82),(r*.86,z+h)],m,6,'z')
BX=2.62;NUA=1.03;DAY=.112
def matvan(u,v):
    x=u*4.;d=max(0,abs(x)-(4-1.12))/1.12;w=NUA*math.sqrt(max(0,1-d**2.35))*(1-.035*(x/4)**2)
    k=max(0,abs(x)-2.98);z=.36*k*k/(k+.34)*1.55 if k else 0
    loi=.085*abs(v)**2.6*(1-min(1,max(0,abs(x)-2.5)/1.2)*.75)
    return x,v*w,z+loi
def tam():
    nu,nv=200,28;bm=bmesh.new();uvl=bm.loops.layers.uv.new();G=[]
    us=[math.copysign(1-(1-abs(t))**1.7,t) if abs(t)>.6 else t*(1-.4**1.7)/.6 for t in(-1+2*i/nu for i in range(nu+1))];us=[max(-.99992,min(.99992,u)) for u in us]
    def luoi(dz):
        return[[bm.verts.new((lambda p:(p[0],p[1],p[2]+dz))(matvan(u,-1+2*j/nv)))for j in range(nv+1)]for u in us]
    T=luoi(0);B=luoi(-DAY)
    for L,mi in((T,0),(B,1)):
        for i in range(nu):
            for j in range(nv):
                f=bm.faces.new((L[i][j],L[i+1][j],L[i+1][j+1],L[i][j+1]));f.material_index=mi
                for l in f.loops:l[uvl].uv=(.5+l.vert.co.y/2.12,.5+l.vert.co.x/8.05)
    vong=lambda L:[L[i][0]for i in range(nu+1)]+[L[nu][j]for j in range(1,nv+1)]+[L[i][nv]for i in range(nu-1,-1,-1)]+[L[0][j]for j in range(nv-1,0,-1)]
    a,b=vong(T),vong(B);n=len(a);muc=[a];tam_=[Vector((v.co.x*.985,0,0))for v in a]
    for k in range(1,8):
        t=k/8;p=.045*math.sqrt(max(0,1-(2*t-1)**2));R=[]
        for i in range(n):
            c=a[i].co.lerp(b[i].co,t);ng=Vector((a[(i-1)%n].co.y-a[(i+1)%n].co.y,a[(i+1)%n].co.x-a[(i-1)%n].co.x,0));ng=ng.normalized()if ng.length else Vector((1,0,0))
            if ng.dot(Vector((c.x*.2,c.y,0)))<0:ng=-ng
            R.append(bm.verts.new(c+ng*p))
        muc.append(R)
    muc.append(b)
    for k in range(8):
        for i in range(n):
            j=(i+1)%n;q=(muc[k][i],muc[k][j],muc[k+1][j],muc[k+1][i])
            if len(set(q))<4 or (q[0].co-q[1].co).length<1e-7:pass
            f=bm.faces.new(q);f.material_index=2
            for l,y in zip(f.loops,(k,k,k+1,k+1)):l[uvl].uv=(i/n,min(.999,y/8))
    return xong('van',bm,[vl_nham(),vl_tranh(),vl_ly()])
def truc(s,M):
    """Một bộ trục, gốc ở mặt dưới ván, z xuống là âm. s=+1 mũi, -1 đuôi"""
    r=[];kl,toi,cs,banh,loi,thep=M['kl'],M['toi'],M['cs'],M['banh'],M['loi'],M['thep']
    r.append(hop('dem',.86,.6,.045,cs,.012,(0,0,-.022)));r.append(hop('de',.82,.56,.06,kl,.022,(0,0,-.075)))
    bm=bmesh.new()                                      # ụ đế, vát lên chỗ chốt
    for x,y,z in[(-.36,-.2,-.1),(.36,-.2,-.1),(.36,.2,-.1),(-.36,.2,-.1),(-.2,-.12,-.25),(.2,-.13,-.2),(.2,.13,-.2),(-.2,.12,-.25)]:bm.verts.new((x,y,z))
    bm.verts.ensure_lookup_table();[bm.faces.new([bm.verts[i]for i in f])for f in((0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))];r.append(xong('u-de',bm,kl,True,.05))
    # thân trục: tiết diện đổi dần từ giữa ra hai đầu, có ụ giữa nhô xuống
    bm=bmesh.new();n=28;V_=[];zt=-.50
    for k in range(61):
        y=-1.0+2*k/60;a=abs(y);rx=.095+.13*math.exp(-(a/.42)**2.4);rz=.092+.10*math.exp(-(a/.40)**2)+.012*math.cos(a*9)*(a<.9);dz=.055*math.exp(-(a/.33)**2)
        if a>.93:rx*=.9;rz*=.9
        V_.append([bm.verts.new((rx*math.copysign(abs(math.cos(t))**.85,math.cos(t)),y,zt+dz+rz*math.copysign(abs(math.sin(t))**.85,math.sin(t))))for t in(i/n*math.tau for i in range(n))])
    for A,B in zip(V_,V_[1:]):
        for i in range(n):bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i]))
    bm.faces.new(V_[0]);bm.faces.new(V_[-1]);r.append(xong('than-truc',bm,kl))
    # cổ xoay chọc vào cốc đế
    q=tron_xoay('co-xoay',[(.05,0),(.085,.03),(.1,.16),(.17,.3)],kl,32,'z');q.rotation_euler=(0,math.radians(118*1),0);q.location=(-.3,0,-.22);r.append(q)
    # chốt giữa nghiêng, hai cục cao su, vòng đệm, đai ốc
    g=bpy.data.objects.new('chot',None);bpy.context.scene.collection.objects.link(g);g.location=(.12,0,-.2);g.rotation_euler=(0,math.radians(-14),0);r.append(g)
    for o in(tron_xoay('cao-su-1',[(.15,-.02),(.172,-.05),(.172,-.13),(.15,-.16)],cs,40,'z'),tron_xoay('dem-1',[(.175,-.0),(.18,-.01),(.18,-.022),(.175,-.03)],thep,40,'z'),
             tron_xoay('vanh',[(.2,-.17),(.235,-.19),(.235,-.27),(.2,-.29)],kl,40,'z'),tron_xoay('cao-su-2',[(.165,-.3),(.165,-.35),(.13,-.44)],cs,40,'z'),
             tron_xoay('dem-2',[(.135,-.44),(.14,-.45),(.14,-.465),(.13,-.475)],thep,40,'z'),luc_giac('dai-oc',.105,.09,thep,-.565),tron_xoay('chot-ren',[(.05,-.54),(.05,-.61),(.04,-.62)],thep,20,'z')):o.parent=g;r.append(o)
    for k in(-1,1):                                     # trục sắt, bánh, bạc đạn, đai ốc
        o=tron_xoay('truc-sat',[(.043,.9),(.043,1.41),(.034,1.425)],thep,20);r.append(o);o.scale=(1,k,1);o.location=(0,0,zt)
        b=bpy.data.objects.new(f'banh{s}{k}',None);bpy.context.scene.collection.objects.link(b);b.location=(0,k*1.17,zt);b.scale=(1,k,1);r.append(b)
        w=.165;R_=.275
        p=[(.115,-w*.55),(.125,-w*.8),(.17,-w*.98),(.205,-w),(.232,-w*.93),(.262,-w*.66),(R_,-w*.4),(R_,w*.4),(.262,w*.66),(.232,w*.93),(.205,w),(.17,w*.95),(.13,w*.72),(.118,w*.5)]
        for o in(tron_xoay('banh',p,banh,96),tron_xoay('loi',[(.118,-.12),(.118,.105),(.112,.112)],loi,48),tron_xoay('bac-ngoai',[(.11,.085),(.11,.116),(.1,.119),(.097,.108)],thep,48),tron_xoay('nap-bac',[(.097,.095),(.094,.109),(.066,.111),(.062,.1)],M['nap'],48),
                 tron_xoay('bac-trong',[(.06,.09),(.06,.121),(.046,.121)],thep,36),tron_xoay('long-den',[(.07,.121),(.07,.132),(.045,.132)],thep,30),tron_xoay('dai-oc-banh',[(.062,.133),(.073,.145),(.073,.19),(.062,.2)],thep,6)):o.parent=b;r.append(o)
    return r
def dung(ten='van-truot'):
    G=bpy.data.objects.new(ten,None);bpy.context.scene.collection.objects.link(G);v=tam();v.parent=G
    M=dict(kl=vl_kl('nhom-duc','#a9adb6',.3),toi=vl_kl('thep-den','#2a2a2e',.4),thep=vl_kl('thep','#b9bcc4',.24,.5),cs=vl_pu('cao-su','#7a35d8','#5a1fae',.35),banh=vl_pu('banh-pu','#e9dcc0','#c9b48c',.95),loi=vl_pu('loi-banh','#ff7a1f','#e35f0c',.3),nap=vl_pu('nap-bac','#12b5a4','#0c8f82',.2),vang=vl_kl('oc-vang','#e8b13a',.25,.3))
    for s in(1,-1):
        T=bpy.data.objects.new(f'truc{s}',None);bpy.context.scene.collection.objects.link(T);T.parent=G;T.location=(s*BX,0,-DAY-.002);T.rotation_euler=(0,0,0 if s<0 else math.pi)
        for o in truc(s,M):
            if not o.parent:o.parent=T
        for i,(x,y)in enumerate([(-.3,-.19),(.3,-.19),(.3,.19),(-.3,.19)]):   # ốc xuyên ván
            o=tron_xoay('oc-tren',[(.052,.0),(.05,.012),(.02,.012),(.016,.002)],M['vang']if(i==0 and s>0)else M['toi'],24,'z');o.parent=T;o.location=(x,y,DAY)
            o=luc_giac('oc-duoi',.052,.05,M['thep'],-.155);o.parent=T;o.location=(x,y,0)
    return G
