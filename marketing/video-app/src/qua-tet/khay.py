"""Blender 4.3, không cần tải tài nguyên.
blender -b -t 2 -P khay.py -- /tmp/khay.png 100 16
Đơn vị cm. Gốc tại mặt khay mứt quất. Kích thước từ qua-tet/nguon/canh.js.
"""
import bpy, sys, random, subprocess, tempfile
from math import pi,sin,cos,exp
from mathutils import Vector, noise

out,pct,samples=sys.argv[sys.argv.index('--')+1:][:3]
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=int(samples)
s.cycles.use_denoising=False
s.cycles.max_bounces=2
s.cycles.diffuse_bounces=1
s.cycles.sample_clamp_indirect=3
s.render.resolution_x,s.render.resolution_y=1080,1920
s.render.resolution_percentage=int(pct)
s.render.image_settings.color_mode='RGB'
s.view_settings.look='AgX - Medium High Contrast'
s.world=bpy.data.worlds.new('Trời')
s.world.color=(.23,.18,.19)
random.seed(9)
R=random.uniform
def mat(n,c,r=.45,metal=0,grain=0,low=None):
    m=bpy.data.materials.new(n)
    m.use_nodes=True
    t=m.node_tree
    p=t.nodes.get('Principled BSDF').inputs
    p['Base Color'].default_value=(*c,1)
    p['Roughness'].default_value=r
    p['Metallic'].default_value=metal
    if grain:
        g=t.nodes.new('ShaderNodeTexNoise')
        g.inputs['Scale'].default_value=grain
        g.inputs['Detail'].default_value=3
        b=t.nodes.new('ShaderNodeBump')
        b.inputs['Distance'].default_value=.025
        b.inputs['Strength'].default_value=.32
        t.links.new(g.outputs[0],b.inputs['Height'])
        t.links.new(b.outputs[0],p['Normal'])
        if low:
            a=t.nodes.new('ShaderNodeValToRGB')
            for e,col,x in zip(a.color_ramp.elements,[low,c],[.26,.69]):
                e.position=x
                e.color=(*col,1)
            t.links.new(g.outputs[0],a.inputs[0])
            t.links.new(a.outputs[0],p['Base Color'])
    return m

red=mat('Mận',(.124,.002,.019),.61,0,44)
pink=mat('Đào',(.91,.48,.51),.58,0,45)
ivory=mat('Giấy',(.97,.89,.79),.5,0,38)
gold=mat('Vàng',(.95,.65,.31),.26,.89)
jam=mat('Mứt quất',(1,.39,.009),.18,0,14,(.76,.105,.002))
stem=mat('Cuống',(.115,.04,.005))
nut=mat('Điều',(.98,.76,.43),.47,0,8,(.53,.22,.048))
plum=mat('Mận gừng',(.33,.05,.028),.4,0,15,(.046,.004,.01))
peach=mat('Đào dẻo',(.94,.55,.1),.36,0,12,(.68,.08,.018))
def obj(name,data,m,pos):
    o=bpy.data.objects.new(name,data)
    s.collection.objects.link(o)
    o.location=pos
    data.materials.append(m)
    return o

def block(pos,dims,m,b=.07):
    bpy.ops.mesh.primitive_cube_add(size=1,location=pos)
    o=bpy.context.object
    o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(m)
    mod=o.modifiers.new('Bo','BEVEL')
    mod.width=b
    mod.segments=4
    mod.harden_normals=True
    return o

def disc(x,y,z,r,h,m):
    bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=r,depth=h,location=(x,y,z))
    o=bpy.context.object
    o.data.materials.append(m)
    mod=o.modifiers.new('Mép','BEVEL')
    mod.width=min(h*.42,.14)
    mod.segments=5
    mod.harden_normals=True
    return o

def surface(m,pos,N,L,point,closed=False):
    v=[point(i*2*pi/N,j) for j in range(L) for i in range(N)]
    f=[]
    for j in range(L if closed else L-1):
        for i in range(N):
            a=j*N+i
            b=j*N+(i+1)%N
            f.append((a,b,(b+N)%len(v),(a+N)%len(v)))
    d=bpy.data.meshes.new(m.name)
    d.from_pydata(v,[],f)
    d.polygons.foreach_set('use_smooth',[True]*len(f))
    return obj(m.name,d,m,pos)

block((0,-6.05,-1.7),(33.8,24.8,3.4),pink)
for y in [6.3,-18.4]:
    block((0,y,-1),(34,.32,7.8),red)
for x in [-16.86,16.86]:
    block((x,-6.05,-1),(.32,24.7,7.8),red)
# Vành giấy ô vuông bo tròn.
def tray(x,y):
    profile=[(.05,0),(.05,.08),(.26,.09),(.31,.13),(.31,.19),
             (.27,.23),(-.1,.23),(-.15,.19),(-.15,.02),(-.12,0)]
    def rim(a,j):
        r,z=profile[j]
        return (3.4*(1 if cos(a)>0 else -1)+(1.5+r)*cos(a),
                3.95*(1 if sin(a)>0 else -1)+(1.5+r)*sin(a),z)
    surface(ivory,(x,y,0),128,len(profile),rim,True)
    block((x,y,-.1),(9.56,10.66,.23),ivory,.7)
for x,y in [(0,0),(11,0),(-11,-12.1),(0,-12.1)]:
    tray(x,y)

# Hộp trà, ép kim trên nắp.
disc(11,-12.1,.22,3.63,.9,red)
disc(11,-12.1,1.26,3.65,1.4,gold)
disc(11,-12.1,1.97,3.24,.06,mat('Mật ong',(.93,.22,.005)))
disc(-11,0,.12,4.54,.3,red)
disc(-11,0,1.07,4.59,1.65,gold)
disc(-11,0,1.875,4.16,.05,red)
for rad in [3.7,3.87,4.3]:
    bpy.ops.mesh.primitive_torus_add(major_radius=rad,minor_radius=.028,major_segments=120,location=(-11,0,1.899))
    bpy.context.object.data.materials.append(gold)
for i in range(5):
    a=i*2*pi/5
    disc(-11+.66*sin(a),1.72+.66*cos(a),1.905,.58,.012,pink)
disc(-11,1.72,1.915,.24,.012,gold)
font=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')
for label,y,size in [('Trà nhài',-.46,1.32),('100 g',-2.52,.74),('Mật ong',.31,.95),('hoa nhãn',-.57,.95)]:
    d=bpy.data.curves.new(label,'FONT')
    d.body=label
    d.align_x=d.align_y='CENTER'
    d.font=font
    d.size=size
    d.extrude=.008
    if size==.95:
        obj(label,d,red,(11,y-12.1,2.015))
    else:
        obj(label,d,gold,(-11,y,1.905))

def fruit(pos,m,scale):
    k=random.choice([5,6])
    def point(a,j):
        t=(j/48-.5)*pi
        h=cos(t)
        z=sin(t)
        x,y=h*cos(a),h*sin(a)
        b=noise.noise((x*3,y*3,z*3))
        if m==jam:
            r=1+.025*b-.133*exp(-((sin(a*k*.5)*h/.19)**2))*min(1,h*4)
            z=z*.795-(.168 if z>0 else -.1)*exp(-h*h/.059)
        elif m==plum:
            r=.86+.16*abs(b)+.06*abs(noise.noise((x*7,y*7,z*7)))
        else:
            z=.3*z-.32*exp(-h*h/.19)+.07*cos(3*a)*h
            r=1+.09*b
        return x*r,y*r,z*r
    o=surface(m,pos,96 if m==jam else 42,49,point)
    o.scale=(scale,)*3
    o.rotation_euler=(R(-.63,.37),R(-.58,.58),R(0,6.28))
    if m==jam:
        c=disc(0,0,.632,.087,.036,stem)
        c.parent=o

for j in range(3):
    for i in range(3):
        fruit(((i-1)*3.04+R(-.19,.19),(j-1)*3.34+R(-.22,.22),.73),jam,1.57)
for x,y,z in [(-1.5,-1.8,2.49),(1.46,-1.6,2.53),(-1.58,1.58,2.43),(1.47,1.66,2.5)]:
    fruit((x,y,z),jam,1.54)
for i in range(21):
    fruit((8+3*(i%3)+R(-.33,.33),-3.7+(i//3%4)*2.45+R(-.25,.25),.42+1.96*(i//12)),plum,1.46)
for i in range(10):
    fruit((-13+i%2*4+R(-.54,.54),-15.5+i//2%3*3.35,.52+i//6*1.36),peach,2.05)

def cashew(a,j):
    u=sin(pi*(j/28-.5))
    t=u*1.44
    w=(max(0,1-abs(u)**2.8))**.48*(1+.19*u)
    r=.8+w*(.47*cos(a)-.068*exp(-(sin(a)/.22)**2)*cos(a))
    return sin(t)*r,.52-cos(t)*r,w*sin(a)*.44+.041*sin(3*t)
for k in range(3):
    for j in range(7):
        for i in range(4):
            o=surface(nut,(-3.35+i*2.24+R(-.22,.22),-16.5+j*1.46+R(-.2,.2),.24+k*.79+R(-.13,.13)),24,29,cashew)
            o.rotation_euler=(R(-1,1),R(-.47,.46),R(-1.45,1.45)+random.choice([0,pi]))
            o.scale=(R(.89,1.07),)*3

block((0,0,-5.6),(300,300,.3),mat('Nền',(.76,.228,.014)))
def aim(o,p):
    o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(pos,power,w,h,color):
    bpy.ops.object.light_add(type='AREA',location=pos)
    a=bpy.context.object
    a.data.energy=power
    a.data.shape='RECTANGLE'
    a.data.size=w
    a.data.size_y=h
    a.data.color=color
    aim(a,(0,0,0))
    return a
sun=light((-20,1,15),8450,6,7,(1,.77,.53))
light((8,-9,19),2200,11,12,(1,.87,.8))
light((11,9,9),2350,4,10,(1,.85,.63))
# Cùng cơ sở thời gian với canh.js. Chỉ xuất tấm số 810.
s.render.fps=60
s.frame_start,s.frame_end=740,865
target=Vector((-2.5,-2.25,1.85))
bpy.ops.object.camera_add(location=target+Vector((21,-30,34)))
cam=s.camera=bpy.context.object
aim(cam,target)
cam.data.lens=56
cam.data.dof.use_dof=True
cam.data.dof.focus_distance=(cam.location-Vector((0,-1.8,3.35))).length
cam.data.dof.aperture_fstop=.018
# Mỗi nút gồm tâm nhìn, độ dời của máy, điểm lấy nét, cường độ nguồn bên trái.
# Quãng vào bắt từ trên khay. Lướt qua trà, lấy nét mứt rồi vòng ra phía hạt điều.
path=[
    (740,(0,-6,1),(0,-.4,104),(0,-6,1),1650),
    (776,(-8,-1,2),(13,-22,33),(-11,0,1.9),5600),
    (810,tuple(target),(21,-30,34),(0,-1.8,3.35),8450),
    (840,(-.5,-10,2),(12,-20,29),(0,-12,2.2),7950),
    (865,(0,-6,1),(0,-.4,104),(0,-6,1),6700),
]
for f,look,offset,focus,power in path:
    cam.location=Vector(look)+Vector(offset)
    aim(cam,look)
    cam.data.dof.focus_distance=(cam.location-Vector(focus)).length
    sun.data.energy=power
    cam.keyframe_insert('location',frame=f)
    cam.keyframe_insert('rotation_euler',frame=f)
    cam.data.dof.keyframe_insert('focus_distance',frame=f)
    sun.data.keyframe_insert('energy',frame=f)
s.frame_set(810)
assert (cam.location-target-Vector((21,-30,34))).length < .001
if '--luoi' in sys.argv:
    import numpy as np
    graph=bpy.context.evaluated_depsgraph_get()
    points,triangles=[],[]
    start=0
    for ob in s.objects:
        if ob.type not in ('MESH','FONT'): continue
        ev=ob.evaluated_get(graph)
        mesh=ev.to_mesh()
        mesh.calc_loop_triangles()
        xyz=np.empty(3*len(mesh.vertices),np.float32)
        mesh.vertices.foreach_get('co',xyz)
        M=np.array(ev.matrix_world)
        points.append(xyz.reshape(-1,3)@M[:3,:3].T+M[:3,3])
        ids=np.empty(3*len(mesh.loop_triangles),np.int32)
        mesh.loop_triangles.foreach_get('vertices',ids)
        triangles.append(ids.reshape(-1,3)+start)
        start+=len(mesh.vertices)
        ev.to_mesh_clear()
    np.savez(out,xyz=np.vstack(points).astype('f'),tri=np.vstack(triangles))
    sys.exit(0)
if '--check' in sys.argv:
    print('Khung 810',list(cam.location),cam.data.dof.focus_distance,sun.data.energy)
    sys.exit(0)
# Góc thẳng để chọn trong X1 và góc trung gian để giữ màu ở mặt khuất.
if '--tren' in sys.argv:
    cam.data.type='ORTHO'
    cam.data.ortho_scale=44
    cam.location=Vector((0,-6,98))
    cam.rotation_euler=(0,0,0)
    cam.data.dof.use_dof=False
    sun.data.energy=5700
    s.render.resolution_x=s.render.resolution_y=1760
elif '--giua' in sys.argv:
    cam.location=Vector((10,-20,54))
    aim(cam,(-1,-5,1))
    cam.data.lens=46
    cam.data.dof.use_dof=False
    sun.data.energy=7200
    s.render.resolution_x=s.render.resolution_y=1920
if '--tren' in sys.argv or '--giua' in sys.argv:
    cam.animation_data_clear()
    cam.data.dof.id_data.animation_data_clear()
    sun.data.animation_data_clear()
# Bản Cycles ở đây thiếu OpenImageDenoise. Khử điểm nhiễu trên từng kênh
# rồi lọc vùng đồng màu để giữ đường gân mứt và nét chữ trên nắp trà.
with tempfile.TemporaryDirectory() as tmp:
    s.render.filepath=tmp+'/raw.png'
    bpy.ops.render.render(write_still=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',s.render.filepath,
                    '-vf','format=gbrp,median=radius=2,nlmeans=s=2.5:p=5:r=9,gblur=sigma=0.72,format=rgb24',
                    '-frames:v','1',out],check=True)
