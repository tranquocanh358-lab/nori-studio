"""Đồ rời của sân, mỗi thứ một hàm trả về vật gốc (kéo gốc là cả món đi theo).
mam(ban='sach'|'tray'), khoi(), phich(), o_cam(), quay_tra(), giay(mau), den_roi(tu,toi), bia(k)"""
import bpy,bmesh,math,os,random
from mathutils import Vector,Matrix,noise
from van import V,lin,xong,hop,tron_xoay
import van,san as S,tap2 as T
g_=lambda k:bpy.data.materials.get(k)
def _co(ten,ham): return g_(ten)or ham(ten)
# ----- mâm nhôm bà Rùa: vành cuốn, vết móp thật trên lưới, vòng tiện đồng tâm
def _vl_mam(ten,tray):
    v=V(ten);o=v.toado('Object');q=v.n('SeparateXYZ',{0:o}).outputs;r=v.toan('SQRT',v.toan('ADD',v.toan('MULTIPLY',q[0],q[0]),v.toan('MULTIPLY',q[1],q[1])));k=v.on(9,8,o,.7);vong=v.on(1,3,v.n('CombineXYZ',{0:v.toan('MULTIPLY',r,150.)}).outputs[0]);x=v.dai(v.on(4,10,v.toado('Object',(3,46,3)),.72),.56,.62)
    c=v.tron(v.dai(k,.4,.7,0,.55),lin('#d3d6da'),lin('#8e9298'));nh=v.toan('ADD',v.dai(k,.3,.7,.2,.38),v.toan('MULTIPLY',x,.18 if tray else .04))
    if tray:c=v.tron(v.toan('MULTIPLY',x,.85),c,lin('#f4f6f8'));c=v.tron(v.dai(v.toan('ADD',v.toan('MULTIPLY',v.on(5,8,o,.7),.6),v.toan('MULTIPLY',r,1.6)),.56,.72,0,.85),c,lin('#33241f'));c=v.tron(v.dai(r,.24,.27,0,.35),c,lin('#b4683a'))
    return v.dat(Base_Color=c,Metallic=.95,Roughness=nh,Normal=v.bump(v.toan('ADD',v.toan('MULTIPLY',vong,.12),v.toan('MULTIPLY',x,-.6 if tray else -.15)),.3,.002))
def mam(ban='sach'):
    """bán kính 0,275 m, đáy ở z=0, tâm ở gốc. 'tray': móp sâu, xước sáng, ám khói"""
    t=ban=='tray';o=tron_xoay('mam-'+ban,[(.001,.004),(.08,.004),(.16,.004),(.20,.004),(.225,.0045),(.240,.008),(.252,.018),(.262,.028),(.270,.0315),(.2755,.030),(.2765,.0265),(.273,.0245),(.266,.0255),(.255,.016),(.243,.004),(.228,.0005),(.16,0),(.08,0),(.001,0)],_co('nhom-'+ban,lambda n:_vl_mam(n,t)),128,'z')
    R=random.Random(5);M=[(R.uniform(0,6.28),R.uniform(.12,.27),R.uniform(.03,.06),R.uniform(-.004,.003))for _ in range(9)]
    if t:M+=[(R.uniform(0,6.28),R.uniform(.16,.275),R.uniform(.035,.075),R.uniform(-.026,-.012))for _ in range(8)]
    for p in o.data.vertices:
        for a,r,w,s in M:d=math.hypot(p.co.x-r*math.cos(a),p.co.y-r*math.sin(a));p.co.z+=s*math.exp(-(d/w)**2)
        if t:p.co.z+=.007*math.cos(2*math.atan2(p.co.y,p.co.x))*(math.hypot(p.co.x,p.co.y)/.275)**3
    return o
def khoi(cao=.75,rong=.34):
    """khói mỏng cho mâm trầy: ba tấm chéo nhau, độ mờ bằng nhiễu; khoi_luc(t) cho khói bay lên"""
    v=V('khoi');tc=v.n('TexCoord').outputs['UV'];mp=v.n('Mapping',{'Vector':tc,'Scale':(2.2,1.5,1)});q=v.n('SeparateXYZ',{0:tc}).outputs;k=v.on(1.6,6,mp.outputs[0],.6)
    ngang=v.toan('SINE',v.toan('MULTIPLY',q[0],math.pi));a=v.toan('MULTIPLY',v.toan('MULTIPLY',v.dai(k,.46,.74),v.toan('POWER',ngang,2.)),v.toan('MULTIPLY',v.dai(q[1],0,.1),v.dai(q[1],.35,1,1,0)));v.dat(Base_Color=lin('#dfe4ee'),Alpha=v.toan('MULTIPLY',a,.42),Roughness=1.);g=S.nhom('khoi')
    for i in range(3):a=i*math.pi/3;x,y=math.cos(a)*rong/2,math.sin(a)*rong/2;o=S.tam('khoi',[(-x,-y,.03),(x,y,.03),(x*1.25,y*1.25,cao),(-x*1.25,-y*1.25,cao)],v.m);o.parent=g;o.visible_shadow=False
    return g
def khoi_luc(t,khung=None):
    for n in bpy.data.materials['khoi'].node_tree.nodes:
        if n.type=='MAPPING':
            i=n.inputs['Location'];i.default_value=(.05*math.sin(t*2),-t*.55,t*.12)
            if khung is not None:i.keyframe_insert('default_value',frame=khung)
# ----- phích và ổ cắm
def _den():return _co('cao-su-den',lambda n:S.vl_nhua(n,'#17161c',.5,.4))
def phich(day=()):
    """phích hai chân tròn, chân hướng +x. day: các điểm (hệ toạ độ thế giới) dây chạy tới"""
    m=_den();th=bpy.data.materials['thep-ong'];g=S.nhom('phich');q=S.vat(tron_xoay('phich',[(.001,-.026),(.017,-.026),(.0205,-.022),(.0205,-.004),(.0185,.002),(.0185,.012),(.0145,.026),(.010,.034),(.0085,.036),(.0085,.040),(.0072,.042),(.0072,.046),(.0085,.048),(.0085,.052),(.0072,.054),(.0072,.058),(.0082,.060),(.0082,.064),(.0060,.067),(.0045,.078)],m,40,'z'),(0,0,.021),(0,-90,0),cha=g)
    for y in(-.0095,.0095):S.vat(tron_xoay('chan',[(.0024,0),(.0024,.019),(.0020,.0215),(.001,.022)],th,16,'z'),(.026,y,.021),(0,90,0),cha=g);S.vat(tron_xoay('chan',[(.0032,0),(.0032,.004)],m,16,'z'),(.026,y,.021),(0,90,0),cha=g)
    for i in range(7):S.vat(S.hop('gan',.0012,.030,.003,m,.0004),(-.004-i*.0032,0,.041-i*.0006),cha=g)
    if day:S.ong('day-phich',_tron(day),.0058,m)
    return g
def _tron(P,n=10):
    P=[Vector(p)for p in P];P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];Q=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3];Q+=[.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)for u in(j/n for j in range(n))]
    return[tuple(q)for q in Q+[P[-2]]]
def o_cam(day=()):
    """ổ kéo ba lỗ, vỏ nhựa ngả vàng, công tắc đỏ, băng keo vá; mặt ổ ngửa lên, hơi nghiêng"""
    vo=_co('o-cam',lambda n:S.vl_nhua(n,'#e2d8c0',.42,.7));m=_den();dn=_co('cong-tac',lambda n:S.vl_nhua(n,'#d3202c',.3));kv=_co('keo-va',lambda n:S.vl_nhua(n,'#2f3a8c',.35));g=S.nhom('o-cam');S.vat(S.hop('o',.235,.066,.036,vo,.007),(0,0,.018),cha=g);S.vat(S.hop('o',.225,.056,.006,vo,.0025),(0,0,.0375),cha=g)
    for i in range(3):
        x=-.068+i*.055;S.vat(tron_xoay('lo',[(.0212,.0400),(.0212,.0430),(.0196,.0434),(.0190,.0410),(.001,.0408)],vo,36,'z'),(x,0,0),cha=g)
        for y in(-.0095,.0095):S.vat(tron_xoay('lo',[(.0036,.0408),(.0035,.0413),(.001,.0413)],m,16,'z'),(x,y,0),cha=g)
    S.vat(S.hop('ct',.019,.030,.012,dn,.003),(.090,0,.042),(0,9,0),cha=g);S.vat(S.hop('ct',.025,.037,.004,m,.001),(.090,0,.0405),cha=g);S.vat(S.hop('va',.030,.0672,.0372,kv,.007),(-.100,0,.0182),cha=g)
    for x in(-.108,.108):S.vat(tron_xoay('vit',[(.004,.0402),(.003,.0412),(.001,.0412)],bpy.data.materials['thep-ong'],14,'z'),(x,.018,0),cha=g)
    if day:S.ong('day-o-cam',_tron(day),.0062,m)
    return g
# ----- giày treo
def giay(m,trang,nhan):
    """giày cổ cao cỡ 0,3 m, mũi về +x, đế ở z=0; gốc ở giữa đế"""
    g=S.nhom('giay');n=48
    def vien(xg,xm,w,eo=.12,z=0):
        P=[]
        for i in range(n):
            a=i/n*math.tau;c,s=math.cos(a),math.sin(a);u=(c+1)/2;x=xg+(xm-xg)*u;b=w*(1-eo*math.exp(-((u-.42)/.17)**2))*(.86+.20*u-.05*u*u);P.append((x,b*math.copysign(abs(s)**.72,s)+.006*math.sin(u*3),z))
        return P
    def khoi_(ten,H,m,day_=True,tren=False):
        bm=bmesh.new();A=[[bm.verts.new(p)for p in h]for h in H]
        for P,Q in zip(A,A[1:]):
            for i in range(n):f=bm.faces.new((P[i],P[(i+1)%n],Q[(i+1)%n],Q[i]));f.smooth=True
        if day_:bm.faces.new(A[0][::-1])
        if tren:bm.faces.new(A[-1])
        o=xong(ten,bm,m);o.parent=g;return o
    khoi_('de',[vien(-.146,.156,.050,z=0),vien(-.151,.163,.053,z=.004),vien(-.152,.164,.054,z=.030),vien(-.149,.160,.052,z=.034)],trang,True,True);khoi_('soc',[vien(-.1535,.1655,.0552,z=.020),vien(-.1535,.1655,.0552,z=.0245)],nhan,False)
    M=[(.034,-.146,.155,.049),(.048,-.146,.152,.049),(.062,-.144,.140,.0475),(.076,-.142,.114,.046),(.090,-.140,.082,.0445),(.106,-.138,.054,.043),(.124,-.136,.030,.0415),(.142,-.135,.012,.041),(.160,-.136,.000,.0415),(.174,-.138,-.004,.0425),(.179,-.136,-.007,.041),(.176,-.131,-.012,.037),(.150,-.128,-.008,.035),(.09,-.12,.02,.03)]
    khoi_('mu-giay',[vien(a,b,w,.10,z)for z,a,b,w in M],m)
    P=[]                                            # mũi cao su trắng ôm đầu giày
    for z,a,b,w in M[:3]+[(.068,-.143,.129,.0468)]:q=vien(a,b,w,.10,z);P.append([(x*1.012+.001,y*1.03,z+.0008)for x,y,_ in q if x>.088])
    bm=bmesh.new();L=min(map(len,P));A=[]
    for h in P:h=sorted(h,key=lambda p:math.atan2(p[1],p[0]-.05));A.append([bm.verts.new(h[int(i*(len(h)-1)/(L-1))])for i in range(L)])
    for a,b in zip(A,A[1:]):
        for i in range(L-1):f=bm.faces.new((a[i],a[i+1],b[i+1],b[i]));f.smooth=True
    xong('mui',bm,trang).parent=g
    S.vat(S.hop('luoi-ga',.012,.058,.105,m,.005),(.000,0,.150),(0,-26,0),cha=g);S.vat(S.hop('got',.008,.030,.085,nhan,.003),(-.139,0,.115),(0,-3,0),cha=g);S.vat(tron_xoay('tem',[(.001,.0035),(.015,.003),(.0165,0)],trang,28,'z'),(-.085,-.0445,.135),(90,0,0),cha=g);S.vat(tron_xoay('tem',[(.001,.0035),(.015,.003),(.0165,0)],trang,28,'z'),(-.085,.0445,.135),(-90,0,0),cha=g)
    for i,(x,z)in enumerate(((.116,.080),(.092,.092),(.068,.106),(.046,.121),(.027,.138),(.012,.155))):       # dây buộc đan chéo và khoen
        w=.021+.0016*i
        for s in(-1,1):S.ong('day-buoc',[(x+.006,s*w,z-.004),(x+.004,s*w*.5,z+.004),(x-.004,-s*w*.4,z+.009),(x-.016,-s*(w+.001),z+.008)],.0030,trang).parent=g;S.vat(tron_xoay('khoen',[(.0045,0),(.0040,.0016),(.0022,.0016)],bpy.data.materials['thep-ong'],14,'z'),(x+.007,s*(w+.002),z-.005),(s*-38,38,0),cha=g)
    return g
# ----- đèn chiếu sân khấu
def den_roi(tu,toi,mau_kinh):
    den=bpy.data.materials['nhua-den'];th=bpy.data.materials['thep-ong'];g=S.nhom('den-roi',tu);g.rotation_euler=(Vector(toi)-Vector(tu)).to_track_quat('Z','Y').to_euler()
    S.vat(tron_xoay('vo',[(.001,-.235),(.060,-.232),(.072,-.222),(.076,-.200),(.080,-.196),(.080,-.188),(.076,-.184),(.076,-.172),(.080,-.168),(.080,-.160),(.076,-.156),(.076,-.144),(.082,-.138),(.094,-.090),(.098,-.02),(.106,-.014),(.106,.004),(.098,.006),(.092,.000)],den,44,'z'),cha=g);S.vat(tron_xoay('kinh',[(.001,-.004),(.05,-.008),(.092,-.018)],mau_kinh,40,'z'),cha=g)
    for a in range(4):                              # bốn lá chắn sáng
        e=S.nhom('la-chan',(0,0,.002),(0,0,a*90));e.parent=g;S.vat(S.hop('la',.150 if a%2 else .125,.100,.003,den,.001),(0,.112,.045),(48,0,0),cha=e);S.vat(S.hop('la',.05,.012,.008,th,.002),(0,.100,.006),cha=e)
    for s in(-1,1):S.vat(S.hop('chac',.006,.024,.20,den,.002),(s*.106,.075,-.09),(52,0,0),cha=g);S.vat(tron_xoay('num',[(.020,0),(.020,.012),(.014,.016),(.001,.016)],th,18,'z'),(s*.109,0,-.09),(0,s*90,0),cha=g)
    S.vat(S.hop('chac',.224,.026,.006,den,.002),(0,.153,-.092),cha=g);S.vat(S.hop('kep',.05,.045,.06,th,.006),(0,.180,-.092),cha=g);S.ong('day-den',[(0,.0,-.235),(0,.05,-.29),(.02,.16,-.24),(.03,.30,-.12)],.006,den).parent=g
    return g
# ----- bìa cứng
def bia(k,x,y,r,z=0):
    """tấm thùng cắt phẳng: gãy theo nếp, góc cong, mép sóng, chữ in mờ"""
    def vl(n):
        v=V(n);A=T._hinh(v,'bia.png')[0];o=v.toado('Object');q=v.on(5,8,o,.7);so=v.toan('SINE',v.toan('MULTIPLY',v.n('SeparateXYZ',{0:o}).outputs[0],700.));return v.dat(Base_Color=v.tron(v.dai(q,.45,.75,0,.4),A,lin('#6a4a34')),Roughness=v.dai(q,.3,.7,.7,.95),Normal=v.bump(v.toan('ADD',v.toan('MULTIPLY',so,.10),q),.3,.0025))
    m=_co('bia-thung',vl);R=random.Random(k+3);w,h=1.30,.95;nx,ny=52,36;P=[];U=[];goc=[R.uniform(.02,.085)for _ in range(4)]
    for i in range(nx+1):
        P.append([]);U.append([]);u=i/nx
        for j in range(ny+1):
            v=j/ny;e=.004*noise.noise((u*9,v*9,k));zz=.006+.004*noise.noise((u*3+k,v*3,1));zz+=.016*max(0,1-abs(u-.25)/.05)+.012*max(0,1-abs(u-.752)/.05)+.008*max(0,1-abs(v-.73)/.05)
            for(a,b),c in zip(((0,0),(1,0),(1,1),(0,1)),goc):d=max(0,1-math.hypot((u-a)*w,(v-b)*h)/.34);zz+=c*d*d
            P[-1].append(((u-.5)*w+e*(1 if u in(0,1)else 0),(v-.5)*h+(.010*noise.noise((u*22,k,3))if j in(0,ny)else 0),zz));U[-1].append(((k%3+u)/3,v))
    o=T.luoi('bia',P,U,m,.0055);keo=_co('keo-giay',lambda n:S.vl_nhua(n,'#e9d9b0',.35,.5))
    S.vat(o,(x,y,z),(0,0,r));q=T.luoi('keo',[[(P[int((.5+a)*nx)][int(j)][0],P[0][int(j)][1],P[int((.5+a)*nx)][int(j)][2]+.0012)for j in range(2,ny-1)]for a in(-.03,0,.03)],[[(0,0)]*(ny-3)]*3,keo);q.parent=o;return o
# ----- quầy trà đá bà Rùa
def _vl_tre(ten,a='#c99a4e',b='#e6c480'):
    v=V(ten);o=v.toado('Object');k=v.on(3,8,v.toado('Object',(4,4,4)),.65);s=v.on(3,8,v.toado('Object',(40,40,2)),.6);c=v.tron(v.dai(s,.3,.7),lin(a),lin(b));c=v.tron(v.dai(k,.55,.75,0,.65),c,lin('#6b4522'));return v.dat(Base_Color=c,Roughness=v.dai(k,.3,.7,.32,.6),Normal=v.bump(s,.25,.002))
def quay_tra(x,y,rong=1.14,sau=.52):
    """bàn tre 0,62 m, ấm nhôm, ly trà có đá, hũ kẹo, phích đá, bảng TRÀ ĐÁ treo cọc; mặt quầy quay về -y. Có chỗ trống giữa bàn cho cái mâm"""
    tre=_co('tre',_vl_tre);tre2=_co('tre-sam',lambda n:_vl_tre(n,'#8a5f2c','#b88a48'));nh=_co('nhom-am',lambda n:_vl_mam(n,False));lat=_co('day-lat',lambda n:S.vl_nhua(n,'#7a5a30',.8,.6));den=bpy.data.materials['nhua-den'];g=S.nhom('quay-tra',(x,y,0));R=random.Random(12);w,d,H=rong/2,sau/2,.62
    def ong_tre(p,q,r,m=tre):
        p,q=Vector(p),Vector(q);L=(q-p).length;pr=[(.001,0),(r*.7,0),(r*.98,.004)];z=R.uniform(.05,.14)
        while z<L-.03:pr+=[(r*.97,z-.010),(r*1.10,z-.003),(r*1.10,z+.002),(r*.93,z+.005),(r*.97,z+.012)];z+=R.uniform(.17,.25)
        o=tron_xoay('tre',pr+[(r*.98,L-.004),(r*.7,L),(r*.62,L-.004),(.001,L-.01)],m,16,'z');o.location=p;o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler();o.parent=g;return o
    def buoc(p,tr='x'):
        for i in range(5):S.ong('lat',[(p[0]+(0 if tr=='z'else(i-2)*.007)+.030*math.cos(a)*(tr=='z'),p[1]+.030*math.sin(a),p[2]+(.030*math.cos(a)if tr!='z'else(i-2)*.007))for a in(k/12*math.tau for k in range(12))],.0038,lat,cyc=True).parent=g
    for sx in(-1,1):
        for sy in(-1,1):ong_tre((sx*(w-.06),sy*(d-.05),0),(sx*(w-.06),sy*(d-.05),H-.02),.026);buoc((sx*(w-.06),sy*(d-.05),H-.05),'z');buoc((sx*(w-.06),sy*(d-.05),.20),'z')
        ong_tre((sx*(w-.06),-d-.03,.20),(sx*(w-.06),d+.03,.20),.018);ong_tre((sx*(w-.06),-d-.04,H-.045),(sx*(w-.06),d+.04,H-.045),.020)
    for sy in(-1,1):ong_tre((-w-.02,sy*(d-.05),.225),(w+.02,sy*(d-.05),.225),.018);ong_tre((-w-.05,sy*(d-.05),H-.075),(w+.05,sy*(d-.05),H-.075),.020);ong_tre((-w+.06,sy*(d-.03),.24),(w-.06,sy*(d-.03),H-.09),.012,tre2)
    n=15
    for i in range(n):ong_tre((-w-.04+R.uniform(-.015,.015),-d+.018+i*(sau-.036)/(n-1),H-.012),(w+.04+R.uniform(-.015,.015),-d+.018+i*(sau-.036)/(n-1),H-.012),.0185,tre if R.random()<.75 else tre2)
    for i in range(9):ong_tre((-w+.02,-d+.05+i*(sau-.10)/8,.245),(w-.02,-d+.05+i*(sau-.10)/8,.245),.014,tre2)
    z0=H+.008
    # ấm nhôm: thân phồng, nắp có núm, vòi cong, quai gỗ
    a=S.nhom('am-nhom',(-.33,.03,z0),(0,0,-28));a.parent=g
    S.vat(tron_xoay('am',[(.001,0),(.112,0),(.120,.006),(.128,.030),(.131,.062),(.124,.100),(.106,.134),(.082,.154),(.078,.158),(.078,.163),(.084,.165)],nh,64,'z'),cha=a);S.vat(tron_xoay('nap',[(.086,.164),(.084,.169),(.064,.181),(.030,.190),(.012,.192),(.010,.200),(.020,.206),(.021,.216),(.012,.223),(.001,.224)],nh,48,'z'),cha=a)
    bm=bmesh.new();A=[]
    for t in(i/16 for i in range(17)):
        c=Vector((.112+.115*t,0,.055+.030*t+.085*t*t*(1.4-.4*t)));tt=Vector((.115,0,.030+.17*t)).normalized();r=.030*(1-t)**1.3+.0125;nn=Vector((-tt.z,0,tt.x));A.append([bm.verts.new(c+nn*r*math.cos(b)+Vector((0,1,0))*r*math.sin(b))for b in(k/18*math.tau for k in range(18))])
    for P,Q in zip(A,A[1:]):
        for k in range(18):f=bm.faces.new((P[k],P[(k+1)%18],Q[(k+1)%18],Q[k]));f.smooth=True
    xong('voi',bm,nh).parent=a;S.ong('quai',[(.100*math.cos(t),0,.135+.165*math.sin(t))for t in(k/20*math.pi for k in range(21))],.0045,nh).parent=a;S.ong('quai-go',[(.100*math.cos(t),0,.1355+.165*math.sin(t))for t in(1.12+k/8*.9 for k in range(9))],.0115,bpy.data.materials['go-thung']).parent=a
    # ly thuỷ tinh có trà, đá viên, ống hút
    def kinh(n):v=V(n);return v.dat(Base_Color=lin('#eef7f4'),Roughness=.04,Transmission_Weight=.95,IOR=1.35)
    def tra(n):v=V(n);z=v.n('SeparateXYZ',{0:v.toado('Object')}).outputs[2];return v.dat(Base_Color=v.tron(v.dai(z,.01,.09),lin('#c8580f'),lin('#f0a336')),Roughness=.06,Transmission_Weight=.35,Emission_Color=lin('#d9741c'),Emission_Strength=.10)
    kk,tr=_co('kinh-ly',kinh),_co('tra-da',tra);dav=_co('da-vien',lambda n:V(n).dat(Base_Color=lin('#fdf3e2'),Roughness=.1,Transmission_Weight=.5))
    for i,(lx,ly)in enumerate(((.10,-.15),(.21,-.10),(.32,-.16),(.27,.02),(.02,.17))):
        l=S.nhom('ly',(lx,ly,z0),(0,0,R.random()*360));l.parent=g;S.vat(tron_xoay('ly',[(.001,.001),(.027,0),(.030,.003),(.0315,.02),(.038,.124),(.0365,.1245),(.0302,.022),(.0285,.012),(.001,.011)],kk,32,'z'),cha=l)
        if i<4:
            S.vat(tron_xoay('nuoc',[(.001,.0125),(.0278,.0125),(.0352,.104),(.001,.104)],tr,28,'z'),cha=l)
            for q in range(3):S.vat(S.hop('da',.019,.019,.019,dav,.003),(.013*math.cos(q*2.1),.013*math.sin(q*2.1),.103+.004*q),(R.random()*50,R.random()*50,R.random()*90),cha=l)
            S.ong('ong-hut',[(.010,0,.02),(-.020,.004,.135),(-.026,.005,.158),(-.050,.007,.176)],.0032,bpy.data.materials[f'ket{i%4}']).parent=l
    # hũ kẹo nắp đỏ, bình đá
    do=_co('nhua-do',lambda n:S.vl_nhua(n,'#d3202c',.35,.4))
    for k,(hx,hy)in enumerate(((.45,.12),(.47,-.04))):
        l=S.nhom('hu',(hx,hy,z0));l.parent=g;S.vat(tron_xoay('hu',[(.001,.001),(.048,0),(.054,.006),(.054,.105),(.046,.122),(.044,.130),(.0425,.130),(.044,.120),(.051,.104),(.051,.008),(.001,.006)],kk,36,'z'),cha=l);S.vat(tron_xoay('nap',[(.050,.122),(.051,.146),(.047,.150),(.001,.151)],do,36,'z'),cha=l)
        for q in range(34):t=R.random()*6.28;b=.040*math.sqrt(R.random());S.vat(S.hop('keo-lac',.024,.014,.010,bpy.data.materials[f'ket{R.randrange(4)}']if k else tre,.003),(b*math.cos(t),b*math.sin(t),.013+.082*q/34),(R.random()*180,R.random()*60,R.random()*180),cha=l)
    b=S.nhom('binh-da',(-w+.22,.02,.262));b.parent=g;S.vat(tron_xoay('binh',[(.001,0),(.100,0),(.108,.008),(.118,.19),(.124,.196),(.124,.206),(.116,.208)],bpy.data.materials['ghe-xanh'],40,'z'),cha=b);S.vat(tron_xoay('nap',[(.123,.207),(.122,.222),(.090,.232),(.03,.235),(.028,.252),(.001,.254)],bpy.data.materials['de-trang']if g_('de-trang')else do,40,'z'),cha=b)
    for i in range(3):l=S.nhom('cat-ly',(.10+i*.10,.0,.262));l.parent=g;[S.vat(tron_xoay('ly-up',[(.038,q*.03),(.0315,q*.03+.10),(.028,q*.03+.12),(.001,q*.03+.121)],kk,24,'z'),cha=l)for q in range(2)]
    # bảng treo trên hai cọc tre, đèn dầu nhỏ cho lúc cúp điện (tắt sẵn)
    bx=-w+.30;ong_tre((bx-.36,d+.02,0),(bx-.36,d+.02,1.94),.022);ong_tre((bx+.36,d+.02,0),(bx+.36,d+.02,1.90),.022);ong_tre((bx-.44,d+.02,1.84),(bx+.44,d+.02,1.84),.018)
    for s in(-1,1):S.ong('day-bang',[(bx+s*.27,d+.02,1.84),(bx+s*.27,d-.005,1.745)],.004,lat).parent=g
    v=V('bang-tra-da');im=T._hinh(v,'tra-da.png');k=v.on(3,8,v.toado('Object',(1,9,9)),.6);v.dat(Base_Color=v.tron(im[1],v.tron(k,lin('#7a5230'),lin('#a87a48')),im[0]),Roughness=v.dai(k,.3,.7,.5,.75),Normal=v.bump(k,.2,.003));S.vat(S.hop('bang',.66,.022,.43,bpy.data.materials['go-thung'],.004),(bx,d-.005,1.53),(4,0,1.5),cha=g);q=S.tam('bang-chu',[(-.325,0,-.21),(.325,0,-.21),(.325,0,.21),(-.325,0,.21)],v.m);S.vat(q,(bx,d-.0175,1.53),(4,0,1.5),cha=g)
    return g
def nho_vat():
    """đồ rời của tập 2 đặt đúng chỗ đầu phim: mâm sạch trên bàn, phích đang cắm trong ổ"""
    import duong as D
    Q=D.QUAY;m=mam();S.vat(m,(Q['x']+.02,Q['y']+.06,.633));m.name='mam';x,y=D.O_CAM;o=o_cam([(x-.118,y,.014),(x-.22,y+.03,.007),(x-.42,y+.42,.007),(x-.30,y+1.2,.007),(x-.62,y+2.4,.007),(x-.70,y+3.1,.007)]);o.location=(x,y,0);return m,o
def vang_phich():
    """khung cúp điện: phích đã văng khỏi ổ, dây uốn trên sàn về phía Gà"""
    import duong as D
    x,y=D.PHICH;a=math.radians(158);c_,s_=math.cos(a),math.sin(a);g=phich([(x-.05*c_,y-.05*s_,.021),(x-.10*c_,y-.10*s_,.012),(x+.24,y+.02,.007),(x+.42,y+.22,.007),(x+.30,y+.46,.007),(x+.12,y+.62,.007),(x+.26,y+.86,.007),(x+.46,y+.92,.06)]);S.vat(g,(x,y,0),(0,0,158));return g
def la(i,m):
    """lá bàng rụng: có gân giữa, hai mép cong lên"""
    R=random.Random(i);P=[];n=8;c=R.uniform(.004,.016)
    for a in range(n+1):
        u=a/n;w=.019*math.sin(math.pi*u**.8)**.8 if 0<u<1 else .0008;P.append([((u-.5)*.075,b*w,c*(b*b)+.012*(u-.5)**2*4*R.uniform(.8,1.2))for b in(-1,-.5,0,.5,1)])
    return T.luoi('la',P,[[(0,0)]*5]*(n+1),m)
# ----- tia lửa mâm nghiến thanh
def tia_lua(t,cham,huong,n=260,manh=1.):
    """gọi mỗi khung: t giây, điểm chạm, hướng mâm đang chạy (tia bắn ngược lại). Cùng t cho cùng hình. manh=0 là tắt"""
    m=_co('tia-lua',lambda k:S.vl_sang(k,'#ff9a2e',42));m2=_co('tia-lua-trang',lambda k:S.vl_sang(k,'#ffe2a0',90));o=bpy.data.objects.get('tia-lua')
    if not o:o=bpy.data.objects.new('tia-lua',bpy.data.meshes.new('tia-lua'));S.col().link(o);o.data.materials.append(m);o.data.materials.append(m2);l=bpy.data.lights.new('tia-lua-den','POINT');q=bpy.data.objects.new('tia-lua-den',l);S.col().link(q);l.color=lin('#ff9c3c')[:3];l.shadow_soft_size=.03;q['tia']=1
    q=bpy.data.objects['tia-lua-den'];C,H=Vector(cham),-Vector(huong).normalized();bm=bmesh.new();SONG=.42
    if manh>0:
        for i in range(n):
            k=math.floor(t/SONG-i/n);tu=t-(k+i/n)*SONG;R=random.Random(i*977+k*31);doi=R.uniform(.35,1)*SONG
            if tu>doi:continue
            v=(H*R.uniform(1.,4.6)+Vector((R.gauss(0,.9),R.gauss(0,.9),R.uniform(-.2,2.6))))*manh;f=lambda a:C-H*0+v*a*(1-.5*a)+Vector((0,0,-4.9*a*a));a,b=f(tu),f(max(0,tu-R.uniform(.016,.042)))
            for p in(a,b):p.z=max(p.z,.006)if p.z>-.4 else .006
            d=a-b
            if d.length<1e-4:continue
            r=R.uniform(.0024,.0058)*(1-tu/doi*.7);u=d.cross(Vector((.3,.8,.5))).normalized()*r;w=d.cross(u).normalized()*r;A=[bm.verts.new(b+(u*math.cos(e)+w*math.sin(e))*.25)for e in(0,2.1,4.2)];B=[bm.verts.new(a+u*math.cos(e)+w*math.sin(e))for e in(0,2.1,4.2)]
            for e in range(3):bm.faces.new((A[e],A[(e+1)%3],B[(e+1)%3],B[e])).material_index=int(tu<.10)
            bm.faces.new(B).material_index=int(tu<.10)
    bm.to_mesh(o.data);bm.free();q.location=C+Vector((0,0,.05));q.data.energy=70*manh*(.65+.35*noise.noise((t*23,1,2)));return o
