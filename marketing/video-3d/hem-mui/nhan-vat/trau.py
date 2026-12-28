# Trâu Đô cho loạt Hẻm Mùi. Chụp thử: python trau.py anh.png [mẫu] [tỉ lệ]
# dung() trả về đối tượng có dat(khung, **thong_so). Mặt trước nhìn về -Y, cao khoảng 3,7.
# Dựng một lần ở dáng nghỉ (áo chạy mô phỏng vải, lưu trau_ao.npz), đổi dáng bằng trọng số xương.
import bpy, bmesh, math, os, sys, time, random
import numpy as np
from mathutils import Matrix
from mathutils.bvhtree import BVHTree
from mathutils import Vector, Euler, noise
V=Vector

def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)

def vl(ten,mau,nham=.6,kim=0.,hat=0,cao=.3,bien=.22,loang=5.,mon=(),bui=None,soi=None):
    """bien: độ loang màu và bóng; mon: [(tâm,bán kính,màu)] chỗ sờn; bui: (z dưới, z trên, màu) bám bụi; soi: (mau tối, tỉ lệ xyz) vệt dài"""
    m=bpy.data.materials.new(ten);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    def nut(loai,vao={},**k):
        n=nt.nodes.new(loai)
        for a,v in k.items():setattr(n,a,v)
        for a,v in vao.items():
            if isinstance(v,bpy.types.NodeSocket):nt.links.new(v,n.inputs[a])
            else:n.inputs[a].default_value=v
        return n.outputs[0]
    an=nt.nodes.new('ShaderNodeAttribute');an.attribute_name='nghi';P=an.outputs['Vector']
    def nhieu(tl,ct=4,vec=None):return nut('ShaderNodeTexNoise',{'Vector':vec or P,'Scale':tl,'Detail':ct,'Roughness':.62})
    def khoang(v,a,b_,c=0.,d=1.):return nut('ShaderNodeMapRange',{0:v,1:a,2:b_,3:c,4:d})
    def tron(f,a,b_):
        n=nt.nodes.new('ShaderNodeMix');n.data_type='RGBA'
        for k,v in(('Factor',f),('A',a),('B',b_)):
            if isinstance(v,bpy.types.NodeSocket):nt.links.new(v,n.inputs[k])
            else:n.inputs[k].default_value=v
        return n.outputs['Result']
    c=lin(mau);toi=(*[x*(1-bien*1.6) for x in c],1);sang=(*[min(1,x*(1+bien*1.5)+bien*.012) for x in c],1)
    mau_=tron(khoang(nhieu(loang),.34,.66),toi,sang)
    if soi:
        v=nut('ShaderNodeVectorMath',{0:P,1:soi[1]},operation='MULTIPLY')
        mau_=tron(khoang(nhieu(1.,3,v),.52,.68,0,.85),mau_,(*lin(soi[0]),1))
    xyz=nut('ShaderNodeSeparateXYZ',{0:P});
    for tam,bk,mm in mon:
        d=nut('ShaderNodeVectorMath',{0:P,1:tam},operation='DISTANCE');d=nt.nodes[-1].outputs['Value']
        f=nut('ShaderNodeMath',{0:khoang(d,bk,bk*.3),1:khoang(nhieu(22,6),.40,.62)},operation='MULTIPLY')
        mau_=tron(f,mau_,(*lin(mm),1))
    if bui:
        z=nt.nodes[xyz.node.name].outputs['Z']
        f=nut('ShaderNodeMath',{0:khoang(z,bui[1],bui[0]),1:khoang(nhieu(13,6),.38,.64)},operation='MULTIPLY')
        mau_=tron(f,mau_,(*lin(bui[2]),1))
    nt.links.new(mau_,b.inputs['Base Color'])
    nt.links.new(khoang(nhieu(loang*2.3),.3,.7,max(.03,nham-bien),min(1,nham+bien*.6)),b.inputs['Roughness'])
    b.inputs['Metallic'].default_value=kim
    if hat:
        u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=cao;u.inputs['Distance'].default_value=.02
        nt.links.new(nhieu(hat,3),u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal'])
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

def nhan(o,lan=0):
    """Nhăn vải: đẩy bề mặt theo nhiễu"""
    t=bpy.data.textures.get('nhan') or bpy.data.textures.new('nhan','CLOUDS');t.noise_scale=.24;t.noise_depth=1
    m=o.modifiers.new('n','DISPLACE');m.texture=t;m.strength=.02 if not lan else lan*.7;m.mid_level=.5;m.texture_coords='LOCAL'
    return o

def cay(o):
    """Cây tìm điểm gần nhất trên lưới đã đúc của vật, tính trong hệ của chính nó"""
    dg=bpy.context.evaluated_depsgraph_get();return BVHTree.FromObject(o,dg)

def dan(T,diem,noi_=.006,k=10):
    """Đường dán lên mặt vải: trả về danh sách (điểm, pháp tuyến)"""
    ra=[]
    for p in muot(diem,k):
        h,n,_,_=T.find_nearest(V(p[:3]));ra.append((h+n*noi_,n))
    return ra

def hop(bm,tam,x,y,z):
    q=[bm.verts.new(tam+x*i+y*j+z*l) for i in(-1,1) for j in(-1,1) for l in(-1,1)]
    for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)):bm.faces.new([q[i] for i in f])

def rai(duong,buoc):
    """Các điểm cách đều dọc đường: (điểm, hướng đi, pháp tuyến)"""
    du=0
    for(a,n),(b,_) in zip(duong,duong[1:]):
        d=b-a;L=d.length
        while du<L:
            yield a+d*(du/L),d.normalized(),n
            du+=buoc
        du-=L

def chi(bm,duong,buoc=.038,dai=.012,day=.0042):
    """Đường may: từng mũi chỉ"""
    for p,t,n in rai(duong,buoc):hop(bm,p,t*dai,t.cross(n).normalized()*day,n*day)

def gan_song(ten,diem,m,cha,n=160,gan=40,sau=.055):
    """Bo dệt gân: ống có tiết diện lượn sóng"""
    bm=bmesh.new();S=muot(diem,6);R=[];u=None
    for i,p in enumerate(S):
        t=(V(S[min(i+1,len(S)-1)][:3])-V(S[max(i-1,0)][:3])).normalized()
        u=t.orthogonal().normalized() if u is None else (u-t*u.dot(t)).normalized();v=t.cross(u)
        R.append([bm.verts.new(V(p[:3])+(u*math.cos(a)+v*math.sin(a))*p[3]*(1+sau*math.sin(a*gan))) for a in(j/n*math.tau for j in range(n))])
    noi(bm,R);return moi_vat(ten,bm,m,cha)

D=os.path.dirname(os.path.abspath(__file__))
TAM_DAU=V((0,-.34,3.10))
VAI=(.86,.05,2.50);KHUYU=(1.20,.04,1.92);CO_TAY=(.90,-.52,1.66)
HONG=(.36,.02,1.32);GOI=(.43,-.03,.90);CO_CHAN=(.46,.02,.48)
def bx(p,k):return V((k*p[0],p[1],p[2]))

def nuong(o):
    """Áp mọi modifier thành lưới thật"""
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));cu=o.data;o.modifiers.clear();o.data=me;bpy.data.meshes.remove(cu)
    for p in me.polygons:p.use_smooth=True
    return o
def toa_do(me):
    a=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',a);return a.reshape(-1,3).astype(np.float64)
def ghi_nghi(o):
    me=o.data
    if 'nghi' not in me.attributes:me.attributes.new('nghi','FLOAT_VECTOR','POINT')
    me.attributes['nghi'].data.foreach_set('vector',toa_do(me).astype(np.float32).ravel())
def cach_doan(P,a,b):
    a=np.array(a);ab=np.array(b)-a;t=np.clip((P-a)@ab/(ab@ab),0,1);return np.linalg.norm(P-a-t[:,None]*ab,axis=1)
def tron_so(x,a,b):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)

def w_ao(P):
    ten=['hong','than'];d=[]
    z=P[:,2];rt=cach_doan(P,(0,0,1.45),(0,.08,2.62))/.78
    ds=[rt]
    for k,h in((1,'T'),(-1,'P')):
        for n,a,b,r in(('tren',VAI,KHUYU,.34),('duoi',KHUYU,CO_TAY,.26)):
            q=cach_doan(P,bx(a,k),bx(b,k))/r;q=np.where(P[:,0]*k>.35,q,9.);ds.append(q);ten.append('tay'+h+'_'+n)
    W=np.stack([np.maximum(q,.25)**-7 for q in ds],1);W/=W.sum(1)[:,None]
    f=tron_so(z,1.45,2.05) # thân trên và hông
    return ten,np.concatenate([W[:,:1]*(1-f[:,None]),W[:,:1]*f[:,None],W[:,1:]],1)
def w_quan(P):
    ten=['hong'];ds=[np.where(P[:,2]>1.18,.5,cach_doan(P,(-.2,0,1.36),(.2,0,1.36))/.34)]
    for k,h in((1,'T'),(-1,'P')):
        for n,a,b in(('tren',HONG,GOI),('duoi',GOI,CO_CHAN)):
            q=cach_doan(P,bx(a,k),bx(b,k))/.34;ds.append(np.where(P[:,0]*k>0,q,9.));ten.append('chan'+h+'_'+n)
    W=np.stack([np.maximum(q,.25)**-7 for q in ds],1);return ten,W/W.sum(1)[:,None]

def vai_mo_phong(o,than):
    """Cho áo rủ một lần bằng mô phỏng vải quanh một thân lót; trả về tọa độ đỉnh"""
    me=o.data;g=o.vertex_groups.new(name='ghim')
    for v in me.vertices:
        x,y,z=v.co;w=0.
        if z>2.55:w=min(1,(z-2.55)/.2)
        if z<1.44:w=1.                      # lai bo ôm chặt
        if abs(x)>.6 and math.hypot(y+.5,z-1.66)<.34:w=1.   # cổ tay
        if w>0:g.add([v.index],w,'REPLACE')
    than.modifiers.new('va','COLLISION');than.collision.thickness_outer=.012;than.collision.cloth_friction=8
    m=o.modifiers.new('vai','CLOTH');c=m.settings;c.quality=6;c.mass=.35;c.air_damping=3
    c.tension_stiffness=18;c.compression_stiffness=6;c.shear_stiffness=6;c.bending_stiffness=.9;c.vertex_group_mass='ghim';c.pin_stiffness=.8
    c.shrink_min=-.055;c.shrink_max=-.055   # vải dư so với người nên mới có nếp
    cc=m.collision_settings;cc.collision_quality=3;cc.distance_min=.012;cc.use_self_collision=False
    sc=bpy.context.scene;sc.gravity=(0,0,-4.5);m.point_cache.frame_start=1;m.point_cache.frame_end=26
    for f in range(1,27):sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
    e=o.evaluated_get(dg);em=e.to_mesh();P=toa_do(em);e.to_mesh_clear();o.modifiers.remove(m);sc.frame_set(1);sc.gravity=(0,0,-9.81)
    return P

class Toc:
    """Sợi lông, tóc bằng đường cong của Blender"""
    def __init__(s):s.p=[];s.r=[];s.n=[]
    def soi(s,diem,goc,ngon=.0005):
        s.n.append(len(diem));s.p+=[tuple(x) for x in diem];s.r+=[goc+(ngon-goc)*i/(len(diem)-1) for i in range(len(diem))]
    def vat(s,ten,m):
        c=bpy.data.hair_curves.new(ten);c.add_curves(s.n)
        c.points.foreach_set('position',np.array(s.p,np.float32).ravel())
        if 'radius' not in c.attributes:c.attributes.new('radius','FLOAT','POINT')
        c.attributes['radius'].data.foreach_set('value',np.array(s.r,np.float32));c.materials.append(m)
        o=bpy.data.objects.new(ten,c);bpy.context.scene.collection.objects.link(o);return o

def long_ngan(o,n,dai,hat,m,tru=None):
    me=o.data;me.calc_loop_triangles();tg=list(me.loop_triangles);rnd=random.Random(hat);t_=Toc()
    for t in rnd.choices(tg,[t.area for t in tg],k=n):
        a,b,c=[me.vertices[i].co for i in t.vertices];u,v=rnd.random(),rnd.random()
        if u+v>1:u,v=1-u,1-v
        p=a+(b-a)*u+(c-a)*v;nf=t.normal.copy()
        if tru and tru(p):continue
        h=V((p.x*.4,.35,-1));h=(h-nf*h.dot(nf)).normalized();L=dai*(.5+rnd.random())
        t_.soi([p-nf*.004,p+(nf*.6+h*.45)*L,p+(nf*.75+h*1.15)*L],.0022,.0003)
    return t_.vat('long',m)

class Trau:
    def __init__(s):
        s.M=dict(
            da=vl('da','685a5f',.52,hat=38,cao=.45,bien=.2,loang=6),
            mom=vl('mom','8b7276',.32,hat=55,cao=.35,bien=.16,loang=8),
            long_da=vl('long_da','8a797d',.45,bien=.2),toi=vl('toi','1a1314',.35,bien=.1),uot=vl('uot','8b7276',.05,bien=0),
            sung=vl('sung','62564b',.5,hat=18,cao=.7,bien=.26,loang=7,soi=('2b211c',(3,26,26)),mon=[((1.24,-.3,3.62),.24,'d9ccb4'),((-1.24,-.3,3.62),.24,'d9ccb4')]),
            toc=vl('toc','4d3f41',.45,bien=.3,loang=9),hong=vl('hong','b97d7b',.55,hat=40,cao=.4),
            ao=vl('ao','4b5f3a',.86,hat=75,cao=.45,bien=.14,loang=3.5,bui=(1.30,1.75,'5d5c40'),mon=[((1.2,.0,1.86),.24,'67704f'),((-1.2,.0,1.86),.24,'67704f')]),
            bo=vl('bo','3a4a2e',.95,hat=110,cao=.6,bien=.14),kem=vl('kem','d2c29e',.85,hat=75,cao=.45,bien=.1,mon=[((.95,-.35,2.45),.28,'8f7a54')]),
            thun=vl('thun','ded6c4',.9,hat=120,cao=.5,bien=.12),
            quan=vl('quan','45464f',.9,hat=120,cao=.8,bien=.26,loang=6,soi=('6c707f',(60,60,22)),bui=(.56,.90,'75695a')),
            lai=vl('lai','77726a',.92,hat=100,cao=.9,bien=.22,loang=9,bui=(.38,.62,'93826a')),
            giay=vl('giay','2a4130',.62,hat=130,cao=.7,bien=.24,loang=10),
            de=vl('de','cfc3a6',.55,hat=30,cao=.4,bien=.18,loang=12,bui=(.0,.12,'6d5b49')),
            muigiay=vl('muigiay','dbd1ba',.5,hat=30,cao=.4,bien=.16,mon=[((.46,-.66,.16),.16,'7c6a56'),((-.46,-.66,.16),.16,'7c6a56')]),
            day=vl('day_giay','e8e0cc',.8,hat=120,cao=.5),chi=vl('chi','8d906a',.7),chi_kem=vl('chi_kem','8b7a58',.8),chi_quan=vl('chi_quan','a88450',.7),
            vang=vl('vang','b7934c',.34,kim=1.,bien=.2,loang=30),mat=vl('mat','fbf7ec',.04,bien=.02),trong_mieng=vl('trong_mieng','3a1014',.6),rang=vl('rang','f1e9d2',.25,bien=.06),luoi=vl('luoi','c0575f',.35,hat=60,cao=.3),ma=vl('ma','8c6a70',.5,hat=40,cao=.4,bien=.2),nau=vl('nau','47250f',.05,bien=.3,loang=40),mong=vl('mong','2b2224',.3,bien=.2,loang=20))
        s.da=[]     # lưới gắn trọng số: (vật, tọa độ nghỉ, tên xương, trọng số)
        s.cung=[]   # vật cứng đi theo một xương: (vật, tên xương)
        s.goc=chot('goc',None,(0,0,0))
        s._ao();s._quan();s._giay();s._tay();s._dau()
        s.gan={n:chot('gan_'+n,None,(0,0,0)) for n in('lung','dau','tayT','tayP')}
        s.dat(0)

    # ---- gắn ----
    def _gan(s,o,ham):
        nuong(o) if o.modifiers else None
        ghi_nghi(o);P=toa_do(o.data);ten,W=ham(P);s.da.append((o,P,ten,W));o.parent=s.goc;return o
    def _cung(s,o,xuong):
        if o.type=='MESH':
            if o.modifiers:nuong(o)
            ghi_nghi(o)
        o.parent=s.goc;s.cung.append((o,xuong));return o
    def _moi(s,ten,ve,m,co=None,lan=3):
        bm=bmesh.new();ve(bm);o=moi_vat(ten,bm,m)
        if co:duc(o,co,lan);nuong(o)
        return o

    # ---- áo khoác ----
    def _than_ao(s,bm,hep=0.):
        khoi(bm,[(1.36,.66-hep,.50-hep,-.02),(1.55,.77-hep,.64-hep,-.09),(1.85,.82-hep,.68-hep,-.10),(2.15,.86-hep,.64-hep,-.02),(2.42,.91-hep,.62-hep,.02),(2.66,.83-hep,.57-hep,.07),(2.86,.60-hep,.44-hep,.09),(2.98,.30-hep,.30-hep,.04)],mu=.9)
        cau(bm,(0,.20,2.55),(.66-hep,.50-hep,.52-hep))   # gù vai
        for k in(-1,1):
            cau(bm,(k*.76,.08,2.54),(.40-hep,.42-hep,.37-hep),(0,k*28,0))
            ong(bm,[(k*.76,.08,2.56,.33-hep),(k*1.10,.08,2.22,.30-hep),(k*1.20,.05,1.90,.28-hep),(k*1.08,-.24,1.70,.23-hep),(k*.90,-.50,1.66,.17-hep)])
    def _ao(s):
        M=s.M
        o=s._moi('ao',s._than_ao,M['ao'],.044,5)
        luu=os.path.join(D,'trau_ao.npz');P=None
        if os.path.exists(luu):
            z=np.load(luu)
            if len(z['P'])==len(o.data.vertices):P=z['P'].astype(np.float64)
        if P is None:
            lot=s._moi('lot',lambda bm:s._than_ao(bm,.05),M['ao'],.06,4)
            P=vai_mo_phong(o,lot);bpy.data.objects.remove(lot)
            if not np.isfinite(P).all() or np.abs(P-toa_do(o.data)).max()>.6:raise RuntimeError('mô phỏng vải hỏng')
            np.savez_compressed(luu,P=P.astype(np.float32))
        o.data.vertices.foreach_set('co',P.astype(np.float32).ravel());o.data.update()
        sm=o.modifiers.new('m','SMOOTH');sm.iterations=5;sm.factor=.55;nuong(o)
        T=cay(o)
        def ao_(x,lop=.004):return dan(T,x,lop)
        # miếng kem ở vai trái: một mảng riêng ôm theo áo
        mieng=o.data;bm=bmesh.new();bm.from_mesh(mieng);tam=V((.74,-.22,2.66))
        bo_=[f for f in bm.faces if (lambda c:((c.x-tam.x)/.40)**2+((c.z-tam.z)/.34)**2+((c.y-tam.y)/.62)**2>1)(f.calc_center_median())]
        bmesh.ops.delete(bm,geom=bo_,context='FACES')
        bm.normal_update()
        for v in bm.verts:v.co+=v.normal*.014
        bien_=[e for e in bm.edges if e.is_boundary]
        for i in range(6):bmesh.ops.smooth_vert(bm,verts=list({v for e in bien_ for v in e.verts}),factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        vien=[(e.verts[0].co.copy(),e.verts[1].co.copy(),e.verts[0].normal.copy()) for e in bien_]
        kem=moi_vat('mieng_kem',bm,M['kem']);s._gan(kem,w_ao)
        bm=bmesh.new()
        for i,(a,b,n) in enumerate(vien):
            c=(a+b)/2;g=(tam-c);g=(g-n*g.dot(n)).normalized();t=(b-a).normalized()
            for lui in(.022,.048):
                if i%2==0:hop(bm,c+g*lui+n*.006,t*.014,t.cross(n).normalized()*.004,n*.004)
        s._gan(moi_vat('may_kem',bm,M['chi_kem']),w_ao)
        # khóa kéo: dải viền, răng so le, tay kéo
        keo=ao_([(0,-.80,z,0) for z in(2.56,2.3,2.05,1.8,1.6,1.46)],.006)
        for k in(-1,1):
            bm=bmesh.new();ong(bm,[(*(p+V((k*.034,0,0))),.015) for p,_ in keo],n=8,k=1);s._gan(moi_vat('vien_keo',bm,M['bo']),w_ao)
            bm=bmesh.new()
            for them in(.055,.085):chi(bm,[(p+V((k*them,0,0))+n*.004,n) for p,n in keo],.045,.014,.0045)
            s._gan(moi_vat('may_keo',bm,M['chi']),w_ao)
        bm=bmesh.new()
        for i,(p,t,n) in enumerate(rai(keo,.021)):
            b=t.cross(n).normalized();hop(bm,p+b*(.011 if i%2 else -.011)+n*.013,b*.017,t*.0072,n*.011)
        s._gan(moi_vat('rang_keo',bm,M['vang']),w_ao)
        p,n=keo[2];bm=bmesh.new();cau(bm,p+n*.035,(.048,.028,.040));ong(bm,[(*(p+n*.050),.012),(*(p+n*.062+V((0,0,-.06))),.012)],n=8);cau(bm,p+n*.064+V((0,0,-.12)),(.042,.013,.068));s._gan(moi_vat('quai_keo',bm,M['vang']),w_ao)
        # cổ áo: cổ lọ bẻ hai ve, gân; áo thun bên trong
        s._gan(s._moi('thun',lambda bm:cau(bm,(0,-.42,2.58),(.30,.15,.24),(30,0,0)),M['thun']),w_ao)
        for k in(-1,1):
            ve=gan_song('ve',[(k*.10,.30,3.02,.05),(k*.36,.02,2.99,.075),(k*.42,-.38,2.87,.095),(k*.27,-.66,2.66,.085),(k*.07,-.76,2.44,.03)],M['bo'],None,n=72,gan=18,sau=.04);s._gan(ve,w_ao)
            la=s._moi('la_co',lambda bm:ong(bm,[(k*.40,-.12,2.95,.03),(k*.49,-.42,2.80,.12),(k*.34,-.68,2.56,.10),(k*.09,-.79,2.40,.012)],det=.22),M['ao']);s._gan(la,w_ao)
            bm=bmesh.new();chi(bm,dan(cay(la),[(k*.40,-.3,2.90,0),(k*.54,-.52,2.76,0),(k*.38,-.80,2.55,0),(k*.12,-.86,2.42,0)],.004),.045,.013,.0045);s._gan(moi_vat('may_co',bm,M['chi']),w_ao)
        lai=s._moi('lai_ao',lambda bm:None,M['bo']);bpy.data.objects.remove(lai)
        bm=bmesh.new();n=240;R=[]
        for z,a,b in((1.29,.64,.48),(1.33,.70,.54),(1.42,.725,.575),(1.50,.71,.565),(1.53,.67,.53)):
            R.append([bm.verts.new((math.copysign(abs(math.cos(w))**.9,math.cos(w))*a*(1+.013*math.sin(w*70)),-.04+math.copysign(abs(math.sin(w))**.9,math.sin(w))*b*(1+.013*math.sin(w*70)),z)) for w in(j/n*math.tau for j in range(n))])
        noi(bm,R);s._gan(moi_vat('lai_ao',bm,M['bo']),w_ao)
        for k in(-1,1):
            bm=bmesh.new()
            for lech in(0,.04):
                chi(bm,ao_([(k*(.30+lech),.05,3.0,0),(k*(.66+lech),.0,3.0,0),(k*(1.20+lech),-.05,2.45,0),(k*(1.45+lech),-.10,1.95,0),(k*(1.20+lech),-.50,1.72,0)]),.046,.014,.0045)
                chi(bm,ao_([(k*(.55+lech),-.45,2.75,0),(k*(.72+lech),-.62,2.3,0),(k*(.70+lech),-.62,1.9,0),(k*(.62+lech),-.62,1.55,0)]),.046,.014,.0045)
            s._gan(moi_vat('may_ao',bm,M['chi']),w_ao)
            tui=ao_([(k*.34,-.80,2.02,0),(k*.45,-.78,1.84,0),(k*.56,-.70,1.66,0)],.008)
            bm=bmesh.new();ong(bm,[(*p,.015) for p,_ in tui],n=8,k=1);s._gan(moi_vat('long_tui',bm,M['toi']),w_ao)
            bm=bmesh.new();ong(bm,[(*(p+V((-k*.045,0,-.015))),.026) for p,_ in tui],n=10,k=1,det=.55);s._gan(moi_vat('mep_tui',bm,M['bo']),w_ao)
            co=gan_song('bo_tay',[(*bx((1.02,-.36,1.685),k),.205),(*bx((.96,-.43,1.67),k),.225),(*bx((.86,-.55,1.65),k),.215),(*bx((.80,-.60,1.64),k),.17)],M['bo'],None,n=180,gan=30,sau=.03);s._gan(co,w_ao)

        s._gan(o,w_ao)

    # ---- quần ----
    def _quan(s):
        M=s.M
        def ve(bm):
            cau(bm,(0,.02,1.25),(.64,.47,.30))
            for k in(-1,1):ong(bm,[(k*.31,.02,1.30,.36),(k*.40,-.03,.98,.40),(k*.45,-.01,.72,.43),(k*.47,.02,.62,.40)])
        o=s._moi('quan',ve,M['quan'],.03,3);nhan(o,.085);nuong(o)
        T=cay(o)
        for k in(-1,1):
            for i,(z,a0,r) in enumerate(((.70,-2.2,.040),(.82,-1.5,.032),(.97,-2.6,.028),(1.12,-1.1,.022))): # nếp dồn
                d=dan(T,[(k*.45+math.cos(a0+j*.34)*.5,math.sin(a0+j*.34)*.5,z+.07*math.sin(j*1.3+i),0) for j in range(6)],-.014,5)
                bm=bmesh.new();ong(bm,[(*p,.003+r*math.sin(math.pi*j/(len(d)-1))) for j,(p,_) in enumerate(d)],n=10,k=1,det=.8);s._gan(moi_vat('nep_quan',bm,M['quan']),w_quan)
        bm=bmesh.new()
        for k in(-1,1):
            for gx,gy in((0,-1),(k,-.3)):
                for lech in(0,.035):chi(bm,dan(T,[(k*.34+gx*.40,gy*.45+lech,1.22,0),(k*.43+gx*.45,gy*.50+lech,.95,0),(k*.47+gx*.45,gy*.48+lech,.70,0)],.004),.045,.013,.0045)
        chi(bm,dan(T,[(0,-.6,1.34,0),(.02,-.6,1.15,0),(0,-.6,1.0,0)],.004),.04,.013,.0045)
        s._gan(moi_vat('may_quan',bm,M['chi_quan']),w_quan)
        s._gan(o,w_quan)
        for k,h in((1,'T'),(-1,'P')): # gấu gập cao, lộ mặt trong vải
            c=bx((.47,.02,.57),k)
            bm=bmesh.new();ong(bm,[(*(c+V((0,0,z))),r) for z,r in((.115,.40),(.095,.455),(.02,.462),(-.085,.448),(-.11,.39))],n=64,k=5)
            for v in bm.verts:v.co.z+=.018*noise.noise(v.co*4);v.co+=V((v.co.x-c.x,v.co.y-c.y,0))*.05*noise.noise(v.co*6)
            s._cung(moi_vat('lai_quan',bm,M['lai']),'chan'+h+'_duoi')
            bm=bmesh.new()
            for z in(.070,-.055):
                for i in range(64):
                    a=i/64*math.tau;rr=.466
                    hop(bm,c+V((math.cos(a)*rr,math.sin(a)*rr,z)),V((-math.sin(a),math.cos(a),0))*.013,V((math.cos(a),math.sin(a),0))*.008,V((0,0,.0048)))
            s._cung(moi_vat('may_lai',bm,M['chi_quan']),'chan'+h+'_duoi')

    # ---- giày vải to ----
    def _giay(s):
        M=s.M
        for k,h in((1,'T'),(-1,'P')):
            x0=k*.47;xuong='giay'+h
            def v(p):return V((x0+p[0]*1.22,p[1]*1.22,p[2]*1.22))
            def cv(bm,p,r,**kw):cau(bm,v(p),tuple(a*1.22 for a in r),**kw)
            than=s._moi('than_giay',lambda bm:(cv(bm,(0,-.10,.17),(.22,.33,.14)),cv(bm,(0,.05,.21),(.21,.20,.16))),M['giay'],.02,3);s._cung(than,xuong)
            s._cung(s._moi('mui_giay',lambda bm:cv(bm,(0,-.35,.12),(.19,.15,.095)),M['muigiay']),xuong)
            bm=bmesh.new()
            R=[vong(bm,v((0,y,z)),V((1,0,0)),V((0,1,0)),a*1.22,b*1.22,48,.82) for z,a,b,y in((0,.265,.40,-.10),(.014,.28,.415,-.10),(.078,.285,.42,-.10),(.105,.262,.395,-.10))];noi(bm,R);s._cung(moi_vat('de_giay',bm,M['de']),xuong)
            bm=bmesh.new()
            for i in range(56):
                a=i/56*math.tau;cs,sn=math.cos(a),math.sin(a)
                hop(bm,v((math.copysign(abs(cs)**.82,cs)*.283,-.10+math.copysign(abs(sn)**.82,sn)*.418,.046)),V((-sn,cs,0)).normalized()*.009,V((cs,sn,0)).normalized()*.006,V((0,0,.030)))
            s._cung(moi_vat('ranh_de',bm,M['muigiay']),xuong)
            T=cay(than)
            lo=[[dan(T,[(*v((sx*.09,-.30+j*.08,.50)),0)]*2,.008,1)[0] for sx in(-1,1)] for j in range(4)]
            bm=bmesh.new()
            for hang in lo:
                for p,n in hang:
                    u=n.orthogonal().normalized();w=n.cross(u);ong(bm,[(*(p+(u*math.cos(a)+w*math.sin(a))*.026),.008) for a in(i/8*math.tau for i in range(9))],n=8,k=2)
            s._cung(moi_vat('lo_day',bm,M['vang']),xuong)
            bm=bmesh.new()
            for j in range(3):
                for a,b in((0,1),(1,0)):
                    p,q=lo[j][a][0],lo[j+1][b][0];ong(bm,[(*p,.016),(*((p+q)/2+V((0,-.016,.042+.008*a))),.020),(*q,.016)],n=8,k=8,det=.55)
            g=(lo[3][0][0]+lo[3][1][0])/2+V((0,0,.03))
            for sx in(-1,1):
                ong(bm,[(*g,.015),(*(g+V((sx*.11,-.02,.06))),.015),(*(g+V((sx*.14,0,.006))),.015),(*g,.015)],n=8,k=8,det=.6)
                ong(bm,[(*g,.015),(*(g+V((sx*.09,-.11,.012))),.015),(*(g+V((sx*.15,-.17,-.11))),.012)],n=8,k=8)
            s._cung(moi_vat('day_buoc',bm,M['day']),xuong)
            bm=bmesh.new()
            for sx in(-1,1):chi(bm,dan(T,[(*v((sx*.14,-.36,.34)),0),(*v((sx*.21,-.18,.28)),0),(*v((sx*.25,.04,.24)),0),(*v((sx*.16,.22,.25)),0)],.004),.033,.010,.0042)
            s._cung(moi_vat('may_giay',bm,M['day']),xuong)

    # ---- bàn tay ba ngón móng ----
    def _tay(s):
        M=s.M;s.ngon={};s.ban={}
        for k,h in((1,'T'),(-1,'P')):
            xg='tay'+h+'_duoi';n0=len(s.cung)
            def p(x,y,z):return (k*x,y,z)
            long_=s._moi('long_ban',lambda bm:(cau(bm,p(.72,-.64,1.63),(.17,.15,.17)),ong(bm,[(*p(.86,-.55,1.65),.13),(*p(.73,-.63,1.63),.14)])),M['da'],.016,3)
            s._cung(long_,xg);s._cung(long_ngan(long_,260,.02,11,M['long_da']),xg)
            for i in range(3):
                z=1.74-i*.115;ten=h+str(i)
                ng=s._moi('ngon',lambda bm:ong(bm,[(*p(.68,-.70,z),.066),(*p(.56,-.76,z-.02),.062),(*p(.44,-.74,z-.05),.052)],n=16),M['da'],.012,2)
                s._cung(ng,'ngon'+ten)
                s._cung(s._moi('mong',lambda bm:cau(bm,p(.425,-.735,z-.056),(.052,.050,.055)),M['mong']),'ngon'+ten)
                s.ngon[ten]=(xg,V(p(.69,-.69,z)),k)
            s._cung(s._moi('cai',lambda bm:ong(bm,[(*p(.76,-.66,1.78),.07),(*p(.66,-.74,1.86),.058),(*p(.56,-.75,1.86),.044)],n=16),M['da'],.012,2),xg)
            s.ban[h]=[o for o,_ in s.cung[n0:]]

    # ---- đầu ----
    def _dau(s):
        M=s.M;C=TAM_DAU
        def t(x,y,z):return C+V((x,y,z))
        def cd(bm,p,r,q=(0,0,0)):cau(bm,C+V(p),r,q)
        def od(bm,d,**kw):ong(bm,[(*(C+V(q[:3])),q[3]) for q in d],**kw)
        def so_(bm):
            cd(bm,(0,.0,.05),(.42,.36,.40));cd(bm,(0,-.06,-.15),(.43,.33,.27))
            for k in(-1,1):cd(bm,(k*.19,-.22,.20),(.21,.15,.11),(0,k*14,0));cd(bm,(k*.24,-.12,-.14),(.20,.22,.20))
            od(bm,[(0,.34,-.52,.40),(0,.14,-.22,.37),(0,-.02,-.02,.30)])          # cổ dày liền lưng
        so=s._moi('so',so_,M['da'],.02,6)
        for k in(-1,1): # hốc mắt
            c_=s._moi('hoc',lambda bm:cd(bm,(k*.19,-.36,.05),(.148,.125,.138)),M['da']);c_.hide_render=c_.hide_viewport=True
            m=so.modifiers.new('h','BOOLEAN');m.object=c_;m.operation='DIFFERENCE';m.solver='EXACT';nuong(so);bpy.data.objects.remove(c_)
        def mom_(bm): # mõm trâu: dài, chóp bè và vuông
            od(bm,[(0,-.20,-.04,.22),(0,-.46,-.13,.24),(0,-.70,-.21,.23)],det=.85)
            def vuong(tam,r,mu):
                g=bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=26,radius=1)
                for v in g['verts']:v.co=C+V(tam)+V([math.copysign(abs(c)**mu,c)*a for c,a in zip(v.co,r)])
            vuong((0,-.78,-.23),(.34,.20,.20),.62)
            for k in(-1,1):cd(bm,(k*.21,-.82,-.21),(.15,.15,.15))
        mo=s._moi('mom',mom_,M['mom'],.014,5)
        for k in(-1,1):
            c_=s._moi('khoet',lambda bm:cd(bm,(k*.235,-1.00,-.17),(.070,.16,.046),(0,k*32,k*30)),M['toi']);c_.hide_render=c_.hide_viewport=True
            m=mo.modifiers.new('k','BOOLEAN');m.object=c_;m.operation='DIFFERENCE';m.solver='EXACT';m.material_mode='TRANSFER';nuong(mo);bpy.data.objects.remove(c_)
        T=cay(mo)
        for k in(-1,1):
            u=V((math.cos(k*.55),0,-math.sin(k*.55)));w=V((math.sin(k*.55),0,math.cos(k*.55)));c_=t(k*.235,-1.02,-.17)
            d=dan(T,[(*(c_+u*math.cos(a)*.088+w*math.sin(a)*.064),0) for a in(i/12*math.tau for i in range(13))],.001,4)
            bm=bmesh.new();ong(bm,[(*p,.016) for p,_ in d],n=10,k=1);s._cung(moi_vat('vanh_mui',bm,M['mom']),'dau')
        def duong(x,lop,k_=8):return dan(T,[(*t(a,-1.2,z),0) for a,z in x],lop,k_)
        for z,r in((-.085,.010),(-.045,.009),(-.470,.010)):
            d=duong([(x,z+.02*math.cos(x*9)) for x in(i/6*.34-.17 for i in range(7))],-.004,5)
            bm=bmesh.new();ong(bm,[(*p,.001+r*math.sin(math.pi*i/(len(d)-1))) for i,(p,_) in enumerate(d)],n=8,k=1,det=.6);s._cung(moi_vat('nep_mom',bm,M['mom']),'dau')
        bm=bmesh.new()
        for i in range(60):
            a=i*2.39996;rr=math.sqrt(i/60);h,n,_,_=T.find_nearest(t(math.cos(a)*rr*.28,-1.1,-.17+math.sin(a)*rr*.08));cau(bm,h,(.004+.003*(i%3==0),)*3,n=8)
        s._cung(moi_vat('am',bm,M['uot']),'dau')
        cam=s._moi('cam',lambda bm:cd(bm,(0,-.58,-.41),(.24,.26,.11)),M['mom'],.018,4)
        lo=lambda p:any((p-t(k*.19,-.34,.05)).length<.17 for k in(-1,1))
        s._cung(long_ngan(so,5200,.030,1,M['long_da'],lo),'dau');s._cung(long_ngan(mo,700,.014,2,M['long_da'],lambda p:p.y<C.y-.90),'dau');s._cung(long_ngan(cam,500,.045,5,M['toc']),'ham')
        for o in(so,mo):s._cung(o,'dau')
        s._cung(cam,'ham')
        bm=bmesh.new()
        for o in(mo,cam):bm.from_mesh(o.data)
        s.cay_mom=BVHTree.FromBMesh(bm);bm.free();s.mieng_vat=[];s.mieng_cu=None
        s.ma={}
        for k,h in((1,'T'),(-1,'P')):
            o=s._moi('ma',lambda bm:cd(bm,(k*.27,-.40,-.15),(.16,.17,.13)),M['da'],.016,3);s._cung(o,'ma'+h)
            s._cung(long_ngan(o,260,.026,30+k,M['long_da']),'ma'+h)
        s.mat={}
        for k,h in((1,'T'),(-1,'P')):
            tam=t(k*.19,-.30,.05);R=.129
            s._cung(s._moi('nhan',lambda bm:cau(bm,tam,(R,R*.92,R)),M['mat']),'dau')
            for ten,dy,r,m in(('trong',-.107,(.083,.019,.083),'nau'),('dong',-.122,(.049,.009,.049),'toi')):
                s._cung(s._moi(ten,lambda bm:cau(bm,tam+V((0,dy,0)),r),M[m]),'nhin'+h)
            s._cung(s._moi('dom',lambda bm:(cau(bm,tam+V((.033,-.132,.034)),(.027,.006,.027),n=12),cau(bm,tam+V((-.030,-.130,-.030)),(.013,.005,.013),n=10)),M['day']),'nhin'+h)
            def chom(bm,r,muc,tren):
                a0=math.asin(muc);a1=math.pi/2 if tren else -math.pi/2;Rg=[vong(bm,tam+V((0,0,r[2]*math.sin(a))),V((1,0,0)),V((0,1,0)),r[0]*math.cos(a),r[1]*math.cos(a),32) for a in(a0+(a1-a0)*j/10 for j in range(10))];noi(bm,Rg,(False,True))
            s._cung(s._moi('mitren',lambda bm:chom(bm,(.141,.131,.141),.08,True),M['da']),'mi'+h)
            s._cung(s._moi('miduoi',lambda bm:chom(bm,(.138,.127,.138),-.60,False),M['da']),'mid'+h)
            mi=Toc()
            for i in range(26):
                a=-math.pi/2+(i-12.5)*.078;p=tam+V((math.cos(a)*.141,math.sin(a)*.131,0));d=V((math.cos(a)*.3+k*.12,math.sin(a),0))
                mi.soi([p,p+d*.028+V((0,0,-.006)),p+d*.047+V((0,0,.014))],.0042)
            s._cung(mi.vat('long_mi',M['toi']),'mi'+h)
            # mày: đầu trong nhướng cao, đuôi cụp
            goc_=[V((k*.045,-.385,.285)),V((k*.13,-.415,.268)),V((k*.23,-.395,.225)),V((k*.33,-.31,.17))]
            bm=bmesh.new();od(bm,[(*goc_[0],.028),(*goc_[1],.045),(*goc_[2],.036),(*goc_[3],.006)],n=20,det=.55);s._cung(moi_vat('may',bm,M['da']),'may'+h)
            lm=Toc();rnd=random.Random(20+k)
            for i in range(260):
                u=rnd.random()*2.6;j=int(u);f=u-j;p=C+goc_[j].lerp(goc_[j+1],f)+V((rnd.uniform(-.015,.015),-.035,rnd.uniform(-.02,.03)));d=V((k*.05,-.008,.004-.018*u))
                lm.soi([p,p+d*.5+V((0,-.008,.006)),p+d],.0036)
            s._cung(lm.vat('long_may',M['toc']),'may'+h)
            s.mat[h]=(tam,C+goc_[0],k)
            # tai ngang dưới sừng
            tai=s._moi('tai',lambda bm:od(bm,[(k*.36,.02,.05,.07),(k*.56,0,.0,.16),(k*.76,-.02,-.08,.11),(k*.90,-.04,-.13,.01)],det=.40),M['da']);s._cung(tai,'dau');s._cung(long_ngan(tai,450,.032,8+k,M['long_da']),'dau')
            s._cung(s._moi('long_tai',lambda bm:od(bm,[(k*.47,-.050,.02,.03),(k*.62,-.072,-.005,.095),(k*.78,-.064,-.075,.03)],det=.32),M['hong']),'dau')
            # sừng: gốc to, cong xuống rồi vểnh, rộng cỡ vai
            bm=bmesh.new();od(bm,[(k*.16,.08,.36,.215),(k*.47,.10,.34,.185),(k*.78,.09,.17,.140),(k*1.07,.06,.17,.100),(k*1.22,.02,.37,.060),(k*1.11,-.02,.62,.005)],n=72,k=40)
            bm.normal_update()
            for v in bm.verts:
                r_=abs(v.co.x);g=noise.noise(v.co*7);gn=max(0,min(1,(1.05-r_)/.5))
                v.co+=v.normal*((abs(math.sin(r_*44+g*2.2))**.35-1)*.026*gn-max(0,1-abs(noise.noise(V((v.co.x*3,v.co.y*22,v.co.z*22))))*14)*.006+noise.noise(v.co*24)*.003)
            s._cung(moi_vat('sung',bm,M['sung']),'dau')
        # chỏm tóc: từng lọn dài ngắn, mỗi lọn một chùm sợi xoắn nhẹ
        toc=Toc();rnd=random.Random(7)
        for lon in range(46):
            x=rnd.uniform(-.21,.21);y=rnd.uniform(-.27,.10);g=t(x,y,.43-.5*x*x-.25*(y+.05)**2)
            L=rnd.choice((.16,.24,.34,.42));h=V((.55+x+rnd.uniform(-.5,.5),-.85+rnd.uniform(-.3,.45),0)).normalized()
            nang=rnd.uniform(.05,.17);roi=rnd.uniform(.02,.16);pha=rnd.uniform(0,6)
            truc=[g+h*(L*u)+V((0,0,nang*math.sin(u*2.6)-roi*u*u)) for u in(0,.3,.6,1)]
            for i in range(34):
                lech=V((rnd.gauss(0,.030),rnd.gauss(0,.030),rnd.gauss(0,.018)));cat=rnd.uniform(.7,1.05)
                d=[truc[j]+lech*(1-.8*j/3)+V((math.sin(pha+j*1.9+i)*.010,math.cos(pha+j*2.3+i)*.010,0))*j/3 for j in range(4)]
                d[3]=d[2].lerp(d[3],cat);toc.soi(d,.0048,.0004)
        s._cung(toc.vat('toc',M['toc']),'dau')

    # ---- miệng: khoang tối, môi, răng, lưỡi; dựng lại mỗi khi đổi hình ----
    def _mieng(s,mo,ngang,chu,cuoi):
        lech=getattr(s,'lech',0)
        khoa=(round(lech,3),round(mo,3),round(ngang,3),round(chu,3),round(cuoi,3))
        if khoa==s.mieng_cu:return
        s.mieng_cu=khoa
        for o in s.mieng_vat:
            d=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(d)
        s.cung=[c for c in s.cung if c[0] not in s.mieng_vat];s.mieng_vat=[]
        C=TAM_DAU;w=.22*ngang*(1-.55*chu);cao=.20*mo;z0=-.292
        def dinh(x,z,lop):
            h=s.cay_mom.ray_cast(C+V((x,-2,z)),V((0,1,0)))
            if h[0] is None:h=s.cay_mom.find_nearest(C+V((x,-.95,z)))
            return h[0]+V((0,-lop,0))
        def mep(u,tren): # u từ -1 tới 1 dọc miệng
            x=u*w;cong=cuoi*.055*(u*u-.35)+lech*.034*(u*abs(u)+.25*u)
            tron_=math.sqrt(max(0,1-u*u))**(1.0 if chu>.5 else .8)
            return x,z0+cong+(cao*.22*tron_+chu*.02*tron_ if tren else -cao*.88*tron_-chu*.02*tron_)
        N=28;U=[-1+2*i/N for i in range(N+1)]
        def mang(ten,m,a,b,lop,J=8):
            bm=bmesh.new()
            R=[[bm.verts.new(dinh(*(lambda p,q:(p[0],p[1]+(q[1]-p[1])*j/J))(a(u),b(u)),lop)) for u in U] for j in range(J+1)]
            for A,B in zip(R,R[1:]):
                for i in range(N):bm.faces.new((A[i],A[i+1],B[i+1],B[i]))
            o=moi_vat(ten,bm,m);ghi_nghi(o);o.parent=s.goc;s.cung.append((o,'dau'));s.mieng_vat.append(o)
        tren=lambda u:mep(u,True);duoi=lambda u:mep(u,False)
        if mo>.04:
            mang('khoang',s.M['trong_mieng'],tren,duoi,.012)
            def noi_(f,g,t):return lambda u:(f(u)[0],f(u)[1]+(g(u)[1]-f(u)[1])*t)
            mang('rang',s.M['rang'],tren,noi_(tren,duoi,.20),.022,2)
            mang('luoi',s.M['luoi'],noi_(tren,duoi,.62),noi_(tren,duoi,.93),.022,3)
        for f,r_ in((tren,.012),(duoi,.012 if mo<=.04 else .022)):
            d=[dinh(*f(u),.016) for u in U]
            bm=bmesh.new();ong(bm,[(*p,.003+r_*math.sin(math.pi*(i+.6)/(len(d)+.2))) for i,p in enumerate(d)],n=8,k=1)
            o=moi_vat('moi',bm,s.M['toi'] if mo<=.04 else s.M['mom']);ghi_nghi(o);o.parent=s.goc;s.cung.append((o,'dau'));s.mieng_vat.append(o)

    # ---- dáng ----
    def dat(s,khung,**p):
        """goc=(x,y,z,xoay độ); hong,bung,nguc,co,dau=(gập,nghiêng,vặn) độ; nen; tayT,tayP=điểm cổ tay; chanT,chanP=điểm đế giày (trong goc)
        bantayT/P 0..1; tuiT,tuiP đút hẳn tay vào túi; nhin=(x,y); miT,miP 0..1; mayT,mayP -1..1; nghieng
        mieng=(mở, ngang, chu); cuoi -1..1; ma 0..1; muc=0|1|2 mức lông"""
        x,y,z,q=p.get('goc',(0,0,0,0));s.goc.location=(x,y,z);s.goc.rotation_euler=(0,0,math.radians(q))
        nen=p.get('nen',0);ti=getattr(s,'ti',1);s.goc.scale=(ti/math.sqrt(1-nen),ti/math.sqrt(1-nen),ti*(1-nen))
        def quay(tam,a):return Matrix.Translation(tam)@Euler([math.radians(v) for v in a]).to_matrix().to_4x4()@Matrix.Translation(-V(tam))
        K={}
        hong=quay((0,0,1.35),p.get('hong',(0,0,0)))
        bung=hong@quay((0,0,1.55),p.get('bung',(0,0,0)))
        tho=math.sin(khung/60*math.tau/3.6)
        than=bung@quay((0,0,2.0),p.get('nguc',(0,0,0)))@Matrix.Translation((0,0,.006*tho))
        dx,dy,dz=p.get('dau',(3,0,0))
        dau=than@quay((0,0,2.75),p.get('co',(0,0,0)))@quay(TAM_DAU+V((0,.1,-.2)),(dx,dy+p.get('nghieng',0),dz))
        K.update(hong=hong,than=than,dau=dau)
        K['ham']=dau@Matrix.Translation((0,.012,-.085*max(0,p.get('mieng',(0,1,0))[0]-.15)))
        rut=V((0,0,.012*math.sin(khung/60*math.tau/5.2)))
        def khuc(a,b,a2,b2,nen_):
            """Đưa đoạn a-b (đã quay theo nen_) tới a2-b2"""
            R=nen_.to_3x3();q_=(R@(b-a)).rotation_difference(b2-a2)
            return Matrix.Translation(a2)@q_.to_matrix().to_4x4()@R.to_4x4()@Matrix.Translation(-a)
        for k,h in((1,'T'),(-1,'P')):
            S,E,W=bx(VAI,k),bx(KHUYU,k),bx(CO_TAY,k);l1,l2=(E-S).length,(W-E).length
            S2=than@S+rut
            W2=V(p['tay'+h]) if 'tay'+h in p else than@W
            l=max(1,(W2-S2).length/((l1+l2)*.985));a1,a2=l1*min(l,1.18),l2*min(l,1.18)   # được giãn nhẹ kiểu hoạt hình
            E2=khuyu(S2,W2,a1,a2,than.to_3x3()@V((k*1.,.35,-.25)))
            d=W2-S2;W2=S2+d.normalized()*min(d.length,a1+a2-1e-3)
            K['tay'+h+'_tren']=khuc(S,E,S2,E2,than);K['tay'+h+'_duoi']=khuc(E,W,E2,W2,than)
            s.gan['tay'+h].location=s.goc.matrix_world@W2
            c=V(p.get('chan'+h,(k*.47,0,0)));H,G,A=bx(HONG,k),bx(GOI,k),bx(CO_CHAN,k)
            H2=hong@H;A2=V((c.x,c.y+.02,c.z+A.z));G2=khuyu(H2,A2,(G-H).length,(A-G).length,V((k*.2,-1,0)))
            K['chan'+h+'_tren']=khuc(H,G,H2,G2,hong);K['chan'+h+'_duoi']=khuc(G,A,G2,A2,Matrix.Identity(4))
            K['giay'+h]=Matrix.Translation(c-V((k*.47,0,0)))@quay((k*.47,0,0),(0,0,k*7))
        for i,(ten,(xg,khop,k)) in enumerate(s.ngon.items()):
            nam=p.get('bantay'+ten[0],.45)
            K['ngon'+ten]=K[xg]@quay(khop,(0,0,k*(nam-.45)*75))
        nx,ny=p.get('nhin',(-.15,-.1))
        for h,(tam,dau_may,k) in s.mat.items():
            K['nhin'+h]=dau@quay(tam,(ny*22,0,nx*30))
            mo=p.get('mi'+h,.22);K['mi'+h]=dau@quay(tam,(-50+mo*80,0,0))
            may=p.get('may'+h,0)
            K['mid'+h]=dau@quay(tam,(-30*max(0,p.get('ma',0)),0,0))
            K['may'+h]=dau@Matrix.Translation((0,0,may*.05-max(0,mo-.3)*.02))
        ma=p.get('ma',0)
        for k,h in((1,'T'),(-1,'P')):K['ma'+h]=dau@Matrix.Translation((k*.035*ma,-.03*ma,.075*ma))
        mieng=p.get('mieng',(0,1,0));s._mieng(*mieng,p.get('cuoi',.6))
        for h in('T','P'):
            an=bool(p.get('tui'+h,False))
            for o in s.ban[h]:o.hide_render=an;o.hide_viewport=an
        muc=p.get('muc',2)
        for o,_ in s.cung:
            if o.name.startswith('long') and o.type=='CURVES' and not o.name.startswith(('long_mi','long_may')):o.hide_render=muc==0
        for o,P,ten,W in s.da:
            co=np.zeros_like(P);H=np.c_[P,np.ones(len(P))]
            for j,n in enumerate(ten):
                w=W[:,j]
                if w.max()<1e-4:continue
                co+=w[:,None]*(H@np.array(K[n])[:3].T)
            o.data.vertices.foreach_set('co',co.astype(np.float32).ravel());o.data.update()
        for o,n in s.cung:o.matrix_parent_inverse=Matrix();o.matrix_basis=K[n]
        s.gan['lung'].location=s.goc.matrix_world@(than@V((0,.85,2.5)));s.gan['dau'].location=s.goc.matrix_world@(dau@(TAM_DAU+V((0,0,.55))))

def dung():
    return Trau()

# ---- chụp thử ----
def san_khau():
    sc=bpy.context.scene
    w=bpy.data.worlds.new('t');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(*lin('d9d0d2'),1);bg.inputs[1].default_value=.55
    def den(vi,cx,w_,mau):
        l=bpy.data.lights.new('d','AREA');l.size=cx;l.energy=w_;l.color=mau;o=bpy.data.objects.new('d',l);sc.collection.objects.link(o);o.location=vi
        o.rotation_euler=(V((0,0,1.8))-V(vi)).to_track_quat('-Z','Y').to_euler()
    den((-3.6,-4.4,5.6),2.2,340,(1,.93,.84));den((4.8,-3,2.4),3.5,80,(.86,.9,1));den((2.6,3.4,4.6),1.2,320,(1,.88,.78))
    bm=bmesh.new();P=[(-18,0)]+[(3+3*math.sin(a),3-3*math.cos(a)) for a in(i/16*math.pi/2 for i in range(17))]+[(6,20)]
    R=[[bm.verts.new((x,y,z)) for x in(-18,18)] for y,z in P]
    for A,B in zip(R,R[1:]):bm.faces.new((A[0],A[1],B[1],B[0]))
    ghi_nghi(moi_vat('nen',bm,vl('nen','d5cbcd',.95,bien=0)))
    c=bpy.data.cameras.new('m');o=bpy.data.objects.new('m',c);sc.collection.objects.link(o);sc.camera=o
    o.location=(0,-13.5,2.9);o.rotation_euler=(V((0,0,1.95))-o.location).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.angle=math.radians(17.6)

def chup(f,mau=48,ti=1.):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=mau;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6
    s.render.hair_type='STRAND'
    s.view_settings.view_transform='Khronos PBR Neutral';s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=int(ti*100)
    s.render.image_settings.file_format='JPEG' if f.endswith('jpg') else 'PNG';s.render.image_settings.quality=92;s.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True)

TUI=dict(tayT=(.64,-.46,1.66),tayP=(-.64,-.46,1.66),tuiT=True,tuiP=True)
# sáu hình miệng (mở, ngang, chu)
MIENG={'nghi':(0,1,0),'A':(1,1,0),'EI':(.38,1.32,0),'O':(.72,.80,.6),'U':(.36,.62,1),'MBP':(0,.68,.35)}
# tám nét mặt
NET={'hien':dict(cuoi=.6),
     'vui':dict(mieng=(.55,1.3,0),cuoi=1,ma=1,miT=.42,miP=.42,mayT=.3,mayP=.3),
     'buon':dict(cuoi=-1,miT=.42,miP=.42,nhin=(0,-.8),mayT=.5,mayP=.5,dau=(14,0,0)),
     'ngac':dict(mieng=MIENG['O'],miT=0,miP=0,mayT=1.6,mayP=1.6,cuoi=0),
     'so':dict(mieng=(.3,1.2,0),cuoi=-.8,miT=0,miP=0,mayT=1.4,mayP=1.4,nhin=(-.7,0)),
     'nguong':dict(cuoi=.8,ma=1,miT=.45,miP=.45,nhin=(.7,-.7),dau=(12,6,10)),
     'quyet':dict(mieng=(0,.9,0),cuoi=-.2,miT=.36,miP=.36,mayT=-.9,mayP=-.9),
     'nghi_ngo':dict(mieng=(0,.75,0),cuoi=.2,miT=.45,miP=.15,mayT=-.5,mayP=1.2,nhin=(.8,.2))}
DANG={ # chính diện, nghiêng, khung 5 (ôm cột) và ba dáng tập 2
 'chinh':dict(TUI,goc=(0,0,0,8),hong=(0,2,0),dau=(4,-6,-5),chanT=(.50,-.06,0)),
 'nghieng':dict(TUI,goc=(0,0,0,84),dau=(4,0,0)),
 'om-cot':dict(goc=(.22,0,0,-8),hong=(0,3,0),nguc=(7,4,-22),dau=(8,13,12),tayP=(-.66,-.98,1.78),tayT=(-.40,-1.02,2.20),bantayT=1,bantayP=1,
               chanP=(-.52,.08,0),chanT=(.46,-.16,0),nhin=(.85,-.45),miT=.30,miP=.30),
 'o':dict(goc=(0,0,0,-14),nguc=(4,0,0),dau=(-6,7,0),tayT=(1.22,-.14,1.22),tayP=(-1.22,-.14,1.22),bantayT=.1,bantayP=.1,mieng=(.5,.8,.6),cuoi=-.3,miT=0,miP=0,mayT=1.2,mayP=1.2,nhin=(0,.1)),
 'nhac':dict(goc=(0,0,0,12),hong=(-3,0,0),nguc=(-6,0,0),dau=(-20,0,0),tayT=(.72,-.72,3.60),tayP=(-.72,-.72,3.60),bantayT=.35,bantayP=.35,
             chanT=(.62,-.05,0),chanP=(-.62,.05,0),mieng=(.55,1.3,0),cuoi=1,ma=1,nhin=(0,.9),mayT=.8,mayP=.8,miT=.05,miP=.05),
 'ngua':dict(goc=(0,0,0,24),nguc=(-7,0,0),co=(-14,0,0),dau=(-24,4,0),tayT=(1.16,-.22,1.26),tayP=(-1.16,-.22,1.26),bantayT=.2,bantayP=.2,
             mieng=(.95,.9,.25),cuoi=0,miT=0,miP=0,mayT=1.4,mayP=1.4,nhin=(0,.9))}

def di_bo(khung,fps=60,nhip=1.1,buoc=.34):
    """Một vòng đi bộ tại chỗ: hai bước mỗi nhip giây, tay trong túi, người lắc nặng"""
    f=(khung/fps/nhip)%1;a=f*math.tau
    def chan(k,pha):
        q=(f+pha)%1
        if q<.62:return(k*.47,-buoc+2*buoc*q/.62,0)          # chân trụ lùi đều, không trượt
        t=(q-.62)/.38;return(k*.47,buoc-2*buoc*(t*t*(3-2*t)),.16*math.sin(math.pi*t))
    nhun=-.095*(.5+.5*math.cos(2*a-1.1))**2                  # rơi người ngay sau khi chân chạm đất rồi mới gượng lên
    def giu(c):return(c[0],c[1],c[2]-nhun)                    # thân nhún, bàn chân vẫn đứng trên đất
    return dict(TUI,goc=(.06*math.sin(a),0,nhun,0),hong=(0,4*math.sin(a),8*math.cos(a)),nguc=(5-55*nhun,-4*math.sin(a),-18*math.cos(a)),
                dau=(3-45*nhun,-2*math.sin(a),8*math.cos(a)),chanT=giu(chan(1,0)),chanP=giu(chan(-1,.5)))
def dung_khong(khung,fps=60):
    """Đứng không, vòng 5,2 giây: rụt vai (trong dat), dồn chân, liếc, chớp"""
    a=khung/fps/5.2*math.tau;t=khung/fps%5.2
    chop=max(0,1-abs(t-2.6)/.09)
    return dict(TUI,goc=(.03*math.sin(a),0,0,0),hong=(0,2.2*math.sin(a),0),dau=(4+2*math.sin(2*a),-4*math.sin(a),5*math.sin(a+1)),
                nhin=(.55*math.tanh(4*math.sin(a+2)),-.1),miT=.22+.78*chop,miP=.22+.78*chop,cuoi=.6)

def cot():
    """Cột điện cũ cho dáng ôm cột (chỉ để chụp thử)"""
    m=vl('cot','9a8f84',.85,hat=30,cao=.8,bien=.45,loang=5)
    bm=bmesh.new();ong(bm,[(-.62,-1.14,-.1,.17),(-.60,-1.14,2.0,.152),(-.57,-1.14,5.6,.135)],n=40);ghi_nghi(moi_vat('cot',bm,m))

if __name__=='__main__':
    t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True)
    san_khau();tr=dung();t1=time.time()
    ra=sys.argv[1] if len(sys.argv)>1 else '.';mau=int(sys.argv[2]) if len(sys.argv)>2 else 48;ti=float(sys.argv[3]) if len(sys.argv)>3 else 1.
    print(f'dựng {t1-t0:.1f}s')
    for ten in(sys.argv[4].split(',') if len(sys.argv)>4 else DANG):
        t2=time.time();tr.dat(0,**DANG[ten])
        if ten=='om-cot':cot()
        chup(os.path.join(ra,f'trau-{ten}.jpg'),mau,ti);print(f'{ten}: {time.time()-t2:.1f}s')
