# Đồ nghề chung: vật tròn xoay, vật liệu, đèn, chụp. Chạy bằng: pip install bpy==5.3.1 (Blender dạng thư viện Python)
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler, noise
D=os.path.dirname(os.path.abspath(__file__))
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)
def moi():
    bpy.ops.wm.read_factory_settings(use_empty=True);return bpy.context.scene
def vat(ten,bm,m=None,min_=True):
    me=bpy.data.meshes.new(ten);bm.normal_update();bm.to_mesh(me);bm.free();o=bpy.data.objects.new(ten,me);bpy.context.scene.collection.objects.link(o)
    if min_:
        for p in me.polygons:p.use_smooth=True
    if m:me.materials.append(m)
    return o
def bo(pts,r=.12,n=5):
    """Bo góc một đường gấp khúc: mỗi điểm (x,z[,r])"""
    ra=[]
    for i,p in enumerate(pts):
        if i in(0,len(pts)-1):ra.append((p[0],p[1]));continue
        P=Vector(p[:2]);a=Vector(pts[i-1][:2])-P;b=Vector(pts[i+1][:2])-P;q=min(p[2] if len(p)>2 else r,a.length*.48,b.length*.48)
        A=P+a.normalized()*q;B=P+b.normalized()*q
        for k in range(n+1):
            t=k/n;v=A*(1-t)**2+P*2*t*(1-t)+B*t*t;ra.append((v.x,v.y))
    return ra
def xoay(ten,pts,m,n=128,kin=False):
    """Vật tròn xoay quanh trục z; kin=True thì khép đường"""
    bm=bmesh.new();V=[]
    for x,z in pts:
        if abs(x)<1e-6:V.append([bm.verts.new((0,0,z))]);continue
        V.append([bm.verts.new((x*math.cos(a),x*math.sin(a),z)) for a in(i/n*math.tau for i in range(n))])
    R=list(zip(V,V[1:]))+([(V[-1],V[0])] if kin else [])
    for A,B in R:
        for i in range(n):
            j=(i+1)%n;q=[A[i%len(A)],A[j%len(A)],B[j%len(B)],B[i%len(B)]];u=[]
            for v in q:
                if v not in u:u.append(v)
            if len(u)>2:bm.faces.new(u)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return vat(ten,bm,m)
def ong(ten,ds,r,m,n=24,rong=None,uv=False):
    """Ống theo đường ds; rong=(ngang,day) thì thành dải dẹt"""
    bm=bmesh.new();V=[];up=Vector((0,1,0))
    for i,p in enumerate(ds):
        t=(ds[min(i+1,len(ds)-1)]-ds[max(i-1,0)]).normalized();u=up-t*up.dot(t);u.normalize();v=t.cross(u)
        if rong:
            a,b=rong;q=[(math.copysign(abs(math.cos(w))**.35,math.cos(w))*a,math.copysign(abs(math.sin(w))**.35,math.sin(w))*b) for w in(k/n*math.tau for k in range(n))]
        else:q=[(math.cos(k/n*math.tau)*r,math.sin(k/n*math.tau)*r) for k in range(n)]
        V.append([bm.verts.new(p+u*x+v*y) for x,y in q])
    for A,B in zip(V,V[1:]):
        for i in range(n):bm.faces.new([A[i],A[(i+1)%n],B[(i+1)%n],B[i]])
    if not uv:bm.faces.new(V[0]);bm.faces.new(V[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return vat(ten,bm,m)
def vl(ten,**k):
    m=bpy.data.materials.new(ten);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    N={'mau':'Base Color','nham':'Roughness','kim':'Metallic','trong':'Transmission Weight','ior':'IOR','sss':'Subsurface Weight','sssr':'Subsurface Radius','ssss':'Subsurface Scale','phu':'Coat Weight','phun':'Coat Roughness','bong':'Specular IOR Level'}
    for a,v in k.items():
        if a=='mau':v=(*lin(v),1) if isinstance(v,str) else (*v,1)
        b.inputs[N[a]].default_value=v
    return m,b,m.node_tree
def nut(nt,loai,vao={},**k):
    n=nt.nodes.new(loai)
    for a,v in k.items():setattr(n,a,v)
    for a,v in vao.items():
        if isinstance(v,bpy.types.NodeSocket):nt.links.new(v,n.inputs[a])
        else:n.inputs[a].default_value=v
    return n
def san_sui(nt,b,tl,cao,xa=.05,ct=3):
    """Gồ ghề bằng nhiễu"""
    tc=nut(nt,'ShaderNodeTexCoord');n=nut(nt,'ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':tl,'Detail':ct});u=nut(nt,'ShaderNodeBump',{'Height':n.outputs[0],'Strength':cao,'Distance':xa});nt.links.new(u.outputs[0],b.inputs['Normal']);return n
def den(vi,nhin,cx,cy,w,mau=(1,1,1),an=True):
    l=bpy.data.lights.new('den','AREA');l.shape='RECTANGLE';l.size=cx;l.size_y=cy;l.energy=w;l.color=mau;o=bpy.data.objects.new('den',l);bpy.context.scene.collection.objects.link(o);o.location=vi;o.rotation_euler=(Vector(nhin)-Vector(vi)).to_track_quat('-Z','Y').to_euler();o.visible_camera=not an;return o
def troi(giua,canh,muc=1.):
    """Trời: màu giữa ở hướng trước sau, đậm dần ra hai bên, để đồ nhựa trong có viền"""
    w=bpy.data.worlds.new('t');bpy.context.scene.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];g=nut(nt,'ShaderNodeTexCoord');s=nut(nt,'ShaderNodeSeparateXYZ',{0:g.outputs['Generated']});a=nut(nt,'ShaderNodeMath',{0:s.outputs[0]},operation='ABSOLUTE')
    r=nut(nt,'ShaderNodeMapRange',{0:a.outputs[0],1:.3,2:.85});m=nut(nt,'ShaderNodeMixRGB',{0:r.outputs[0],1:(*giua,1),2:(*canh,1)});lp=nut(nt,'ShaderNodeLightPath');m2=nut(nt,'ShaderNodeMixRGB',{0:lp.outputs['Is Diffuse Ray'],1:m.outputs[0],2:(.62,.58,.6,1)});nt.links.new(m2.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=muc
def may(vi,nhin,goc,lech=(0,0)):
    c=bpy.data.cameras.new('m');o=bpy.data.objects.new('m',c);s=bpy.context.scene;s.collection.objects.link(o);s.camera=o;o.location=vi;o.rotation_euler=(Vector(nhin)-Vector(vi)).to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.angle=math.radians(goc);c.clip_end=2000;c.shift_x,c.shift_y=lech;return o
def chup(f,w,h,mau,ts=1.,trong=True,tren='Khronos PBR Neutral'):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=mau;c.use_adaptive_sampling=True;c.adaptive_threshold=.015;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=24;c.transmission_bounces=20;c.transparent_max_bounces=24;c.glossy_bounces=8;c.diffuse_bounces=4;c.volume_bounces=2;c.sample_clamp_indirect=8;c.caustics_refractive=True;c.caustics_reflective=False;c.blur_glossy=.5
    s.render.film_transparent=trong;c.film_transparent_glass=False;s.view_settings.view_transform=tren;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=int(ts*100);s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=f;s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('NHAN','3'));bpy.ops.render.render(write_still=True)
def dat(o,vi=(0,0,0),q=(0,0,0),tl=1):
    o.location=vi;o.rotation_euler=[math.radians(a) for a in q];o.scale=(tl,)*3 if not isinstance(tl,tuple) else tl;return o
def them(o,loai,**k):
    m=o.modifiers.new(loai,loai)
    for a,v in k.items():setattr(m,a,v)
    return m
