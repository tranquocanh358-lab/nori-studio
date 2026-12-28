# Clip soi sức nặng vòng đi bộ của Trâu: 24 khung một vòng, 270x480, góc ba phần tư. python di_thu.py thư_mục_khung
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,trau as T
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);T.san_khau();r=T.dung()
c=bpy.context.scene.camera;c.location=(0,-13.5,2.6);c.rotation_euler=(Vector((0,0,1.9))-c.location).to_track_quat('-Z','Y').to_euler()
for i in range(24):
    p=T.di_bo(i,24,1.0);p['goc']=(*p['goc'][:3],35);r.dat(i,**p);T.chup(os.path.join(sys.argv[1],f'{i:02d}.png'),24,.375)
