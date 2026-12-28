# Bà Rùa cho loạt Hẻm Mùi. Dùng chung khung xương và dat() của trau.py, thu nhỏ còn 0,68. Chụp: python rua.py [thư mục] [mẫu] [tỉ lệ]
# dung() như mọi nhân vật; mam() là cái mâm nhôm rời (gốc ở tâm mâm).
import bpy,bmesh,math,os,sys,time,random
from mathutils import Vector as V,Matrix,Euler,noise
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import trau as T
from trau import vl,moi_vat,vong,noi,khoi,ong,cau,duc,nhan,cay,dan,hop,rai,chi,gan_song,nuong,ghi_nghi,long_ngan,Toc,bx,TAM_DAU

def vl_hoa(ten,nen,hoa,nhuy,tl=9.):
    """Vải bông: nền, cánh hoa tròn năm múi, nhụy"""
    m=vl(ten,nen,.85,hat=90,cao=.4,bien=.12);nt=m.node_tree;b=nt.nodes['Principled BSDF'];goc=b.inputs['Base Color'].links[0].from_socket
    def n(k,vao,**a):
        o=nt.nodes.new(k)
        for q,v in a.items():setattr(o,q,v)
        for q,v in vao.items():
            if isinstance(v,bpy.types.NodeSocket):nt.links.new(v,o.inputs[q])
            else:o.inputs[q].default_value=v
        return o
    P=n('ShaderNodeAttribute',{},attribute_name='nghi').outputs['Vector'];vo=n('ShaderNodeTexVoronoi',{'Vector':P,'Scale':tl})
    d=vo.outputs['Distance']
    def tron(f,a,c):
        o=n('ShaderNodeMix',{},data_type='RGBA');nt.links.new(f,o.inputs['Factor'])
        for k,v in(('A',a),('B',c)):
            if isinstance(v,bpy.types.NodeSocket):nt.links.new(v,o.inputs[k])
            else:o.inputs[k].default_value=v
        return o.outputs['Result']
    nh=n('ShaderNodeTexNoise',{'Vector':P,'Scale':tl*4.5}).outputs[0]
    f=n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:d,1:n('ShaderNodeMath',{0:nh,1:.55},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0],1:.56},operation='LESS_THAN').outputs[0]
    g=n('ShaderNodeMath',{0:d,1:.09},operation='LESS_THAN').outputs[0]
    nt.links.new(tron(g,tron(f,goc,(*T.lin(hoa),1)),(*T.lin(nhuy),1)),b.inputs['Base Color'])
    return m
def vl_soc(ten,a,c,tl):
    m=vl(ten,a,.9,hat=120,cao=.4);nt=m.node_tree;b=nt.nodes['Principled BSDF'];goc=b.inputs['Base Color'].links[0].from_socket
    at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='nghi';ck=nt.nodes.new('ShaderNodeTexChecker');ck.inputs['Scale'].default_value=tl
    mp=nt.nodes.new('ShaderNodeVectorMath');mp.operation='MULTIPLY';mp.inputs[1].default_value=(1,0,1);nt.links.new(at.outputs['Vector'],mp.inputs[0]);nt.links.new(mp.outputs[0],ck.inputs['Vector'])
    mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(ck.outputs['Fac'],mx.inputs['Factor']);nt.links.new(goc,mx.inputs['A']);mx.inputs['B'].default_value=(*T.lin(c),1);nt.links.new(mx.outputs['Result'],b.inputs['Base Color'])
    return m
def vl_ke(ten,nen,soc,tl=9.):
    """Vải kẻ ô: sọc dọc và sọc ngang, chỗ giao đậm hơn"""
    m=vl(ten,nen,.92,hat=110,cao=.8,bien=.2,loang=5);nt=m.node_tree;b=nt.nodes['Principled BSDF'];mau=b.inputs['Base Color'].links[0].from_socket
    at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='nghi';tach=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(at.outputs['Vector'],tach.inputs[0])
    def toan(op,a,c):
        o=nt.nodes.new('ShaderNodeMath');o.operation=op;nt.links.new(a,o.inputs[0]);o.inputs[1].default_value=c;return o.outputs[0]
    for truc,do in(('X',.34),('Z',.34),('X',.9),('Z',.9)):
        f=toan('FRACT',toan('MULTIPLY',tach.outputs[truc],tl),0)
        f=toan('LESS_THAN',f,.42) if do<.5 else toan('LESS_THAN',toan('PINGPONG',toan('ADD',f,.29),.5),.035)
        mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(toan('MULTIPLY',f,.5 if do<.5 else .8),mx.inputs['Factor']);nt.links.new(mau,mx.inputs['A']);mx.inputs['B'].default_value=(*T.lin(soc),1);mau=mx.outputs['Result']
    nt.links.new(mau,b.inputs['Base Color']);return m
def vl_trong(ten,mau,ior,nham=.02):
    m=vl(ten,mau,nham,bien=0);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=ior;return m

def mam(vat_lieu=None):
    """Mâm nhôm móp, vành cuộn, vòng dập giữa lòng"""
    m=vat_lieu or vl('nhom','c9ccd0',.3,kim=1.,bien=.18,loang=9,soi=('9a9ca0',(2,40,40)))
    goc=bpy.data.objects.new('mam',None);bpy.context.scene.collection.objects.link(goc)
    bm=bmesh.new();n=96
    R=[[bm.verts.new((r*math.cos(a),r*math.sin(a),z+(.012*noise.noise(V((r*math.cos(a)*5,r*math.sin(a)*5,0))) if r>.1 else 0))) for a in(i/n*math.tau for i in range(n))]
       for r,z in((.02,0),(.2,0),(.34,.012),(.36,0),(.52,0),(.58,.012),(.65,.085),(.685,.095),(.70,.075),(.675,.062),(.63,.066),(.56,-.012),(.02,-.014))]
    noi(bm,R);o=moi_vat('mat_mam',bm,m,goc);ghi_nghi(o)
    return goc

class Rua(T.Trau):
    ti=.66;lech=1.
    def __init__(s):
        xanh='9b9a78'
        s.M=dict(da=vl('rua_da',xanh,.55,hat=30,cao=.75,bien=.18,loang=8,mon=[(tuple(TAM_DAU+V((k*.28,-.38,-.15))),.17,'b9877a') for k in(-1,1)]+[(tuple(TAM_DAU+V((k*.19,-.45,.13))),.13,'b48a7c') for k in(-1,1)]),mom=vl('rua_mom','a5a080',.45,hat=40,cao=.6,bien=.2),long_da=vl('rua_long','a8a78a',.6),
            toi=vl('rua_toi','2a1f1a',.4),toc=vl('rua_toc','b9b5b2',.4,bien=.3,loang=12),
            ao=vl_hoa('rua_ao','b4a9b6','86687f','d8bd78',13.),bo=vl('rua_bo','95889a',.9,hat=100,cao=.5),
            quan=vl('rua_quan','4b454e',.9,hat=100,cao=.6,bien=.2),lai=vl('rua_lai','3d3841',.9,hat=100,cao=.7),
            vai=vl_ke('tap_de','cdb99a','8d7257'),
            chi=vl('rua_chi','7a6248',.8),khan=vl_soc('khan','e9e2d3','b4544a',13.),
            giay=vl('rua_dep','5f8d8b',.32,hat=60,cao=.2,bien=.2),de=vl('rua_de','d6cbb2',.55,bien=.18,bui=(.0,.12,'6d5b49')),muigiay=vl('rua_mui','ddd3bd',.5,bien=.16),
            day=vl('rua_day','ece4d2',.8),vang=vl('rua_vang','b08d4a',.3,kim=1.,bien=.2),mat=vl('rua_mat','f6f0dc',.05,bien=.02),nau=vl('rua_nau','3d2a14',.05),mong=vl('rua_mong','565438',.35),
            trong_mieng=vl('rua_tm','3a1014',.6),rang=vl('rua_rang','e9dfc4',.3),luoi=vl('rua_luoi','b4565c',.35),ma=vl('rua_ma','a9806a',.6),
            mai=vl('mai','4c5230',.38,hat=16,cao=.8,bien=.4,loang=7),mai_vien=vl('mai_vien','9a8b52',.45,hat=30,cao=.6,bien=.3),
            gong=vl('gong','7a5a30',.25,kim=1.,bien=.2),kinh=vl_trong('kinh','ffffff',1.02),thuy=vl_trong('thuy','f4fbff',1.45),tra=vl('tra','b5651a',.12,bien=.15),ong_hut=vl_soc('ong_hut','e8e0cc','c23b3b',30.))
        s.da=[];s.cung=[];s.goc=T.chot('goc',None,(0,0,0))
        s._ao();s._tapde();s._quan();s._giay();s._tay();s._mai();s._dau();s._ly()
        s.gan={n:T.chot('gan_'+n,None,(0,0,0)) for n in('lung','dau','tayT','tayP')}
        s.dat(0)

    def _ao(s):
        M=s.M
        def ve(bm):
            khoi(bm,[(1.30,.70,.52,-.02),(1.55,.76,.60,-.07),(1.85,.76,.60,-.06),(2.15,.74,.52,0),(2.45,.72,.46,.03),(2.70,.56,.38,.05),(2.90,.30,.28,.03)],mu=.92)
            for k in(-1,1):
                cau(bm,(k*.60,.06,2.38),(.29,.29,.26))
                ong(bm,[(k*.62,.06,2.42,.21),(k*1.04,.07,2.13,.22),(k*1.20,.04,1.90,.21),(k*1.10,-.22,1.74,.17),(k*.95,-.44,1.68,.13)])
        o=s._moi('ao',ve,M['ao'],.03,5);nhan(o,.06);nuong(o);s.T=cay(o);s._gan(o,T.w_ao)
        for k in(-1,1):
            s._gan(gan_song('bo_tay',[(*bx((1.02,-.34,1.70),k),.15),(*bx((.92,-.47,1.675),k),.16),(*bx((.86,-.54,1.66),k),.13)],M['bo'],None,n=120,gan=24,sau=.03),T.w_ao)
            la=s._moi('la_co',lambda bm:ong(bm,[(k*.20,-.10,2.92,.04),(k*.34,-.36,2.76,.13),(k*.22,-.56,2.55,.09),(k*.03,-.64,2.38,.012)],det=.22),M['bo']);s._gan(la,T.w_ao)
        keo=dan(s.T,[(0,-.8,z,0) for z in(2.4,2.2,2.05)],.01)
        bm=bmesh.new()
        for p,t,n in rai(keo,.13):cau(bm,p+n*.012,(.032,.018,.032),n=14)
        s._gan(moi_vat('cuc',bm,M['vang']),T.w_ao)

    def _tapde(s):
        M=s.M;s.cay_ao=s.T
        def diem(x,z,lop):
            h=s.T.ray_cast(V((x,-3,max(z,1.34))),V((0,1,0)))
            y=h[0].y if h[0] is not None else -.45
            return V((x,y-lop-(max(0,1.34-z))*.10+.012*math.sin(x*17+z*4)*(z<1.6),z))
        def mang(ten,x0,x1,z0,z1,lop,m,nx=36,nz=36,w=None):
            bm=bmesh.new();R=[]
            for j in range(nz+1):
                z=z0+(z1-z0)*j/nz;a=w(j/nz) if w else 1
                R.append([bm.verts.new(diem((x0+x1)/2+(x1-x0)/2*a*(2*i/nx-1),z,lop)) for i in range(nx+1)])
            for A,B in zip(R,R[1:]):
                for i in range(nx):bm.faces.new((A[i],A[i+1],B[i+1],B[i]))
            o=moi_vat(ten,bm,m);s._gan(o,T.w_ao)
            bm=bmesh.new()
            vien=[diem((x0+x1)/2+(x1-x0)/2*(w(t) if w else 1)*sx*.93,z0+(z1-z0)*t,lop+.008) for sx in(-1,) for t in(i/12 for i in range(13))]
            for bo in(vien,[V((-p.x+x0+x1,p.y,p.z)) for p in vien],[diem(x0+(x1-x0)*(.06+.88*i/14),z1-.04,lop+.008) for i in range(15)],[diem(x0+(x1-x0)*(.06+.88*i/14),z0+.05,lop+.008) for i in range(15)]):
                chi(bm,[(p,V((0,-1,0))) for p in bo],.04,.012,.0045)
            s._gan(moi_vat('may_'+ten,bm,M['chi']),T.w_ao)
        mang('than_tapde',-.66,.66,1.02,1.92,.035,M['vai'],w=lambda t:1-.22*t*t)
        mang('yem',-.34,.34,1.92,2.30,.035,M['vai'],24,16,w=lambda t:1-.3*t)
        mang('tui',-.46,.46,1.24,1.60,.075,M['vai'],30,14)
        mang('khan',-.06,.26,1.30,1.78,.11,M['khan'],14,22,w=lambda t:1-.12*math.sin(t*3))
        for k in(-1,1):
            d=[diem(k*.23,2.30,.04),diem(k*.30,2.48,.02),V((k*.34,-.30,2.72)),V((k*.24,.0,2.93))]
            bm=bmesh.new();ong(bm,[(*p,.03) for p in d],n=10,det=.3);s._gan(moi_vat('day_yem',bm,M['vai']),T.w_ao)
        d=[diem(x,1.92,.045) for x in(i/20*1.2-.6 for i in range(21))]
        bm=bmesh.new();ong(bm,[(*p,.035) for p in d],n=10,k=2,det=.35);s._gan(moi_vat('cap',bm,M['vai']),T.w_ao)

    def _quan(s):
        M=s.M
        def ve(bm):
            cau(bm,(0,.02,1.22),(.62,.44,.30))
            for k in(-1,1):ong(bm,[(k*.30,.02,1.28,.33),(k*.39,-.02,.95,.31),(k*.45,0,.68,.29),(k*.46,.02,.50,.24)])
        o=s._moi('quan',ve,M['quan'],.028,3);nhan(o,.06);nuong(o);s._gan(o,T.w_quan)
        for k,h in((1,'T'),(-1,'P')):
            c=bx((.46,.02,.50),k);bm=bmesh.new();ong(bm,[(*(c+V((0,0,z))),r) for z,r in((.05,.245),(.02,.272),(-.04,.268),(-.06,.23))],n=48,k=4);s._cung(moi_vat('lai_quan',bm,M['lai']),'chan'+h+'_duoi')

    def _giay(s):
        M=s.M
        for k,h in((1,'T'),(-1,'P')):
            x0=k*.47;xg='giay'+h
            def v(x,y,z):return V((x0+x,y,z))
            bm=bmesh.new()
            R=[vong(bm,v(0,y,z),V((1,0,0)),V((0,1,0)),a,b,48,.85) for z,a,b,y in((0,.24,.40,-.12),(.02,.262,.425,-.12),(.085,.262,.425,-.12),(.105,.235,.40,-.12))];noi(bm,R);s._cung(moi_vat('de_dep',bm,M['giay']),xg)
            s._cung(s._moi('chan_tran',lambda bm:(ong(bm,[(*v(0,.04,.56),.13),(*v(0,.02,.30),.125),(*v(0,-.08,.19),.13)]),cau(bm,v(0,-.16,.17),(.19,.28,.085)),
                          [cau(bm,v(i*.11,-.42+abs(i)*.03,.155),(.062,.10,.062)) for i in(-1,0,1)]),M['da'],.015,2),xg)
            for i in(-1,0,1):s._cung(s._moi('mong_chan',lambda bm:cau(bm,v(i*.11,-.50+abs(i)*.03,.165),(.038,.028,.030)),M['mong']),xg)
            bm=bmesh.new()
            for y,cao in((-.27,.285),(-.14,.295)):
                ong(bm,[(*v(sx*.235,y,.09),.028) if abs(sx)==1 else (*v(sx*.235,y,cao),.028) for sx in(-1,-.55,0,.55,1)],n=10,k=8,det=.6)
            s._cung(moi_vat('quai_dep',bm,M['giay']),xg)

    def _mai(s):
        M=s.M;tam=V((0,.50,2.05));r=V((.92,.58,.98))
        bm=bmesh.new();cau(bm,tam,r,n=96)
        # ô mai: mỗi ô phồng, rãnh sâu giữa các ô, có vân vòng
        O=[V((math.cos(a)*e*.75,.66,math.sin(a)*e*.80)).normalized() for e,ks in((0,1),(.62,6),(1.15,11)) for a in(i/ks*math.tau+e for i in range(ks))]
        bm.normal_update()
        for v in bm.verts:
            q=v.co-tam;u=V((q.x/r.x,q.y/r.y,q.z/r.z)).normalized()
            if u.y<-.05:continue
            d=sorted((u-o).length for o in O);kh=d[1]-d[0]
            ranh=max(0,1-kh/.07)
            v.co+=v.normal*(.085*min(1,kh/.35)-.045*ranh+.006*math.sin(d[0]*120)*(d[0]<.35)+.008*noise.noise(v.co*9))
        s._cung(moi_vat('mai',bm,M['mai']),'than')
        bm=bmesh.new();ong(bm,[(math.cos(a)*r.x*1.0,tam.y-.06,tam.z+math.sin(a)*r.z*1.0,.085) for a in(i/24*math.tau for i in range(25))],n=16,k=4,det=.8)
        bm.normal_update()
        for v in bm.verts:
            a=math.atan2(v.co.z-tam.z,v.co.x);v.co+=v.normal*(-.02*max(0,1-abs(math.sin(a*11))*6))
        s._cung(moi_vat('vien_mai',bm,M['mai_vien']),'than')

    def _ly(s):
        """Ly trà đá trên tay phải của bà: thủy tinh có gân, trà, đá, ống hút"""
        M=s.M;c=V((-.40,-.86,1.66));xg='tayP_duoi'
        def tru(bm,ds,n=48,gan=0):
            R=[[bm.verts.new(c+V((math.cos(a)*r*(1+gan*math.sin(a*16)),math.sin(a)*r*(1+gan*math.sin(a*16)),z))) for a in(i/n*math.tau for i in range(n))] for r,z in ds];noi(bm,R)
        bm=bmesh.new();tru(bm,((.150,.27),(.168,.40),(.176,.405),(.180,.40),(.170,.37),(.156,.268)),gan=.012);s._cung(moi_vat('ly',bm,M['thuy']),xg)
        bm=bmesh.new();tru(bm,((.02,.0),(.138,.0),(.150,.02),(.166,.27),(.02,.272)));s._cung(moi_vat('tra',bm,M['tra']),xg)
        rnd=random.Random(3);bm=bmesh.new()
        for i in range(4):
            p=c+V((rnd.uniform(-.06,.06),rnd.uniform(-.06,.06),.24+rnd.uniform(-.02,.05)))
            e=Euler((rnd.random(),rnd.random(),rnd.random())).to_matrix();hop(bm,p,e.col[0]*.042,e.col[1]*.042,e.col[2]*.042)
        s._cung(moi_vat('da_vien',bm,M['thuy']),xg)
        bm=bmesh.new();ong(bm,[(*(c+V((.03,0,.06))),.016),(*(c+V((-.10,-.02,.56))),.016)],n=10);s._cung(moi_vat('ong_hut',bm,M['ong_hut']),xg)

    def _dau(s):
        M=s.M;C=TAM_DAU
        def cd(bm,p,r,q=(0,0,0)):cau(bm,C+V(p),r,q)
        def od(bm,d,**kw):ong(bm,[(*(C+V(q[:3])),q[3]) for q in d],**kw)
        def so_(bm):
            cd(bm,(0,0,.06),(.45,.40,.42));cd(bm,(0,-.14,-.20),(.48,.38,.28));cd(bm,(0,-.34,-.20),(.30,.22,.20))
            for k in(-1,1):cd(bm,(k*.28,-.20,-.17),(.22,.22,.19));cd(bm,(k*.19,-.26,.22),(.18,.14,.09),(0,k*8,0))
            od(bm,[(0,.24,-.62,.30),(0,.10,-.34,.28),(0,0,-.08,.30)])
        so=s._moi('so',so_,M['da'],.018,5)
        for k in(-1,1):
            c_=s._moi('hoc',lambda bm:cd(bm,(k*.19,-.40,.06),(.13,.11,.12)),M['da']);c_.hide_render=c_.hide_viewport=True
            m=so.modifiers.new('h','BOOLEAN');m.object=c_;m.operation='DIFFERENCE';m.solver='EXACT';nuong(so);bpy.data.objects.remove(c_)
        Tc=cay(so);s.cay_mom=Tc;s.mieng_vat=[];s.mieng_cu=None;s.ma={}
        def duong(x,lop,k_=6):return dan(Tc,[(*(C+V((a,-1.1,z))),0) for a,z in x],lop,k_)
        for k in(-1,1):
            bm=bmesh.new();cau(bm,duong([(k*.055,-.12)]*2,0,1)[0][0],(.020,.014,.014),(0,k*25,k*25));s._cung(moi_vat('lo_mui',bm,M['toi']),'dau')
        rnh=[[(-.15,.34),(0,.37),(.15,.34)],[(-.12,.29),(0,.31),(.12,.29)],[(-.10,-.055),(0,-.04),(.10,-.055)]]
        rnh+=[[(k*a,b) for a,b in((.09,-.04),(.19,-.085),(.29,-.035))] for k in(-1,1)]+[[(k*a,b) for a,b in((.11,-.09),(.19,-.125),(.27,-.095))] for k in(-1,1)]
        rnh+=[[(k*a,b) for a,b in((.13,-.17),(.23,-.24),(.245,-.33))] for k in(-1,1)]+[[(-.17,.27),(0,.255),(.17,.27)]]
        rnh+=[[(k*a,b) for a,b in((.33,.07),(.40,.05),(.45,.0))] for k in(-1,1)]+[[(k*a,b) for a,b in((.32,.02),(.38,-.04),(.41,-.10))] for k in(-1,1)]+[[(k*a,b) for a,b in((.24,-.18),(.30,-.27),(.29,-.38))] for k in(-1,1)]
        for x in rnh: # nếp nhăn
            d=duong(x,-.003);bm=bmesh.new();ong(bm,[(*p,.001+.0125*math.sin(math.pi*(i+.5)/len(d))) for i,(p,_) in enumerate(d)],n=8,k=1,det=.5);s._cung(moi_vat('nhan_da',bm,M['da']),'dau')
        bm=bmesh.new()  # nếp cổ chảy xệ
        for z,y,rr,day in((-.40,.07,.285,.030),(-.49,.13,.30,.034),(-.58,.20,.31,.028)):
            ong(bm,[(*(C+V((math.sin(a)*rr,y-math.cos(a)*rr,z-.035*math.cos(a)+.008*math.sin(a*5)))),.004+day*max(0,math.cos(a*.55))) for a in(i/16*4.2-2.1 for i in range(17))],n=10,k=4)
        s._cung(moi_vat('nep_co',bm,M['da']),'dau')
        for k in(-1,1):s._cung(s._moi('nong',lambda bm:cau(bm,C+V((k*.20,-.30,-.33)),(.14,.13,.10),(0,k*25,0)),M['da']),'dau')
        lo=lambda p:any((p-(C+V((k*.19,-.38,.06)))).length<.16 for k in(-1,1))
        s._cung(so,'dau')
        s.mat={}
        for k,h in((1,'T'),(-1,'P')):
            tam=C+V((k*.19,-.345,.06));R=.100
            s._cung(s._moi('nhan',lambda bm:cau(bm,tam,(R,R*.92,R)),M['mat']),'dau')
            for ten,dy,r,m in(('trong',-.083,(.056,.014,.056),'nau'),('dong',-.095,(.033,.007,.033),'toi')):
                s._cung(s._moi(ten,lambda bm:cau(bm,tam+V((0,dy,0)),r),M[m]),'nhin'+h)
            s._cung(s._moi('dom',lambda bm:cau(bm,tam+V((.022,-.103,.006)),(.014,.005,.014),n=12),M['day']),'nhin'+h)
            def chom(bm,r,muc,tren):
                a0=math.asin(muc);a1=math.pi/2 if tren else -math.pi/2;Rg=[vong(bm,tam+V((0,0,r*math.sin(a))),V((1,0,0)),V((0,1,0)),r*math.cos(a),r*.93*math.cos(a),32) for a in(a0+(a1-a0)*j/10 for j in range(10))];noi(bm,Rg,(False,True))
            s._cung(s._moi('mitren',lambda bm:chom(bm,.114,0,True),M['da']),'mi'+h)
            a_=[(math.cos(a)*.114,math.sin(a)*.106) for a in(i/12*math.pi+math.pi for i in range(13))]
            bm=bmesh.new();ong(bm,[(*(tam+V((x,y,0))),.014) for x,y in a_],n=8,k=2);s._cung(moi_vat('vien_mi',bm,M['da']),'mi'+h)
            s._cung(s._moi('miduoi',lambda bm:chom(bm,.111,-.55,False),M['da']),'dau')
            g=[V((k*.06,-.455,.245)),V((k*.19,-.475,.265)),V((k*.32,-.39,.225))]
            lm=Toc();rnd=random.Random(40+k)
            for i in range(200):
                u=rnd.random()*2;j=min(int(u),1);p=C+g[j].lerp(g[j+1],u-j)+V((rnd.uniform(-.012,.012),0,rnd.uniform(-.018,.018)));d=V((k*.05,-.01,.008-.02*u))
                lm.soi([p,p+d*.5+V((0,-.01,.006)),p+d],.0034)
            s._cung(lm.vat('long_may',M['toc']),'may'+h);s.mat[h]=(tam,C+g[0],k)
            # kính tròn gọng đồng
            kc=C+V((k*.17,-.585,-.105));bm=bmesh.new()
            ong(bm,[(*(kc+V((math.cos(a)*.145,.02*math.cos(a)*k*math.cos(a),math.sin(a)*.128))),.012) for a in(i/24*math.tau for i in range(25))],n=10,k=3)
            ong(bm,[(*(kc+V((k*.142,.01,.02))),.012),(*(C+V((k*.45,-.27,.02))),.011),(*(C+V((k*.46,.05,.06))),.010),(*(C+V((k*.43,.13,-.04))),.008)],n=8)
            s._cung(moi_vat('gong',bm,M['gong']),'dau')
        bm=bmesh.new();od(bm,[(-.028,-.59,-.08,.011),(0,-.615,-.045,.012),(.028,-.59,-.08,.011)],n=8);s._cung(moi_vat('cau_kinh',bm,M['gong']),'dau')
        # tóc bạc: phủ sau đầu, búi tròn quấn sợi, trâm cài
        toc=Toc();rnd=random.Random(9)
        tam=C+V((0,.02,.07));r=V((.46,.41,.43))
        for i in range(2600):
            while True:
                u=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized()
                if u.z>.55+min(0,u.y)*.0 and u.y>-.55 or (u.y>.25 and u.z>-.35) or (u.z>.78):break
            p=tam+V((u.x*r.x,u.y*r.y,u.z*r.z));bui=C+V((0,.10,.52))
            h=(bui-p);h=(h-u*h.dot(u)).normalized()
            q=[p+h*(.06*j)+u*(.012+.006*j-.003*j*j) for j in range(3)];toc.soi(q,.0042,.0015)
        b=C+V((0,.10,.56))
        for i in range(900):
            e=Euler((rnd.uniform(-.5,.5),rnd.uniform(-.5,.5),rnd.uniform(0,6.3))).to_matrix();a0=rnd.uniform(0,6.3);rr=rnd.uniform(.11,.19)
            toc.soi([b+e@V((math.cos(a0+j*.45)*rr,math.sin(a0+j*.45)*rr,(j-2)*.012+rnd.uniform(-.004,.004)))*1 for j in range(5)],.0046,.0022)
        s._cung(toc.vat('toc',M['toc']),'dau')
        s._cung(s._moi('loi_bui',lambda bm:cau(bm,b,(.14,.14,.11)),M['toc']),'dau')
        bm=bmesh.new();ong(bm,[(*(b+V((-.27,-.02,-.08))),.004),(*(b+V((.25,-.02,.12))),.016)],n=8);cau(bm,b+V((.26,-.02,.125)),(.035,.035,.035),n=14);s._cung(moi_vat('tram',bm,M['vang']),'dau')

    def dat(s,khung,**p):
        q=dict(tayP=(-.055,-.93,1.52),tayT=(.055,-.95,1.47),bantayT=.85,bantayP=.85,miT=.55,miP=.55,mayT=-.15,mayP=.25,cuoi=.45,mieng=(0,.62,0),nhin=(.25,.05))
        q.update(p)
        # lưng còng cộng thêm vào dáng được yêu cầu, mặt vẫn ngẩng
        def cong(ten,x,md=(0,0,0)):
            v=q.get(ten,md);q[ten]=(v[0]+x,v[1],v[2])
        cong('bung',9);cong('nguc',15);cong('dau',-17,(2,4,0))
        ly=q.pop('ly',False);T.Trau.dat(s,khung,**q)
        for o,n in s.cung:
            if o.name.split('.')[0] in('ly','tra','da_vien','ong_hut'):o.hide_render=o.hide_viewport=not ly
        # đầu to hơn khung chung một nấc, chúi ra trước và thấp xuống
        C=TAM_DAU+V((0,0,-.28));to=Matrix.Translation(C)@Matrix.Scale(1.16,4)@Matrix.Translation(-C);ha=Matrix.Translation((0,-.07,-.13))
        for o,n in s.cung:
            if n=='dau' or n.startswith(('nhin','mi','may')):o.matrix_basis=ha@o.matrix_basis@to

def dung():return Rua()

DANG={'chinh':dict(goc=(0,0,0,10),dau=(3,5,-4)),
      'nghieng':dict(goc=(0,0,0,78)),
      'moi-tra':dict(goc=(0,0,0,-8),ly=True,tayP=(-.40,-.86,1.66),tayT=(.10,-.93,1.50)),
      'dua-mam':dict(goc=(0,0,0,-14),nguc=(5,0,0),dau=(6,-7,-6),tayT=(.62,-1.12,1.80),tayP=(-.62,-1.12,1.80),bantayT=.6,bantayP=.6,miT=.40,miP=.40)}

# bốn nét của bà
NET={'hien':dict(mieng=(0,.7,0),cuoi=.9,miT=.45,miP=.45,mayT=.4,mayP=.4,nhin=(0,0)),
     'liec':dict(cuoi=.5,miT=.62,miP=.55,mayT=-.5,mayP=1.1,nhin=(.95,0),dau=(2,8,-9)),
     'hang-giong':dict(mieng=(.34,.45,.9),cuoi=-.1,miT=.93,miP=.93,mayT=.6,mayP=.6,dau=(9,0,0)),
     'sung':dict(mieng=(.42,.6,.8),cuoi=-.2,miT=.12,miP=.12,mayT=1.6,mayP=1.6,nhin=(0,0),dau=(-4,0,0))}

if __name__=='__main__':
    t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);T.san_khau();r=dung();print(f'dựng {time.time()-t0:.1f}s')
    c=bpy.context.scene.camera;c.location=(0,-10.5,2.25);c.rotation_euler=(V((0,0,1.32))-c.location).to_track_quat('-Z','Y').to_euler();c.data.angle=math.radians(17)
    ra=sys.argv[1] if len(sys.argv)>1 else '.';mau=int(sys.argv[2]) if len(sys.argv)>2 else 48;ti=float(sys.argv[3]) if len(sys.argv)>3 else 1.
    for ten,p in DANG.items():
        r.dat(0,**p);m=None
        if ten=='dua-mam':
            bpy.context.view_layer.update();m=mam();m.location=r.goc.matrix_world@V((0,-1.36,1.80));m.scale=(.68,)*3;m.rotation_euler=(math.radians(10),0,math.radians(-14))
        t=time.time();T.chup(os.path.join(ra,f'rua-{ten}.jpg'),mau,ti);print(f'{ten}: {time.time()-t:.1f}s')
