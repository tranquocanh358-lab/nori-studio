# Trâu Đô cho loạt Hẻm Mùi. Chụp thử: python trau.py anh.png [mẫu] [tỉ lệ]
# dung() trả về đối tượng có dat(khung, **thong_so). Mặt trước nhìn về -Y, cao khoảng 3.
import bpy, bmesh, math, os, sys, time
from mathutils import Vector, Euler, noise
V=Vector

def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)

def vl(ten,mau,nham=.6,kim=0.,hat=0,cao=.3):
    m=bpy.data.materials.new(ten);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*lin(mau),1);b.inputs['Roughness'].default_value=nham;b.inputs['Metallic'].default_value=kim
    if hat:
        tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=hat;n.inputs['Detail'].default_value=3
        u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=cao;u.inputs['Distance'].default_value=.02
        nt.links.new(tc.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs[0],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal'])
    return m

def moi_vat(ten,bm,m,cha=None):
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(ten);bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=True
    me.materials.append(m);o=bpy.data.objects.new(ten,me);bpy.context.scene.collection.objects.link(o)
    if cha:o.parent=cha
    return o

def vong(bm,tam,u,v,a,b,n,mu=1.):
    """Một vòng tiết diện siêu elip quanh tâm, trên hai trục u v"""
    ra=[]
    for k in range(n):
        w=k/n*math.tau;c,s=math.cos(w),math.sin(w)
        ra.append(bm.verts.new(tam+u*(math.copysign(abs(c)**mu,c)*a)+v*(math.copysign(abs(s)**mu,s)*b)))
    return ra

def noi(bm,R,day=(True,True)):
    for A,B in zip(R,R[1:]):
        n=len(A)
        for i in range(n):bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i]))
    if day[0]:bm.faces.new(R[0])
    if day[1]:bm.faces.new(R[-1])

def muot(P,k=8):
    """Catmull Rom qua các điểm (bộ số)"""
    ra=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=(P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)])
        for j in range(k):
            t=j/k
            ra.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3)))
    ra.append(tuple(P[-1]));return ra

def khoi(bm,tang,n=48,mu=1.,k=6):
    """Khối xếp tầng: mỗi tầng (z, rộng/2, sâu/2, y lệch)"""
    R=[vong(bm,V((0,y,z)),V((1,0,0)),V((0,1,0)),a,b,n,mu) for z,a,b,y in muot(tang,k)]
    noi(bm,R)

def ong(bm,diem,n=24,k=8,det=1.):
    """Ống qua các điểm (x,y,z,bán kính)"""
    S=muot(diem,k);R=[];u=None
    for i,p in enumerate(S):
        t=(V(S[min(i+1,len(S)-1)][:3])-V(S[max(i-1,0)][:3])).normalized()
        if u is None:u=t.orthogonal().normalized()
        u=(u-t*u.dot(t)).normalized();v=t.cross(u)
        R.append(vong(bm,V(p[:3]),u,v,p[3],p[3]*det,n))
    noi(bm,R)

def cau(bm,tam,r,q=(0,0,0),n=32):
    """Hình cầu méo ba trục r, xoay q độ"""
    e=Euler([math.radians(a) for a in q]).to_matrix()
    g=bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n*2//3,radius=1)
    for v in g['verts']:v.co=e@V((v.co.x*r[0],v.co.y*r[1],v.co.z*r[2]))+V(tam)

def duc(o,co,lan=2):
    """Đúc liền các khối chồng nhau thành một lớp da, rồi làm láng"""
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=co;m.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH');s.iterations=lan;s.factor=.5
    return o

def chot(ten,cha,vi):
    o=bpy.data.objects.new(ten,None);bpy.context.scene.collection.objects.link(o);o.parent=cha
    o.location=vi;return o

def khuyu(a,c,l1,l2,huong):
    """Khớp giữa của chuỗi hai đoạn, gập về phía huong"""
    d=c-a;L=max(1e-4,min(d.length,l1+l2-1e-3));n=d.normalized()
    x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(0,l1*l1-x*x))
    p=huong-n*huong.dot(n);return a+n*x+p.normalized()*h

class Trau:
    TEN=('hong','bung','nguc','co','dau')
    def __init__(s):
        s.M=dict(
            da=vl('da','6d6064',.62,hat=38,cao=.35), mom=vl('mom','9a8386',.55,hat=45,cao=.3),
            toi=vl('toi','241d1f',.5), sung=vl('sung','5a4b40',.38,hat=14,cao=.5),
            toc=vl('toc','3a2f30',.7), hong=vl('hong','c98783',.6),
            ao=vl('ao','245640',.92,hat=70,cao=.55), bo=vl('bo','173a2b',.95,hat=110,cao=.6),
            kem=vl('kem','e9dcbd',.9,hat=70,cao=.5), thun=vl('thun','ece5d6',.9,hat=90,cao=.3),
            quan=vl('quan','404047',.93,hat=80,cao=.55), lai=vl('lai','6b6863',.93,hat=80,cao=.5),
            giay=vl('giay','1f4a37',.55,hat=30,cao=.2), de=vl('de','e6dcc4',.6),
            vang=vl('vang','c9a253',.32,kim=1.), long_=vl('mat','ead9a0',.25), nau=vl('nau','4a2712',.15))
        s.goc=chot('goc',None,(0,0,0))
        s.hong=chot('hong',s.goc,(0,0,.82));s.bung=chot('bung',s.hong,(0,0,.14))
        s.nguc=chot('nguc',s.bung,(0,0,.34));s.co=chot('co',s.nguc,(0,-.05,.67));s.dau=chot('dau',s.co,(0,-.06,.12))
        s.ao_tayT=s._cheo('ao_tay',.96)
        s.tam=[] # lưới dựng lại mỗi khi đổi dáng
        s._than();s._dau();s._giay()
        s.gan=dict(lung=chot('gan_lung',s.nguc,(0,.62,.2)),dau=chot('gan_dau',s.dau,(0,0,.82)),
                   tayT=chot('gan_tayT',s.goc,(0,0,0)),tayP=chot('gan_tayP',s.goc,(0,0,0)))
        s.dat(0)

    # ---- thân ----
    def _than(s):
        bm=bmesh.new() # áo khoác: bụng phồng trên lai bo, vai tròn xuôi
        khoi(bm,[(.02,.57,.43,0),(.14,.68,.52,-.03),(.38,.69,.52,-.02),(.60,.74,.49,0),(.80,.79,.45,.01),(.99,.66,.38,.02),(1.11,.34,.27,0)],mu=.82)
        s.ao=duc(moi_vat('ao',bm,s.M['ao'],s.bung),.028,4)
        # mảng kem to chéo vai: tô theo vị trí lúc nghỉ, chạy từ vai trái của nó xuống hông bên kia
        s.ao.data.materials[0]=s._cheo('ao_than',0)
        bm=bmesh.new();khoi(bm,[(-.02,.585,.445,0),(.03,.615,.47,-.005),(.11,.60,.455,-.01)],mu=.82);moi_vat('lai_ao',bm,s.M['bo'],s.bung)
        bm=bmesh.new() # cổ áo thun lộ ra giữa hai ve
        cau(bm,(0,-.27,.91),(.25,.17,.24),(18,0,0));moi_vat('thun',bm,s.M['thun'],s.bung)
        for k in(-1,1): # ve cổ
            bm=bmesh.new();ong(bm,[(k*.34,-.20,1.09,.050),(k*.28,-.37,1.00,.085),(k*.17,-.47,.86,.065),(k*.02,-.52,.70,.028)],det=.55);moi_vat('ve',bm,s.M['ao'],s.bung)
        keo=[(0,-.525,.70,.014),(0,-.555,.50,.014),(0,-.565,.30,.014),(0,-.550,.10,.014)]
        bm=bmesh.new();ong(bm,keo,n=10);moi_vat('keo',bm,s.M['vang'],s.bung)
        bm=bmesh.new();cau(bm,(0,-.548,.655),(.028,.016,.075));moi_vat('quai_keo',bm,s.M['vang'],s.bung)

    def _cheo(s,ten,z0):
        """Vải xanh có một mảng kem to vắt chéo qua vai trái; z0 là cao độ của bụng trong hệ của vật"""
        m=s.M['ao'].copy();m.name=ten;nt=m.node_tree;b=nt.nodes['Principled BSDF']
        def t(op,a,b_):
            n=nt.nodes.new('ShaderNodeMath');n.operation=op
            for i,v in enumerate((a,b_)):
                if isinstance(v,float):n.inputs[i].default_value=v
                else:nt.links.new(v,n.inputs[i])
            return n.outputs[0]
        tc=nt.nodes.new('ShaderNodeTexCoord');x=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],x.inputs[0])
        d=t('ADD',t('SUBTRACT',x.outputs['Z'],float(z0)),t('MULTIPLY',x.outputs['X'],.95))
        trong=t('MULTIPLY',t('GREATER_THAN',d,.84),t('LESS_THAN',d,1.46))
        mix=nt.nodes.new('ShaderNodeMix');mix.data_type='RGBA'
        nt.links.new(trong,mix.inputs['Factor']);mix.inputs['A'].default_value=(*lin('245640'),1);mix.inputs['B'].default_value=(*lin('e9dcbd'),1)
        nt.links.new(mix.outputs['Result'],b.inputs['Base Color'])
        return m

    # ---- đầu ----
    def _dau(s):
        D=s.dau;M=s.M
        bm=bmesh.new() # sọ, má, gốc mũi đúc liền
        cau(bm,(0,0,.36),(.40,.36,.39));cau(bm,(0,-.05,.17),(.40,.32,.24));cau(bm,(0,-.20,.30),(.26,.24,.27));cau(bm,(0,.05,.02),(.34,.30,.30))
        for k in(-1,1):cau(bm,(k*.19,-.22,.47),(.20,.14,.11),(0,k*-12,0)) # gờ mày
        duc(moi_vat('so',bm,M['da'],D),.022,6)
        bm=bmesh.new() # mõm bè
        cau(bm,(0,-.38,.10),(.37,.23,.22));cau(bm,(0,-.42,.20),(.27,.20,.15))
        for k in(-1,1):cau(bm,(k*.20,-.45,.11),(.17,.17,.16))
        duc(moi_vat('mom',bm,M['mom'],D),.018,5)
        for k in(-1,1):
            bm=bmesh.new();cau(bm,(k*.155,-.605,.165),(.075,.04,.048),(0,k*28,k*22));moi_vat('lo_mui',bm,M['toi'],D)
        bm=bmesh.new() # nụ cười lệch, hiền
        ong(bm,[(-.22,-.555,.012,.006),(-.11,-.605,-.022,.012),(.04,-.62,-.030,.012),(.18,-.585,-.002,.010),(.245,-.545,.040,.006)],n=10);moi_vat('mieng',bm,M['toi'],D)
        bm=bmesh.new();cau(bm,(0,-.30,-.07),(.25,.22,.11));duc(moi_vat('cam',bm,M['mom'],D),.018,4)
        s.mat={}
        for k,ten in((1,'T'),(-1,'P')): # T là bên trái của nó (+x)
            tam=V((k*.175,-.325,.375))
            c=chot('mat'+ten,D,tam)
            bm=bmesh.new();cau(bm,(0,0,0),(.095,.075,.085));moi_vat('nhan'+ten,bm,M['long_'],c)
            ng=chot('nhin'+ten,c,(0,0,0))
            bm=bmesh.new();cau(bm,(0,-.069,0),(.047,.012,.047));moi_vat('trong'+ten,bm,M['nau'],ng)
            bm=bmesh.new();cau(bm,(0,-.079,0),(.024,.005,.024));moi_vat('dong'+ten,bm,M['toi'],ng)
            bm=bmesh.new();cau(bm,(.018,-.087,.02),(.011,.004,.011),n=12);moi_vat('dom'+ten,bm,M['de'],ng)
            mi=chot('mi'+ten,c,(0,0,0))
            bm=bmesh.new();s._chom(bm,(.104,.086,.095),.0,True);moi_vat('mitren'+ten,bm,M['da'],mi)
            bm=bmesh.new();s._chom(bm,(.102,.084,.093),-.55,False);moi_vat('miduoi'+ten,bm,M['da'],c)
            bm=bmesh.new()
            ong(bm,[(k*.055,-.385,.475,.016),(k*.17,-.435,.500,.030),(k*.30,-.37,.505,.018)],n=14,det=.7)
            may=chot('may'+ten,D,(0,0,0));moi_vat('long_may'+ten,bm,M['toi'],may)
            s.mat[ten]=(ng,mi,may)
        for k in(-1,1):
            bm=bmesh.new() # sừng: dang ngang, võng xuống rồi vút lên
            ong(bm,[(k*.20,.04,.64,.135),(k*.50,.06,.68,.125),(k*.80,.05,.66,.102),(k*1.04,.02,.72,.074),(k*1.15,-.02,.90,.046),(k*1.08,-.05,1.08,.008)],n=28)
            o=moi_vat('sung',bm,M['sung'],D)
            for v in o.data.vertices: # ngấn sừng
                r=abs(v.co.x)
                if r<.9:v.co+=v.normal*(.007*max(0,math.sin(r*62))*(1-r/.9))
            bm=bmesh.new();ong(bm,[(k*.34,.04,.36,.07),(k*.55,.02,.33,.15),(k*.75,-.01,.27,.11),(k*.88,-.03,.23,.01)],det=.42);moi_vat('tai',bm,M['da'],D)
            bm=bmesh.new();ong(bm,[(k*.45,-.035,.335,.03),(k*.60,-.052,.315,.085),(k*.76,-.045,.265,.03)],det=.35);moi_vat('long_tai',bm,M['hong'],D)
        bm=bmesh.new() # chỏm tóc rẽ ngôi
        for i,(x,dx,z,r) in enumerate([(-.02,.30,.84,.095),(.02,.20,.90,.085),(-.08,-.22,.82,.085),(.05,.34,.77,.065),(-.10,-.30,.74,.055),(0,.08,.93,.06)]):
            ong(bm,[(x*.3,-.02,.70,r),(x+dx*.35,-.20-.01*i,z,r*.8),(x+dx*.8,-.30,z-.05,r*.35),(x+dx,-.32,z-.13,.005)],n=14,det=.6)
        moi_vat('toc',bm,M['toc'],D)

    def _chom(s,bm,r,muc,tren):
        """Mí: chỏm vỏ ôm nhãn cầu, từ mép muc tới đỉnh (hoặc đáy)"""
        a0=math.asin(muc);a1=math.pi/2 if tren else -math.pi/2
        R=[]
        for j in range(9):
            a=a0+(a1-a0)*j/9
            R.append(vong(bm,V((0,0,r[2]*math.sin(a))),V((1,0,0)),V((0,1,0)),r[0]*math.cos(a),r[1]*math.cos(a),28))
        noi(bm,R,(False,True))

    # ---- giày ----
    def _giay(s):
        s.chan={}
        for k,ten in((1,'T'),(-1,'P')):
            c=chot('giay'+ten,s.goc,(k*.40,0,0));s.chan[ten]=c
            def x(ten_,m,cau_,co=None):
                bm=bmesh.new()
                for a in cau_:cau(bm,*a)
                o=moi_vat(ten_,bm,m,c)
                if co:duc(o,co,3)
                return o
            x('than_giay',s.M['giay'],[((0,-.10,.17),(.22,.33,.14)),((0,.05,.21),(.21,.20,.15))],.018)
            x('mui_giay',s.M['de'],[((0,-.34,.12),(.19,.15,.09))],.015)
            bm=bmesh.new();g=[(0,.27,.30,-.10),(.015,.245,.385,-.10),(.075,.25,.39,-.10),(.10,.235,.375,-.10)]
            R=[vong(bm,V((0,y,z)),V((1,0,0)),V((0,1,0)),a,b,40,.82) for z,a,b,y in g];noi(bm,R);moi_vat('de_giay',bm,s.M['de'],c)
            for j in range(3):
                y=-.30+j*.085;z=.235+j*.028
                bm=bmesh.new();ong(bm,[(-.11,y,z,.017),(0,y-.015,z+.045,.019),(.11,y,z,.017)],n=8);moi_vat('day',bm,s.M['de'],c)

    # ---- dáng ----
    def _tam(s,ten,bm,m,co=None,lan=3):
        o=moi_vat(ten,bm,m,s.goc)
        if co:duc(o,co,lan)
        s.tam.append(o);return o

    def dat(s,khung,**p):
        """Đặt dáng ở một khung, chỉ phụ thuộc thông số đưa vào.
        goc=(x,y,z,xoay độ); hong,bung,nguc,co,dau=(gập,nghiêng,vặn) độ; nen; tayT,tayP,chanT,chanP=điểm đích trong goc
        bantayT/P 0..1 (đang đút túi nên chưa thấy); nhin=(x,y); miT,miP; mayT,mayP (-1 hạ, 1 nhướng); nghieng"""
        for o in s.tam:
            me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
        s.tam=[]
        x,y,z,q=p.get('goc',(0,0,0,0));s.goc.location=(x,y,z);s.goc.rotation_euler=(0,0,math.radians(q))
        nen=p.get('nen',0);s.goc.scale=(1/math.sqrt(1-nen),1/math.sqrt(1-nen),1-nen)
        nghi=dict(hong=(0,0,0),bung=(0,0,0),nguc=(0,0,0),co=(3,0,0),dau=(3,-7,-6))
        for t in s.TEN:
            a=list(p.get(t,nghi[t]))
            if t=='dau':a[1]+=p.get('nghieng',0)
            getattr(s,t).rotation_euler=[math.radians(v) for v in a]
        tho=math.sin(khung/60*math.tau/3.6) # thở
        s.nguc.scale=(1+.008*tho,1+.012*tho,1)
        bpy.context.view_layer.update()
        G=s.goc.matrix_world.inverted();B=G@s.bung.matrix_world;H=G@s.hong.matrix_world
        rut=.012*math.sin(khung/60*math.tau/5.2) # tật: rụt vai
        for k,ten in((1,'T'),(-1,'P')):
            vai=B@V((k*.60,.01,.87+rut))
            dich=V(p.get('tay'+ten,B@V((k*.36,-.37,.20))))
            kh=khuyu(vai,dich,.52,.50,V((k*1.,.2,-.1)))
            co_=kh.lerp(dich,.62)
            bm=bmesh.new()
            ong(bm,[(*B@V((k*.42,.02,.93+rut)),.21),(*vai.lerp(kh,.25),.225),(*kh,.21),(*co_,.16),(*co_.lerp(dich,.25),.13)],n=28)
            s._tam('tay_ao',bm,s.ao_tayT if k>0 else s.M['ao'],.022,3)
            bm=bmesh.new();ong(bm,[(*co_.lerp(dich,-.02),.142),(*co_.lerp(dich,.25),.15),(*co_.lerp(dich,.48),.132)],n=28);s._tam('bo_tay',bm,s.M['bo'])
            bm=bmesh.new();cau(bm,co_.lerp(dich,.50),(.09,.09,.085));s._tam('ban_tay',bm,s.M['da'])
            s.gan['tay'+ten].location=dich
            # miệng túi
            bm=bmesh.new();ong(bm,[(*B@V((k*.27,-.545,.36)),.016),(*B@V((k*.36,-.545,.23)),.030),(*B@V((k*.47,-.49,.10)),.016)],n=10);s._tam('mieng_tui',bm,s.M['bo'])
            # chân: quần rộng ống phồng, lai xắn
            c=V(p.get('chan'+ten,(k*.40,0,0)));s.chan[ten].location=c;s.chan[ten].rotation_euler=(0,0,math.radians(k*9))
            hg=H@V((k*.26,0,.02));co_chan=c+V((0,.02,.31))
            goi=khuyu(hg,co_chan,.268,.264,V((k*.15,-1,0)))
            bm=bmesh.new();ong(bm,[(*hg,.31),(*goi,.30),(*(co_chan+V((0,0,.08))),.265)],n=32);s._tam('ong_quan',bm,s.M['quan'],.024,3)
            bm=bmesh.new();ong(bm,[(*(co_chan+V((0,0,.10))),.272),(*(co_chan+V((0,0,.075))),.30),(*(co_chan+V((0,0,-.03))),.305),(*(co_chan+V((0,0,-.055))),.27)],n=36,k=5);s._tam('lai_quan',bm,s.M['lai'])
        bm=bmesh.new();cau(bm,H@V((0,.02,.04)),(.56,.40,.27));s._tam('mong_quan',bm,s.M['quan'],.026,3)
        nx,ny=p.get('nhin',(-.25,0))
        for ten in('T','P'):
            ng,mi,may=s.mat[ten]
            ng.rotation_euler=(math.radians(ny*25),0,math.radians(nx*30))
            mo=p.get('mi'+ten,.42);mi.rotation_euler=(math.radians(-48+mo*75),0,0) # 0 mở, 1 nhắm
            may.location=(0,0,p.get('may'+ten,0)*.045-mo*.012)

def dung():
    return Trau()

# ---- chụp thử ----
def san_khau():
    sc=bpy.context.scene
    w=bpy.data.worlds.new('t');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(*lin('d9d0d2'),1);bg.inputs[1].default_value=.55
    def den(vi,cx,w_,mau):
        l=bpy.data.lights.new('d','AREA');l.size=cx;l.energy=w_;l.color=mau;o=bpy.data.objects.new('d',l);sc.collection.objects.link(o);o.location=vi
        o.rotation_euler=(V((0,0,1.3))-V(vi)).to_track_quat('-Z','Y').to_euler()
    den((-3.2,-3.8,4.4),2.2,230,(1,.95,.88));den((4,-2.5,1.8),3.5,60,(.88,.92,1));den((2.2,3,3.6),1.2,200,(1,.9,.82))
    bm=bmesh.new();P=[(-14,0)]+[(2.5+3*math.sin(a),3-3*math.cos(a)) for a in(i/16*math.pi/2 for i in range(17))]+[(5.5,16)]
    R=[[bm.verts.new((x,y,z)) for x in(-14,14)] for y,z in P]
    for A,B in zip(R,R[1:]):bm.faces.new((A[0],A[1],B[1],B[0]))
    moi_vat('nen',bm,vl('nen','d5cbcd',.95))
    c=bpy.data.cameras.new('m');o=bpy.data.objects.new('m',c);sc.collection.objects.link(o);sc.camera=o
    o.location=(.0,-9.6,2.15);o.rotation_euler=(V((0,0,1.36))-o.location).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.angle=math.radians(16.4)

def chup(f,mau=48,ti=1.):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=mau;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6
    s.view_settings.view_transform='Khronos PBR Neutral';s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=int(ti*100)
    s.render.image_settings.file_format='JPEG' if f.endswith('jpg') else 'PNG';s.render.image_settings.quality=92;s.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True)

if __name__=='__main__':
    t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True)
    san_khau();tr=dung();t1=time.time()
    chup(sys.argv[1] if len(sys.argv)>1 else 'trau.png',int(sys.argv[2]) if len(sys.argv)>2 else 48,float(sys.argv[3]) if len(sys.argv)>3 else 1.)
    dg=bpy.context.evaluated_depsgraph_get()
    n=0
    for o in bpy.context.scene.objects:
        if o.type=='MESH':
            e=o.evaluated_get(dg);me=e.to_mesh();n+=len(me.polygons);e.to_mesh_clear()
    print(f'dựng {t1-t0:.1f}s, chụp {time.time()-t1:.1f}s, {n} mặt')
