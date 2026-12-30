# blender -b -t 2 -P v2/model.py
import bpy as b, math as m, random
from mathutils import Vector
random.seed(41)
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.max_bounces=3;sc.cycles.use_denoising=False
sc.render.resolution_x=1200;sc.render.resolution_y=1560;sc.render.resolution_percentage=100
sc.render.film_transparent=True
sc.world=b.data.worlds.new('softbox');sc.world.color=(.42,.36,.41)
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
def mat(name,rgb,rough=.38,metal=0):
 a=b.data.materials.new(name);a.use_nodes=True
 n=a.node_tree.nodes.get('Principled BSDF')
 n.inputs['Base Color'].default_value=(*rgb,1);n.inputs['Roughness'].default_value=rough;n.inputs['Metallic'].default_value=metal
 return a
mint=mat('jade',(.013,.53,.47),.26);teal=mat('edge',(.009,.14,.16));brass=mat('satin',(.98,.5,.08),.23,.68)
paper=mat('adhesive',(.9,.9,.85),.54);warm=mat('cream',(.98,.74,.51),.65)
dark=mat('hoof',(.07,.025,.025),.34);ivory=mat('rim',(.68,.64,.55))
def obj(ma,bevel=0):
 o=b.context.object;o.data.materials.append(ma);b.ops.object.shade_smooth()
 if bevel:
  md=o.modifiers.new('round','BEVEL');md.width=bevel;md.segments=6;o.modifiers.new('normal','WEIGHTED_NORMAL')
 return o
def cyl(y,r,h,ma,bev=.03,z=0):
 b.ops.mesh.primitive_cylinder_add(vertices=128,radius=r,depth=h,location=(0,y,z),rotation=(m.pi/2,0,0))
 return obj(ma,bev)
def ball(x,y,z,sz,ma,ang=0):
 b.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=(x,y,z))
 o=obj(ma);o.scale=sz;o.rotation_euler.z=ang;return o
def box(x,y,z,sz,ma,rad,ang=0):
 b.ops.mesh.primitive_cube_add(location=(x,y,z));o=b.context.object;o.scale=sz;b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler.z=ang;return obj(ma,rad)
cyl(1,1.43,6,paper,.055)
cyl(4,.93,.09,ivory);cyl(4.07,.75,.125,mint);cyl(4.15,.5,.08,teal);cyl(4.2,.28,.11,brass)
cyl(-2.06,1.42,.16,mint,.065);cyl(-2.19,1.22,.12,teal);cyl(-2.29,.89,.15,mint)
cyl(-2.65,.41,.72,brass);cyl(-4.65,.63,3.63,mint,.19)
cyl(-3.04,.66,.155,teal);cyl(-3.17,.645,.06,brass,.016)
for i in range(6):cyl(-3.35-i*.095,.647,.05,mint,.018)
cyl(-6.38,.64,.21,teal,.09)
# cream forearm behind the grip and two curved split hoof tips, matching de-bong.js
ball(4.4,-6.39,-.35,(4.68,1.12,1.08),warm,-.42)
ball(.57,-4.87,-.18,(1.14,1.14,.86),dark)
for j in (-1,1):
 box(.12,-4.9+j*.48,.75,(1.02,.461,.51),dark,.38,-.13)
 box(-.69,-4.82+j*.48,.33,(.31,.425,.55),dark,.29,-.13)
# short guard hairs along forearm outline
cu=b.data.curves.new('fur','CURVE');cu.dimensions='3D';cu.bevel_depth=.012;cu.bevel_resolution=0;cu.materials.append(warm)
for i in range(4100):
 x=random.uniform(-3.42,3.4);a=random.uniform(0,6.28);r=1.08*m.sqrt(1-(x/4.68)**2);q=Vector((x,r*m.cos(a),r*m.sin(a)))
 sp=cu.splines.new('POLY');sp.points.add(1)
 for k in range(2):
  p=q+Vector((.115,m.cos(a)*.09,m.sin(a)*.09))*k*random.uniform(.45,1.5)
  sp.points[k].co=(4.4+.913*p.x+.408*p.y,-6.39-.408*p.x+.913*p.y,-.35+p.z,1);sp.points[k].radius=1-k*.95
sc.collection.objects.link(b.data.objects.new('fur',cu))
def aim(o,point):o.rotation_euler=(Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
for xyz,size,power,col in [((-5,6,8),5,1230,(1,.82,.67)),((6,1,4),4,800,(.54,.8,1)),((-2,-5,6),4,360,(1,.62,.45))]:
 b.ops.object.light_add(type='AREA',location=xyz);o=b.context.object;o.data.energy=power;o.data.size=size;o.data.color=col;aim(o,(0,0,0))
b.ops.object.camera_add(location=(3,4.5,24));o=b.context.object;aim(o,(3,-.7,0));o.data.type='ORTHO';o.data.ortho_scale=15.6;sc.camera=o
sc.render.filepath='/tmp/a2/grip.png';b.ops.wm.save_as_mainfile(filepath='/tmp/a2/grip.blend');b.ops.render.render(write_still=True)
