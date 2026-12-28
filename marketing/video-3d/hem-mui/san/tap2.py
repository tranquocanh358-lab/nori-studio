"""Đồ và đèn riêng của tập 2 "Té lần thứ 47". san.dung(gio, tap=2) gọi vào đây; tap=None thì sân y như cũ.

them(): ván bật, ba ghế đỏ, chữ trên mặt dốc, vệt dạ quang theo đúng duong.duong_de, vết mâm (ẩn), 47 vạch phấn
nguon(muc): 1 = có điện như 'dem', 0 = cúp điện. Đặt khoá theo khung được: nguon(.3, khung=40)
den_xe(t): đèn xe trên cầu quét, gọi mỗi khung với t giây (khi muc=0 mới thấy)"""
import bpy,bmesh,math,os,random
from mathutils import Vector
import duong as D
from van import V,lin,xong,hop,tron_xoay
import san as S
DQ='#5cffb0'
def _hinh(v,f,vec=None): return v.n('TexImage',{'Vector':vec or v.n('TexCoord').outputs['UV']},image=bpy.data.images.load(os.path.join(S.D,'tx',f),check_existing=True)).outputs
def luoi(ten,P,uv,m,day=0):
    """lưới từ bảng điểm P[i][j], uv cùng cỡ"""
    bm=bmesh.new();l=bm.loops.layers.uv.new();A=[[bm.verts.new(p)for p in h]for h in P]
    for i in range(len(A)-1):
        for j in range(len(A[0])-1):
            f=bm.faces.new((A[i][j],A[i+1][j],A[i+1][j+1],A[i][j+1]));f.smooth=True
            for q,(a,b)in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))):q[l].uv=uv[a][b]
    o=xong(ten,bm,m)
    if day:q=o.modifiers.new('day','SOLIDIFY');q.thickness=day;q.offset=-1
    return o
def vl_dan(ten,f,mau=None,nh=.55,sang=0.):
    """hình dán trong suốt. mau: thay màu tranh"""
    v=V(ten);A=_hinh(v,f);a=v.toan('MULTIPLY',A[1],v.dai(v.on(9,8,v.toado('Object'),.75),.33,.45,.15,1));v.dat(Base_Color=lin(mau)if mau else A[0],Alpha=a,Roughness=nh)
    if mau:v.dat(Emission_Color=lin(mau),Emission_Strength=sang)
    return v.m
def vl_ghe(ten,h,h2):
    """nhựa đúc: chỗ ngồi mòn bóng nhạt màu, chân lấm bùn, xước li ti"""
    v=V(ten);o=v.toado('Object');z=v.n('SeparateXYZ',{0:o}).outputs[2];k=v.on(6,8,o,.7);x=v.on(3,9,v.toado('Object',(30,3,30)),.7);c=v.tron(v.dai(k,.35,.7,0,.8),lin(h),lin(h2));c=v.tron(v.toan('MULTIPLY',v.dai(x,.6,.68),.4),c,lin('#ffb0a4'));c=v.tron(v.toan('MULTIPLY',v.dai(z,0,.13,1,0),v.dai(k,.3,.6)),c,lin('#4a3a38'));c=v.tron(v.toan('MULTIPLY',v.dai(z,.40,.415),v.dai(k,.4,.65,.1,.55)),c,lin('#ff8a78'))
    return v.dat(Base_Color=c,Roughness=v.dai(k,.3,.7,.26,.5),Normal=v.bump(v.tron(.5,x,v.on(60,4,o)),.12,.003),Subsurface_Weight=.12,Subsurface_Radius=(.03,.008,.006),Subsurface_Scale=.3)
_ghe={}
def ghe(x,y,r,m,ten='ghe-tap2'):
    """ghế nhựa đúc liền: mặt vuông bo góc có gờ và lỗ xách, thân loe, khoét vòm bốn mặt, gân ngang"""
    if m.name not in _ghe or _ghe[m.name].name not in bpy.data.meshes:
        bm=bmesh.new();n=96
        def vg(a,rc):
            q=[]
            for i in range(n):
                t=i/n*math.tau;c,s=math.cos(t),math.sin(t);e=2/(2+ (a/max(rc,1e-3)-1)*2.2);q.append((a*math.copysign(abs(c)**e,c),a*math.copysign(abs(s)**e,s)))
            return q
        pr=[(.016,.411,.016),(.03,.4145,.03),(.09,.4175,.05),(.128,.418,.045),(.138,.421,.045),(.146,.420,.045),(.151,.412,.045),(.152,.392,.045),(.153,.366,.045),(.159,.362,.045),(.160,.343,.045)]+[(.160+.034*(.343-z)/.343,z,.045)for z in(.33,.318,.306,.294,.282,.27,.24,.2,.165,.15,.12,.08,.04,0)]
        V_=[[bm.verts.new((*p,z))for p in vg(a,c)]for a,z,c in pr]
        for A,B,(a,z,_),(a2,z2,_)in zip(V_,V_[1:],pr,pr[1:]):
            for i in range(n):
                j=(i+1)%n
                if (z+z2)/2<.30 and abs(((i+.5)+12)%24-12)<6:continue            # khoét bốn mặt theo đúng cột lưới, mép chân thẳng
                bm.faces.new((A[i],B[i],B[j],A[j]))
        for q in[q for q in bm.verts if not q.link_faces]:bm.verts.remove(q)
        for s in(-1,1):
            for tr in(0,1):
                w,zz=(.176,.157)
                for a,b in((-.115,.115),):
                    C=[(a,s*(w-.010),zz-.012),(b,s*(w-.010),zz-.012),(b,s*(w-.010),zz+.012),(a,s*(w-.010),zz+.012),(a,s*w,zz-.012),(b,s*w,zz-.012),(b,s*w,zz+.012),(a,s*w,zz+.012)]
                    if tr:C=[(q[1],q[0],q[2])for q in C]
                    U=[bm.verts.new(q)for q in C]
                    for f in((0,1,2,3),(4,5,6,7),(0,1,5,4),(3,2,6,7)):bm.faces.new([U[k]for k in f])
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces);o=xong(ten,bm,m);k=o.modifiers.new('day','SOLIDIFY');k.thickness=.0045;k.offset=0;k=o.modifiers.new('bo','BEVEL');k.width=.0014;k.segments=2;k.limit_method='ANGLE';_ghe[m.name]=o.data
        return S.vat(o,(x,y,0),(0,0,r))
    g=next(o for o in bpy.data.objects if o.data==_ghe[m.name]);return S.vat(S.ban_sao(g),(x,y,0),(0,0,r))
def van_bat(go,thep):
    B=D.BAT;x0,x1=B['x']-B['rong']/2,B['x']+B['rong']/2;n=20;R=B['R'];pr=[(B['chan']+R*math.sin(a),R-R*math.cos(a))for a in(math.radians(B['goc'])*i/n for i in range(n+1))]
    v=V('mat-bat');o=v.toado('Object');k=v.on(5,8,v.toado('Object',(5,.6,5)),.65);c=v.tron(v.dai(k,.3,.7),lin('#a8743c'),lin('#dfb273'));vet=v.dai(v.on(3,9,v.toado('Object',(16,.5,1)),.6),.54,.68,0,.75);c=v.tron(vet,c,lin('#2a2028'));c=v.tron(v.toan('MULTIPLY',v.dai(v.n('SeparateXYZ',{0:o}).outputs[1],B['mep']-.16,B['mep']-.15),.9),c,v.tron(v.dai(v.on(7,8,o),.42,.5),lin('#e8323c'),lin('#a8743c')))
    v.dat(Base_Color=c,Roughness=v.dai(k,.3,.7,.42,.7),Normal=v.bump(k,.25,.006));luoi('mat-bat',[[(x,y,z+.012)for x in(x0,x1)]for y,z in pr],[[(x,y)for x in(0,1)]for y,z in pr],v.m,.018)
    ho=S.vl_son('son-hong-bat','hong.jpg','#b98a55',.66,xam=.03)
    for x,d in((x0+.012,-.018),(x1-.012,.018)):     # hai hông ván ép
        bm=bmesh.new();l=bm.loops.layers.uv.new();P=[(y,z)for y,z in pr]+[(B['mep'],0)];f=bm.faces.new([bm.verts.new((x,y,max(z-.006,0)))for y,z in P])
        for q in f.loops:q[l].uv=((q.vert.co.y-B['chan'])/2.1+.18,q.vert.co.z/1.26+.30)
        q=xong('hong-bat',bm,ho,False);q.modifiers.new('day','SOLIDIFY').thickness=.018
    for i in range(1,6):                            # xương và lưng hở nhìn từ phía sau
        y,z=pr[int(i*n/5)];S.vat(hop('xuong',B['rong']-.05,.036,max(.04,z-.02),go,.003),(B['x'],y-.02,max(.04,z-.02)/2))if z>.07 else 0
    for x in(-.2,.2):S.vat(hop('xuong',.036,.03,B['cao']-.03,go,.003),(B['x']+x,B['mep']+.012,(B['cao']-.03)/2),(0,0,0))
    S.vat(hop('xuong',B['rong']-.03,.03,.07,go,.003),(B['x'],B['mep']+.012,.035))
    y,z=pr[-1];S.ong('mep-bat',[(x0-.005,y,z+.008),(x1+.005,y,z+.008)],.0125,thep);S.vat(hop('nep-chan',B['rong'],.10,.004,thep,.001),(B['x'],B['chan']+.03,.004),(2,0,0))
    for x in(-.42,-.2,.02,.24,.42):
        for j in(3,8,13,18):q=S.vat(tron_xoay('vit',[(.007,0),(.006,.0015),(.001,.002)],thep,10,'z'),(B['x']+x,pr[j][0],pr[j][1]+.0125));q.rotation_euler=(math.radians(B['goc'])*j/n,0,0)
def _hien(v):
    n=v.n('Value');n.name='toi-dau';n.outputs[0].default_value=0.;x=v.n('SeparateXYZ',{0:v.n('TexCoord').outputs['UV']}).outputs;return x,v.dai(v.toan('SUBTRACT',n.outputs[0],x[0]),0,.004)
def _vl_ngoc():
    v=V('vet-ngoc');x,h=_hien(v);r=v.toan('ABSOLUTE',v.toan('SUBTRACT',v.toan('ADD',x[1],v.toan('MULTIPLY',v.toan('SUBTRACT',v.on(1.6,3,v.toado('UV',(26,1,1))),.5),.10)),.5));loi=v.dai(r,.035,.075,1,0);soi=v.toan('MULTIPLY',v.dai(v.on(3,6,v.toado('UV',(5,46,1)),.7),.50,.60),v.dai(r,.05,.17,1,0));quang=v.toan('MULTIPLY',v.toan('POWER',v.dai(r,.02,.5,1,0),3.),.30)
    a=v.toan('MAXIMUM',v.toan('MAXIMUM',loi,v.toan('MULTIPLY',soi,.75)),quang);return v.dat(Base_Color=(0,0,0,1),Emission_Color=v.tron(loi,lin('#12f0cf'),lin('#c8fff2')),Emission_Strength=v.toan('ADD',v.toan('MULTIPLY',loi,9.),5.),Alpha=v.toan('MULTIPLY',a,h),Roughness=1.)
def _vl_bac():
    v=V('vet-bac');x,h=_hien(v);A=_hinh(v,'vet-bac.png');return v.dat(Base_Color=v.tron(.25,A[0],lin('#cfd6de')),Alpha=v.toan('MULTIPLY',A[1],h),Metallic=.55,Roughness=.24,Emission_Color=lin('#f3f7ff'),Emission_Strength=.22)
_MOC=[(0,0),(1,1)]
def vet(t,loai='ngoc',khung=None):
    """vệt trên cột hiện tới chỗ Dê đang đứng ở giây t của duong_de; t=99 là đủ, t=0 là chưa có"""
    if t<_MOC[0][0]:u=0.
    else:
        i=max(k for k,q in enumerate(_MOC)if q[0]<=t);a,b=_MOC[i],_MOC[min(i+1,len(_MOC)-1)];u=a[1]+(b[1]-a[1])*((t-a[0])/(b[0]-a[0])if b[0]>a[0]else 1)
    o=bpy.data.materials['vet-'+loai].node_tree.nodes['toi-dau'].outputs[0];o.default_value=min(u,1)*1.01
    for q in bpy.data.objects:
        if q.name.startswith('vet-'+loai)and khung is None:q.hide_render=u<=0
    if khung is not None:o.keyframe_insert('default_value',frame=khung)
def an(nhom,co=True):
    """giấu đồ theo khung: 'bat' ván bật, 'ghe' ba ghế đỏ, 'quay' quầy trà"""
    for o in list(bpy.data.objects):
        if o.name.startswith({'bat':('mat-bat','hong-bat','mep-bat'),'ghe':('ba-ghe',),'quay':('quay-tra',)}[nhom])or(nhom=='bat'and o.get('bat')):
            for c in[o,*o.children_recursive]:c.hide_render=co
def _vet(ten,m,bx,P,L0,LT,rong,doan):
    H=[];U=[];l=L0
    for i,(p,n)in enumerate(P):
        a,b=Vector(P[max(i-1,0)][0]),Vector(P[min(i+1,len(P)-1)][0]);h=(b-a).normalized();n=Vector(n);s=h.cross(n).normalized();p=Vector(p);l+=0 if not i else(p-Vector(P[i-1][0])).length;H.append([]);U.append([])
        for j in range(9):
            w=(j/8-.5)*rong;q=p+s*w
            if doan=='cot':d=Vector((q.x-D.COT[0],q.y-D.COT[1],0)).normalized()*(D.COT[2]+bx);q=Vector((D.COT[0]+d.x,D.COT[1]+d.y,q.z))
            H[-1].append(q);U[-1].append((l/LT,j/8))
    return luoi(ten,H,U,m)
def them(go,thep):
    import nha,do_san;nha.quanh();Q=D.QUAY;do_san.quay_tra(Q['x'],Q['y'],Q['rong'],Q['sau']);nho=do_san.nho_vat()
    cu=set(bpy.data.objects);van_bat(go,thep)
    for o in set(bpy.data.objects)-cu:o['bat']=1
    do=vl_ghe('ghe-tap2-do','#e0202c','#c0141f');rd=random.Random(3)
    for i,(x,y)in enumerate(D.GHE):ghe(x+rd.uniform(-.012,.012),y,rd.uniform(-5,5),do).name=f'ba-ghe-{i+1}'
    d=D.DOC;n=26;xt=d['chan'];P=[[(xt-(d['R']-.004)*math.sin(a),y,d['R']-(d['R']-.004)*math.cos(a)+.012)for y in(d['y0'],d['y1'])]for a in(d['a']*i/n for i in range(n+1))]
    luoi('chu-mat-doc',P,[[(j,i/n)for j in(0,1)]for i in range(n+1)],vl_dan('son-mat-doc','mat-doc.png',nh=.42))
    # vệt dạ quang sơn sẵn: mũi tên trên sàn từ chân dốc tới cột và nửa vòng đầu trên cột
    dq=vl_dan('son-da-quang','da-quang.png','#c9f7a8',.6);E=D.DE;san=[((*p[:2],.004),(0,0,1))for p,k in zip(E.p,E.k)if k=='luot_san'][::2];r=D.COT[2]+.004;cot=[];gio=[]
    for t,p,k in list(zip(E.t,E.p,E.k))[::2]:
        if k=='len_cot':a=math.atan2(p[1]-D.COT[1],p[0]-D.COT[0]);cot.append(((D.COT[0]+r*math.cos(a),D.COT[1]+r*math.sin(a),max(.30,p[2])),(math.cos(a),math.sin(a),0)));gio.append(t)
    L=lambda P:sum(math.dist(a[0],b[0])for a,b in zip(P,P[1:]));l1,l2=L(san),L(cot);san=[q for q in san if q[0][0]<2.72];n=next(i for i in range(len(cot))if L(cot[:i+1])>3.1)
    _vet('vet-dq-san',dq,.004,san,0,l1+4.5,.62,'san');_vet('vet-dq-cot',dq,.004,cot[:n],l1,l1+4.5,.50,'cot')
    # vệt mâm: 'ngoc' đang cháy trong tối, 'bac' là vệt xước còn lại. vet(t) cho hiện tới đâu theo giờ của duong_de
    global _MOC;_MOC=[(gio[i],L(cot[:i+1])/l2)for i in range(len(cot))]
    _vet('vet-ngoc',_vl_ngoc(),.010,cot,0,l2,.46,'cot');_vet('vet-bac',_vl_bac(),.008,cot,0,l2,.26,'cot');vet(0,'ngoc');vet(0,'bac')
    import phan;phan.tren_san();phan.tren_cot()
# ----- cúp điện
CHU_KY=2.9
def _dien(ten,k,loc,den,e,mau,co=.3,goc=50,mo=.5):
    l=bpy.data.lights.new(ten,k);l.energy=e;l.color=lin(mau)[:3]
    if k=='SPOT':l.spot_size=math.radians(goc);l.spot_blend=mo;l.shadow_soft_size=co
    elif k=='AREA':l.size=co
    o=bpy.data.objects.new(ten,l);S.col().link(o);o.location=loc;o.rotation_euler=(Vector(den)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o['cup']=e;return o
def dung_cup():
    """thêm bộ đèn cúp điện bên cạnh bộ đèn đang có; gọi một lần, sau khi đã dựng đèn 'dem'"""
    for o in bpy.data.objects:
        if o.type=='LIGHT':o['co_dien']=o.data.energy
    _dien('cup-troi-trai','AREA',(-7.5,-3,5.2),(.5,0,.6),400,'#4f74ff',4.5);_dien('cup-troi-phai','AREA',(7.5,-1,5.0),(-.5,.5,.8),330,'#6f7cff',4.);_dien('cup-tuong','AREA',(0,3.0,5.6),(0,5,2.2),42,'#5c74ff',5.)
    _dien('cup-vien','AREA',(0,4.3,5.9),(0,-1.5,.6),620,'#86b4ff',3.2);_dien('cup-xe-1','SPOT',(-8,-9,6),(0,2,1),0,'#ffe3b5',.12,40,.35);_dien('cup-xe-2','SPOT',(-8,-9,6),(0,2,1),0,'#ffe3b5',.12,40,.35)
    W=bpy.context.scene.world;W['co_dien']=W.node_tree.nodes['Background'].inputs[1].default_value
    for m in bpy.data.materials:
        if m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED'and m.name.split('.')[0]in('neon-hong','neon-ngoc','neon-vang','bong-den')or n.type=='BSDF_PRINCIPLED'and m.name.startswith('kinh-#'):
                    m['co_dien']=n.inputs['Emission Strength'].default_value;n.inputs['Base Color'].default_value=[c*.22 for c in n.inputs['Emission Color'].default_value[:3]]+[1];n.inputs['Roughness'].default_value=.2
                if n.type=='BSDF_PRINCIPLED'and(m.name.startswith('cs')or m.name=='nha-den'):m['co_dien']=n.inputs['Emission Strength'].default_value;m['con']=.12
                if n.type=='EMISSION'and m.name.startswith('luong'):m['co_dien']=1.;m['mau']=list(n.inputs[0].default_value)
    # bớt sáng, bớt rực màu sơn phía sau khi cúp điện: (độ rực, độ sáng) lúc muc=0
    for ten,(sa,va)in{'tranh-tuong':(.62,.20),'son-ban':(.62,.20),'son-cot':(.75,.50),'ket0':(.65,.24),'ket1':(.65,.24),'ket2':(.65,.24),'ket3':(.65,.24)}.items():
        m=bpy.data.materials.get(ten)
        if not m:continue
        t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED').inputs['Base Color'];h=t.nodes.new('ShaderNodeHueSaturation');h.name='toi'
        if b.links:t.links.new(b.links[0].from_socket,h.inputs['Color'])
        else:h.inputs['Color'].default_value=b.default_value
        t.links.new(h.outputs[0],b);m['toi']=(sa,va)
    nguon(0);den_xe(.75)
def nguon(muc,khung=None):
    k=lambda o,p:khung is None or o.keyframe_insert(p,frame=khung)
    for o in bpy.data.objects:
        if o.type=='LIGHT':
            if'co_dien'in o:o.data.energy=o['co_dien']*muc;k(o.data,'energy')
            elif'cup'in o and'xe'not in o.name:o.data.energy=o['cup']*(1-muc);k(o.data,'energy')
    b=bpy.context.scene.world.node_tree.nodes['Background'].inputs[1];b.default_value=bpy.context.scene.world['co_dien']*muc+1.25*(1-muc);k(b,'default_value')
    for m in bpy.data.materials:
        if'co_dien'in m:
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED':n.inputs['Emission Strength'].default_value=m['co_dien']*(m.get('con',0)+(1-m.get('con',0))*muc);k(n.inputs['Emission Strength'],'default_value')
                if n.type=='EMISSION':n.inputs[0].default_value=[c*muc for c in m['mau'][:3]]+[1];k(n.inputs[0],'default_value')
        if'toi'in m:
            h=m.node_tree.nodes['toi']
            for i,x in zip(('Saturation','Value'),m['toi']):h.inputs[i].default_value=x+(1-x)*muc;k(h.inputs[i],'default_value')
    for ten,s in(('son-da-quang',5.),):
        m=bpy.data.materials.get(ten)
        if m:
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED':n.inputs['Emission Color'].default_value=lin(DQ);n.inputs['Emission Strength'].default_value=s*(1-muc);k(n.inputs['Emission Strength'],'default_value')
    bpy.context.scene['nguon']=muc
def den_xe(t,khung=None):
    """một xe chạy ngang mỗi CHU_KY giây: hai đèn pha trôi từ trái qua phải, bóng cột quét qua sân và tranh tường"""
    u=(t%CHU_KY)/CHU_KY;s=max(0,math.sin(math.pi*min(1,u/.72)))**1.3 if u<.72 else 0;x=-9+u/.72*18
    for i in(1,2):
        o=bpy.data.objects[f'cup-xe-{i}'];o.location=(x+(i-1)*1.5,-10.5,4.6);den=Vector((x*.38+(i-1)*.5,3.,1.7));o.rotation_euler=(den-o.location).to_track_quat('-Z','Y').to_euler();o.data.energy=4200*s*(1-bpy.context.scene.get('nguon',0))
        if khung is not None:o.keyframe_insert('location',frame=khung);o.keyframe_insert('rotation_euler',frame=khung);o.data.keyframe_insert('energy',frame=khung)
