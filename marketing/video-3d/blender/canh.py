# Nhận khung xuất từ three.js (xuat.js) rồi dựng thành cảnh Blender: lưới, lông mọc từ gốc cố định, chất liệu, đèn, máy quay.
# Lưới giữ nguyên qua các khung, chỉ thay vị trí đỉnh và vận tốc (để nhòe chuyển động). Gốc sợi lông gieo một lần nên không nhấp nháy.
import bpy,json,base64,io,os,math,numpy as np
from mathutils import Vector,Matrix
f4=lambda s:np.frombuffer(base64.b64decode(s),'<f4')
def lin(h):
    c=[int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)
def chuan(v):return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def phap(P,F):
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
    for i in range(3):
        for k in range(3):N[:,k]+=np.bincount(F[:,i],n[:,k],len(P))
    return chuan(N)
class Vat:
    """Một vật: hàn các đỉnh trùng ở đường nối uv để bề mặt liền"""
    def __init__(s,ten,l,P):
        s.ten,s.l=ten,l;m=l['dem'];n=l['n'];ix=np.frombuffer(base64.b64decode(l['ix']),'<u4').reshape(-1,3).astype(int);nm=f4(l['nm']).reshape(-1,3);lp=f4(l['lp']).reshape(-1,3)
        k=np.c_[np.round(lp/2e-4),np.round(nm*(0 if ten in('chan','nem') else 2))];_,rep,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
        if len(lp)==0 or np.ptp(lp)<1e-6:rep=np.arange(m);inv=rep
        F=inv[ix];ok=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]);s.ok=ok;s.rep=np.concatenate([rep+i*m for i in range(n)]);s.F=np.concatenate([F[ok]+i*len(rep) for i in range(n)])
        me=s.me=bpy.data.meshes.new(ten);me.vertices.add(len(s.rep));me.loops.add(len(s.F)*3);me.polygons.add(len(s.F));me.loops.foreach_set('vertex_index',s.F.ravel().astype('i4'));me.polygons.foreach_set('loop_start',np.arange(0,len(s.F)*3,3,dtype='i4'));me.vertices.foreach_set('co',P[s.rep].ravel());me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(s.F),bool))
        if l.get('uv'):
            u=me.uv_layers.new(name='uv');uv=f4(l['uv']).reshape(-1,2)[ix[ok]].reshape(-1,2);u.data.foreach_set('uv',np.tile(uv,(n,1)).ravel())
        if l.get('mau'):
            s.C=f4(l['mau']).reshape(-1,3);a=me.color_attributes.new('mau','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[s.C[s.rep%m],np.ones(len(s.rep))].astype('f4').ravel())
        if l.get('mi'):
            c=f4(l['mi']).reshape(-1,3);a=me.color_attributes.new('mau','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[c[s.rep//m],np.ones(len(s.rep))].astype('f4').ravel())
        g=lp
        if ten=='chan':g=np.array([[(k/78-.5)*6.3,(1-j/62)*4.25,0] for j in range(63) for k in range(79)],'f4')
        if ten=='nem':g=np.array([[(k/34-.5)*5.2,j/40*6.75,0] for j in range(41) for k in range(35)],'f4')
        s.goc=g;a=me.attributes.new('goc','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',g[s.rep%m].astype('f4').ravel())
        o=s.o=bpy.data.objects.new(ten,me);bpy.context.scene.collection.objects.link(o)
        if l.get('nhom'):
            t=np.zeros(len(ix),'i4')
            for a,b,c in l['nhom']:t[a//3:(a+b)//3]=c
            s.mi=np.tile(t[ok],n);me.polygons.foreach_set('material_index',s.mi)
    def dat(s,P,V=None):
        s.me.vertices.foreach_set('co',P[s.rep].ravel());a=s.me.attributes.get('velocity')
        if V is not None:
            a=a or s.me.attributes.new('velocity','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',V[s.rep].ravel())
        elif a:s.me.attributes.remove(a)
        s.me.update()
DIEM=6
class Long:
    """Lông: gieo gốc theo diện tích lúc nghỉ, chụm thành lọn, cong theo chiều chải; mỗi khung chỉ dời gốc theo da"""
    def __init__(s,vat,dai,day,ngan,goc,mau=None,chai=(0,-.55,.15),bk=.0062,xoan=.35,hat=1,lon=260,chum=.42,to=None):
        from scipy.spatial import cKDTree
        s.vat=vat;r=np.random.default_rng(abs(hash(0))+hat);F=vat.F;goc=goc[vat.rep].astype(float);ngan=ngan[vat.rep];e1,e2=goc[F[:,1]]-goc[F[:,0]],goc[F[:,2]]-goc[F[:,0]];A=np.linalg.norm(np.cross(e1,e2),axis=1)/2
        A=A*(ngan[F].mean(1)>.004);tong=A.sum();n=s.n=int(tong*day);t=s.t=r.choice(len(F),n,p=A/tong);u,v=r.random(n),r.random(n);k=u+v>1;u[k],v[k]=1-u[k],1-v[k];s.b=np.c_[1-u-v,u,v]
        G=(goc[F[t]]*s.b[...,None]).sum(1);N=phap(goc,F);s.nn=n;nm=chuan((N[F[t]]*s.b[...,None]).sum(1));ng=(ngan[F[t]]*s.b).sum(1)
        L=dai*ng*(.62+.38*r.random(n)**.7);h=np.linspace(0,1,DIEM);c=np.array(chai);ch=c-(nm@c)[:,None]*nm
        # lọn: mỗi sợi ngả ngọn về sợi đầu lọn gần nhất
        m=max(1,int(tong*lon));gi=r.choice(n,m,replace=False);_,g=cKDTree(G[gi]).query(G);g=gi[g];nhieu=r.normal(size=(n,3))*.2;loi=nm+ch*.0+nhieu
        D=np.zeros((n,DIEM,3));wob=r.normal(size=(n,3));pha=r.random(n)*6.28
        for i,x in enumerate(h):
            d=chuan(loi+ch*x*1.1+wob*x*x*.12);D[:,i]=d*(L*x)[:,None]
            D[:,i]+=xoan*.05*L[:,None]*x*np.c_[np.sin(x*7+pha),np.cos(x*6+pha),np.sin(x*5+pha*2)]
        k=(h**1.6*chum)[None,:,None];s_l=np.minimum(1,ng/np.maximum(ng[g],1e-3))[:,None,None];ngon=(G[g]-G)[:,None,:]+D[g]*(L/np.maximum(L[g],1e-6))[:,None,None];D=D*(1-k*s_l)+ngon*k*s_l
        s.D,s.G,s.L,s.nm0=D,G,L,nm;s.R0=s.khung(goc);s.D0=np.einsum('nij,nkj->nki',s.R0,D);s.h=h
        cu=s.cu=bpy.data.hair_curves.new(vat.ten+'_long');cu.add_curves([DIEM]*n);rad=np.tile(bk*np.array([1,.98,.9,.75,.5,.12][:DIEM]),n)*np.repeat(.7+.6*r.random(n),DIEM);a=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',rad.astype('f4'))
        C=(vat.C[vat.rep][F[t]]*s.b[...,None]).sum(1) if mau is None else np.tile(np.array(lin(mau)),(n,1));C=C if to is None else to(G,C);C=np.minimum(1,C*(.93+.16*r.random((n,1))));a=cu.attributes.new('mau','FLOAT_COLOR','CURVE');a.data.foreach_set('color',np.c_[C,np.ones(n)].astype('f4').ravel())
        s.o=bpy.data.objects.new(vat.ten+'_long',cu);bpy.context.scene.collection.objects.link(s.o)
    def khung(s,P):
        F=s.vat.F;t=s.t;N=chuan((phap(P,F)[F[t]]*s.b[...,None]).sum(1));e=P[F[t,1]]-P[F[t,0]];e=chuan(e-(e*N).sum(1)[:,None]*N);return np.stack([e,np.cross(N,e),N],1)
    def tinh(s,P,gio):
        P=P[s.vat.rep].astype(float);R=s.khung(P);g=(P[s.vat.F[s.t]]*s.b[...,None]).sum(1);D=np.einsum('nij,nki->nkj',R,s.D0)
        if gio is not None:D=D+(gio[None,None,:]*(s.h**2)[None,:,None]*.6*s.L[:,None,None])
        return (g[:,None,:]+D).astype('f4')
    def dat(s,P,V,gio,dt):
        X=s.tinh(P,gio);s.cu.position_data.foreach_set('vector',X.ravel());a=s.cu.attributes.get('velocity')
        if V is not None:
            Y=(s.tinh(P+V*dt,gio)-X)/dt;a=a or s.cu.attributes.new('velocity','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',Y.ravel())
        elif a:s.cu.attributes.remove(a)
        s.cu.update_tag()
# ---------- vật liệu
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
def toa(nt,tl=(1,1,1)):
    a=nut(nt,'ShaderNodeAttribute',attribute_name='goc');return nut(nt,'ShaderNodeMapping',{0:a.outputs['Vector'],'Scale':tl}).outputs[0]
def nhieu(nt,v,tl,ct=4,**k):return nut(nt,'ShaderNodeTexNoise',{'Vector':v,'Scale':tl,'Detail':ct,**k}).outputs[0]
def toan(nt,op,*a):return nut(nt,'ShaderNodeMath',dict(enumerate(a)),operation=op).outputs[0]
def go_ghe(nt,b,cao,manh=.5,xa=.05):
    n=nut(nt,'ShaderNodeBump',{'Height':cao,'Strength':manh,'Distance':xa},**{});cu=b.inputs['Normal']
    if cu.is_linked:nt.links.new(cu.links[0].from_socket,n.inputs['Normal'])
    nt.links.new(n.outputs[0],cu)
def dai_mau(nt,f,ds):
    r=nut(nt,'ShaderNodeValToRGB',{0:f});e=r.color_ramp.elements;e[0].position,e[0].color=ds[0][0],(*lin(ds[0][1]),1);e[1].position,e[1].color=ds[-1][0],(*lin(ds[-1][1]),1)
    for p,c in ds[1:-1]:x=e.new(p);x.color=(*lin(c),1)
    return r.outputs[0]
