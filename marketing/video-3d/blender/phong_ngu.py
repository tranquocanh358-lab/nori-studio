# Chất liệu, đèn, trời cho phòng ngủ tập 5. Gán theo tên vật do vao-xuat.js đặt (nhóm_số_màu), không đụng file phim.
import re
from canh import *
TUIMG={}
def anh(d,u):
    if u in d['anh']:
        import tempfile;f=tempfile.mktemp('.png');open(f,'wb').write(base64.b64decode(d['anh'][u].split(',')[1]))
        if u in TUIMG:TUIMG[u].filepath=f;TUIMG[u].reload()
        else:TUIMG[u]=bpy.data.images.load(f)
    return TUIMG.get(u)
KHO={}
def nho(f):
    def g(*a):
        k=(f.__name__,)+a
        if k not in KHO:KHO[k]=f(*a)
        return KHO[k]
    return g
@nho
def go(sang,toi,tl=1.,huong='x'):
    m,b,nt=vl('go',nham=.42,phu=.12,phun=.35);s={'x':(.35,3.2,3.2),'y':(3.2,.35,3.2)}[huong];v=toa(nt,tuple(a*tl for a in s));v=nut(nt,'ShaderNodeVectorMath',{0:v},operation='ADD').outputs[0]
    u=nut(nt,'ShaderNodeObjectInfo').outputs['Random'];w=nut(nt,'ShaderNodeTexNoise',{'Vector':v,'Scale':1.1,'Detail':2,'Distortion':.6}).outputs[0];vong=toan(nt,'FRACT',toan(nt,'MULTIPLY',w,9.));tho=nhieu(nt,nut(nt,'ShaderNodeMapping',{0:v,'Scale':(1,9,9)}).outputs[0],3.,5)
    f=toan(nt,'ADD',toan(nt,'MULTIPLY',vong,.5),toan(nt,'MULTIPLY',tho,.55));c=dai_mau(nt,f,[(.18,toi),(.5,sang),(.85,toi)]);p=nut(nt,'ShaderNodeNewGeometry').outputs['Pointiness'];mon=nut(nt,'ShaderNodeMapRange',{0:p,1:.53,2:.60}).outputs[0]
    x=nut(nt,'ShaderNodeMixRGB',{0:toan(nt,'MULTIPLY',mon,.55),1:c,2:(*lin('#d9a36c'),1)});nt.links.new(x.outputs[0],b.inputs['Base Color']);nt.links.new(nut(nt,'ShaderNodeMapRange',{0:tho,1:.3,2:.7,3:.34,4:.6}).outputs[0],b.inputs['Roughness']);go_ghe(nt,b,f,.35,.03);return m
@nho
def son(mau,cu):
    m,b,nt=vl('son',nham=.38,phu=.25,phun=.25);v=toa(nt);n=nhieu(nt,v,1.3,5);c=dai_mau(nt,n,[(.3,cu),(.65,mau)]);p=nut(nt,'ShaderNodeNewGeometry').outputs['Pointiness'];k=toan(nt,'MULTIPLY',nut(nt,'ShaderNodeMapRange',{0:p,1:.53,2:.58}).outputs[0],nut(nt,'ShaderNodeMapRange',{0:nhieu(nt,v,7,4),1:.45,2:.6}).outputs[0]);x=nut(nt,'ShaderNodeMixRGB',{0:toan(nt,'MULTIPLY',k,.3),1:c,2:(*lin('#cfc7a4'),1)});nt.links.new(x.outputs[0],b.inputs[0]);go_ghe(nt,b,nhieu(nt,nut(nt,'ShaderNodeMapping',{0:v,'Scale':(1,1,.25)}).outputs[0],16,3),.12,.03);return m
def det(nt,v,tl):
    """Vân dệt: hai hướng sợi đan nhau"""
    s=nut(nt,'ShaderNodeSeparateXYZ',{0:v});a=toan(nt,'SINE',toan(nt,'MULTIPLY',s.outputs[0],tl));c=toan(nt,'SINE',toan(nt,'MULTIPLY',s.outputs[1],tl));return toan(nt,'MULTIPLY',a,c)
@nho
def chan_bong():
    m,b,nt=vl('chan',nham=.95,nhung=.12,nhungn=.5,bong=.08);b.inputs['Sheen Tint'].default_value=(1,.75,.3,1);v=toa(nt);s=nut(nt,'ShaderNodeSeparateXYZ',{0:v});q=.93
    def duong(x,le):f=toan(nt,'FRACT',toan(nt,'ADD',toan(nt,'DIVIDE',x,q),le));return toan(nt,'ABSOLUTE',toan(nt,'SUBTRACT',f,.5))   # .5 ngay đường chỉ
    dx,dy=duong(s.outputs[0],100.5),duong(s.outputs[1],100.);chi=toan(nt,'MAXIMUM',dx,dy);ranh=nut(nt,'ShaderNodeMapRange',{0:chi,1:.40,2:.5},interpolation_type='SMOOTHSTEP').outputs[0]
    nhan=nhieu(nt,v,3.4,3);to=toan(nt,'MULTIPLY',nhan,nut(nt,'ShaderNodeMapRange',{0:chi,1:.22,2:.46}).outputs[0]);soi_=det(nt,v,95)
    c=dai_mau(nt,nhieu(nt,v,2.1,4),[(.3,'#c48f1c'),(.7,'#e0ae34')]);c=nut(nt,'ShaderNodeMixRGB',{0:toan(nt,'MULTIPLY',ranh,.45),1:c,2:(*lin('#7d4d08'),1)}).outputs[0];
    mep=nut(nt,'ShaderNodeMapRange',{0:s.outputs[1],1:3.82,2:3.86}).outputs[0];c=nut(nt,'ShaderNodeMixRGB',{0:mep,1:c,2:(*lin('#ead9bd'),1)}).outputs[0];nt.links.new(c,b.inputs[0])
    go_ghe(nt,b,toan(nt,'MULTIPLY',ranh,-1),.8,.12);go_ghe(nt,b,to,.5,.13);go_ghe(nt,b,soi_,.3,.012);return m
@nho
def vai(mau,cu,tl,ghe=.25,soc=None):
    m,b,nt=vl('vai',nham=.9,nhung=.3,nhungn=.5,bong=.25);v=toa(nt);d=det(nt,v,tl);n=nhieu(nt,v,2.2,4);c=dai_mau(nt,n,[(.3,cu),(.7,mau)])
    if soc:
        s=nut(nt,'ShaderNodeSeparateXYZ',{0:v})
        for i in(0,1):
            f=toan(nt,'FRACT',toan(nt,'ADD',toan(nt,'MULTIPLY',s.outputs[i],1.9),50.));k=toan(nt,'LESS_THAN',f,.5);c=nut(nt,'ShaderNodeMixRGB',{0:toan(nt,'MULTIPLY',k,.5),1:c,2:(*lin(soc),1)}).outputs[0]
    nt.links.new(c,b.inputs[0]);go_ghe(nt,b,nhieu(nt,v,2.6,3),.45,.12);go_ghe(nt,b,d,ghe,.012);return m
@nho
def kim(mau,nham=.22,xuoc=.12):
    m,b,nt=vl('kim',mau=mau,kim=1.,nham=nham);v=toa(nt);n=nhieu(nt,nut(nt,'ShaderNodeMapping',{0:v,'Scale':(1,14,3)}).outputs[0],9,4);nt.links.new(nut(nt,'ShaderNodeMapRange',{0:n,1:.3,2:.7,3:nham*.7,4:nham*1.7}).outputs[0],b.inputs['Roughness']);go_ghe(nt,b,n,xuoc,.008);return m
@nho
def men(mau,nham=.28,phu=.7):
    m,b,nt=vl('men',mau=mau,nham=nham,phu=phu,phun=.07);v=toa(nt);go_ghe(nt,b,nhieu(nt,v,40,2),.05,.01);return m
@nho
def tron(mau,nham,anh_=None):
    m,b,nt=vl('tron',mau=mau,nham=nham)
    if anh_:t=nut(nt,'ShaderNodeTexImage');t.image=TUIMG[anh_];nt.links.new(t.outputs[0],b.inputs[0])
    return m
@nho
def da(mau,sss=.25):
    m,b,nt=vl('da',nham=.55,sss=sss,sssr=(1.,.45,.3),ssss=.12)
    if mau=='vc':a=nut(nt,'ShaderNodeAttribute',attribute_name='mau');nt.links.new(a.outputs[0],b.inputs[0])
    else:b.inputs[0].default_value=(*lin(mau),1)
    return m
@nho
def soi():
    m,b,nt=vl('soi',nham=.5,bong=.35);a=nut(nt,'ShaderNodeAttribute',attribute_name='mau');h=nut(nt,'ShaderNodeHairInfo');k=nut(nt,'ShaderNodeMapRange',{0:h.outputs['Intercept'],1:0,2:.7,3:.84,4:1.08}).outputs[0];c=nut(nt,'ShaderNodeMixRGB',{0:1.,1:a.outputs[0],2:k},blend_type='MULTIPLY').outputs[0];nt.links.new(c,b.inputs[0])
    t=nut(nt,'ShaderNodeBsdfTranslucent',{0:c});x=nut(nt,'ShaderNodeMixShader',{0:.28,1:b.outputs[0],2:t.outputs[0]});nt.links.new(x.outputs[0],nt.nodes['Material Output'].inputs[0]);return m
@nho
def mat_den():
    m,b,nt=vl('mat',mau='#0b0608',nham=.05,phu=1.,phun=.02);return m
@nho
def sung():
    m,b,nt=vl('sung',nham=.38,phu=.3,phun=.2,sss=.15,sssr=(1.,.5,.2),ssss=.1);v=toa(nt);n=nhieu(nt,nut(nt,'ShaderNodeMapping',{0:v,'Scale':(6,1,6)}).outputs[0],2.5,5);c=dai_mau(nt,n,[(.3,'#a8701e'),(.55,'#dca23c'),(.8,'#f0c56a')]);nt.links.new(c,b.inputs[0]);go_ghe(nt,b,n,.5,.03);return m
@nho
def mieng(u,sang=0.):
    m,b,nt=vl('mieng',nham=.5,phatm=sang);t=nut(nt,'ShaderNodeTexImage');t.image=TUIMG[u];nt.links.new(t.outputs[0],b.inputs[0]);nt.links.new(t.outputs[0],b.inputs['Emission Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);return m
@nho
def phat(mau,manh):
    m,b,nt=vl('phat',mau='#000000',phat=mau,phatm=manh);return m
@nho
def tuong_():
    m,b,nt=vl('tuong',nham=.85);tc=nut(nt,'ShaderNodeTexCoord').outputs['Object'];n=nhieu(nt,tc,.6,5);c=dai_mau(nt,n,[(.3,'#75687f'),(.7,'#87798f')]);nt.links.new(c,b.inputs[0]);go_ghe(nt,b,nhieu(nt,tc,14,5),.18,.03)
    s=nut(nt,'ShaderNodeSeparateXYZ',{0:tc});f=toan(nt,'SINE',toan(nt,'MULTIPLY',toan(nt,'ADD',s.outputs[0],s.outputs[1]),7.));go_ghe(nt,b,toan(nt,'POWER',toan(nt,'ABSOLUTE',f),.25),.25,.02);return m
@nho
def tham():
    m,b,nt=vl('tham',nham=1.,nhung=.6,nhungn=.5,bong=.1);tc=nut(nt,'ShaderNodeTexCoord').outputs['Object'];n=nhieu(nt,tc,9,5);c=dai_mau(nt,n,[(.3,'#5d3f86'),(.7,'#9573bd')]);nt.links.new(c,b.inputs[0]);go_ghe(nt,b,nhieu(nt,tc,16,4),1.,.12);return m
@nho
def rem():
    m,b,nt=vl('rem',mau='#cfc3d6',nham=.9,nhung=.3);d=det(nt,nut(nt,'ShaderNodeTexCoord').outputs['UV'],700);go_ghe(nt,b,d,.1,.01);t=nut(nt,'ShaderNodeBsdfTranslucent',{0:(*lin('#dfcfe0'),1)});x=nut(nt,'ShaderNodeMixShader',{0:.4,1:b.outputs[0],2:t.outputs[0]});nt.links.new(x.outputs[0],nt.nodes['Material Output'].inputs[0]);return m
SO=lambda t:int(t.split('_')[1]) if '_' in t else -1
BO=set(range(4,22))|set(range(22,48))|{0,48,51,59}|set(range(76,92))   # tường sau (dựng lại có lỗ cửa), trời, kính vẽ, vệt nắng vẽ, đồ tường không thấy
def chat_lieu(t,l,d):
    v=l['vl'][0];nh=l['nh'];so=SO(t);mau='#'+(v.get('mau') or 'ffffff');nham=v.get('nham') or .5
    for q in l['vl']:
        if q['anh']:anh(d,q['anh'])
    if t=='chan':return chan_bong()
    if t=='nem':return vai('#efe6da','#d9cbbb',90)
    if nh=='giuong':return son('#6f9a7c','#567f66')
    if nh=='tu':return kim('#c99a3a',.25) if mau=='#ffcf3a' else go('#a0602f','#6b3618',1.)
    if t in('phong_000_ffffff','phong_002_ffffff','phong_022_ffffff','phong_042_ffffff'):return tuong_()
    if so==49:return tham()
    if so in(60,61):return rem()
    if 52<=so<=58:return go('#7d5230','#4a2c16',.6)
    if so in(1,3,23):return go('#7d5230','#4a2c16',.6)
    if so==50:return tron('#a99bb0',.9)
    if so==232:return vai('#efe3d2','#dccbb5',70)
    if so==233:return vai('#e9e0ea','#d9cbe0',60,.25,'#a68cc6')
    if so==234:return vai('#e6b13a','#c98f1e',60)
    if so==62:return kim('#8d6a3c',.35)
    if so==92:return vai('#d9c9b8','#b9a48f',45,.6)
    if nh=='de':
        if l['long']:return da('vc' if l.get('mau') else '#'+l['long']['mau'])
        if mau in('#ffcf33',):return sung() if l['dem']==1281 else kim('#d9a02c',.2,.05)
        if mau=='#1a0f1c':return mat_den()
        if v['loai']=='MeshBasicMaterial':return phat('#ffffff',.9)
        if so==237:return da('#f4d3b8',.35)
        if so==238:return da('#e8687f',.4)
        if mau in('#fff1dc','#d98a4b'):return da(mau)
        if mau=='#53301f':return tron('#4a2a1a',.8)
        if mau=='#4a2a2a':return men('#4a2a22',.4,.3)
        if v['anh']:return ao(v['anh'])
        if mau=='#1b1722':return vai('#1f1b26','#15121b',160)
        if mau=='#6f9fe6':return vai('#6f93c9','#50709f',150)
    if nh=='dh':
        if mau in('#ff7a2b','#e8561a'):return men('#e2641c',.25)
        if mau=='#ffcf3a':return kim('#d79a3a',.2)
        if mau=='#1a0f1c':return mat_den()
        if v['loai']=='MeshBasicMaterial':
            if v['anh']:return mieng(v['anh'])
            return phat('#ffffff',.9) if mau=='#ffffff' else tron('#f0a48c',.7)
        if mau=='#4a2a22':return men('#4a2a22',.4,.3)
    if mau=='#5a2f2a':return tron(mau,.6)
    if v['anh'] and v.get('trong'):return mieng(v['anh'],.8)
    if v['loai']=='MeshBasicMaterial':return phat(mau,1.5)
    return tron(mau,max(nham,.35),v['anh'])
@nho
def ao(u):
    m,b,nt=vl('ao',nham=.92,nhung=.35,nhungn=.4,bong=.2);t=nut(nt,'ShaderNodeTexImage');t.image=TUIMG[u];nt.links.new(t.outputs[0],b.inputs[0]);w=nut(nt,'ShaderNodeTexCoord').outputs['UV'];d=det(nt,nut(nt,'ShaderNodeMapping',{0:w,'Scale':(4,1,1)}).outputs[0],420);go_ghe(nt,b,nhieu(nt,nut(nt,'ShaderNodeMapping',{0:w,'Scale':(9,2,1)}).outputs[0],2.2,3),.5,.12);go_ghe(nt,b,d,.25,.01);return m
def mat_phang(ten,pts,m):
    me=bpy.data.meshes.new(ten);me.from_pydata([p for q in pts for p in q],[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(pts))]);me.materials.append(m);o=bpy.data.objects.new(ten,me);bpy.context.scene.collection.objects.link(o);return o
def boi_canh(gio=0.):
    s=bpy.context.scene;Y=4.6;x0,x1,z0,z1=-4.75,-1.15,5.8,10.2;B=11.4;H=12.4
    mat_phang('tuong_sau',[[(-B,Y,0),(x0,Y,0),(x0,Y,H),(-B,Y,H)],[(x1,Y,0),(B,Y,0),(B,Y,H),(x1,Y,H)],[(x0,Y,0),(x1,Y,0),(x1,Y,z0),(x0,Y,z0)],[(x0,Y,z1),(x1,Y,z1),(x1,Y,H),(x0,Y,H)]],tuong_())
    # trời bình minh: xanh tờ mờ trên cao, cam ở chân trời; chỉ là phông ngoài cửa sổ
    w=bpy.data.worlds.new('t');s.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];g=nut(nt,'ShaderNodeSeparateXYZ',{0:nut(nt,'ShaderNodeTexCoord').outputs['Generated']});n=nhieu(nt,nut(nt,'ShaderNodeMapping',{0:nut(nt,'ShaderNodeTexCoord').outputs['Generated'],'Scale':(3,3,14)}).outputs[0],2.2,4)
    z=toan(nt,'ADD',g.outputs[2],toan(nt,'MULTIPLY',toan(nt,'SUBTRACT',n,.5),.10));c=dai_mau(nt,nut(nt,'ShaderNodeMapRange',{0:z,1:-.16,2:.34}).outputs[0],[(.0,'#4a3a6a'),(.26,'#6a4a78'),(.36,'#ffb45c'),(.48,'#ee8f86'),(.62,'#8f86cf'),(.8,'#4f74c6'),(1.,'#2f57ad')]);c=nut(nt,'ShaderNodeMixRGB',{0:nut(nt,'ShaderNodeLightPath').outputs['Is Camera Ray'],1:(.60,.50,.50,1),2:c}).outputs[0];nt.links.new(c,bg.inputs[0]);bg.inputs[1].default_value=1.25;w.light_settings.distance=3.
    def den(ten,loai,vi,nhin,w,mau,**k):
        l=bpy.data.lights.new(ten,loai);l.energy=w;l.color=lin(mau)
        for a,q in k.items():setattr(l,a,q)
        o=bpy.data.objects.new(ten,l);s.collection.objects.link(o);o.location=vi;o.rotation_euler=(Vector(nhin)-Vector(vi)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
    d=Vector((3.3,-3.6,-4.3));q=Vector((-2.95,Y,8.));den('nang','SUN',q-d*5,q,60.,'#ffa454',angle=math.radians(1.6))
    den('cua','AREA',(-2.95,5.3,8.2),(-1,-2,3),900,'#9db4ff',shape='RECTANGLE',size=3.4,size_y=4.2)
    den('dem','AREA',(7,-14,9),(0,0,3.5),1900,'#bcb4f2',shape='RECTANGLE',size=7,size_y=6)
    den('am','AREA',(-7.5,-4.5,8.5),(-.3,2,4.3),1900,'#ffc890',shape='RECTANGLE',size=2.6,size_y=3.4)

def tham_soi(kc=1.):
    """Thảm: sợi thật, gieo một lần, cả phim dùng chung"""
    r=np.random.default_rng(5);n=int(420000*kc);g=np.c_[r.uniform(-8,8,n),r.uniform(-9,4.5,n),np.zeros(n)];h=np.linspace(0,1,4);ng=r.normal(size=(n,3))*.55;ng[:,2]=1;ng=chuan(ng);L=.11+.09*r.random(n)
    X=g[:,None,:]+ng[:,None,:]*(L[:,None]*h)[...,None]+(r.normal(size=(n,1,3))*.05)*(h**2)[None,:,None];cu=bpy.data.hair_curves.new('tham_soi');cu.add_curves([4]*n);cu.position_data.foreach_set('vector',X.astype('f4').ravel())
    a=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.tile(np.array([1,1,.8,.3])*.0095,n).astype('f4'))
    t=(np.sin(g[:,0]*1.3)*np.sin(g[:,1]*1.1+1)*.12+r.random(n)*.5+.25)[:,None];C=np.array(lin('#6b4a96'))*(1-t)+np.array(lin('#b08fd2'))*t;a=cu.attributes.new('mau','FLOAT_COLOR','CURVE');a.data.foreach_set('color',np.c_[C,np.ones(n)].astype('f4').ravel());cu.materials.append(soi());o=bpy.data.objects.new('tham_soi',cu);bpy.context.scene.collection.objects.link(o)

def to_chan(G,C):
    """Màu nhung chăn: tối lại dọc đường chỉ may, mép trên màu kem"""
    q=np.maximum(np.abs((G[:,0]/.93+100.5)%1-.5),np.abs((G[:,1]/.93+100)%1-.5));k=np.clip((q-.405)/.075,0,1);k=(k*k*(3-2*k))[:,None]*.72;C=C*(1-k)+np.array(lin('#6b420a'))*k;m=np.clip((G[:,1]-3.8)/.05,0,1)[:,None];return C*(1-m)+np.array(lin('#f3e6d0'))*m
