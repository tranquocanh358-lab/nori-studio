"""Hình phấn vẽ dần theo thời gian. Mỗi hình là nét thật (dải lưới), u chạy theo thứ tự tay vẽ.
ve(ten, u, khung): ten = 'phan-vit' (con vịt và ba ghế) | 'phan-ten-ghe' (mũi tên đâm vào ghế) | 'phan-ten-qua' (mũi tên vòng qua ghế) | 'phan-vach-cuoi' (vạch thứ 47 rồi số 47)
u từ 0 tới 1. ngoi(ten, u): đầu phấn đang ở đâu, để gắn tay nhân vật"""
import bpy,math,random
from mathutils import Vector
from van import V,lin
import tap2 as T,duong as D
_N={}
GOC=(-1.32,-6.62);RONG,DAY=1.0,1.55                        # góc trái dưới của hình trên sàn; kéo dài theo chiều sâu vì máy đặt thấp
def _sm(P,kin=False,n=7):
    import do_san
    if not kin:return do_san._tron([(*p,0)for p in P],n)
    m=len(P);Q=[]
    for i in range(m):
        a,b,c,d=[Vector(P[(i+k)%m])for k in(-1,0,1,2)];Q+=[(*(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)),0)for u in(j/n for j in range(n))]
    return Q+[Q[0]]
def _th(*P):                                               # nét thẳng, chia nhỏ
    Q=[]
    for a,b in zip(P,P[1:]):Q+=[(a[0]+(b[0]-a[0])*i/8,a[1]+(b[1]-a[1])*i/8,0)for i in range(8)]
    return Q+[(*P[-1],0)]
def vl(ten,hien=True):
    v=V(ten);h=T._hien(v)[1]if hien else 1.;uv=v.n('SeparateXYZ',{0:v.n('TexCoord').outputs['UV']}).outputs;o=v.toado('Object');mep=v.dai(v.toan('ABSOLUTE',v.toan('SUBTRACT',uv[1],.5)),.22,.5,1,0);hat=v.dai(v.toan('ADD',v.toan('MULTIPLY',v.on(150,3,o,.7),.75),v.toan('MULTIPLY',mep,.36)),.47,.60)
    return v.dat(Base_Color=lin('#fbf5e6'),Alpha=v.toan('MULTIPLY',v.toan('MULTIPLY',hat,h),.96),Roughness=1.,Emission_Color=lin('#fbf5e6'),Emission_Strength=.10)
def net(ten,nets,ham,rong,m):
    """ham(x,y) -> (điểm, pháp tuyến)"""
    R=random.Random(len(nets)*7);L=[sum(math.dist(a,b)for a,b in zip(P,P[1:]))for P in nets];tong=sum(L);l=0;V_=[];F=[];U=[];_N[ten]=[]
    for P in nets:
        p0=R.random()*9;k0=len(V_)
        for i,p in enumerate(P):
            if i:l+=math.dist(p,P[i-1])
            a,b=P[max(i-1,0)],P[min(i+1,len(P)-1)];q,n=ham(p[0],p[1]);h=Vector(ham(b[0],b[1])[0])-Vector(ham(a[0],a[1])[0]);s=h.cross(Vector(n)).normalized()*rong/2*(.82+.25*math.sin(i*.9+p0));q=Vector(q)
            for w in(-1,1):V_.append(q+s*w);U.append((l/tong,(w+1)/2))
            if i:k=k0+2*i;F.append((k-2,k-1,k+1,k))
            _N[ten].append((l/tong,tuple(q)))
    me=bpy.data.meshes.new(ten);me.from_pydata([tuple(q)for q in V_],[],F);u=me.uv_layers.new()
    for p in me.polygons:
        for i in p.loop_indices:u.data[i].uv=U[me.loops[i].vertex_index]
    me.materials.append(m);o=bpy.data.objects.new(ten,me);T.S.col().link(o);return o
def ngoi(ten,u):
    N=_N[ten];i=max((k for k,q in enumerate(N)if q[0]<=u),default=0);a,b=N[i],N[min(i+1,len(N)-1)];k=(u-a[0])/(b[0]-a[0])if b[0]>a[0]else 0;return tuple(x+(y-x)*min(1,k)for x,y in zip(a[1],b[1]))
def ve(ten,u,khung=None):
    o=bpy.data.materials[ten].node_tree.nodes['toi-dau'].outputs[0];o.default_value=-.01 if u<=0 else min(1,u)*1.005
    if khung is None:bpy.data.objects[ten].hide_render=u<=0
    else:bpy.data.objects[ten].hide_render=False;o.keyframe_insert('default_value',frame=khung)
def tren_san():
    f=lambda x,y:((GOC[0]+x*RONG,GOC[1]+y*DAY,.0045),(0,0,1))
    vit=[_sm([(.335,.30),(.355,.355),(.325,.405),(.265,.415),(.220,.380),(.215,.325),(.205,.280),(.150,.262),(.085,.275),(.030,.310),(.040,.215),(.085,.135),(.165,.100),(.250,.105),(.315,.150),(.335,.215),(.318,.262)],True),
      _sm([(.352,.372),(.400,.372),(.440,.352),(.400,.334),(.350,.330)]),_th((.352,.352),(.415,.352)),_sm([(.110,.215),(.165,.170),(.235,.185),(.245,.225),(.180,.232)]),_sm([(.288,.368),(.296,.374),(.294,.362),(.287,.366)]),
      _th((.165,.100),(.160,.035),(.205,.030)),_th((.240,.104),(.238,.035),(.285,.030))]
    for i in range(3):x=.64+i*.195;vit+=[_th((x-.078,.035),(x-.050,.215),(x+.050,.215),(x+.078,.035),(x+.044,.035),(x+.030,.125),(x-.030,.125),(x-.044,.035),(x-.078,.035)),_th((x-.036,.170),(x+.036,.170))]
    net('phan-vit',vit,f,.0225,vl('phan-vit'));net('phan-ten-ghe',[_sm([(.455,.350),(.490,.335),(.525,.290),(.553,.235)]),_th((.500,.262),(.556,.226),(.570,.296))],f,.028,vl('phan-ten-ghe'))
    net('phan-ten-qua',[_sm([(.440,.392),(.540,.470),(.700,.525),(.880,.525),(1.060,.465),(1.200,.350),(1.290,.215),(1.335,.110)],n=12),_th((1.255,.170),(1.342,.082),(1.395,.200))],f,.028,vl('phan-ten-qua'))
    for k in('phan-vit','phan-ten-ghe','phan-ten-qua'):ve(k,0)
A0,A1,Z0,Z1=math.radians(212),math.radians(268),.84,1.33
def tren_cot():
    """mảng sơn lăn tối làm bảng, 46 vạch có sẵn, vạch 47 và số 47 hiện dần"""
    r=D.COT[2];w=(A1-A0)*r;h=Z1-Z0
    def f(x,y,d=.005):a=A0+x/r;c,s=math.cos(a),math.sin(a);return(D.COT[0]+(r+d)*c,D.COT[1]+(r+d)*s,Z0+y),(c,s,0)
    v=V('bang-cot');uv=v.n('TexCoord').outputs['UV'];q=v.n('SeparateXYZ',{0:uv}).outputs;m=v.toan('MINIMUM',v.toan('MINIMUM',v.toan('MULTIPLY',q[0],w),v.toan('MULTIPLY',v.toan('SUBTRACT',1.,q[0]),w)),v.toan('MINIMUM',v.toan('MULTIPLY',q[1],h),v.toan('MULTIPLY',v.toan('SUBTRACT',1.,q[1]),h)));n=v.on(2.2,7,v.toado('UV',(1.2,14,1)),.7);k=v.on(5,8,v.toado('Object'),.7)
    v.dat(Base_Color=v.tron(v.dai(k,.3,.7),lin('#23404a'),lin('#31596a')),Alpha=v.dai(v.toan('ADD',m,v.toan('MULTIPLY',v.toan('SUBTRACT',n,.5),.055)),.006,.014),Roughness=v.dai(k,.3,.7,.6,.85),Normal=v.bump(v.toan('ADD',n,k),.2,.003))
    T.luoi('bang-cot',[[f(w*i/24,h*j/2,.003)[0]for j in range(3)]for i in range(25)],[[(i/24,j/2)for j in range(3)]for i in range(25)],v.m)
    R=random.Random(9);g=lambda:R.uniform(-.0035,.0035);cu=[];dem=0
    for k in range(10):
        x=.040+(k%4)*.083;y=h-.125-(k//4)*.118
        for i in range(5):
            dem+=1
            if dem>47:break
            P=_th((x-.012+g(),y+.012+g()),(x+.060+g(),y+.072+g()))if i==4 else _th((x+i*.0155+g(),y+.082+g()),(x+i*.0155+g()+.002,y+g()))
            cu.append(P)
    net('phan-46',cu[:46],f,.0085,vl('phan-46',False));X,Y=.392,h-.235
    net('phan-vach-cuoi',[cu[46],_th((X+.052,Y+.120),(X,Y+.045),(X+.078,Y+.045)),_th((X+.056,Y+.082),(X+.056,Y-.010)),_th((X+.092,Y+.118),(X+.150,Y+.118),(X+.112,Y-.010))],f,.0115,vl('phan-vach-cuoi'));ve('phan-vach-cuoi',0)
