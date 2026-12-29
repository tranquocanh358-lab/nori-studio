# Phim ngắn trong căn nhà. python phim.py <mẫu> <tỉ lệ %> <khung,khung | a:b:bước>   ra ra/phim/%04d.png
import sys,os,math; A=sys.argv[:]; sys.argv=['nha.py','nha','100','8']
ma=open('nha.py',encoding='utf-8').read(); ma=ma[:ma.index("P=lambda x,y,z,w,s")]; ma=ma.replace("CO=1.7 if CANH=='nha' else 1.0","CO=1.35"); exec(compile(ma,'nha.py','exec'))
F=30; DAI=255; s=bpy.context.scene; s.render.fps=F; s.frame_start=0; s.frame_end=DAI-1
cl=lambda x:max(0,min(1,x)); em=lambda x:(lambda k:k*k*k*(k*(6*k-15)+10))(cl(x)); mix=lambda a,b,k:a+(b-a)*k
# ---- phông giấy vàng, cong liền từ sàn lên tường, để căn nhà như mô hình trên bàn quay phim
giay=vl('#FFD10A',.95,van=0)
def cong(u,v):
    x=-40+80*u; d=v*60; y0=9.; R=7.
    if d<30: return (x,-21+d,-.42)
    a=(d-30)/R
    if a<math.pi/2: return (x,y0+R*math.sin(a),-.42+R*(1-math.cos(a)))
    return (x,y0+R,-.42+R+(d-30-R*math.pi/2))
vai(1,1,giay,cong,4,120,day=0,phan=0)
# ---- điện thoại trên bàn trà, sáng theo từng tin
ph=nhom((2.03,1.2,.0),.3,f=lambda:(hop((-.085,-.17,0),(.085,.17,.016),vl('#16181b',.25,.6),bo=.012,doan=5),))
man=bpy.data.materials.new('man'); man.use_nodes=True; B=man.node_tree.nodes['Principled BSDF']; B.inputs['Base Color'].default_value=(0,0,0,1); im=man.node_tree.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath('hoi.png')); man.node_tree.links.new(im.outputs[0],B.inputs['Emission Color'])
bpy.ops.mesh.primitive_plane_add(size=1); mp=bpy.context.object; mp.scale=(.152,.316,1); mp.location=(0,0,.0168); mp.data.materials.append(man); mp.parent=ph
dg=bpy.context.evaluated_depsgraph_get(); hit=s.ray_cast(dg,Vector((1.62,1.12,1.5)),Vector((0,0,-1))); ph.location.z=.0; 
for o in ph.children: o.hide_viewport=False
import mathutils
zs=[]
for o in list(s.collection.objects):
    pass
print('MAT BAN',hit[0],hit[1]); ZB=float(os.environ.get('ZB','.353')); ph.location.z=ZB
lp=den((2.03,1.2,ZB+.05),(2.03,1.2,3),1,.22,'#BFD8FF')
TIN=[.3,.75,1.25,1.65,1.95,2.2]
def tinsang(t): return sum(math.exp(-(t-a)*3.2)*cl((t-a)/.04) for a in TIN if t>=a)
# ---- tin nhắn bay lên, tự phát sáng
BONG=[]
for i in range(6):
    m=bpy.data.materials.new('b%d'%i); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; g=N.new('ShaderNodeTexImage'); g.image=bpy.data.images.load(os.path.abspath('bong%d.png'%i)); L.new(g.outputs[0],b.inputs['Base Color']); L.new(g.outputs[0],b.inputs['Emission Color']); L.new(g.outputs[1],b.inputs['Alpha']); b.inputs['Emission Strength'].default_value=.55; b.inputs['Roughness'].default_value=.6
    w,h=g.image.size; bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; k=.00142; o.scale=(w*k,h*k,1); o.data.materials.append(m); o['w']=o.scale[0]; o['h']=o.scale[1]; o.visible_shadow=False; BONG.append(o)
HX=[-.10,.10,-.12,.12,-.30,.28]; HY=[.0,-.05,.05,.0,-.05,.05]
# ---- đèn từng phòng: khach, bep, ngu, tam, thang. Ấm, bật lệch nhau.
def P(x,y,z,w,r,c='#FFD9A8'): o=den((x,y,z),(x,y+.25,0 if z<Z else Z),w,r,c); o['w']=w; return o
PH=[(3.55,[P(1.9,1.2,2.7,62,1.1)]),(3.95,[P(6.5,1.2,2.7,64,1.1)]),(4.4,[P(1.9,1.2,T-.25,50,1.1)]),(4.8,[P(6.5,1.2,T-.25,54,1.0)]),(5.1,[P(4.4,.6,T-.25,20,.7)])]
trang_=den((9,-9,13),(3.5,1,2.5),1,3.2,'#7FA4FF'); ven=den((-9,5,9),(3,1.5,3),1,3,'#6F92FF')
ngayA=den((-6,-9,12),(3.5,1,3),1,4.5,'#FFF1E0'); ngayB=den((12,-9,6),(4,1,3),1,6,'#FFDCDD'); mt=den((-5,-7,13),(4,1.5,4),0,0,'#FFF0DC',kieu='SUN'); mt.data.angle=.09
gd=den((4,-6,16),(4,6,0),1,12,'#FFF3DC')
W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True; bg=W.node_tree.nodes['Background']
c=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',c); s.collection.objects.link(cam); s.camera=cam; c.sensor_fit='HORIZONTAL'; c.sensor_width=36*1080/1333; c.dof.use_dof=True; c.dof.aperture_blades=0
HV=Vector((-5.4,-15.4,6.2)); HN=Vector((2.95,1.5,3.42))
def may(t):
    # một cú máy: sát điện thoại, lùi chậm, rồi lùi hẳn ra trọn căn nhà
    a=Vector((2.30,.22,.98)); an=Vector((2.02,1.24,.50)); b=Vector((2.05,-1.35,1.32)); bn=Vector((1.96,1.3,1.02))
    k1=1-(1-cl(t/3.2))**2.2; vi=a.lerp(b,k1); nh=an.lerp(bn,k1); f=26.
    k=em((t-3.0)/4.9)
    # đường lùi cong: ra xa trước, lên cao sau
    if k>0:
        kx=em((t-3.0)/5.1); kz=em((t-3.35)/4.6); vi=Vector((mix(vi.x,HV.x,kx**1.25),mix(vi.y,HV.y,k),mix(vi.z,HV.z,kz))); nh=nh.lerp(HN,em((t-3.0)/4.3)); f=mix(26,47,em((t-3.2)/4.7))
    return vi,nh,f
BD=[]
for m_ in bpy.data.materials:
    b_=m_.node_tree.nodes.get('Principled BSDF') if m_.node_tree else None
    if b_ and b_.inputs['Emission Strength'].default_value>.05 and not b_.inputs['Emission Color'].is_linked:
        dt=[o for o in s.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==m_]; z=max([(o.matrix_world@o.data.vertices[0].co).z for o in dt] or [0]); x=max([(o.matrix_world@o.data.vertices[0].co).x for o in dt] or [0]); e_=b_.inputs['Emission Strength']; BD.append((e_,e_.default_value,x,z)); print('DEN',round(x,2),round(z,2),round(e_.default_value,2))
def dat(fr):
    t=fr/F; vi,nh,f=may(t); q=(nh-vi).to_track_quat('-Z','Y'); cam.location=vi; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=q; c.lens=f; k=em((t-3.0)/4.9); c.shift_y=mix(.02,DY,em((t-3.4)/4.5))
    c.dof.focus_distance=mix((Vector((2.03,1.2,ZB+.25))-vi).length,(Vector((3.2,1.0,3))-vi).length,em((t-3.0)/2.2)); c.dof.aperture_fstop=mix(1.1,.9,k) if t<7 else mix(.9,4,em((t-6.6)/1.4))
    ts=tinsang(t); tat=1-em((t-3.2)/.8); B.inputs['Emission Strength'].default_value=(1.5+1.2*ts)*mix(.4,1,tat); lp.data.energy=(7+16*ts)*tat+.01
    for i,o in enumerate(BONG):
        a=TIN[i]; u=t-a
        if u<0 or t>3.7: o.hide_render=True; continue
        o.hide_render=False; n=cl(u/.32); sc=1+2.7*(n-1)**3+1.7*(n-1)**2; ra=1-em((t-2.95-(5-i)*.05)/.32); up=.14+.17*em(u/.45)+.232*sum(em((t-b)/.38) for b in TIN[i+1:])
        vt=Vector((1.98+HX[i]*(1-math.exp(-u*2.4)),0.93+HY[i],ZB+up)); o.location=vt+Vector((0,0,.03*math.sin(t*1.7+i))); d=(vi-vt); o.rotation_euler=(q@mathutils.Euler((0,0,.05*math.sin(i*2.3+t))).to_quaternion()).to_euler(); sc=max(.001,sc*ra); o.scale=(o['w']*sc,o['h']*sc,1)
    for a,L_ in PH:
        u=t-a; v=0 if u<0 else (cl(u/.05)*(1 if u<.07 else .25 if u<.13 else 1))
        ng=em((t-6.3)/1.7)
        for o in L_: o.data.energy=o['w']*v*mix(1.,.78,ng)+.0001
    for e_,g_,x,z in BD:
        a=3.55 if z<2.9 and x<5 else 3.95 if z<2.9 else 4.4
        if z<2.9 and x>5: e_.default_value=g_*mix(.12,1,em((t-6.)/2)); continue
        e_.default_value=g_*(1 if t>a+.12 else 0)
    n=em((t-6.0)/2.0); trang_.data.energy=mix(620,0,n)+.001; ven.data.energy=mix(300,0,n)+.001; ngayA.data.energy=900*n+.001; ngayB.data.energy=260*n+.001; mt.data.energy=2.6*n; gd.data.energy=GD*n+.001
    m=(.06,.13,.46); bg.inputs[0].default_value=(*[mix(a,b,n) for a,b in zip(m,(1,.93,.88))],1); bg.inputs[1].default_value=mix(.26,.42,n); s.view_settings.exposure=mix(.55,-.05,n)
DY=float(os.environ.get('DY','0.1')); GD=float(os.environ.get('GD','160'))
r=s.render; r.engine='CYCLES'; y=s.cycles; y.samples=int(A[1]); y.use_adaptive_sampling=True; y.adaptive_threshold=.05; y.adaptive_min_samples=8; y.use_denoising=True; y.denoiser='OPENIMAGEDENOISE'; y.max_bounces=6; y.diffuse_bounces=3; y.glossy_bounces=3; y.transparent_max_bounces=10; y.sample_clamp_indirect=3; y.caustics_reflective=y.caustics_refractive=False; y.seed=3
r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=int(A[2]); r.threads_mode='FIXED'; r.threads=int(os.environ.get('LUONG','4')); r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; r.use_persistent_data=True; os.makedirs('ra/phim',exist_ok=True)
import time
for f_ in range(-1,DAI+1):
    vi,nh,f=may(max(0,f_/F)); q=(nh-vi).to_track_quat('-Z','Y'); cam.rotation_mode='QUATERNION'
    if f_>-1 and q.dot(cam.rotation_quaternion)<0: q.negate()
    cam.location=vi; cam.rotation_quaternion=q; c.lens=f; cam.keyframe_insert('location',frame=f_); cam.keyframe_insert('rotation_quaternion',frame=f_); c.keyframe_insert('lens',frame=f_)
r.use_motion_blur=True; r.motion_blur_shutter=.5
if ':' in A[3]: L=range(*map(int,A[3].split(':')))
else: L=[int(x) for x in A[3].split(',')]
TM=os.environ.get('RA','ra/phim')
os.makedirs(TM,exist_ok=True)
for fr in L:
    p=f'{TM}/{fr:04d}.png'
    if os.path.exists(p) and not os.environ.get('LAI'): continue
    t0=time.time(); s.frame_set(fr); dat(fr); r.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True); print('KHUNG',fr,round(time.time()-t0,1),flush=True)
