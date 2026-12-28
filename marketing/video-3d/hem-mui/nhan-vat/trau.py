# Trâu Đô cho loạt Hẻm Mùi. Chụp thử: python trau.py anh.png [mẫu] [tỉ lệ]
# dung() trả về đối tượng có dat(khung, **thong_so). Mặt trước nhìn về -Y, cao khoảng 3.
import bpy, bmesh, math, os, sys, time, random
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
    P=nut('ShaderNodeTexCoord');P=nt.nodes[-1].outputs['Object']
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

class Trau:
    TEN=('hong','bung','nguc','co','dau')
    def __init__(s):
        s.M=dict(
            da=vl('da','6d6064',.55,hat=40,cao=.45,bien=.2,loang=6),mom=vl('mom','93797c',.3,hat=55,cao=.3,bien=.14,loang=8),long_da=vl('long_da','84767a',.5,bien=.2),
            toi=vl('toi','1c1516',.3,bien=.1),uot=vl('uot','9a8386',.04,bien=0),
            sung=vl('sung','62564d',.52,hat=18,cao=.7,bien=.26,loang=7,soi=('2b211c',(3,26,26)),mon=[((1.28,-.06,1.10),.22,'d9ccb4'),((-1.28,-.06,1.10),.22,'d9ccb4')]),
            toc=vl('toc','4a3d3f',.6,hat=60,cao=.4,soi=('150f10',(40,8,8)),bien=.2),hong=vl('hong','c98783',.55,hat=40,cao=.4),
            ao=vl('ao','245640',.78,hat=260,cao=.25,bien=.11,loang=4.5,bui=(.02,.30,'5f6b4c')),
            bo=vl('bo','1a4230',.95,hat=120,cao=.6),kem=vl('kem','d9ccab',.62,bien=.1,mon=[((.95,-.3,.55),.34,'9c8660')]),
            thun=vl('thun','e4ddce',.9,hat=120,cao=.5,bien=.12),
            quan=vl('quan','4a4f5e',.88,hat=130,cao=.9,soi=('757a8a',(70,70,26)),bien=.28,loang=7,bui=(.36,.56,'6e6458')),
            lai=vl('lai','726f69',.92,hat=90,cao=.9,bien=.22,loang=9,bui=(.20,.40,'9a8770')),
            giay=vl('giay','1f4a37',.5,hat=45,cao=.5,bien=.25,loang=11),
            de=vl('de','d8ccb0',.55,hat=30,cao=.4,bien=.18,loang=12,bui=(.0,.09,'6d5b49')),
            muigiay=vl('muigiay','e4dac2',.5,hat=30,cao=.4,bien=.14,mon=[((0,-.47,.13),.13,'7c6a56')]),
            day=vl('day_giay','efe8d6',.8,hat=120,cao=.5),chi=vl('chi','b9b08a',.7),chi_quan=vl('chi_quan','b98f55',.7),
            vang=vl('vang','c9a253',.3,kim=1.,bien=.18,loang=30),long_=vl('mat','f1e8cc',.12,bien=.04),nau=vl('nau','4a2712',.08,bien=.3,loang=40))
        s.goc=chot('goc',None,(0,0,0))
        s.hong=chot('hong',s.goc,(0,0,.87));s.bung=chot('bung',s.hong,(0,0,.14))
        s.nguc=chot('nguc',s.bung,(0,0,.34));s.co=chot('co',s.nguc,(0,-.36,.38));s.dau=chot('dau',s.co,(0,-.06,.12));s.dau.scale=(1.1,1.1,1.1)
        s.ao_tayT=s._cheo('ao_tay',.96)
        s.tam=[] # lưới dựng lại mỗi khi đổi dáng
        s._than();s._dau();s._giay()
        s.gan=dict(lung=chot('gan_lung',s.nguc,(0,.62,.2)),dau=chot('gan_dau',s.dau,(0,0,.82)),
                   tayT=chot('gan_tayT',s.goc,(0,0,0)),tayP=chot('gan_tayP',s.goc,(0,0,0)))
        s.dat(0)

    # ---- thân ----
    def _than(s):
        bm=bmesh.new() # bụng nặng xệ ra trước, ngực, hai quả vai đùn cao như núi
        khoi(bm,[(.02,.58,.44,-.02),(.13,.71,.56,-.07),(.34,.74,.58,-.08),(.56,.69,.50,0),(.80,.78,.49,.05),(1.04,.87,.50,.12),(1.34,.84,.47,.21),(1.66,.66,.41,.28),(1.90,.30,.25,.31)],mu=.9)
        for k in(-1,1):cau(bm,(k*.66,.17,1.40),(.45,.40,.42),(0,k*32,0))
        cau(bm,(0,.36,1.55),(.78,.44,.47));cau(bm,(0,.42,1.10),(.66,.46,.52))
        s.ao=nhan(duc(moi_vat('ao',bm,s.M['ao'],s.bung),.024,4))
        s.ao.data.materials[0]=s._cheo('ao_than',0)
        bm=bmesh.new();n=220;R=[]
        for z,a,b in((-.045,.575,.435),(-.02,.615,.475),(.05,.635,.495),(.105,.62,.48),(.13,.595,.455)):
            R.append([bm.verts.new((math.copysign(abs(math.cos(w))**.86,math.cos(w))*a*(1+.014*math.sin(w*64)),-.03+math.copysign(abs(math.sin(w))**.86,math.sin(w))*b*(1+.014*math.sin(w*64)),z)) for w in(j/n*math.tau for j in range(n))])
        noi(bm,R);moi_vat('lai_ao',bm,s.M['bo'],s.bung)
        bm=bmesh.new();cau(bm,(0,-.30,.93),(.27,.19,.25),(18,0,0));moi_vat('thun',bm,s.M['thun'],s.bung)
        gan_song('co_thun',[(-.20,-.40,1.10,.025),(-.11,-.50,.99,.028),(0,-.53,.95,.03),(.11,-.50,.99,.028),(.20,-.40,1.10,.025)],s.M['thun'],s.bung,n=40,gan=10,sau=.12)
        for k in(-1,1): # cổ áo bẻ hai lá
            gan_song('ve',[(k*.34,-.22,1.14,.050),(k*.33,-.42,1.03,.092),(k*.20,-.53,.87,.075),(k*.045,-.58,.73,.030)],s.M['bo'],s.bung,n=64,gan=16,sau=.04)
        bpy.context.view_layer.update();T=cay(s.ao)
        may=bmesh.new()
        for muc_ in(.66,1.36): # viền may đôi quanh mảng kem
            for them in(-.028,.028):
                for sau_ in(-1,1):
                    d=dan(T,[(x_,sau_*.75+.1,muc_+them-.95*x_,0) for x_ in(i/10*1.5-.6 for i in range(11)) if -.05<muc_+them-.95*x_<1.6],.004)
                    if len(d)>1:chi(may,d,.034,.011,.004)
        moi_vat('may_kem',may,s.M['chi'],s.bung)
        for k in(-1,1): # nếp vải thật: nách, hông, quanh tay đút túi
            for dg_,rr in(([(.64,-.4,.98),(.50,-.6,.84),(.32,-.7,.80)],.030),([(.68,-.3,.86),(.56,-.6,.68),(.40,-.7,.60)],.026),
                          ([(.66,-.4,.50),(.50,-.6,.45),(.36,-.7,.46)],.022),([(.68,-.3,.28),(.52,-.6,.29),(.36,-.7,.33)],.024),([(.10,-.7,.24),(.22,-.7,.19),(.34,-.6,.10)],.016)):
                d=dan(T,[(k*x_,y_,z_,0) for x_,y_,z_ in dg_],-.010)
                bm=bmesh.new();ong(bm,[(*p,.003+rr*math.sin(math.pi*i/(len(d)-1))) for i,(p,_) in enumerate(d)],n=10,k=1,det=.7);o_=moi_vat('nep_ao',bm,s.M['ao'],s.bung)
                if k>0:o_.data.materials[0]=s._cheo('ao_nep',0)
        keo=dan(T,[(0,-.60,.76,0),(0,-.62,.55,0),(0,-.66,.35,0),(0,-.64,.14,0),(0,-.52,.02,0)],.004)
        for k in(-1,1): # hai dải viền và hàng răng cài so le
            d=[(p+V((k*.027,0,0)),n) for p,n in keo]
            bm=bmesh.new();ong(bm,[(*p,.012) for p,_ in d],n=8,k=1);moi_vat('vien_keo',bm,s.M['bo'],s.bung)
            bm=bmesh.new();chi(bm,[(p+V((k*.03,0,0))+n*.006,n) for p,n in d]);moi_vat('may_keo',bm,s.M['chi'],s.bung)
        bm=bmesh.new()
        for i,(p,t,n) in enumerate(rai(keo,.0165)):
            b=t.cross(n).normalized();hop(bm,p+b*(.008 if i%2 else -.008)+n*.010,b*.013,t*.0055,n*.008)
        moi_vat('rang_keo',bm,s.M['vang'],s.bung)
        p,n=keo[3]
        bm=bmesh.new();cau(bm,p+n*.028,(.036,.022,.032));ong(bm,[(*(p+n*.040),.009),(*(p+n*.050+V((0,0,-.045))),.009)],n=8)
        cau(bm,p+n*.052+V((0,0,-.085)),(.030,.010,.048));moi_vat('quai_keo',bm,s.M['vang'],s.bung)
        for k in(-1,1):
            bm=bmesh.new() # đường may vai, sườn, lai
            for lech in(0,.035):chi(bm,dan(T,[(k*(.26+lech),-.20,1.40,0),(k*(.52+lech),-.30,1.30,0),(k*(.64+lech),-.40,.98,0),(k*(.62+lech),-.46,.62,0),(k*(.60+lech),-.48,.42,0)],.005))
            chi(bm,dan(T,[(k*.04,-.66,.19,0),(k*.30,-.63,.19,0),(k*.52,-.50,.195,0),(k*.70,-.20,.20,0)],.005))
            chi(bm,dan(T,[(k*.04,-.66,.16,0),(k*.30,-.63,.16,0),(k*.52,-.50,.165,0),(k*.70,-.20,.17,0)],.005))
            moi_vat('may_ao',bm,s.M['chi'],s.bung)
            mieng=dan(T,[(k*.27,-.64,.47,0),(k*.38,-.62,.33,0),(k*.50,-.56,.19,0)],.010)
            bm=bmesh.new();ong(bm,[(*p,.011) for p,_ in mieng],n=8,k=1);moi_vat('long_tui',bm,s.M['toi'],s.bung)
            for lech,day in((-.034,.020),(.030,.011)):
                d=dan(T,[(*(p+V((k*lech,0,lech*.4*k))),0) for p,_ in mieng[::6]]+[(*(mieng[-1][0]+V((k*lech,0,0))),0)],.008)
                bm=bmesh.new();ong(bm,[(*p,day) for p,_ in d],n=10,k=1,det=.6);moi_vat('mep_tui',bm,s.M['ao'],s.bung)
                bm=bmesh.new();chi(bm,[(p+n*day*.7,n) for p,n in d],.03,.010,.0036);moi_vat('may_tui',bm,s.M['chi'],s.bung)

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
        trong=t('MULTIPLY',t('GREATER_THAN',d,.66),t('LESS_THAN',d,1.36))
        mix=nt.nodes.new('ShaderNodeMix');mix.data_type='RGBA'
        nt.links.new(trong,mix.inputs['Factor']);mix.inputs['A'].default_value=(*lin('245640'),1);mix.inputs['B'].default_value=(*lin('e9dcbd'),1)
        nen=b.inputs['Base Color'].links[0].from_socket
        kem=s.M['kem'].node_tree.nodes['Principled BSDF'].inputs['Base Color']
        nt.links.new(nen,mix.inputs['A'])
        mau_kem=mix.inputs['B'];tc2=nt.nodes.new('ShaderNodeTexNoise');tc2.inputs['Scale'].default_value=7;tc2.inputs['Detail'].default_value=5
        o2=nt.nodes.new('ShaderNodeMix');o2.data_type='RGBA';nt.links.new(tc.outputs['Object'],tc2.inputs['Vector']);mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.45;mr.inputs[2].default_value=.7
        nt.links.new(tc2.outputs[0],mr.inputs[0]);nt.links.new(mr.outputs[0],o2.inputs['Factor']);o2.inputs['A'].default_value=(*lin('ded3b5'),1);o2.inputs['B'].default_value=(*lin('b9a67e'),1);nt.links.new(o2.outputs['Result'],mau_kem)
        nt.links.new(mix.outputs['Result'],b.inputs['Base Color'])
        return m

    # ---- đầu ----
    def _dau(s):
        D=s.dau;M=s.M
        bm=bmesh.new() # sọ, má, gốc mũi đúc liền
        cau(bm,(0,0,.36),(.40,.36,.39));cau(bm,(0,-.05,.17),(.40,.32,.24));cau(bm,(0,-.20,.30),(.26,.24,.27));cau(bm,(0,.05,.02),(.34,.30,.30))
        for k in(-1,1):cau(bm,(k*.19,-.22,.47),(.20,.14,.11),(0,k*-12,0)) # gờ mày
        so=duc(moi_vat('so',bm,M['da'],D),.022,6);s._long(so,3500,.028,1)
        bm=bmesh.new() # mõm bè
        cau(bm,(0,-.38,.10),(.37,.23,.22));cau(bm,(0,-.42,.20),(.27,.20,.15))
        for k in(-1,1):cau(bm,(k*.20,-.45,.11),(.17,.17,.16))
        mo=duc(moi_vat('mom',bm,M['mom'],D),.014,4)
        for k in(-1,1): # khoét lỗ mũi thật, thêm vành gờ
            bm=bmesh.new();cau(bm,(k*.160,-.610,.170),(.052,.10,.036),(0,k*28,k*18));c_=moi_vat('khoet',bm,M['toi'],D);c_.hide_render=c_.hide_viewport=True
            m=mo.modifiers.new('k','BOOLEAN');m.object=c_;m.operation='DIFFERENCE';m.solver='EXACT';m.material_mode='TRANSFER'
        s._long(mo,500,.014,2)
        bpy.context.view_layer.update();T=cay(mo)
        for hang,(z_,rr) in enumerate(((.275,.009),(.315,.008),(.010,.010))): # nếp da trên sống mõm và dưới mép
            d=dan(T,[(x_,-.7,z_+.022*math.cos(x_*9),0) for x_ in(i/6*.36-.18 for i in range(7))],-.004,5)
            bm=bmesh.new();ong(bm,[(*p,.001+rr*math.sin(math.pi*i/(len(d)-1))) for i,(p,_) in enumerate(d)],n=8,k=1,det=.6);moi_vat('nep_mom',bm,M['mom'],D)
        for k in(-1,1):
            u=V((math.cos(k*.5),0,-math.sin(k*.5)));w_=V((math.sin(k*.5),0,math.cos(k*.5)));c_=V((k*.160,-.62,.170))
            d=dan(T,[(*(c_+u*math.cos(a)*.064+w_*math.sin(a)*.049),0) for a in(i/10*math.tau for i in range(11))],.001,4)
            bm=bmesh.new();ong(bm,[(*p,.013) for p,_ in d],n=10,k=1);moi_vat('vanh_mui',bm,M['mom'],D)
        bm=bmesh.new()
        for i in range(46): # giọt ẩm trên chóp mõm
            a=i*2.39996;rr=math.sqrt(i/46)
            h,n,_,_=T.find_nearest(V((math.cos(a)*rr*.30,-.66,.19+math.sin(a)*rr*.07)))
            cau(bm,h,(.0045+.003*(i%3==0),)*3,n=8)
        moi_vat('am',bm,M['uot'],D)
        d=dan(T,[(x_,-.75,z_,0) for x_,z_ in((-.21,.045),(-.11,.0),(.02,-.014),(.15,.006),(.23,.062))],-.001,8)
        bm=bmesh.new();ong(bm,[(*p,.002+.009*math.sin(math.pi*(i+1)/(len(d)+1))) for i,(p,_) in enumerate(d)],n=8,k=1);moi_vat('mieng',bm,M['toi'],D)
        bm=bmesh.new();cau(bm,(0,-.30,-.07),(.25,.22,.11));duc(moi_vat('cam',bm,M['mom'],D),.018,4)
        bm=bmesh.new()
        for i in range(160):
            a=(i*.61803)%1*2-1;b_=(i*.41421)%1
            p=V((a*.17,-.45+.10*abs(a)-.05*b_,-.145+.04*abs(a)+.02*b_))
            ong(bm,[(*p,.0035),(*(p+V((a*.015,-.008,-.022))),.002),(*(p+V((a*.02+.008*math.sin(i*7),-.004,-.038))),.0004)],n=4,k=2)
        moi_vat('rau',bm,M['toc'],D)
        s.mat={}
        for k,ten in((1,'T'),(-1,'P')): # T là bên trái của nó (+x)
            tam=V((k*.175,-.325,.375))
            c=chot('mat'+ten,D,tam);c.scale=(1.38,1.16,1.38)
            bm=bmesh.new();cau(bm,(0,0,0),(.095,.075,.085));moi_vat('nhan'+ten,bm,M['long_'],c)
            ng=chot('nhin'+ten,c,(0,0,0))
            bm=bmesh.new();cau(bm,(0,-.069,0),(.058,.012,.058));moi_vat('trong'+ten,bm,M['nau'],ng)
            bm=bmesh.new();cau(bm,(0,-.079,0),(.036,.005,.036));moi_vat('dong'+ten,bm,M['toi'],ng)
            bm=bmesh.new();cau(bm,(.022,-.088,.024),(.017,.004,.017),n=12);cau(bm,(-.020,-.087,-.022),(.008,.003,.008),n=10);moi_vat('dom'+ten,bm,M['de'],ng)
            mi=chot('mi'+ten,c,(0,0,0))
            bm=bmesh.new()
            for i in range(13):
                a=-math.pi/2+(i-6)*.17;p=V((math.cos(a)*.104,math.sin(a)*.088,0));q=V((p.x*.2+k*.004,-.016,.002))
                ong(bm,[(*p,.0058),(*(p+q*.6+V((0,0,-.006))),.0038),(*(p+q+V((k*.012,0,.012))),.0006)],n=5,k=3)
            moi_vat('long_mi'+ten,bm,M['toi'],mi)
            bm=bmesh.new();s._chom(bm,(.104,.086,.095),.0,True);moi_vat('mitren'+ten,bm,M['da'],mi)
            bm=bmesh.new();s._chom(bm,(.102,.084,.093),-.55,False);moi_vat('miduoi'+ten,bm,M['da'],c)
            bm=bmesh.new()
            ong(bm,[(k*.040,-.375,.468,.022),(k*.10,-.415,.492,.040),(k*.19,-.428,.515,.040),(k*.29,-.385,.508,.026),(k*.335,-.34,.49,.004)],n=20,det=.55)
            may=chot('may'+ten,D,(0,0,0));moi_vat('long_may'+ten,bm,M['toc'],may)
            s.mat[ten]=(ng,mi,may)
        for k in(-1,1):
            bm=bmesh.new() # sừng to: gốc bè, dang ngang, võng rồi vút
            ong(bm,[(k*.14,.04,.64,.30),(k*.48,.06,.68,.255),(k*.87,.05,.57,.180),(k*1.20,.02,.65,.122),(k*1.36,-.03,.91,.070),(k*1.23,-.08,1.17,.006)],n=72,k=40)
            bm.normal_update()
            for v in bm.verts:
                r_=abs(v.co.x);g=noise.noise(v.co*7)
                goc_=max(0,min(1,(1.02-r_)/.5))
                vong_=abs(math.sin(r_*44+g*2.2))**.35-1 # rãnh vòng hẹp
                nut_=-max(0,1-abs(noise.noise(V((v.co.x*3,v.co.y*22,v.co.z*22))))*14)
                v.co+=v.normal*(vong_*.028*goc_+nut_*.006+noise.noise(v.co*24)*.003)
            moi_vat('sung',bm,M['sung'],D)
            bm=bmesh.new() # vết trầy sáng
            for x0,a0,L in((.55,-1.9,.09),(.60,-1.4,.06),(.93,-1.7,.11),(1.14,-2.0,.05)):
                if (k<0)==(x0>.9):x0-=.08
                z0=.68 if x0<1 else .73
                rr=.155 if x0<.7 else(.105 if x0<1 else .082)
                p=V((k*x0,.04-rr*.93,z0+.01*math.sin(a0*7)))
                ong(bm,[(*p,.0008),(*(p+V((k*L*.5,-.004,.014))),.0036),(*(p+V((k*L,.004,.022))),.0006)],n=5,k=4)
            moi_vat('tray',bm,M['de'],D)
            bm=bmesh.new();ong(bm,[(k*.34,.04,.36,.07),(k*.55,.02,.33,.15),(k*.75,-.01,.27,.11),(k*.88,-.03,.23,.01)],det=.42);moi_vat('tai',bm,M['da'],D)
            bm=bmesh.new();ong(bm,[(k*.45,-.035,.335,.03),(k*.60,-.052,.315,.085),(k*.76,-.045,.265,.03)],det=.35);moi_vat('long_tai',bm,M['hong'],D)
        bm=bmesh.new() # mái tóc: một búi gốc và nhiều lọn rủ lệch về một bên
        cau(bm,(0,-.03,.73),(.21,.20,.09))
        rnd=random.Random(7)
        for i in range(420):
            a=rnd.uniform(-1,1);b_=rnd.random();g=V((a*.19,.07-.24*b_,.74+.07*(1-a*a)))
            d=V((.09+a*.09+rnd.uniform(-.05,.05),-.20-.07*rnd.random(),0));len_=.6+.6*rnd.random()
            ong(bm,[(*g,.012),(*(g+d*.5*len_+V((0,0,.09+rnd.uniform(-.02,.04)))),.009),(*(g+d*len_+V((.04,-.02,.04))),.005),(*(g+d*1.25*len_+V((.09,-.02,-.05-.05*rnd.random()))),.0006)],n=5,k=4)
        moi_vat('toc',bm,M['toc'],D)

    def _long(s,vat_,n,dai,hat_giong):
        """Lông ngắn thưa: sợi tam giác mọc trên da, xuôi xuống và ra sau"""
        rnd=random.Random(hat_giong);bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get();me=vat_.evaluated_get(dg).to_mesh()
        me.calc_loop_triangles();tg=list(me.loop_triangles);W=[t.area for t in tg];bm=bmesh.new()
        for t in rnd.choices(tg,W,k=n):
            a,b_,c=[me.vertices[i].co for i in t.vertices];u,v=rnd.random(),rnd.random()
            if u+v>1:u,v=1-u,1-v
            p=a+(b_-a)*u+(c-a)*v;nf=t.normal.copy()
            h=V((p.x*.4,.35,-1));h=(h-nf*h.dot(nf)).normalized();ng=nf.cross(h)*.0024
            L=dai*(.5+rnd.random())
            q=[bm.verts.new(p-ng),bm.verts.new(p+ng),bm.verts.new(p+(h*.8+nf*.6+V((rnd.random()-.5,rnd.random()-.5,0))*.5)*L)]
            bm.faces.new(q)
        moi_vat('long_to',bm,s.M['long_da'],s.dau)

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
            c=chot('giay'+ten,s.goc,(k*.43,0,0));s.chan[ten]=c
            def x(ten_,m,cau_,co=None):
                bm=bmesh.new()
                for a in cau_:cau(bm,*a)
                o=moi_vat(ten_,bm,m,c)
                if co:duc(o,co,3)
                return o
            x('than_giay',s.M['giay'],[((0,-.10,.17),(.22,.33,.14)),((0,.05,.21),(.21,.20,.15))],.018)
            x('mui_giay',s.M['muigiay'],[((0,-.34,.12),(.19,.15,.09))],.015)
            bm=bmesh.new();g=[(0,.27,.30,-.10),(.015,.245,.385,-.10),(.075,.25,.39,-.10),(.10,.235,.375,-.10)]
            R=[vong(bm,V((0,y,z)),V((1,0,0)),V((0,1,0)),a,b,40,.82) for z,a,b,y in g];noi(bm,R);moi_vat('de_giay',bm,s.M['de'],c)
            bpy.context.view_layer.update()
            than=next(o for o in c.children if o.name.startswith('than_giay'));T=cay(than)
            lo=[[dan(T,[(sx*.085,-.30+j*.075,.45,0),(sx*.085,-.30+j*.075,.45,0)],.006,1)[0] for sx in(-1,1)] for j in range(4)]
            bm=bmesh.new()
            for hang in lo:
                for p,n in hang:
                    u=n.orthogonal().normalized();v=n.cross(u)
                    ong(bm,[(*(p+(u*math.cos(a)+v*math.sin(a))*.020),.006) for a in(i/8*math.tau for i in range(9))],n=8,k=2)
            moi_vat('lo_day',bm,s.M['vang'],c)
            bm=bmesh.new()
            for j in range(3):
                for a,b in((0,1),(1,0)):
                    p,q=lo[j][a][0],lo[j+1][b][0];g=(p+q)/2+V((0,-.012,.035+.006*a))
                    ong(bm,[(*p,.012),(*g,.015),(*q,.012)],n=8,k=8,det=.6)
            g=(lo[3][0][0]+lo[3][1][0])/2+V((0,0,.02))
            for sx in(-1,1):
                ong(bm,[(*g,.012),(*(g+V((sx*.09,-.02,.05))),.012),(*(g+V((sx*.11,0,.005))),.012),(*g,.012)],n=8,k=8)
                ong(bm,[(*g,.012),(*(g+V((sx*.07,-.09,.01))),.012),(*(g+V((sx*.12,-.13,-.09))),.010)],n=8,k=8)
            moi_vat('day_buoc',bm,s.M['day'],c)
            bm=bmesh.new()
            for sx in(-1,1):chi(bm,dan(T,[(sx*.13,-.36,.33,0),(sx*.19,-.18,.28,0),(sx*.23,.04,.24,0),(sx*.15,.22,.24,0)],.003),.026,.008,.0034)
            moi_vat('may_giay',bm,s.M['day'],c)
            bm=bmesh.new()
            for i in range(44): # rãnh viền đế
                a=i/44*math.tau;cs,sn=math.cos(a),math.sin(a)
                p=V((math.copysign(abs(cs)**.82,cs)*.254,-.10+math.copysign(abs(sn)**.82,sn)*.394,.045))
                hop(bm,p,V((-sn,cs,0)).normalized()*.008,V((cs,sn,0)).normalized()*.004,V((0,0,.026)))
            moi_vat('ranh_de',bm,s.M['muigiay'],c)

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
            vai=B@V((k*.72,.08,1.20+rut))
            dich=V(p.get('tay'+ten,B@V((k*.36,-.50,.23))))
            kh=khuyu(vai,dich,.70,.68,V((k*1.,.12,-.05)))
            co_=kh.lerp(dich,.62)
            bm=bmesh.new()
            ong(bm,[(*B@V((k*.46,.15,1.38+rut)),.28),(*vai.lerp(kh,.25),.25),(*kh,.22),(*co_,.16),(*co_.lerp(dich,.25),.13)],n=28)
            ta=nhan(s._tam('tay_ao',bm,s.ao_tayT if k>0 else s.M['ao'],.020,3),.045)
            ms=s.ao_tayT if k>0 else s.M['ao']
            bpy.context.view_layer.update();T=cay(ta)
            ng_=kh+(kh-(vai+dich)/2).normalized()*.19
            bm=bmesh.new();chi(bm,dan(T,[(*(vai+V((k*.2,0,.16))),0),(*ng_,0),(*(co_+(ng_-kh)*.75),0)],.004));s._tam('may_tay',bm,s.M['chi'])
            bm=bmesh.new() # miếng sờn khuỷu: xơ vải
            for i in range(60):
                a=i*2.39996;rr=math.sqrt(i/60)*.085
                pt,n,_,_=T.find_nearest(ng_+V((math.cos(a)*rr,math.sin(a)*rr*.6,math.sin(a*1.7)*rr)))
                u=n.orthogonal().normalized();hop(bm,pt+n*.003,u*(.007+.006*(i%3)),n.cross(u)*.0022,n*.0018)
            s._tam('son_khuyu',bm,s.M['lai'])
            for t_ in(.30,.42): # nếp gấp ở khuỷu
                tr=kh.lerp(co_,t_);h_=(co_-kh).normalized();u=h_.orthogonal().normalized();v_=h_.cross(u)
                d=dan(T,[(*(tr+(u*math.cos(a)+v_*math.sin(a))*.2),0) for a in(i/6*math.tau*.55-1.8 for i in range(7))],-.006,5)
                bm=bmesh.new();ong(bm,[(*p,.003+.016*math.sin(math.pi*i/(len(d)-1))) for i,(p,_) in enumerate(d)],n=8,k=1);s._tam('nep',bm,ms)
            s.tam.append(gan_song('bo_tay',[(*co_.lerp(dich,-.04),.140),(*co_.lerp(dich,.05),.158),(*co_.lerp(dich,.38),.150),(*co_.lerp(dich,.48),.125)],s.M['bo'],s.goc,n=180,gan=30,sau=.028))
            bm=bmesh.new();ong(bm,[(*co_.lerp(dich,.3),.10),(*co_.lerp(dich,.62),.108),(*co_.lerp(dich,.92),.085)],n=20);s._tam('ban_tay',bm,s.M['da'])
            s.gan['tay'+ten].location=dich
            # chân: quần rộng ống phồng, lai xắn
            c=V(p.get('chan'+ten,(k*.43,0,0)));s.chan[ten].location=c;s.chan[ten].scale=(1.14,1.10,1.08);s.chan[ten].rotation_euler=(0,0,math.radians(k*9))
            hg=H@V((k*.26,0,.02));co_chan=c+V((0,.08,.45))
            goi=khuyu(hg,co_chan,.224,.220,V((k*.15,-1,0)))
            bm=bmesh.new();ong(bm,[(*hg,.31),(*goi,.36),(*(co_chan+V((0,0,.20))),.39),(*(co_chan+V((0,0,.035))),.34)],n=32);oq=nhan(s._tam('ong_quan',bm,s.M['quan'],.020,3),.05)
            bpy.context.view_layer.update();T=cay(oq)
            bm=bmesh.new()
            for gx,gy in((.0,-1),(k*.9,-.45)):
                chi(bm,dan(T,[(*(hg+V((gx*.33,gy*.34,0))),0),(*(goi+V((gx*.34,gy*.34,0))),0),(*(co_chan+V((gx*.3,gy*.3,.13))),0)],.004))
            s._tam('may_quan',bm,s.M['chi_quan'])
            for i,(z_,a0) in enumerate(((.16,-1.9),(.23,-1.2))): # quần dồn nếp trên lai
                tr=co_chan+V((0,0,z_))
                d=dan(T,[(*(tr+V((math.cos(a)*.34,math.sin(a)*.34,.05*math.sin((a-a0)*2.4)))),0) for a in(a0+j*.3 for j in range(6))],-.008,5)
                bm=bmesh.new();ong(bm,[(*p,.003+.022*math.sin(math.pi*j/(len(d)-1))) for j,(p,_) in enumerate(d)],n=8,k=1);s._tam('nep_quan',bm,s.M['quan'])
            bm=bmesh.new();ong(bm,[(*(co_chan+V((0,0,.085))),.355),(*(co_chan+V((0,0,.065))),.388),(*(co_chan+V((0,0,-.075))),.372),(*(co_chan+V((0,0,-.095))),.33)],n=48,k=5);s._tam('lai_quan',bm,s.M['lai'])
            bm=bmesh.new()
            for z_ in(.042,-.048):
                for i in range(56):
                    a=i/56*math.tau;hop(bm,co_chan+V((math.cos(a)*.390,math.sin(a)*.390,z_)),V((-math.sin(a),math.cos(a),0))*.011,V((math.cos(a),math.sin(a),0))*.004,V((0,0,.0042)))
            s._tam('may_lai',bm,s.M['chi_quan'])
        bm=bmesh.new();cau(bm,H@V((0,.02,.04)),(.58,.42,.29));nhan(s._tam('mong_quan',bm,s.M['quan'],.022,3),.03)

        nx,ny=p.get('nhin',(-.2,-.35))
        for ten in('T','P'):
            ng,mi,may=s.mat[ten]
            ng.rotation_euler=(math.radians(ny*25),0,math.radians(nx*30))
            mo=p.get('mi'+ten,.2);mi.rotation_euler=(math.radians(-48+mo*75),0,0) # 0 mở, 1 nhắm
            may.location=(0,0,p.get('may'+ten,0)*.045+.018)
            kk=1 if ten=='T' else -1;g_=math.radians(13)*kk;goc_may=V((kk*.17,-.42,.50));may.rotation_euler=(0,g_,0)
            may.location+=goc_may-Euler((0,g_,0)).to_matrix()@goc_may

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
    moi_vat('nen',bm,vl('nen','d5cbcd',.95,bien=0))
    c=bpy.data.cameras.new('m');o=bpy.data.objects.new('m',c);sc.collection.objects.link(o);sc.camera=o
    o.location=(.0,-9.6,2.2);o.rotation_euler=(V((0,0,1.43))-o.location).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.angle=math.radians(20.3)

def chup(f,mau=48,ti=1.):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=mau;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6
    s.view_settings.view_transform='Khronos PBR Neutral';s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=int(ti*100)
    s.render.image_settings.file_format='JPEG' if f.endswith('jpg') else 'PNG';s.render.image_settings.quality=92;s.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True)

if __name__=='__main__':
    t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True)
    san_khau();tr=dung();t1=time.time()
    ten=sys.argv[1] if len(sys.argv)>1 else 'trau.png';mau=int(sys.argv[2]) if len(sys.argv)>2 else 48;ti=float(sys.argv[3]) if len(sys.argv)>3 else 1.
    g,d=os.path.splitext(ten)
    for hau,xoay in(('',8),('-nghieng',82)):
        tr.dat(0,goc=(0,0,0,xoay),hong=(0,3,0),nguc=(2,-3,-2),dau=(6,-8,-9),chanT=(.47,-.06,0),chanP=(-.43,.04,0))
        chup(g+hau+d,mau,ti)
    dg=bpy.context.evaluated_depsgraph_get()
    n=0
    for o in bpy.context.scene.objects:
        if o.type=='MESH':
            e=o.evaluated_get(dg);me=e.to_mesh();n+=len(me.polygons);e.to_mesh_clear()
    print(f'dựng {t1-t0:.1f}s, chụp {time.time()-t1:.1f}s, {n} mặt')
