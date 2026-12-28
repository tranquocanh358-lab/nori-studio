"""Con hẻm của loạt "Hẻm Mùi", dựng bằng Blender (bpy).

    import hem; H = hem.dung('chieu')                      # đủ mảnh
    H = hem.dung('dem', manh=['nen','quan','tuong_phan'])  # chỉ vài mảnh
    hem.may(H, 'toan_chieu'); hem.dat_dung(720, 1280, 24)

Đơn vị mét. Hẻm chạy theo trục Y: Y âm là đầu hẻm (phía máy quay), Y dương là sâu vào trong. X âm là dãy quán trà và phòng thu,
X dương là tường tranh. Mặt đất z=0. Nhân vật tính cao chừng 1,15 m; ghế nhựa cao 0,40 m.
H.manh[ten] là một collection, tắt mở bằng hide_render. H.moc[ten] là các điểm để diễn. H.cao(x,y) là độ cao mặt ván hoặc đất.
"""
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix
G=os.path.dirname(os.path.abspath(__file__)); TX=G+'/tx/'
MANH=['nen','quan','ghe_do','tuong_phan','tuong_tranh','cot_dien','day_dien','doc_van','van_bat','thung','phong_thu','day_nha','cay']
# --- sân diễn -------------------------------------------------------------------------------------------------
XC=.95                                   # đường chạy: x của tim dốc, ghế và thùng
DOC=dict(rong=1.9,cao=1.05,y0=7.9,y1=9.7,chieu=.75)   # chân dốc y0, mép trên y1, mặt đứng thêm 'chieu' mét
BAT=dict(rong=1.0,cao=.34,y0=4.35,y1=5.35)            # ván bật: dốc lên theo chiều chạy (Y giảm)
GHE=(3.45,2.85,2.25)                     # ba ghế đỏ, xếp dọc đường bay
def _congdoc(t): return DOC['cao']*(1-math.cos(t*math.pi/2.35))/(1-math.cos(math.pi/2.35))   # t 0..1 từ chân lên mép
def cao(x,y):
    if abs(x-XC)<=DOC['rong']/2:
        if DOC['y0']<=y<=DOC['y1']: return _congdoc((y-DOC['y0'])/(DOC['y1']-DOC['y0']))
        if DOC['y1']<y<=DOC['y1']+DOC['chieu']: return DOC['cao']
    if abs(x-XC)<=BAT['rong']/2 and BAT['y0']<=y<=BAT['y1']: return BAT['cao']*(BAT['y1']-y)/(BAT['y1']-BAT['y0'])
    return 0.
MOC=dict(dinh_doc=(XC,DOC['y1']+.35,DOC['cao']),mep_doc=(XC,DOC['y1'],DOC['cao']),chan_doc=(XC,DOC['y0'],0),chan_bat=(XC,BAT['y1'],0),mep_bat=(XC,BAT['y0'],BAT['cao']),
    ghe1=(XC,GHE[0],.40),ghe2=(XC,GHE[1],.40),ghe3=(XC,GHE[2],.40),dap=(XC,1.2,0),thung=(XC,-1.15,0),ban=(-1.75,2.3,.62),mam=(-1.62,2.05,.63),vong_nuoc=(-1.5,2.5,.63),
    ghe_de=(2.15,2.55,.40),vach_phan=(2.93,2.35,1.0),sau_cot=(2.45,4.55,0),ve_dat=(1.95,1.75,0),sau_quay=(-2.75,2.6,0),studio=(-3.6,8.0,3.0))
# --- đồ nghề ----------------------------------------------------------------------------------------------------
def lin(c):
    v=[int(c[i:i+2],16)/255 for i in (1,3,5)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
_vl={}
def vl(mau='#ffffff',nham=.7,kl=0,sang=0,anh=None,la=False,uv=False,co=1.0,alpha=False):
    k=(mau,nham,kl,sang,anh,la,uv,co,alpha)
    if k in _vl: return _vl[k]
    m=bpy.data.materials.new('vl%d'%len(_vl)); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; b=N['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(mau); b.inputs['Roughness'].default_value=nham; b.inputs['Metallic'].default_value=kl
    if sang: b.inputs['Emission Color'].default_value=lin(mau); b.inputs['Emission Strength'].default_value=sang
    if anh:
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TX+anh+'.png',check_existing=True)
        if not uv:
            g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/co,)*3; L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],t.inputs[0])
        L.new(t.outputs[0],b.inputs['Base Color'])
        if alpha: L.new(t.outputs[1],b.inputs['Alpha'])
    if la:       # lá mỏng: nửa hắt lại, nửa cho nắng xuyên qua
        o=N['Material Output']; N.remove(b); d=N.new('ShaderNodeBsdfDiffuse'); t=N.new('ShaderNodeBsdfTranslucent'); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.45
        d.inputs[0].default_value=lin(mau); r,g_,b_,_=lin(mau); t.inputs[0].default_value=(min(1,r*1.7),min(1,g_*1.45),b_*.6,1); L.new(d.outputs[0],x.inputs[1]); L.new(t.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0])
    _vl[k]=m; return m
class Khoi:
    """gom nhiều khối vào MỘT lưới, để cảnh ít vật và dựng nhanh"""
    def __init__(s): s.bm=bmesh.new(); s.uv=s.bm.loops.layers.uv.new(); s.vl=[]
    def _m(s,F,m):
        if m not in s.vl: s.vl.append(m)
        for f in F: f.material_index=s.vl.index(m)
    def hop(s,a,b,m,xoay=None):
        c=Vector([(a[i]+b[i])/2 for i in range(3)]); d=[abs(b[i]-a[i]) for i in range(3)]; M=Matrix.Translation(c)@(xoay.to_4x4() if xoay else Matrix.Identity(4))@Matrix.Diagonal((*d,1)); r=bmesh.ops.create_cube(s.bm,size=1,matrix=M); s._m({f for v in r['verts'] for f in v.link_faces},m); return s
    def thanh(s,p,q,r,m,n=8,r2=None):
        p,q=Vector(p),Vector(q); d=q-p; M=Matrix.Translation((p+q)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); o=bmesh.ops.create_cone(s.bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=d.length,matrix=M); F={f for v in o['verts'] for f in v.link_faces}; s._m(F,m)
        for f in F: f.smooth=len(f.verts)==4
        return s
    def tien(s,vt,ds,m,n=28):
        V=[[s.bm.verts.new((vt[0]+max(r,1e-4)*math.cos(t*math.tau/n),vt[1]+max(r,1e-4)*math.sin(t*math.tau/n),vt[2]+z)) for t in range(n)] for r,z in ds]; F=[s.bm.faces.new((V[i][t],V[i][(t+1)%n],V[i+1][(t+1)%n],V[i+1][t])) for i in range(len(V)-1) for t in range(n)]; s._m(F,m)
        for f in F: f.smooth=True
        return s
    def tam(s,P,m,uv=((0,0),(1,0),(1,1),(0,1)),muot=False):
        f=s.bm.faces.new([s.bm.verts.new(p) for p in P]); s._m([f],m); f.smooth=muot
        for l,q in zip(f.loops,uv): l[s.uv].uv=q
        return s
    def luoi(s,ham,nx,ny,m,muot=True):
        V=[[s.bm.verts.new(ham(i/nx,j/ny)) for i in range(nx+1)] for j in range(ny+1)]; F=[s.bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i])) for j in range(ny) for i in range(nx)]; s._m(F,m)
        for f in F: f.smooth=muot
        return s
    def xong(s,ten='k'):
        me=bpy.data.meshes.new(ten); s.bm.normal_update(); s.bm.to_mesh(me); s.bm.free()
        for m in s.vl: me.materials.append(m)
        return me
class Hem: pass
def _dat(H,ten,me,vt=(0,0,0),xoay=0,co=1,bo=0,rx=0,ry=0):
    o=bpy.data.objects.new(me.name,me); H.manh[ten].objects.link(o); o.location=vt; o.rotation_euler=(rx,ry,xoay); o.scale=(co,)*3 if not isinstance(co,tuple) else co
    if bo: b=o.modifiers.new('b','BEVEL'); b.width=bo; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=.7
    return o
_kho={}
def _chung(ten,f):          # lưới dùng chung cho vật lặp
    if ten not in _kho: _kho[ten]=f()
    return _kho[ten]
# --- vật lặp ----------------------------------------------------------------------------------------------------
def m_ghe(mau):
    k=Khoi(); m=vl(mau,.35); w=.145; k.hop((-w,-w,.372),(w,w,.40),m); k.hop((-w-.006,-w-.006,.345),(w+.006,w+.006,.372),m)
    for x in(-1,1):
        for y in(-1,1): k.thanh((x*(w-.02),y*(w-.02),.36),(x*(w+.03),y*(w+.03),0),.030,m,n=4,r2=.024)
    s=w+.008
    for a,b in(((-s,-s),(s,-s)),((-s,s),(s,s)),((-s,-s),(-s,s)),((s,-s),(s,s))): k.thanh((*a,.15),(*b,.15),.011,m,n=4)
    return k.xong('ghe')
def m_thung(w,d,h,mau='#B98A55',ho=False):
    k=Khoi(); m=vl(mau,.9); t=vl('#D9BE8C',.4); k.hop((-w/2,-d/2,0),(w/2,d/2,h),m); k.hop((-.03,-d/2-.002,.0),(.03,d/2+.002,h+.002),t)
    if ho:
        for s in(1,-1): k.hop((s*w/2-.004,-d/2,h-.02),(s*w/2+.004,d/2,h+.16),m,Matrix.Rotation(s*.9,3,'Y'))
    return k.xong('thung')
def m_tan(hat,n,r,dai,mau,mau2):       # cụm lá phẳng, mỗi lá một tứ giác
    R=random.Random(hat); k=Khoi(); A,B=vl(mau,la=True),vl(mau2,la=True)
    for i in range(n):
        v=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.8))).normalized(); p=v*r*R.uniform(.45,1); d=(v.orthogonal()*R.uniform(-1,1)+v.cross(v.orthogonal())*R.uniform(-1,1)+Vector((0,0,-.45))+v*.4).normalized(); s=d.cross(v+Vector((.01,.02,.3))).normalized(); L=dai*R.uniform(.7,1.2)
        k.tam((p,p+d*L*.5+s*L*.26,p+d*L,p+d*L*.5-s*L*.26),A if R.random()<.6 else B)
    return k.xong('tan')
def m_chau(co=1,mau='#B06A48'):
    return Khoi().tien((0,0,0),[(0,0),(.12,0),(.165,.27),(.18,.275),(.18,.31),(.155,.31),(.15,.26),(0,.26)],vl(mau,.85)).xong('chau')
def m_nha(w,d,h,mau,cua='#4F7F7C',tang=2,hat=1):  # nhà thô: khối, mái, cửa sổ; mặt tiền quay về +X
    k=Khoi(); R=random.Random(hat); k.hop((-d,0,0),(0,w,h),vl(mau,.95)); k.hop((-d-.1,-.12,h),(.28,w+.12,h+.1),vl('#8E5B44',.9)); k.hop((-.0,0,0),(.03,w,.55),vl('#8D8A7E',.95))
    for t in range(tang):
        z=.0 if t==0 else t*h/tang+.55; n=max(1,int(w/1.7))
        for i in range(n):
            y=(i+.5)*w/n; e=.45; c=2.05 if t==0 and i%2==0 else 1.15; z0=0.02 if c>2 else z+(.95 if t==0 else 0)
            k.hop((-.02,y-e-.07,z0-.06),(.05,y+e+.07,z0+c+.07),vl('#D8C7A8',.9)); k.hop((0,y-e,z0),(.065,y+e,z0+c),vl(cua,.6))
            for q in range(1,4): k.hop((.06,y-e,z0+c*q/4-.012),(.08,y+e,z0+c*q/4+.012),vl('#3C6462',.7))
        if t: k.hop((0,.2,t*h/tang+.1),(.55,w-.2,t*h/tang+.2),vl('#B9A88C',.9)); [k.hop((.5,.2+j*(w-.4)/14-.01,t*h/tang+.2),(.53,.2+j*(w-.4)/14+.01,t*h/tang+.95),vl('#3E6B69',.6)) for j in range(15)]; k.hop((.48,.2,t*h/tang+.95),(.55,w-.2,t*h/tang+1.0),vl('#3E6B69',.6))
    return k.xong('nha')
# --- từng mảnh --------------------------------------------------------------------------------------------------
def _nen(H):
    k=Khoi(); k.tam(((-9,-9,0),(9,-9,0),(9,34,0),(-9,34,0)),vl('#A08A7E',.62,anh='gach',co=4.0)); _dat(H,'nen',k.xong('nen'))
def _quan(H):
    go,god,inox=vl('#8A5D3B',.8),vl('#5E3D29',.85),vl('#C9CBCD',.28,1); k=Khoi()
    k.hop((-5.2,.7,0),(-5.05,4.3,3),vl('#D8A44E',.95)); k.hop((-5.1,4.2,0),(-3.0,4.32,2.9),vl('#D9A753',.95)); k.hop((-5.1,.6,0),(-3.2,.72,2.9),vl('#C99848',.95))
    for y in(.75,4.2): k.hop((-1.33,y-.06,0),(-1.21,y+.06,2.25),god)
    k.hop((-1.36,.4,2.2),(-1.2,4.6,2.33),god); k.hop((-3.3,.75,0),(-2.95,3.9,.95),go); k.hop((-3.38,.7,.95),(-2.86,3.95,1.0),god)      # quầy
    for i in range(3): k.hop((-5.05,.9,1.25+i*.45),(-4.7,4.1,1.29+i*.45),go)
    R=random.Random(2)
    for i in range(3):
        for j in range(9): k.thanh((-4.85,1.1+j*.34,1.29+i*.45),(-4.85,1.1+j*.34,1.29+i*.45+R.uniform(.14,.27)),.07,vl(R.choice(('#D9792B','#E9D9B4','#9FB7A5','#B7462E')),.3),n=12)
    k.hop((-2.15,1.5,.58),(-1.35,3.1,.62),inox)
    for x in(-2.08,-1.42):
        for y in(1.57,3.03): k.thanh((x,y,0),(x,y,.58),.018,inox)
    k.tien((-1.85,2.75,.62),[(0,0),(.12,0),(.135,.03),(.125,.13),(.06,.19),(.03,.2),(0,.215)],inox); k.thanh((-1.75,2.75,.68),(-1.6,2.75,.79),.02,inox,r2=.012); k.thanh((-1.95,2.75,.80),(-1.95,2.75,.93),.008,god); k.thanh((-1.75,2.75,.80),(-1.75,2.75,.93),.008,god); k.thanh((-1.96,2.75,.93),(-1.74,2.75,.93),.012,god)
    for x,y in((-1.5,2.5),(-1.55,1.75)): k.tien((x,y,.62),[(0,.004),(.028,0),(.036,.12),(.033,.12),(.026,.01),(0,.01)],vl('#D8812C',.12),n=16)
    _dat(H,'quan',k.xong('quan'),bo=.006)
    k=Khoi(); k.luoi(lambda u,v:(-5.3+u*4.35,.2+v*4.7,3.0-u*.72+.026*math.sin(v*4.7/.11*math.tau/1.4)),6,190,vl('#A9633F',.55,.35)); _dat(H,'quan',k.xong('mai'))
    k=Khoi(); a,b=(-1.17,1.45),(-1.17,2.55); k.hop((-1.2,1.43,1.60),(-1.175,2.57,2.12),vl('#E9DCC2',.8)); k.tam(((-1.17,1.45,1.62),(-1.17,2.55,1.62),(-1.17,2.55,2.10),(-1.17,1.45,2.10)),vl(anh='trada',uv=True,nham=.8)); _dat(H,'quan',k.xong('bang'))
    # mâm nhôm để riêng: diễn viên sẽ cầm, lăn và trượt trên nó
    H.mam=_dat(H,'quan',Khoi().tien((0,0,0),[(0,.004),(.24,.004),(.262,.03),(.275,.03),(.275,.026),(.265,.024),(.245,0),(0,0)],vl('#D5D6D6',.3,1),n=48).xong('mam'),(MOC['mam'][0]-.25,MOC['mam'][1],.622))
    for x,y in((-2.45,1.95),(-1.05,1.25)): _dat(H,'quan',_chung('ghe_xanh',lambda:m_ghe('#5A5FC4')),(x,y,0),.2)
def _ghe(H):
    H.ghe=[_dat(H,'ghe_do',_chung('ghe',lambda:m_ghe('#D5262C')),(XC,y,0),.04*i,bo=.004) for i,y in enumerate(GHE)]; _dat(H,'ghe_do',_chung('ghe',None),(MOC['ghe_de'][0],MOC['ghe_de'][1],0),.3)
def _phan(H):       # mảng tường sơn xanh cũ, phấn trắng nổi rõ
    k=Khoi(); k.hop((3.0,-3.2,0),(3.3,4.1,3.3),vl('#E3B765',.95)); k.hop((2.985,-3.2,0),(3.0,4.1,1.55),vl('#2F6B66',.9)); k.hop((2.9,-3.3,3.3),(3.4,4.2,3.42),vl('#B9A88C',.9))
    k.tam(((2.978,3.5,.35),(2.978,1.1,.35),(2.978,1.1,1.55),(2.978,3.5,1.55)),vl(anh='phan',uv=True,alpha=True,nham=1)); _dat(H,'tuong_phan',k.xong('tuongphan'))
def _tranh(H):
    k=Khoi(); k.hop((3.0,4.9,0),(3.3,11.5,3.9),vl('#D9C3A6',.95)); k.hop((2.9,4.8,3.9),(3.4,11.6,4.03),vl('#B9A88C',.9)); k.tam(((2.99,11.4,.25),(2.99,5.0,.25),(2.99,5.0,3.45),(2.99,11.4,3.45)),vl(anh='tranh',uv=True,nham=.85)); _dat(H,'tuong_tranh',k.xong('tuongtranh'))
def _cot(H):
    k=Khoi(); b=vl('#9A948A',.95); k.thanh((2.62,4.5,0),(2.62,4.5,6.6),.13,b,n=20,r2=.09); s=vl('#7C8285',.6)
    k.hop((1.9,4.44,5.75),(3.3,4.56,5.87),s); k.hop((2.1,4.44,5.25),(3.1,4.56,5.37),s); k.hop((2.35,4.18,3.0),(2.75,4.4,3.5),vl('#B7B6AE',.7)); k.hop((2.42,4.2,3.75),(2.68,4.4,4.05),vl('#A9A9A2',.7)); _dat(H,'cot_dien',k.xong('cot'))
def _day(H):
    c=bpy.data.curves.new('day','CURVE'); c.dimensions='3D'; c.bevel_depth=.011; c.bevel_resolution=1; R=random.Random(4)
    for i in range(22):
        a=Vector((2.62+R.uniform(-.6,.6),4.5,5.2+R.uniform(0,.65))); b=Vector(R.choice(((-3.0,6.5,5.3),(-3.0,11,5.6),(3.3,14,5.2),(-3.2,16,5.0),(-5,-3,5.4),(3.2,-5,5.6),(2.4,22,5.4))))+Vector((R.uniform(-.2,.2),R.uniform(-.8,.8),R.uniform(-.3,.3))); v=R.uniform(.25,.8); s=c.splines.new('POLY'); s.points.add(12)
        for j,p in enumerate(s.points): t=j/12; q=a.lerp(b,t); p.co=(q.x,q.y,q.z-v*4*t*(1-t),1)
    c.materials.append(vl('#26222A',.6)); o=bpy.data.objects.new('day',c); H.manh['day_dien'].objects.link(o)
def _doc(H):
    d=DOC; w=d['rong']/2; go=vl('#C08A52',.55); g2=vl('#8E5E38',.8); k=Khoi(); n=22
    k.luoi(lambda u,v:(XC-w+u*2*w,d['y0']+v*(d['y1']-d['y0']),_congdoc(v)+.004),1,n,go); k.hop((XC-w,d['y1'],d['cao']-.04),(XC+w,d['y1']+d['chieu'],d['cao']+.002),go)
    for x in(XC-w,XC+w):      # hai má dốc
        for i in range(n): a,b=i/n,(i+1)/n; ya,yb=d['y0']+a*(d['y1']-d['y0']),d['y0']+b*(d['y1']-d['y0']); k.tam(((x,ya,0),(x,yb,0),(x,yb,_congdoc(b)),(x,ya,_congdoc(a))),g2)
        for q in(0,.55): k.hop((x-.02,d['y1']+q,0),(x+.02,d['y1']+q+.1,d['cao']),g2)
        k.hop((x-.02,d['y1'],d['cao']-.14),(x+.02,d['y1']+d['chieu'],d['cao']-.04),g2)
    k.thanh((XC-w,d['y1'],d['cao']+.012),(XC+w,d['y1'],d['cao']+.012),.022,vl('#B9BBBD',.3,1),n=14); _dat(H,'doc_van',k.xong('doc'))
def _bat(H):
    b=BAT; w=b['rong']/2; k=Khoi(); go=vl('#C9965C',.6); k.tam(((XC-w,b['y1'],.005),(XC-w,b['y0'],b['cao']),(XC+w,b['y0'],b['cao']),(XC+w,b['y1'],.005)),go); L=b['y1']-b['y0']
    k.hop((XC-w,b['y0'],b['cao']-.03),(XC+w,b['y0']+.02,b['cao']),go)
    for i in range(2):          # kê bằng gạch ống
        for x in(-.32,.32): k.hop((XC+x-.11,b['y0']+.06,i*.13),(XC+x+.11,b['y0']+.25,i*.13+.12),vl('#B9553A',.9))
    _dat(H,'van_bat',k.xong('bat'))
def _thung(H):
    M=[_chung('th1',lambda:m_thung(.62,.45,.42)),_chung('th2',lambda:m_thung(.5,.5,.5,'#A97A48',True)),_chung('th3',lambda:m_thung(.42,.34,.3,'#C79A64'))]
    H.thung=[_dat(H,'thung',M[i],(XC+x,-1.35+y,z),r) for i,x,y,z,r in((0,-.62,.2,0,.12),(1,0,.05,0,-.2),(0,.66,.15,0,.3),(1,-.35,-.5,0,.5),(0,.35,-.5,0,-.1),(2,-.55,.15,.42,.4),(0,.1,-.3,.5,.2),(2,.65,.1,.42,-.3),(2,.05,-.25,.92,.7),(2,-1.05,-.2,0,.2),(2,1.1,-.3,0,.9))]
def _studio(H):
    t=vl('#E0B878',.95); x0,x1,y0,y1=-6.4,-3.0,6.6,11.2; k=Khoi(); kem=vl('#CDB892',.9)
    k.hop((x0,y0,0),(x1,y1,2.75),t); k.hop((x0,y0-.1,2.75),(x1+.75,y1+.1,2.93),kem); k.hop((x0,y0,2.93),(x0+.15,y1,5.5),t); k.hop((x0,y1-.15,2.93),(x1,y1,5.5),t)
    for y in(y0,8.2,9.8): k.hop((x1-.16,y,2.93),(x1,y+.14,5.5),t)
    k.hop((x1-.16,y0,4.95),(x1,y1,5.5),t); k.hop((x0,y0,4.95),(x1,y0+.15,5.5),t); k.hop((x0-.2,y0-.35,5.5),(x1+.55,y1+.2,5.62),vl('#8E5B44',.9)); k.hop((x0,y0,2.93),(x1,y0+.12,3.4),t)
    k.hop((x1,9.4,0),(x1+.05,10.6,2.15),vl('#3F7F80',.6)); k.hop((x1-.04,7.0,1.2),(x1+.05,8.0,2.1),vl('#3F7F80',.6))
    for j in range(24): y=y0+j*(y1-y0)/23; k.hop((x1+.68,y-.011,2.93),(x1+.70,y+.011,3.8),vl('#3E6B69',.6))
    k.hop((x1+.66,y0,3.8),(x1+.73,y1,3.86),vl('#3E6B69',.6))
    # phòng thu: vách mút, bàn trộn, loa màng tím
    k.hop((x0+.15,y0+.15,2.94),(x0+.22,y1-.15,4.95),vl('#4A3350',.95)); k.hop((x0+.5,7.4,2.93),(x0+1.2,9.8,3.65),vl('#6B4630',.7)); k.hop((x0+.45,8.0,3.75),(x0+.5,9.2,4.35),vl('#6FD3E8',.4,sang=1.6))
    for y in(7.5,9.35): k.hop((x0+.5,y,3.68),(x0+.85,y+.38,4.3),vl('#8A5D3B',.7)); k.thanh((x0+.85,y+.19,3.86),(x0+.87,y+.19,3.86),.14,vl('#8B5BD6',.5),n=20)
    k.hop((x0+.24,7.0,4.6),(x0+.27,8.4,4.64),vl('#FF4FB0',.4,sang=9)); k.hop((x0+.24,9.0,4.6),(x0+.27,10.4,4.64),vl('#38E0D0',.4,sang=7)); _dat(H,'phong_thu',k.xong('phongthu'))
    k=Khoi(); b=(x1+.005,6.9,8.9); k.hop((x1,6.95,5.0),(x1+.03,8.95,5.45),vl('#E9DCC2',.8)); k.tam(((x1+.035,6.97,5.02),(x1+.035,8.93,5.02),(x1+.035,8.93,5.43),(x1+.035,6.97,5.43)),vl(anh='hemmui',uv=True,nham=.8)); _dat(H,'phong_thu',k.xong('banghem'))
    k=Khoi(); n=13
    for i in range(n): k.hop((-4.1,4.55+i*.16,0),(-3.05,4.55+(i+1)*.16+.01,(i+1)*2.75/n),vl('#C9B48F',.95))      # cầu thang lên phòng thu
    for i in range(0,n,2): k.thanh((-3.1,4.63+i*.16,(i+1)*2.75/n),(-3.1,4.63+i*.16,(i+1)*2.75/n+.85),.013,vl('#3E6B69',.6))
    k.thanh((-3.1,4.6,1.05),(-3.1,4.6+n*.16,2.75+.85),.02,vl('#3E6B69',.6)); _dat(H,'phong_thu',k.xong('thang'))
def _daynha(H):
    for x,y,xo,a in((-3.2,11.6,0,(4.2,3,5.2,'#9FB0C4','#5B7FA0',2,3)),(-3.6,16.2,-.06,(4.5,3,4.4,'#E2C08A','#4F7F7C',2,5)),(-3.0,21,-.25,(5,3,5.6,'#C98E86','#5B7F6C',2,8))): _dat(H,'day_nha',m_nha(*a),(x,y,0),xo)
    for x,y,xo,a in((3.1,16.2,0,(4.4,3,3.4,'#E8C06A','#4F7F7C',1,2)),(3.3,21.0,.05,(4.6,3,5.4,'#8FBFAE','#8A5D3B',2,4)),(3.0,26.6,.3,(5.4,3,4.6,'#E6D3B0','#5B7FA0',2,6))): _dat(H,'day_nha',m_nha(*a),(x,y,0),math.pi+xo)
    _dat(H,'day_nha',m_nha(7,3,5.0,'#E9CFA6','#4F7F7C',2,9),(-3.4,28.5,0),-math.pi/2)
    k=Khoi(); k.tien((4.6,17.8,5.4),[(0,0),(.6,0),(.6,1.1),(.45,1.25),(0,1.3)],vl('#C9CBCD',.3,1)); _dat(H,'day_nha',k.xong('bon'))
def _cay(H):
    T=[_chung('tan%d'%i,lambda i=i:m_tan(i,330,.62,.19,*(('#4F7A34','#7FA045') if i<2 else ('#3F6E3A','#6C9A48')))) for i in range(3)]; hoa=_chung('hoa',lambda:m_tan(9,300,.6,.13,'#D94F8E','#F08AB4')); R=random.Random(6)
    def cum(x,y,z,n,r,co,L=T):
        for i in range(n): _dat(H,'cay',R.choice(L),(x+R.uniform(-r,r),y+R.uniform(-r,r),z+R.uniform(-r,r)*.6),R.random()*6.28,co*R.uniform(.8,1.15))
    cum(-2.6,10.8,4.3,5,.7,.9); cum(2.9,14.6,3.6,6,.8,1.0,[hoa]); cum(-3.6,15.6,4.6,6,1,1.1); cum(1.6,27.5,5.0,7,1.6,1.7); cum(-2.3,3.6,5.5,7,.75,.9); cum(-.9,8.6,6.6,5,.8,.9)
    k=Khoi(); g=vl('#6B4A35',.9); k.thanh((3.4,14.6,0),(2.9,14.6,3.4),.07,g); k.thanh((-3.4,15.4,0),(-3.6,15.6,4.4),.1,g); k.thanh((1.6,27.5,0),(1.6,27.5,4.6),.16,g); k.thanh((-5.4,3.2,2.0),(-3.4,3.5,5.3),.1,g); k.thanh((-3.4,3.5,5.3),(-1.9,3.7,5.7),.04,g); k.thanh((-3.4,3.5,5.3),(-.8,8.6,6.5),.05,g); _dat(H,'cay',k.xong('than'))
    for x,y,co in((-1.0,4.75,1.15),(-2.6,9.0,1.0),(-2.55,11.1,1.2),(-2.7,13.2,1),(2.65,12.2,1.1),(2.7,13.3,.9),(2.6,-1.9,1.35),(-2.75,19,1.1)): _dat(H,'cay',_chung('chau',m_chau),(x,y,0),0,co); _dat(H,'cay',R.choice(T),(x,y,.62*co),R.random()*6,.62*co); _dat(H,'cay',R.choice(T),(x+.05,y,.95*co),R.random()*6,.5*co)
F=dict(nen=_nen,quan=_quan,ghe_do=_ghe,tuong_phan=_phan,tuong_tranh=_tranh,cot_dien=_cot,day_dien=_day,doc_van=_doc,van_bat=_bat,thung=_thung,phong_thu=_studio,day_nha=_daynha,cay=_cay)
# --- ánh sáng -----------------------------------------------------------------------------------------------------
def _troi(H,gio):
    W=bpy.data.worlds.new('troi'); H.canh.world=W; W.use_nodes=True; N,L=W.node_tree.nodes,W.node_tree.links; b=N['Background']; t=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); r=N.new('ShaderNodeValToRGB'); L.new(t.outputs['Generated'],s.inputs[0]); L.new(s.outputs[2],r.inputs[0]); L.new(r.outputs[0],b.inputs[0])
    D,m=(((0,'#FFD08A'),(.14,'#FFC79A'),(.36,'#E3B4DA'),(1,'#6C9BE4')),1.15) if gio=='chieu' else (((0,'#7A4E93'),(.12,'#4B3A88'),(.45,'#262862'),(1,'#15183E')),.55)
    e=r.color_ramp.elements
    while len(e)<4: e.new(.5)
    for q,(p,c) in zip(e,D): q.position=p; q.color=lin(c)
    # máy quay thấy trời sáng hơn phần trời rọi xuống cảnh, để bóng râm còn sâu
    p=N.new('ShaderNodeLightPath'); q=N.new('ShaderNodeMapRange'); q.inputs[3].default_value=m*.62; q.inputs[4].default_value=m*1.25; L.new(p.outputs['Is Camera Ray'],q.inputs[0]); L.new(q.outputs[0],b.inputs[1])
def _den(H,kieu,suc,mau,vt,nhin=None,co=.2,rong=None):
    l=bpy.data.lights.new('den',kieu); l.energy=suc; l.color=lin(mau)[:3]; o=bpy.data.objects.new('den',l); H.den.objects.link(o); o.location=vt
    if kieu=='SUN': l.angle=co
    elif kieu=='AREA': l.shape='RECTANGLE'; l.size,l.size_y=rong or (co,co)
    else: l.shadow_soft_size=co
    if nhin: o.rotation_euler=(Vector(nhin)-Vector(vt)).to_track_quat('-Z','Y').to_euler()
    return o
NANG=(-.2,1.0,.85)       # hướng tới mặt trời: cuối hẻm, chếch trái
def _sang(H,gio):
    _troi(H,gio)
    if gio=='chieu': _den(H,'SUN',11,'#FFB870',tuple(10*v for v in NANG),(0,0,0),co=.012)
    else:                 # tối đa 6 đèn
        _den(H,'SUN',.22,'#8FA6FF',(6,-8,12),(0,6,0),co=.05); _den(H,'POINT',75,'#FFB45E',(-2.0,2.3,2.2),co=.08); _den(H,'AREA',190,'#FF4FB0',(-3.15,8.2,4.3),(1.5,6.5,0),rong=(2.6,1.2))
        _den(H,'SPOT',620,'#FFC27A',(2.3,12.5,4.6),(1.2,9.5,0),co=.1).data.spot_size=2.2; _den(H,'SPOT',420,'#FFC27A',(2.35,4.1,5.0),(1.0,1.6,0),co=.1).data.spot_size=2.0; _den(H,'POINT',160,'#FFB45E',(-1.6,18,3.0),co=.2)
# --- máy quay dọc 9:16 ---------------------------------------------------------------------------------------------
MAY=dict(        # tên: (đứng ở, nhìn vào, tiêu cự, ghi chú)
    toan_chieu=((.62,-1.15,1.72),(-.05,6.5,1.95),23,'mở đầu và chuyển cảnh: cả hẻm'),
    dat_bay=((XC-.35,.55,.16),(XC,6.2,1.15),20,'sát đất, vật bay ngay trên ống kính'),
    tren_ghe=((XC-.1,2.0,4.1),(XC,2.86,0),30,'từ trên xuống, nằm giữa ba ghế'),
    ghe_de=((.55,1.35,.95),(2.3,2.75,.80),42,'trung, đứa ngồi ghế cạnh tường phấn'),
    vach_phan=((2.05,1.75,.95),(2.98,2.45,.98),50,'cận tay vạch phấn'),
    ve_dat=((1.35,.75,1.0),(1.98,1.85,0),40,'cận đất, tay vẽ phấn'),
    cot_trau=((.55,.9,1.15),(2.3,4.6,1.05),38,'đứa núp sau cột, tường tranh sau lưng'),
    dinh_doc=((XC-.15,11.7,2.25),(XC,4.0,.2),24,'sau lưng, từ đỉnh dốc nhìn xuống'),
    ngang_bay=((-1.0,3.1,.62),(3.0,2.95,1.05),20,'máy ngang đường bay, chạy theo trục Y'),
    quan_tra=((.75,.25,1.15),(-1.85,2.55,.85),35,'bàn trà, ly về vòng nước'))
def may(H,ten):
    vt,nhin,f,_=MAY[ten]; o=H.may.get(ten)
    if not o:
        c=bpy.data.cameras.new(ten); c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=f; c.clip_start=.03; c.clip_end=200; o=bpy.data.objects.new(ten,c); H.canh.collection.objects.link(o); o.location=vt; o.rotation_euler=(Vector(nhin)-Vector(vt)).to_track_quat('-Z','Y').to_euler(); H.may[ten]=o
    H.canh.camera=o; return o
def dat_dung(w=720,h=1280,mau=24,nhan=2):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=w,h; r.resolution_percentage=100; r.threads_mode='FIXED'; r.threads=nhan; r.use_persistent_data=True; y=s.cycles; y.samples=mau; y.use_adaptive_sampling=True; y.adaptive_threshold=.04; y.use_denoising=True; y.denoiser='OPENIMAGEDENOISE'; y.max_bounces=4; y.diffuse_bounces=2; y.glossy_bounces=2; y.transmission_bounces=2; y.transparent_max_bounces=6; y.sample_clamp_indirect=3; y.caustics_reflective=y.caustics_refractive=False; y.use_light_tree=True
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; r.image_settings.file_format='PNG'
def dung(gio='chieu',manh=None):
    assert gio in('chieu','dem'); manh=list(MANH if manh is None else manh); sai=set(manh)-set(MANH); assert not sai,'không có mảnh: %s'%sai
    if not os.path.exists(TX+'gach.png'): import tx_hem; tx_hem.ve()
    _vl.clear(); _kho.clear(); H=Hem(); H.canh=bpy.context.scene; H.gio=gio; H.manh={}; H.may={}; H.moc={k:Vector(v) for k,v in MOC.items()}; H.cao=cao; H.den=bpy.data.collections.new('den'); H.canh.collection.children.link(H.den)
    for t in manh: c=bpy.data.collections.new(t); H.canh.collection.children.link(c); H.manh[t]=c; F[t](H)
    _sang(H,gio); H.canh.view_settings.exposure=.25 if gio=='chieu' else .9
    for t in MAY: may(H,t)
    may(H,'toan_chieu'); return H
