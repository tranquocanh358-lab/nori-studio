# ảnh đích: python dich.py <thư mục hình> <ra.png> <phần trăm cỡ> <số mẫu> [cảnh]
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/may')
import bpy,math;from dt import *
A,RA,PT,MAU=sys.argv[1]+'/',sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);CANH=sys.argv[5] if len(sys.argv)>5 else 'tach'
don();L,m=dienthoai(A);s=studio(mau=MAU);s.render.resolution_percentage=PT
goc=bpy.data.objects.new('goc',None);s.collection.objects.link(goc)
for e in L.values():e.parent=goc
# phông cong liền
b=chat('phong',(.045,.062,.085),0,.55);V=[];F=[];n=40
for i in range(n+1):
    u=i/n
    if u<.5:y,z=-60+u*2*95,0
    else:a=(u-.5)*2*pi/2;y,z=35+25*sin(a),25-25*cos(a)
    if i==n:z=90
    V+=[(-120,y,z),(120,y,z)]
F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)];g=bpy.data.meshes.new('phong');g.from_pydata(V,[],F);g.shade_smooth();o=bpy.data.objects.new('phong',g);them(o,None,b)
if CANH=='tach':
    Z={'man':0,'khung':2.9,'loa':5.6,'pin':5.9,'mach':6.5,'camera':6.9,'sac':11.6,'lung':17.2}
    for k,z in Z.items():L[k].location.z=z
    L['sac'].location.y=-1.7;L['lung'].location.y=-2.0;L['lung'].rotation_euler=(math.radians(-10),0,0)
    goc.rotation_euler=(0,0,math.radians(150));o.location.z=-3.2
    SANG=os.environ.get('PHONG')=='sang';bb=bsdf(b);bb.inputs['Base Color'].default_value=(.42,.42,.42,1) if SANG else (.012,.017,.026,1);bb.inputs['Roughness'].default_value=.5 if SANG else .22
    mayquay((0,-38,35),(-.1,.5,8.7),57,50,2.8);s.view_settings.exposure=.2 if SANG else .35
    den('chinh',(-14,-4,34),(0,0,9),6500,9,20,(1,.97,.93));den('vien',(19,14,20),(0,0,8),8500,4,24,(.62,.8,1));den('truoc',(18,-30,16),(0,0,8),2600,14,18,(1,.93,.86));den('trai',(-22,2,9),(0,0,8),6500,4,24,(1,.72,.46));den('hao',(0,26,7),(0,60,12),16000 if not SANG else 11000,16,12,(.1,.42,.75));den('tren',(-3,20,40),(0,3,12),2600,1.6,26);den('tren2',(7,17,40),(0,3,12),900,.7,22)
else:
    goc.rotation_euler=(math.radians(0),0,math.radians(-20));o.location.z=-1.2
    for k,z in Z0.items():L[k].location.z=z
    mayquay((3,-9,13),(-1.2,4.4,.4),70,13.6,8);den('chinh',(-10,8,16),(-1,4,0),900,8,8,(1,.95,.88));den('vien',(10,14,7),(-1,4,0),700,3,14,(.55,.75,1));den('truoc',(6,-12,10),(-1,4,0),260,10,8,(1,.9,.8))
s.render.filepath=RA;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)

# toạ độ các điểm cần gắn nhãn, đọc trên khung 1080x1920
import json;from bpy_extras.object_utils import world_to_camera_view as wc;from mathutils import Vector as Ve
bpy.context.view_layer.update();D={'lung':(2.9,-2,.08),'sac':(1.9,-1.6,.05),'mic':(*MIC,.25),'camera':(*LENS[1],.5),'mach':(3.1,4,.1),'pin':(-3.1,-1.5,.34),'loa':(-2.9,-6.2,.4),'khung':(3.57,2,0),'man':(-3.4,-5,.03)}
json.dump({k:[round(q[0]*1080),round((1-q[1])*1920)] for k,v in D.items() for q in[wc(s,s.camera,L['camera' if k=='mic' else k].matrix_world@Ve(v))]},open(RA[:-3]+'json','w'))
