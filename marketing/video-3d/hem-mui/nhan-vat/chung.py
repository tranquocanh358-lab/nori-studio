# Bộ khung chung cho cả hội Hẻm Mùi (bpy + numpy). Bé Dê dùng trước, Vịt, Trâu, Cú, Gà, Bà Rùa dùng lại.
# Quy ước: z lên trời, nhân vật nhìn về -y, bên TRÁI của nhân vật (T) là +x, bên phải (P) là -x. Mặt đất z=0.
# Mỗi nhân vật: khối vẽ bằng hàm khoảng cách (sdf) -> luoi_sdf() ra lưới cố định -> gắn xương bằng trọng số -> mỗi khung chỉ dời đỉnh.
# Mọi thứ chỉ phụ thuộc thông số của khung. Đồ kéo lê (tai, dây, đuôi) tính trước bằng NhanVat.dien(hàm diễn, từ, đến).
import bpy,math,os,numpy as np
from mathutils import Matrix,Vector
PI=math.pi
A=lambda *a:np.array(a,float)
cl=lambda x,a=0.,b=1.:np.minimum(b,np.maximum(a,x))
def ss(a,b,x):x=cl((np.asarray(x,float)-a)/(b-a));return x*x*(3-2*x)
mix=lambda a,b,k:a+(b-a)*k
def chuan(v):return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def lin(h):
    c=[int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)];return np.array([x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c])
# ---------- nhiễu mượt ba chiều
_B=np.random.default_rng(7).random(4096)
def nhieu(P,f=1.,hat=0,bac=1):
    r=0.;t=0.;a=1.
    for o in range(bac):
        Q=np.asarray(P)*f+hat*7.31+o*3.17;i=np.floor(Q).astype(np.int64);u=Q-i;u=u*u*(3-2*u);v=0.
        for d in range(8):
            e=np.array([d&1,d>>1&1,d>>2&1]);j=i+e;h=_B[(j[...,0]*73856093^j[...,1]*19349663^j[...,2]*83492791^(hat+o*17)*2654435)&4095];v=v+h*np.prod(np.where(e,u,1-u),-1)
        r=r+a*v;t+=a;a*=.5;f*=2.03
    return r/t*2-1
# ---------- hàm khoảng cách
def cau(P,c,r):
    r=np.broadcast_to(np.asarray(r,float),(3,));q=(P-np.asarray(c))/r;k0=np.linalg.norm(q,axis=-1);k1=np.linalg.norm(q/r,axis=-1);return k0*(k0-1)/np.maximum(k1,1e-6)
def ong(P,a,b,ra,rb=None):
    a,b=np.asarray(a,float),np.asarray(b,float);rb=ra if rb is None else rb;ab=b-a;h=cl(((P-a)@ab)/(ab@ab));return np.linalg.norm(P-a-h[...,None]*ab,axis=-1)-mix(ra,rb,h)
def hop(P,c,s,r,R=None):
    q=P-np.asarray(c)
    if R is not None:q=q@R
    q=np.abs(q)-np.asarray(s)+r;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def gop(*d,k=.05):
    r=d[0]
    for x in d[1:]:h=cl(.5+.5*(x-r)/k);r=mix(x,r,h)-k*h*(1-h)
    return r
def khoet(a,b,k=.03):return -gop(-a,b,k=k)
def xoay(x=0,y=0,z=0):
    cx,sx,cy,sy,cz,sz=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    return A([cz,-sz,0],[sz,cz,0],[0,0,1])@A([cy,0,sy],[0,1,0],[-sy,0,cy])@A([1,0,0],[0,cx,-sx],[0,sx,cx])
def quay(t,g):
    # quay quanh trục t một góc g (g có thể là mảng N) -> (N,3,3) hoặc (3,3)
    t=chuan(np.asarray(t,float));g=np.asarray(g,float);K=A([0,-t[2],t[1]],[t[2],0,-t[0]],[-t[1],t[0],0]);return np.eye(3)+np.sin(g)[...,None,None]*K+(1-np.cos(g))[...,None,None]*(K@K)
# ---------- lưới
def phap(V,F):
    N=np.zeros_like(V)
    for q in([0,1,2],) if F.shape[1]==3 else([0,1,2],[0,2,3]):
        n=np.cross(V[F[:,q[1]]]-V[F[:,q[0]]],V[F[:,q[2]]]-V[F[:,q[0]]])
        for i in q:
            for k in range(3):N[:,k]+=np.bincount(F[:,i],n[:,k],len(V))
    return chuan(N)
def huong_sdf(f,V,e=1e-3):return chuan(np.stack([f(V+d)-f(V-d) for d in np.eye(3)*e],-1))
def luoi_sdf(f,lo,hi,buoc,lang=2):
    """hàm khoảng cách -> lưới tam giác bám sát mặt"""
    from skimage.measure import marching_cubes
    lo,hi=np.asarray(lo,float),np.asarray(hi,float);ax=[np.arange(a,b+buoc,buoc) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);D=np.concatenate([f(x.reshape(-1,3)) for x in np.array_split(G,max(1,G.size//600000))]).reshape(G.shape[:3])
    V,F,_,_=marching_cubes(D,0.,spacing=(buoc,)*3);V=V+lo;F=F[:,::-1].astype(np.int64)
    n=len(V)
    for _ in range(lang):
        S=np.zeros_like(V);c=np.zeros(n)
        for a,b in((0,1),(1,2),(2,0)):
            for i,j in((a,b),(b,a)):
                np.add.at(S,F[:,i],V[F[:,j]]);np.add.at(c,F[:,i],1)
        V=mix(V,S/np.maximum(c,1)[:,None],.6);N=huong_sdf(f,V);V=V-N*f(V)[:,None]
    N=huong_sdf(f,V)
    if (phap(V,F)*N).sum()<0:F=F[:,::-1]
    return V,F
def luoi_o(m,n,kin_n=True):
    """ô lưới m hàng x n cột (kin_n: cột cuối nối cột đầu)"""
    i,j=np.meshgrid(np.arange(m-1),np.arange(n if kin_n else n-1),indexing='ij');a=i*n+j;b=i*n+(j+1)%n;return np.stack([a,b,b+n,a+n],-1).reshape(-1,4)
def ong_cong(D,r,n=20,det=(1,1),nap=True):
    """ống theo đường điểm D (M,3), bán kính r (M) -> V,F, u dọc ống"""
    D=np.asarray(D,float);r=np.broadcast_to(np.asarray(r,float),(len(D),));T=chuan(np.gradient(D,axis=0));u=A(0,0,1) if abs(T[0,2])<.9 else A(0,1,0);V=[]
    for i in range(len(D)):
        u=chuan(u-(u@T[i])*T[i]);v=np.cross(T[i],u);g=np.arange(n)/n*2*PI;V.append(D[i]+r[i]*(np.cos(g)[:,None]*u*det[0]+np.sin(g)[:,None]*v*det[1]))
    Q=luoi_o(len(D),n);V=np.concatenate(V);F=np.r_[Q[:,[0,1,2]],Q[:,[0,2,3]]]
    if nap:k=len(V);V=np.r_[V,D[:1],D[-1:]];j=np.arange(n);e=(len(D)-1)*n;F=np.r_[F,np.c_[(j+1)%n,j,np.full(n,k)],np.c_[e+j,e+(j+1)%n,np.full(n,k+1)]]
    return V,F
def duong(P,n):
    """đường cong mượt qua các điểm (Catmull-Rom)"""
    P=np.asarray(P,float);Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]];t=np.linspace(0,len(P)-1-1e-9,n);i=t.astype(int);u=(t-i)[:,None];a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3];return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
class Luoi:
    """một vật trong Blender: lưới cố định, mỗi khung dời đỉnh. goc: vị trí lúc nghỉ (vân bám theo), mau: màu đỉnh"""
    def __init__(s,ten,V,F,vl,mau=None,mi=None,min=True,**tt):
        s.ten,s.V0,s.F=ten,np.asarray(V,float),np.asarray(F);k=s.F.shape[1];me=s.me=bpy.data.meshes.new(ten);me.vertices.add(len(V));me.loops.add(len(F)*k);me.polygons.add(len(F));me.loops.foreach_set('vertex_index',s.F.ravel().astype('i4'));me.polygons.foreach_set('loop_start',np.arange(0,len(F)*k,k,dtype='i4'));me.vertices.foreach_set('co',s.V0.ravel().astype('f4'));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.full(len(F),min))
        for m in(vl if isinstance(vl,(list,tuple)) else[vl]):me.materials.append(m)
        if mi is not None:me.polygons.foreach_set('material_index',np.asarray(mi,'i4'))
        me.attributes.new('goc','FLOAT_VECTOR','POINT').data.foreach_set('vector',s.V0.astype('f4').ravel());s.mau=mau
        if mau is not None:me.color_attributes.new('mau','FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[mau,np.ones(len(V))].astype('f4').ravel())
        for t,x in tt.items():me.attributes.new(t,'FLOAT','POINT').data.foreach_set('value',np.asarray(x,'f4'))
        s.o=bpy.data.objects.new(ten,me);bpy.context.scene.collection.objects.link(s.o);s.V=s.V0
    def dat(s,V):s.V=V;s.me.vertices.foreach_set('co',V.astype('f4').ravel());s.me.update()
    @property
    def F3(s):return s.F if s.F.shape[1]==3 else np.r_[s.F[:,[0,1,2]],s.F[:,[0,2,3]]]
def cuon(V,a,b,truoc,ds,hat=0):
    """nếp vải nặn tay quanh một ống từ a tới b. Mỗi nếp (vị trí 0..1, hướng rad so với `truoc`, bề ôm rad, độ xiên, bề dày, cao): gờ tròn phía trên, khe gắt phía dưới, hai đầu thon"""
    ab=b-a;L=np.linalg.norm(ab);x=ab/L;e=chuan(truoc-(truoc@x)*x);g=np.cross(x,e);q=V-a;u=(q@x)/L;ph=np.arctan2(q@g,q@e);w=np.zeros(len(V));n1=nhieu(V,5.5,hat);n2=nhieu(V,13,hat+1)
    for i,(u0,p0,om,xien,day,cao) in enumerate(ds):
        d=(ph-p0+PI)%(2*PI)-PI;t=(u-u0-xien*np.sin(d)-.018*n1-.006*n2+.02*np.sin(d*2+i))*L/day;k=ss(om,om*.35,np.abs(d)) if om<3 else .75+.25*np.cos(d);h=np.exp(-np.abs(t/.62)**2.2)-.62*np.exp(-((t-.98)/.30)**2)-.18*np.exp(-((t+1.1)/.45)**2);w+=cao*k*h*(1+.25*n1)
    return w
def chi_may(ten,ao,D,vl,W=None,dai=.013,ho=.007,r=.0019,nho=.0015,lien=False):
    """đường chỉ (hoặc gờ nối khi lien=True) nằm trên mặt vải: D là đường điểm gần mặt, tự dán xuống. Trả (lưới, trọng số)"""
    from scipy.spatial import cKDTree
    N=phap(ao.V0,ao.F3);kd=cKDTree(ao.V0);D=np.asarray(D,float);n=max(2,int(np.linalg.norm(np.diff(D,axis=0),axis=1).sum()/.004));D=duong(D,n);kc,i=kd.query(D,k=4);w=1/(kc+.002);w/=w.sum(1,keepdims=True);D=(ao.V0[i]*w[...,None]).sum(1)+(N[i]*w[...,None]).sum(1)*nho
    if lien:V,F=ong_cong(D,r,8)
    else:
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(D,axis=0),axis=1))];V,F,c=[],[],0
        for a in np.arange(0,s[-1]-dai,dai+ho):
            t=np.linspace(a,a+dai,5);v,f=ong_cong(np.stack([np.interp(t,s,D[:,k]) for k in range(3)],1),r*np.array([.6,1,1.1,1,.6]),7);V.append(v);F.append(f+c);c+=len(v)
        V,F=np.concatenate(V),np.concatenate(F)
    j=kd.query(V)[1];L=Luoi(ten,V,F,vl);return L,({b:q[j] for b,q in W.items()} if isinstance(W,dict) else W)
# ---------- lông
class Long:
    """gieo gốc một lần theo diện tích, chải theo hàm chai(vị trí,pháp tuyến), chụm lọn; mỗi khung dời theo da nên không nhấp nháy.
    dai, day: số hoặc hàm(vị trí). day = số sợi trên một đơn vị vuông (mức 1). mau: hàm(vị trí)->màu tuyến tính"""
    def __init__(s,da,dai,day=26000,chai=None,mau=None,vl=None,muc=1,hat=1,bk=.0026,lon=900,chum=.5,xu=.18,cong=.25,nga=.9,nang=0.,n=7,tranh=None):
        from scipy.spatial import cKDTree
        s.da=da;V=da.V0;F=s.F=da.F3;r=np.random.default_rng(hat);he=(0,.6,2.)[muc];f=lambda x,G:x(G) if callable(x) else np.full(len(G),float(x))
        e1,e2=V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]];S=np.linalg.norm(np.cross(e1,e2),axis=1)/2;tam=V[F].mean(1);d=f(day,tam)*(f(dai,tam)>.002);W=S*d;N=int(W.sum()*he)
        t=r.choice(len(F),N,p=W/W.sum());a,b=r.random(N),r.random(N);k=a+b>1;a[k],b[k]=1-a[k],1-b[k];s.b=np.c_[1-a-b,a,b];G=(V[F[t]]*s.b[...,None]).sum(1);k=f(dai,G)>.003
        if tranh is not None:k&=tranh(G)>-.02
        t=s.t=t[k];s.b=s.b[k];G=G[k];N=len(t);s.R0=s.khung(V);nm=s.R0[:,2]
        L=f(dai,G)*(.6+.4*r.random(N)**.6);c=chuan(chai(G,nm)) if chai else np.tile(A(0,0,-1),(N,1));c=chuan(c-(c*nm).sum(1)[:,None]*nm*.92);h=np.linspace(0,1,n);D=np.zeros((N,n,3));lech=r.normal(size=(N,3))*xu;pha=r.random((N,3))*2*PI;b0=chuan(nm*(1.15-nga)+c*nga+lech)
        # đi từng đốt: hướng nghiêng dần theo chiều chải rồi trĩu xuống
        for i in range(1,n):
            x=h[i];w=chuan(b0+c*x*.7*nga+A(0,0,-1)*nang*x*x+cong*x*np.sin(pha+x*5+nhieu(G,9,hat)[:,None]*2));D[:,i]=D[:,i-1]+w*(L/(n-1))[:,None]
        m=max(1,int(N*lon/max(1,W.sum()/S[d>0].sum()*he)));m=min(m,N);gi=r.choice(N,m,replace=False);kc,g=cKDTree(G[gi]).query(G);g=gi[g];ty=np.minimum(1,L/np.maximum(L[g],1e-6))[:,None,None];ngon=(G[g]-G)[:,None]+D[g]*ty;kk=(chum*h**1.4)[None,:,None]*np.exp(-(kc/np.maximum(L*1.2,.01))**2)[:,None,None];D=D*(1-kk)+ngon*kk
        if tranh is not None:
            # sợi không chui vào đầu: điểm nào lọt vào trong thì đẩy ra mặt
            for i in range(1,n):
                X=G+D[:,i];q=np.maximum(tranh(X),-.045);k=q<.004+.004*h[i]
                if k.any():D[k,i]+=huong_sdf(tranh,X[k])*(.004+.004*h[i]-q[k])[:,None]
        s.D0=np.einsum('nij,nkj->nki',s.R0,D);s.L,s.h=L,h;s.n=N;cu=s.cu=bpy.data.hair_curves.new(da.ten+'_long');cu.add_curves([n]*N);dang=np.interp(h,[0,.55,.85,1],[1,.85,.5,.12]);cu.attributes.new('radius','FLOAT','POINT').data.foreach_set('value',(np.tile(dang,N)*np.repeat(bk*(.7+.6*r.random(N))*(1.6 if muc==1 else .9),n)).astype('f4'))
        C=mau(G) if mau else np.tile(A(.8,.7,.6),(N,1));C=cl(C*(.88+.2*r.random((N,1)))*(1+.07*nhieu(G,14,hat+3)[:,None]));cu.attributes.new('mau','FLOAT_COLOR','CURVE').data.foreach_set('color',np.c_[C,np.ones(N)].astype('f4').ravel());cu.materials.append(vl or vl_long());s.o=bpy.data.objects.new(da.ten+'_long',cu);bpy.context.scene.collection.objects.link(s.o)
    def khung(s,V):
        F=s.F;t=s.t;N=chuan((phap(V,F)[F[t]]*s.b[...,None]).sum(1));e=V[F[t,1]]-V[F[t,0]];e=chuan(e-(e*N).sum(1)[:,None]*N);return np.stack([e,np.cross(N,e),N],1)
    def dat(s,V,gio=None,ep=None):
        # ep: hệ số dài từng sợi (N,), dùng khi lông bị nón, mũ đè
        R=s.khung(V);G=(V[s.F[s.t]]*s.b[...,None]).sum(1);X=np.einsum('nij,nki->nkj',R,s.D0);X=G[:,None]+(X if ep is None else X*ep[:,None,None])
        if gio is not None:X=X+np.asarray(gio)*(s.h**2)[None,:,None]*s.L[:,None,None]
        s.cu.position_data.foreach_set('vector',X.astype('f4').ravel());s.cu.update_tag()
# ---------- xương
def kc_doan(P,a,b):
    ab=b-a;h=cl(((P-a)@ab)/max(ab@ab,1e-9));return np.linalg.norm(P-a-h[:,None]*ab,axis=1)
def trong_so(V,xs,mu=5):
    """xs: [(tên xương, đầu, cuối, bán kính)] -> dict tên: trọng số. mu càng lớn chỗ nối càng gắt"""
    W=np.stack([1/((kc_doan(V,np.asarray(a,float),np.asarray(b,float))/r)**mu+.004) for _,a,b,r in xs],1);W/=W.sum(1,keepdims=True);r={}
    for i,x in enumerate(xs):r[x[0]]=r.get(x[0],0)+W[:,i]
    return r
def ap(M,V):return V@M[:3,:3].T+M[:3,3]
def ma(R,p,q=None):
    """ma trận: xoay R quanh điểm nghỉ p rồi đưa p tới q"""
    M=np.eye(4);M[:3,:3]=R;M[:3,3]=(p if q is None else q)-R@p;return M
def khop2(a,t,l1,l2,cuc,gian=1.12):
    """hai đốt từ a tới t, khuỷu chĩa về cuc -> (khuỷu, cổ tay thật)"""
    d=t-a;D=np.linalg.norm(d);x=d/max(D,1e-6);L=l1+l2;k=min(gian,max(1.,D/(L*.985)));l1,l2=l1*k,l2*k;D=min(max(D,abs(l1-l2)+.02),(l1+l2)*.9995);t=a+x*D;c=(D*D+l1*l1-l2*l2)/(2*D);h=math.sqrt(max(0,l1*l1-c*c));y=cuc-(cuc@x)*x;return a+x*c+chuan(y)*h,t
def khung_dot(a,b,cuc):
    x=chuan(b-a);y=chuan(cuc-(cuc@x)*x);return np.stack([x,y,np.cross(x,y)],1)
class LoXo:
    """lò xo ba chiều: đưa dãy đích (K,3) theo thời gian, trả dãy vị trí trễ và văng"""
    def __init__(s,f=2.4,z=.32):s.f,s.z=f,z
    def chay(s,G,fps,con=8):
        w=2*PI*s.f;x=G[0].copy();v=np.zeros_like(x);R=[x.copy()];dt=1/fps/con
        for k in range(1,len(G)):
            for i in range(con):g=mix(G[k-1],G[k],(i+1)/con);v=v+(w*w*(g-x)-2*s.z*w*v)*dt;x=x+v*dt
            R.append(x.copy())
        return np.array(R)
# ---------- đầu và miệng
class DauMieng:
    """Mặt là một tấm lưới cực quanh đường môi (toạ độ elip): vòng 0 là khe môi, vòng cuối là gáy. Há, ngang, chu, cười chỉ dời đỉnh nên lông không nhảy.
    sdf: hàm khoảng cách của đầu (hình sao nhìn từ tam); huong: hướng từ tam tới miệng; c: nửa bề ngang khe môi (rad); ban_le: trục quay hàm"""
    def __init__(s,sdf,tam,huong,c=.3,ban_le=None,nt=192,nm=120,tui=.17,day_moi=.011,cong=0.,goc_ham=.46,be_ham=.30):
        s.goc_ham,s.be_ham=goc_ham,be_ham
        s.sdf,s.tam=sdf,np.asarray(tam,float);m=s.m=chuan(np.asarray(huong,float));u=s.u=A(1,0,0);v=s.v=np.cross(m,u)*-1;v=s.v=v if v[2]>0 else -v;s.c=c;s.nt=nt;s.ban_le=s.tam if ban_le is None else np.asarray(ban_le,float)
        th=s.th=np.arange(nt)/nt*2*PI;q=np.linspace(0,1,nm);r=PI*(.30*q+.70*q**2.1);r[0]=0;mu=np.arcsinh(r/c);X=c*np.cosh(mu)[:,None]*np.cos(th);Y=c*np.sinh(mu)[:,None]*np.sin(th);a=np.hypot(X,Y);k=ss(.35,.95,q)[:,None];a2=mix(a,np.broadcast_to(r[:,None],a.shape),k);a2=np.minimum(a2,PI-.004);X,Y=X/np.maximum(a,1e-9),Y/np.maximum(a,1e-9)
        s.Xg,s.Yg=(X*a2),(Y*a2);s.Yg=s.Yg+cong*(s.Xg/c)**2*np.exp(-(r/.35)**2)[:,None];a2=np.maximum(np.hypot(s.Xg,s.Yg),1e-9);d=np.cos(a2)[...,None]*m+np.sin(a2)[...,None]*((s.Xg/a2)[...,None]*u+(s.Yg/a2)[...,None]*v);d=d.reshape(-1,3);s.r=np.repeat(r,nt);s.sin=np.tile(np.sin(th),nm);s.X=s.Xg.ravel();V=s.chieu(d);R=.5
        # môi: gờ tròn nhẹ, khe lõm vào
        kr=s.r*R;V=V+d*(day_moi*np.exp(-((kr-.020)/.016)**2)-day_moi*1.4*np.exp(-(kr/.007)**2))[:,None];s.nmat=len(V)
        # túi miệng
        s.nb=9;V=np.r_[V,np.zeros((s.nb*nt,3))];F=luoi_o(nm,nt);j=np.arange(nt);k=s.nmat;B=[np.stack([j,k+j,k+(j+1)%nt,(j+1)%nt],-1)]
        for i in range(s.nb-1):B.append(np.stack([k+i*nt+j,k+(i+1)*nt+j,k+(i+1)*nt+(j+1)%nt,k+i*nt+(j+1)%nt],-1))
        e=k+(s.nb-1)*nt;j=np.arange(1,nt//2-1);B.append(np.stack([e+j,e+nt-j,e+nt-1-j,e+j+1],-1)[:,::-1])  # bịt đáy họng
        s.F=np.r_[F,np.concatenate(B)];s.mi=np.r_[np.zeros(len(F)),np.ones(len(s.F)-len(F))].astype('i4');s.tui=tui;s.V0=V;s.R=R;s.V0=s.bien()
        n=phap(s.V0,s.F[:len(F)])
        if (n[:s.nmat]*d).sum()<0:s.F=s.F[:,::-1]
    def chieu(s,d,xa=1.6):
        """chiếu tia từ tâm ra tới mặt ngoài cùng"""
        T=np.linspace(.05,xa,70);t=np.zeros(len(d));lo=np.full(len(d),.05)
        for x in T:k=s.sdf(s.tam+d*x)<0;lo=np.where(k,x,lo)
        hi=lo+T[1]-T[0]
        for _ in range(18):g=(lo+hi)/2;k=s.sdf(s.tam+d*g[:,None])<0;lo=np.where(k,g,lo);hi=np.where(k,hi,g)
        return s.tam+d*lo[:,None]
    def ham(s,mo):return ma(quay(A(1,0,0),mo*s.goc_ham),s.ban_le)
    def bien(s,mieng=(0,0,0),cuoi=0.,ma_=0.,lech=0.):
        """mieng=(mở 0..1, ngang -1..1, chu 0..1); cuoi -1..1 khoé xuống/lên; ma_ má phồng; lech -1..1 môi lệch một bên"""
        mo,ng,ch=mieng;V=s.V0[:s.nmat].copy();r=s.r*s.R;X=s.X;c=s.c;w=np.exp(-(r/.125)**2);w1=np.exp(-(r/.075)**2);d0=(V-s.tam)
        x=(V@s.u)-s.tam@s.u;V=V+s.u*(x*(.34*ng-.50*ch)*w)[:,None]+s.m*((.050*ch-.012*max(0,ng))*w)[:,None]+s.v*((.05*cuoi+.016*max(0,ng))*np.minimum(1.6,(X/c)**2)*w)[:,None]+(s.u*.02+s.v*.02)[None]*(lech*w*np.sign(X+1e-9)*np.minimum(1,np.abs(X/c)))[:,None]
        k=ss(.01,.12,r);g=lambda q:mix(cl(q)**.82,cl(q*2.2)*(2-cl(q*2.2)),k*.7);tr,du=g(s.sin),g(-s.sin);V=V+s.v*((.045*mo+.012*ch*mo)*tr*w1)[:,None]
        if mo:
            J=du*np.exp(-(r/s.be_ham)**2.0);Q=ap(s.ham(mo),V);V=V+(Q-V)*J[:,None]
        if ma_:
            g=np.exp(-(((np.abs(V[:,0])-.26)/.13)**2+((V[:,2]-(s.tam[2]-.02))/.12)**2))*(V[:,1]<s.tam[1]);V=V+chuan(d0)*(g*.045*ma_)[:,None]
        L=V[:s.nt];C=L.mean(0);B=[]
        for i in range(s.nb):k=(i+1)/s.nb;vao=s.tui*(k**1.3);to=1+.10*math.sin(k*PI)-.55*k**4;B.append(C+(L-C)*A(to,to,to)-s.m*vao-s.v*.02*k-s.m*0)
        return np.r_[V,np.concatenate(B)]
SAU_HINH={'A':(.95,.12,0),'EI':(.34,.85,0),'O':(.62,-.1,.62),'U':(.26,-.1,1.),'MBP':(0,-.05,.12),'nghi':(0,0,0)}
# ---------- mắt
class Mat:
    """nhãn cầu trong hốc, mí là hai mảng ôm sát cầu, quay quanh trục nối hai khoé. ra: hướng nhìn thẳng của hốc"""
    def __init__(s,E,r,ra,nghieng=0.,ben=1,mo_tren=58,mo_duoi=-46,nham=-20,na=56,nb=22,day=.075):
        s.E,s.r,s.ben=np.asarray(E,float),r,ben;z=chuan(np.asarray(ra,float));x=chuan(np.cross(A(0,0,1),z))*1.;y=np.cross(z,x);R=np.stack([x,y,z],1);s.R=R@quay(A(0,0,1),nghieng);s.g=(mo_tren,mo_duoi,nham);s.na,s.nb,s.day=na,nb,day;s.al=np.linspace(.03,.97,na)*PI
    def mi(s,nham=0.,nghieng=0.,duoi=0.,tron=0.):
        """-> (V trên, V dưới). nham 0 mở .. 1 nhắm; nghieng>0 khoé trong nhấc lên (lo), <0 cụp xuống (giận); duoi 0..1 mí dưới đẩy lên; tron 0..1 trợn"""
        t,d,n=s.g;al=s.al;ho=np.sin(al)**.55;sg=np.cos(al)*s.ben;k=nham;tr=mix((t+16*tron)*ho,n*np.sin(al)**.8,k)-nghieng*13*sg*(1-.6*k);du=mix((d-8*tron)*ho,(n-1.5)*np.sin(al)**.8,np.maximum(0,(k-.55)/.45)**1.5 if k>.55 else 0.);du=mix(du,-5*ho,duoi*.62*(1-k));tr=np.maximum(tr,du+1.2);R_=[]
        for e,xa in((tr,118.),(du,-118.)):
            q=np.linspace(0,1,s.nb-3);g=e[None]+(xa-e)[None]*q[:,None]**1.15;rr=(1+s.day)*np.ones_like(g)-.02*q[:,None];sg_=np.sign(xa);dau=[]
            for a,b in((1.0,3.2),(1+s.day*.45,-.4),(1+s.day*.85,-1.0)):dau.append((e+b*sg_,np.full_like(e,a)))
            g=np.r_[np.stack([x[0] for x in dau]),g];rr=np.r_[np.stack([x[1] for x in dau]),rr];b=np.radians(g);P=np.stack([np.broadcast_to(np.cos(al),b.shape),np.sin(al)*np.sin(b),np.sin(al)*np.cos(b)],-1);tr_=np.degrees(np.arccos(cl(P[...,2],-1,1)));tr_=tr_+16*np.abs(np.cos(al))**3;rr=rr-.17*(ss(63,84,tr_) if xa>0 else ss(50,72,tr_));P=P*(rr*s.r)[...,None];R_.append((P.reshape(-1,3))@s.R.T+s.E)
        return R_
    def F(s):return luoi_o(s.nb,s.na,False)
    def cau_mat(s,nm=64,nt=96):
        """nhãn cầu + giác mạc, cực hướng ra trước; thuộc tính goc-mắt: góc tính từ tâm tròng"""
        g=(np.arange(nm)/(nm-1))**1.25*PI;t=np.arange(nt)/nt*2*PI;gg=np.repeat(g,nt);tt=np.tile(t,nm);d=np.stack([np.sin(gg)*np.cos(tt),np.sin(gg)*np.sin(tt),np.cos(gg)],-1);F=luoi_o(nm,nt);return d*s.r,F,gg,tt
    def nhin(s,x,y):
        """ma trận 4x4 đưa cầu (cực +z) về hốc, liếc x (phải khung hình của nó) y (lên)"""
        M=np.eye(4);M[:3,:3]=s.R@quay(A(0,1,0),x*.62)@quay(A(1,0,0),-y*.45);M[:3,3]=s.E;return M
# ---------- chất liệu
def nut(nt,loai,vao={},**k):
    n=nt.nodes.new(loai)
    for a,v in k.items():setattr(n,a,v)
    for a,v in vao.items():
        if isinstance(v,bpy.types.NodeSocket):nt.links.new(v,n.inputs[a])
        else:n.inputs[a].default_value=v
    return n
TEN={'mau':'Base Color','nham':'Roughness','kim':'Metallic','trong':'Transmission Weight','sss':'Subsurface Weight','sssr':'Subsurface Radius','ssss':'Subsurface Scale','phu':'Coat Weight','phun':'Coat Roughness','bong':'Specular IOR Level','nhung':'Sheen Weight','nhungn':'Sheen Roughness','phat':'Emission Color','phatm':'Emission Strength','mo':'Alpha'}
def vl(ten,**k):
    m=bpy.data.materials.new(ten);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items():b.inputs[TEN[a]].default_value=(*lin(v),1) if isinstance(v,str) else v
    return m,b,m.node_tree
def toa(nt,tl=(1,1,1),ten='goc'):return nut(nt,'ShaderNodeMapping',{0:nut(nt,'ShaderNodeAttribute',attribute_name=ten).outputs['Vector'],'Scale':tl}).outputs[0]
def nh_(nt,v,tl,ct=4,**k):return nut(nt,'ShaderNodeTexNoise',{'Vector':v,'Scale':tl,'Detail':ct,**k}).outputs[0]
def toan(nt,op,*a):return nut(nt,'ShaderNodeMath',dict(enumerate(a)),operation=op).outputs[0]
def go_ghe(nt,b,cao,manh=.5,xa=.01):
    n=nut(nt,'ShaderNodeBump',{'Height':cao,'Strength':manh,'Distance':xa});cu=b.inputs['Normal']
    if cu.is_linked:nt.links.new(cu.links[0].from_socket,n.inputs['Normal'])
    nt.links.new(n.outputs[0],cu)
def dai_mau(nt,f,ds):
    r=nut(nt,'ShaderNodeValToRGB',{0:f});e=r.color_ramp.elements;c=lambda q:(*lin(q),1);e[0].position,e[0].color=ds[0][0],c(ds[0][1]);e[1].position,e[1].color=ds[-1][0],c(ds[-1][1])
    for p,q in ds[1:-1]:e.new(p).color=c(q)
    return r.outputs[0]
def nhan_mau(nt,a,b,f=1.,kieu='MULTIPLY'):
    n=nut(nt,'ShaderNodeMix',data_type='RGBA',blend_type=kieu);n.inputs[0].default_value=f if not isinstance(f,bpy.types.NodeSocket) else 0
    if isinstance(f,bpy.types.NodeSocket):nt.links.new(f,n.inputs[0])
    for i,x in((6,a),(7,b)):
        if isinstance(x,bpy.types.NodeSocket):nt.links.new(x,n.inputs[i])
        else:n.inputs[i].default_value=(*lin(x),1)
    return n.outputs[2]
_K={}
def vl_long():
    """sợi lông: khuếch tán + xuyên sáng (nhanh, giữ màu ấm), gốc tối nhẹ, ngọn sáng"""
    if 'long' not in _K or 'soi_long' not in bpy.data.materials:
        m=bpy.data.materials.new('soi_long');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nut(nt,'ShaderNodeOutputMaterial');c=nut(nt,'ShaderNodeAttribute',attribute_name='mau').outputs['Color'];h=nut(nt,'ShaderNodeHairInfo').outputs['Intercept'];c2=nhan_mau(nt,c,dai_mau(nt,h,[(0.,'#ecd9c8'),(.5,'#ffffff')]),.8)
        p=nut(nt,'ShaderNodeBsdfPrincipled',{'Roughness':.5,'Specular IOR Level':.28});t=nut(nt,'ShaderNodeBsdfTranslucent');nt.links.new(c2,p.inputs['Base Color']);nt.links.new(c2,t.inputs['Color']);x=nut(nt,'ShaderNodeMixShader',{0:.36});nt.links.new(p.outputs[0],x.inputs[1]);nt.links.new(t.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);_K['long']=m
    return _K['long']
def vl_mat(trong='#5a2f14',vien='#1a0c08',sang='#b8742c',cung='#fff4e4',ban=.50,con=.27):
    """nhãn cầu: tròng có sợi, đồng tử, viền tối, lòng trắng ấm. ban, con: góc (rad) của tròng và đồng tử"""
    m,b,nt=vl('nhan_cau',nham=.12,phu=.6,phun=.02,bong=.35);g=nut(nt,'ShaderNodeAttribute',attribute_name='gocmat').outputs['Fac'];t=nut(nt,'ShaderNodeAttribute',attribute_name='vong').outputs['Fac'];v=nut(nt,'ShaderNodeCombineXYZ',{0:toan(nt,'MULTIPLY',toan(nt,'COSINE',t),5.),1:toan(nt,'MULTIPLY',toan(nt,'SINE',t),5.),2:toan(nt,'MULTIPLY',g,1.6)}).outputs[0]
    soi=nh_(nt,v,5.,3);x=toan(nt,'DIVIDE',g,ban);ir=dai_mau(nt,toan(nt,'ADD',x,toan(nt,'MULTIPLY',toan(nt,'SUBTRACT',soi,.5),.35)),[(con/ban*.92,trong),(.68,sang),(.84,trong),(.96,vien)]);k=lambda a,b_:nut(nt,'ShaderNodeMapRange',{0:g,1:a,2:b_},interpolation_type='SMOOTHSTEP').outputs[0]
    c=nhan_mau(nt,'#080406',ir,k(con-.012,con+.018),'MIX');c=nhan_mau(nt,c,cung,k(ban-.02,ban+.035),'MIX');nt.links.new(c,b.inputs['Base Color']);b.inputs['Subsurface Weight'].default_value=0;return m
# ---------- nhân vật
class NhanVat:
    """lớp cha. Con khai báo: s.J (khớp lúc nghỉ), s.than_xuong, s.tay, s.chan rồi thêm món bằng gan()/rieng(). dat(khung,**thông số) đặt dáng."""
    CHA={'bung':'hong','nguc':'bung','co':'nguc','dau':'co'}
    MAC=dict(goc=(0,0,0,0),lan=(0,0,0),hong=(0,0,0),bung=(0,0,0),nguc=(0,0,0),co=(0,0,0),dau=(0,0,0),nen=0.,tayT=None,tayP=None,chanT=None,chanP=None,khuyuT=None,khuyuP=None,cotayT=(0,0,0),cotayP=(0,0,0),bantayT=.35,bantayP=.35,nhin=(0,0),miT=0.,miP=0.,miduoi=0.,tron=0.,mayT=0.,mayP=0.,nghieng=0.,mieng=(0,0,0),cuoi=0.,lech=0.,ma=0.,tai=0.,gio=None,dich_hong=(0,0,0))
    def __init__(s):s.J={};s.mon=[];s.ham_rieng=[];s.keo={};s.vang={};s.mac=dict(s.MAC)
    def gan(s,luoi,W):
        """gắn lưới vào xương: W là tên xương (đi cứng) hoặc dict tên->trọng số"""
        s.mon.append((luoi,W,[]));return luoi
    def them_long(s,luoi,**k):
        l=Long(luoi,**k)
        for q in s.mon:
            if q[0] is luoi:q[2].append(l)
        else:s.__dict__.setdefault('long_',{}).setdefault(luoi.ten,[]).append(l)
        return l
    def dich(s,x,M):
        """điểm đích: (x,y,z) theo gốc nhân vật, hoặc ('tên xương',(x,y,z) lúc nghỉ)"""
        return ap(M[x[0]],np.asarray(x[1],float)[None])[0] if isinstance(x[0],str) else ap(M['goc'],np.asarray(x[:3],float)[None])[0]
    def tinh_xuong(s,p):
        g=p['goc'];n=p['nen'];q=1/math.sqrt(1+n);J=s.J;M={'goc':ma(quay(A(0,0,1),g[3] if len(g)>3 else 0),A(0,0,0),np.asarray(g[:3],float)) if p.get('goc4') is None else np.asarray(p['goc4'],float)};S=np.eye(4);S[0,0]=S[1,1]=q;S[2,2]=1+n;M['nen']=M['goc']@ma(xoay(*p['lan']),J['hong'])@S;kd=getattr(s,'CO_DAU',1.)
        h=p['hong'];d=p.get('dich_hong',(0,0,0));M['hong']=M['nen']@ma(xoay(*h),J['hong'],J['hong']+np.asarray(d,float))
        for b in('bung','nguc','co','dau'):M[b]=M[s.CHA[b]]@ma(xoay(*p[b])*(kd if b=='dau' else 1),J[b],J[b]+(np.asarray(getattr(s,'NHAC_DAU',(0,0,0))) if b=='dau' else 0))
        for c,cha,hai in(('tay','nguc',('vai','khuyu','cotay')),('chan','hong',('hang','goi','mat'))):
            for e,sg in(('T',1),('P',-1)):
                a0,e0,w0=(J[x+e] for x in hai);a=ap(M[cha],a0[None])[0];t=p[c+e];t=ap(M[cha] if c=='tay' else M['goc'],w0[None])[0] if t is None else s.dich(t,M);cuc0=chuan(e0-(a0+w0)/2);cuc=p.get(hai[1]+e);R=M['nguc' if c=='tay' else 'goc'][:3,:3];cuc=R@chuan(np.asarray(cuc if cuc is not None else(s.CUC[c][0]*sg,*s.CUC[c][1:]),float))
                k,t=khop2(a,t,np.linalg.norm(e0-a0),np.linalg.norm(w0-e0),cuc,getattr(s,'GIAN',1.12))
                for ten,(u0,v0),(u,v) in((c+'1'+e,(a0,e0),(a,k)),(c+'2'+e,(e0,w0),(k,t))):
                    F0,F1=khung_dot(u0,v0,cuc0),khung_dot(u,v,cuc);l=np.linalg.norm(v-u)/np.linalg.norm(v0-u0);M[ten]=ma(F1@np.diag([l,1/math.sqrt(l),1/math.sqrt(l)])@F0.T,u0,u)
                if c=='tay':
                    R=M['tay2'+e][:3,:3];U,_,Vt=np.linalg.svd(R);M['ban'+e]=ma(U@Vt@xoay(*p['cotay'+e]),w0,t);s.ngon(M,e,sg,p['bantay'+e])
                else:
                    ch=p['chan'+e];gx=ch[3] if ch is not None and not isinstance(ch[0],str) and len(ch)>3 else 0.;gz=ch[4] if ch is not None and not isinstance(ch[0],str) and len(ch)>4 else 0.;
                    if ch is not None and isinstance(ch[0],str):gx,gz=(tuple(ch[2:])+(0,0))[:2]
                    M['ban_chan'+e]=ma((M[ch[0]] if ch is not None and isinstance(ch[0],str) else M['goc'])[:3,:3]@xoay(gx,0,gz),w0,t)
        return M
    CUC={'tay':(.55,.75,-.35),'chan':(.12,-1.,.1)}
    def ngon(s,M,e,sg,nam):
        for ten,cha,p,truc,g in getattr(s,'NGON',{}).get(e,[]):M[ten]=M[cha]@ma(quay(truc,g*nam),p)
    def day(s,k):return {**s.mac,**k}
    def nam(s,p):
        """namT, namP=(x,y,z): đưa LÒNG BÀN TAY tới đúng điểm đó (cán chổi, mép mâm, mặt đất), tự dò cổ tay"""
        for e in 'TP':
            w=p.get('nam'+e)
            if w is None:continue
            w=np.asarray(w,float);t=w.copy()
            for _ in range(6):p['tay'+e]=t;s.M=s.tinh_xuong(p);dd=ap(np.linalg.inv(s.M['goc']),s.diem('tay'+e)[None])[0];t=t+(w-dd)*.9
            p['tay'+e]=t
        return p
    def dat(s,khung=None,**k):
        p=s.p=s.nam(s.day(k));M=s.M=s.tinh_xuong(p);s.lx=s.vang.get(khung,{})
        if p.get('gio_tai') is not None:s.lx={k:v+(np.linalg.inv(M['dau'])[:3,:3]@np.asarray(p['gio_tai'],float) if k.startswith('tai') else 0) for k,v in {'taiT':np.zeros(3),'taiP':np.zeros(3),**s.lx}.items()}
        for l,W,L in s.mon:
            V=l.V0
            if hasattr(l,'bien'):V=l.bien(p)
            if isinstance(W,str):V=ap(M[W],V)
            else:V=sum(w[:,None]*ap(M[b],V) for b,w in W.items())
            l.dat(V)
            for x in L:x.dat(V,p['gio'],x.ep(p) if hasattr(x,'ep') else None)
        for f in s.ham_rieng:f(s,p,M)
        bpy.context.view_layer.update()
    def rieng(s,f):s.ham_rieng.append(f)
    def dien(s,ham,tu,den,fps=24,mem=24):
        """tính trước đồ kéo lê: ham(khung)->dict thông số. Chạy đà `mem` khung trước cho lò xo yên"""
        K=[tu]*mem+list(range(tu,den+1));Q={t:[] for t in s.keo}
        for k in K:
            M=s.tinh_xuong(s.nam(s.day(ham(k))))
            for t,(b,goc,ngon,lx) in s.keo.items():Q[t].append((M[b],ap(M[b],np.stack([goc,ngon]))))
        for t,(b,goc,ngon,lx) in s.keo.items():
            G=np.array([q[1][1] for q in Q[t]]);X=lx.chay(G,fps)
            for i,k in enumerate(K):
                if i>=mem:s.vang.setdefault(k,{})[t]=np.linalg.inv(Q[t][i][0])[:3,:3]@(X[i]-G[i])
        s.ham=ham
    def khung(s,k):s.dat(k,**s.ham(k))
def uon(V,goc,ngon,vang,mu=1.4,u=None):
    """bẻ một món dài (tai, đuôi) theo độ văng ở ngọn"""
    d=np.asarray(ngon)-goc;L=np.linalg.norm(d);u=cl(((V-goc)@d)/(L*L)) if u is None else u;t=np.cross(d,d+vang);g=np.linalg.norm(t)
    if g<1e-7:return V
    a=math.atan2(g,d@(d+vang));return goc+np.einsum('nij,nj->ni',quay(t,cl(a,-1.2,1.2)*u**mu),V-goc)
# ---------- cảnh chụp thử
def canh(w=1080,h=1080,mau=64,ti=1.,nen='#d9cccb',sach=True):
    if sach:bpy.ops.wm.read_factory_settings(use_empty=True)
    S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=mau;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.max_bounces=7;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=6;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False;S.cycles_curves.shape='RIBBONS'
    S.render.resolution_x,S.render.resolution_y=w,h;S.render.resolution_percentage=round(ti*100);S.render.image_settings.file_format='PNG';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.22
    if nen:
        W=bpy.data.worlds.new('t');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(*lin('#e6dcdc'),1);W.node_tree.nodes['Background'].inputs[1].default_value=.75
        m,b,_=vl('phong_chup',mau=nen,nham=.9);g=np.linspace(0,PI/2,16);y=np.r_[-9,2.2+1.5*np.sin(g),3.7];z=np.r_[0,1.5-1.5*np.cos(g),9];x=np.array([-12,12.]);V=np.stack([np.repeat(x[None],len(y),0).ravel(),np.repeat(y,2),np.repeat(z,2)],-1);F=luoi_o(len(y),2,False);Luoi('phong',V,F,m)
        for ten,vi,nhin,cs,co,mau_ in(('chinh',(-2.4,-4.2,3.6),(0,0,1),250,2.2,'#fff1e0'),('dem',(3.2,-3.2,1.8),(0,0,1.1),80,2.4,'#eef0ff'),('vien',(1.8,2.6,3.2),(0,0,1.3),170,1.1,'#ffe2c0'),('vien2',(-2.4,2.4,2.4),(0,0,1.3),70,1.,'#dfe6ff'),('diem_mat',(-1.3,-5.5,2.9),(0,0,1.5),26,1.0,'#ffffff')):den(ten,vi,nhin,cs,co,mau_)
    return S
def den(ten,vi,nhin,cs,co=1.,mau='#ffffff'):
    l=bpy.data.lights.new(ten,'AREA');l.energy=cs;l.size=co;l.color=lin(mau);l.shape='DISK';o=bpy.data.objects.new(ten,l);bpy.context.scene.collection.objects.link(o);o.location=vi;o.rotation_euler=(Vector(nhin)-Vector(vi)).to_track_quat('-Z','Y').to_euler();o.visible_glossy=ten not in('dem','chinh');o.visible_diffuse=ten!='diem_mat';o.visible_transmission=ten!='diem_mat';return o
def may_quay(vi,nhin,mm=70,f=4.,net=None):
    S=bpy.context.scene
    if S.camera is None:c=bpy.data.cameras.new('may');S.camera=bpy.data.objects.new('may',c);S.collection.objects.link(S.camera)
    o=S.camera;c=o.data;c.lens=mm;c.dof.use_dof=f is not None;c.dof.aperture_fstop=f or 8;o.location=vi;d=Vector(nhin)-Vector(vi);c.dof.focus_distance=net or d.length;o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
def chup(duong_dan):
    import time;t=time.time();bpy.context.scene.render.filepath=os.path.abspath(duong_dan);bpy.ops.render.render(write_still=True);return time.time()-t
