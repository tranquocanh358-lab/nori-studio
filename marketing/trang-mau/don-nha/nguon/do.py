# Bộ đồ nghề dựng hình: khối bo cạnh, ống, tiện tròn, vật liệu có hoa văn và lớp bẩn. Chạy bằng Blender (pip install bpy).
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, noise
GOC=os.path.dirname(os.path.abspath(__file__)); TX=GOC+'/tx/'
BAN=0.0            # mức bẩn, đặt trước khi gọi vật liệu có ban=True
_kho={}
def lin(c):
    if len(c)==4: c='#'+''.join(x*2 for x in c[1:])
    v=[int(c[i:i+2],16)/255 for i in (1,3,5)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def vl(mau,nham=.5,kl=0,phu=0,anh=None,co=1,goc=0,lom=0,ban=0,trong=0,sang=0,min=0,van=.06,uv=False,pban=1,loang=None,dich=(0,0,0),nhung=0):
    """mau: mã màu | anh: tên tấm hoa văn, co: số mét một tấm | lom: độ gồ mạch gạch | ban: có ăn lớp bẩn khi BAN>0"""
    k=(mau,nham,kl,phu,anh,co,goc,lom,ban and BAN,trong,sang,min,van,uv,pban,loang,dich,nhung)
    if k in _kho: return _kho[k]
    m=bpy.data.materials.new(str(len(_kho))); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']
    b.inputs['Roughness'].default_value=nham; b.inputs['Metallic'].default_value=kl; b.inputs['Coat Weight'].default_value=phu; b.inputs['Coat Roughness'].default_value=.08
    if nhung: b.inputs['Sheen Weight'].default_value=nhung; b.inputs['Sheen Roughness'].default_value=.4
    if min: b.inputs['Subsurface Weight'].default_value=min; b.inputs['Subsurface Radius'].default_value=(.02,.012,.01)
    g=N.new('ShaderNodeNewGeometry'); 
    if anh:
        im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(TX+anh+'.png',check_existing=True); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/co,)*3; mp.inputs['Rotation'].default_value[2]=goc
        mp.inputs['Location'].default_value=dich
        if uv: t=N.new('ShaderNodeTexCoord'); L.new(t.outputs['UV'],mp.inputs[0]); mp.inputs['Scale'].default_value=(1,1,1)
        else: L.new(g.outputs['Position'],mp.inputs[0]); im.projection='BOX'; im.projection_blend=.02
        L.new(mp.outputs[0],im.inputs[0]); ra=im.outputs[0]
        if lom:
            bw=N.new('ShaderNodeRGBToBW'); L.new(ra,bw.inputs[0]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=abs(lom); bp.inputs['Distance'].default_value=.004; bp.invert=lom<0; L.new(bw.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    else:
        r=N.new('ShaderNodeRGB'); r.outputs[0].default_value=lin(mau); ra=r.outputs[0]
    if van:      # sắc độ lệch nhẹ để mặt không phẳng lì như nhựa máy tính
        no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.3; no.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],no.inputs[0]); hs=N.new('ShaderNodeHueSaturation'); mr=N.new('ShaderNodeMapRange')
        for i,v in((1,.3),(2,.7),(3,1-van),(4,1+van)): mr.inputs[i].default_value=v
        L.new(no.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],hs.inputs['Value']); L.new(ra,hs.inputs['Color']); ra=hs.outputs[0]
        m2=N.new('ShaderNodeMapRange'); 
        for i,v in((1,.3),(2,.7),(3,max(0,nham-.07)),(4,min_(1,nham+.07))): m2.inputs[i].default_value=v
        L.new(no.outputs[0],m2.inputs[0]); L.new(m2.outputs[0],b.inputs['Roughness'])
    if ban and BAN:
        n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=3.1; n1.inputs['Detail'].default_value=9; n1.inputs['Roughness'].default_value=.68; n1.inputs['Distortion'].default_value=.5; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.38); L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],n1.inputs[0])
        ao=N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.22; ao.samples=6
        mr=N.new('ShaderNodeMapRange'); 
        for i,v in((1,.40),(2,.72),(3,0),(4,1)): mr.inputs[i].default_value=v
        L.new(n1.outputs[0],mr.inputs[0]); a2=N.new('ShaderNodeMapRange')
        for i,v in((1,.35),(2,.95),(3,.95),(4,0)): a2.inputs[i].default_value=v
        L.new(ao.outputs['AO'],a2.inputs[0]); ad=N.new('ShaderNodeMath'); ad.operation='ADD'; L.new(mr.outputs[0],ad.inputs[0]); L.new(a2.outputs[0],ad.inputs[1]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.use_clamp=True; mu.inputs[1].default_value=BAN*pban; L.new(ad.outputs[0],mu.inputs[0])
        n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9; L.new(g.outputs['Position'],n2.inputs[0]); cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=lin('#5A3A1E'); cr.color_ramp.elements[1].color=lin('#A07A45'); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[1].position=.65; L.new(n2.outputs[0],cr.inputs[0])
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mu.outputs[0],mx.inputs[0]); L.new(ra,mx.inputs[6]); L.new(cr.outputs[0],mx.inputs[7]); ra=mx.outputs[2]
        mf=N.new('ShaderNodeMix'); L.new(mu.outputs[0],mf.inputs[0]); mf.inputs[2].default_value=nham; mf.inputs[3].default_value=.75; L.new(mf.outputs[0],b.inputs['Roughness']); b.inputs['Coat Weight'].default_value=phu*.2
    L.new(ra,b.inputs['Base Color'])
    if trong: b.inputs['Transmission Weight'].default_value=trong; b.inputs['IOR'].default_value=1.45
    if sang: b.inputs['Emission Strength'].default_value=sang; b.inputs['Emission Color'].default_value=lin(mau)
    _kho[k]=m; return m
min_=lambda a,b:a if a<b else b
def kinh(mau='#F7FCFB',mo=.16):    # kính mỏng: phần lớn cho đi thẳng, giữ phản chiếu
    k=('kinh',mau,mo)
    if k in _kho: return _kho[k]
    m=bpy.data.materials.new('kinh'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; o=N['Material Output']; N.remove(N['Principled BSDF']); t=N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=lin(mau); s=N.new('ShaderNodeBsdfGlossy'); s.inputs['Roughness'].default_value=.03; f=N.new('ShaderNodeFresnel'); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY'; a.use_clamp=True; a.inputs[1].default_value=mo*2.2; L.new(f.outputs[0],a.inputs[0]); x=N.new('ShaderNodeMixShader'); L.new(a.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(s.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); _kho[k]=m; return m
NHOM=[None]
def _them(me,m,vt=(0,0,0),xoay=(0,0,0),bo=0,doan=3,muot=True,goc=38,phan=0,day=0):
    if m and not me.materials: me.materials.append(m)
    o=bpy.data.objects.new('v',me); (NHOM[0] or bpy.context.scene.collection).objects.link(o); o.location=vt; o.rotation_euler=xoay
    if muot:
        for p in me.polygons: p.use_smooth=True
    if day: s=o.modifiers.new('d','SOLIDIFY'); s.thickness=day; s.offset=0
    if phan: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=phan
    if bo: b=o.modifiers.new('b','BEVEL'); b.width=bo; b.segments=doan; b.limit_method='ANGLE'; b.angle_limit=math.radians(40); w=o.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True
    elif muot and not phan: me.set_sharp_from_angle(angle=math.radians(goc))
    return o
def _me(bm):
    me=bpy.data.meshes.new('m'); bm.normal_update(); bm.to_mesh(me); bm.free(); return me
def hop(a,b,m,bo=.012,xoay=(0,0,0),doan=3,**k):
    """khối từ góc a tới góc b"""
    c=[(a[i]+b[i])/2 for i in range(3)]; s=[abs(b[i]-a[i]) for i in range(3)]; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=s,verts=bm.verts); return _them(_me(bm),m,c,xoay,min_(bo,min_(s[0],min_(s[1],s[2]))*.49),doan,**k)
def tru(vt,r,cao,m,r2=None,bo=.008,xoay=(0,0,0),n=48,**k):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=cao); return _them(_me(bm),m,(vt[0],vt[1],vt[2]+(cao/2 if xoay==(0,0,0) else 0)),xoay,bo,**k)
def tien(vt,ds,m,n=64,xoay=(0,0,0),co=1,**k):
    """tiện tròn quanh trục đứng theo dãy (bán kính, cao)"""
    bm=bmesh.new(); V=[]
    for r,z in ds: V.append([bm.verts.new((max(r,1e-5)*co*math.cos(t*math.tau/n),max(r,1e-5)*co*math.sin(t*math.tau/n),z*co)) for t in range(n)])
    for i in range(len(V)-1):
        for t in range(n): bm.faces.new((V[i][t],V[i][(t+1)%n],V[i+1][(t+1)%n],V[i+1][t]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _them(_me(bm),m,vt,xoay,goc=k.pop('goc',50),**k)
def ong(ds,r,m,kin=False,cong=False,vt=(0,0,0),xoay=(0,0,0),n=6):
    """ống đi qua các điểm"""
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=n; c.resolution_u=10; c.use_fill_caps=True; D=ds if ds and isinstance(ds[0][0],(tuple,list,Vector)) else [ds]
    for d in D:
        s=c.splines.new('BEZIER' if cong else 'POLY'); P=s.bezier_points if cong else s.points; P.add(len(d)-1)
        for p,q in zip(P,d):
            if cong: p.co=q; p.handle_left_type=p.handle_right_type='AUTO'
            else: p.co=(*q,1)
        s.use_cyclic_u=kin
    c.materials.append(m); o=bpy.data.objects.new('o',c); (NHOM[0] or bpy.context.scene.collection).objects.link(o); o.location=vt; o.rotation_euler=xoay; return o
def cau(vt,r,m,co=(1,1,1),n=3,**k):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=n,radius=r); bmesh.ops.scale(bm,vec=co,verts=bm.verts); return _them(_me(bm),m,vt,**k)
def vanh(vt,R,r,m,xoay=(0,0,0),n=64):
    return ong([(R*math.cos(i*math.tau/n),R*math.sin(i*math.tau/n),0) for i in range(n)],r,m,kin=True,vt=vt,xoay=xoay)
def tam(vt,w,h,m,xoay=(0,0,0)):     # tấm phẳng có toạ độ ảnh, nằm trong mặt XZ, nhìn về phía -Y
    bm=bmesh.new(); u=bm.loops.layers.uv.new(); f=bm.faces.new([bm.verts.new(p) for p in((-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2))])
    for l,q in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=q
    return _them(_me(bm),m,vt,xoay,muot=False)
def vai(w,h,m,f,nx=60,ny=60,vt=(0,0,0),xoay=(0,0,0),day=.008,phan=1):
    """tấm vải: f(u,v)->(x,y,z), u v chạy 0..1"""
    bm=bmesh.new(); uvl=bm.loops.layers.uv.new(); V=[[bm.verts.new(f(i/nx,j/ny)) for i in range(nx+1)] for j in range(ny+1)]
    for j in range(ny):
        for i in range(nx):
            fa=bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]))
            for l,(a,b) in zip(fa.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[uvl].uv=(a/nx*w,b/ny*h)
    return _them(_me(bm),m,vt,xoay,day=day,phan=phan)
def goi(vt,w,h,d,m,xoay=(0,0,0),hat=1):     # gối, nệm mềm
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2); bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=9,use_grid_fill=True)
    for v in bm.verts:
        x,y,z=v.co; e=(1-abs(x)**3.2)*(1-abs(y)**3.2); s=1-.07*(1-abs(y)**2)*0; q=noise.noise(Vector((x*1.7+hat*3,y*1.7,z)))*.12
        v.co=(x*w/2*(1-.05*(1-y*y)),y*h/2*(1-.05*(1-x*x)),(math.copysign(1,z) if abs(z)>.999 else z)*d/2*(.16+.84*max(0,e)**.42)*(1+q))
    return _them(_me(bm),m,vt,xoay,phan=1)
def la(ds,m,n,dai=.07,rong=.03,hat=1,ru=.4):
    """tán lá: ds là các quả cầu (x,y,z,r), rải n chiếc lá trên mặt"""
    R=random.Random(hat); bm=bmesh.new()
    for _ in range(n):
        x,y,z,r=R.choice(ds); v=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)+.25)).normalized(); p=Vector((x,y,z))+v*r*R.uniform(.72,1.04); t=v.orthogonal().normalized(); t.rotate(Matrix.Rotation(R.random()*6.28,3,v)); d=(t+v*R.uniform(.1,.9)+Vector((0,0,-ru))).normalized(); s=d.cross(v).normalized(); u=s.cross(d); L=dai*R.uniform(.7,1.2); W=rong*R.uniform(.8,1.1)
        P=[p,p+d*L*.35+s*W*.5+u*W*.12,p+d*L*.7+s*W*.36+u*W*.02,p+d*L-u*W*.25,p+d*L*.7-s*W*.36+u*W*.02,p+d*L*.35-s*W*.5+u*W*.12]; q=p+d*L*.35-u*W*.05; w=p+d*L*.7-u*W*.1
        A=[bm.verts.new(c) for c in P]; B=bm.verts.new(q); C=bm.verts.new(w)
        for f in((A[0],A[1],B),(A[1],A[2],C,B),(A[2],A[3],C),(A[3],A[4],C),(A[4],A[5],B,C),(A[5],A[0],B)): bm.faces.new(f)
    return _them(_me(bm),m,goc=180)
def chu(s,co,m,vt,xoay=(math.pi/2,0,0),day=.004,ph='brico'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=co; c.extrude=day; c.align_x='CENTER'; c.align_y='CENTER'; f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../video-3d/src/phong/')+ph+'.ttf'; c.font=bpy.data.fonts.load(f,check_existing=True); c.materials.append(m); o=bpy.data.objects.new('t',c); (NHOM[0] or bpy.context.scene.collection).objects.link(o); o.location=vt; o.rotation_euler=xoay; return o
def nhom(vt,xoay=0,co=1,f=None):
    """dựng một món ở gốc toạ độ rồi đặt cả cụm vào chỗ"""
    sc=bpy.context.scene.collection; cu=set(sc.objects); f(); e=bpy.data.objects.new('nhom',None); sc.objects.link(e)
    for o in set(sc.objects)-cu-{e}:
        if o.parent is None: o.parent=e
    e.location=vt; e.rotation_euler=(0,0,xoay); e.scale=(co,)*3; return e
def den(vt,nhin,suc,co,mau='#ffffff',an=True,kieu='AREA'):
    l=bpy.data.lights.new('d',kieu); l.energy=suc; l.color=lin(mau)[:3]
    if kieu=='AREA': l.size=co
    else: l.shadow_soft_size=co
    o=bpy.data.objects.new('d',l); bpy.context.scene.collection.objects.link(o); o.location=vt; o.rotation_euler=(Vector(nhin)-Vector(vt)).to_track_quat('-Z','Y').to_euler()
    if an: o.visible_camera=False; o.visible_glossy=(an!=2)
    return o
def moi():
    global _kho
    bpy.ops.wm.read_factory_settings(use_empty=True); _kho.clear()
def phanchieu(vt,w,h,z0):
    # tấm phông chỉ hiện trong gương và mặt bóng: tường kem, khung cửa sáng
    for a,b,y,m in(((-w,z0-1),(w,z0+h),0,vl('#F3DDD2',.9,van=0,sang=.62)),((-.9,z0-1),(.15,z0+2.2),.05,vl('#FFF6EA',.9,van=0,sang=1.5)),((-1.0,z0-1),(.25,z0+2.3),.03,vl('#B4574A',.9,van=0,sang=.35))):
        o=hop((vt[0]+a[0],vt[1]+y-.01,a[1]),(vt[0]+b[0],vt[1]+y,b[1]),m,bo=0); o.visible_camera=o.visible_diffuse=o.visible_shadow=o.visible_transmission=False
def bongdat(z,co=60):
    o=hop((-co,-co,z-.02),(co,co,z),vl('#ffffff',.9,van=0),bo=0); o.is_shadow_catcher=True; return o
def chup(ra,vi,nhin,tieu,w,h,mau=128,nen=(1,1,1),sang=.5,trong=True,xoa=None,phoi=0,dx=0,dy=0,nhan=None,look='Medium High Contrast'):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=bpy.data.cameras.new('c'); c.lens=tieu; c.sensor_width=36; c.shift_x=dx; c.shift_y=dy; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=vi; o.rotation_euler=(Vector(nhin)-Vector(vi)).to_track_quat('-Z','Y').to_euler(); s.camera=o
    if xoa: c.dof.use_dof=True; c.dof.focus_distance=xoa[0]; c.dof.aperture_fstop=xoa[1]
    W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(*nen,1); W.node_tree.nodes['Background'].inputs[1].default_value=sang
    y=s.cycles; y.samples=mau; y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.adaptive_min_samples=12; y.use_denoising=True; y.denoiser='OPENIMAGEDENOISE'; y.max_bounces=8; y.diffuse_bounces=4; y.glossy_bounces=4; y.transparent_max_bounces=12; y.sample_clamp_indirect=4; y.caustics_reflective=y.caustics_refractive=False
    r=s.render; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; r.film_transparent=trong; r.threads_mode='FIXED'; r.threads=4; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='16'; r.filepath=ra; s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - '+look
    except Exception as e: print(e)
    s.view_settings.exposure=phoi; bpy.ops.render.render(write_still=True)
