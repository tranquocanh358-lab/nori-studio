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
    Z={'man':0,'khung':2.9,'loa':5.3,'pin':7.6,'mach':10.4,'camera':13.4,'sac':13.4,'lung':20.2}
    for k,z in Z.items():L[k].location.z=z
    L['lung'].location.y=1.6;L['camera'].location=(-3.9,-6.6,13.0);L['lung'].rotation_euler=(math.radians(20),0,0)
    goc.rotation_euler=(0,0,math.radians(-27));o.location.z=-4
    mayquay((0,-46,44),(-.4,.3,10.0),62,61,5);s.view_settings.exposure=.55
    den('chinh',(-16,-10,36),(0,0,10),7500,16,12,(1,.96,.9));den('vien',(20,14,18),(0,0,9),8000,6,24,(.6,.78,1));den('truoc',(16,-34,20),(0,0,8),5200,20,18,(1,.93,.86));den('trai',(-24,-4,8),(0,0,8),5200,7,22,(1,.74,.5));den('phong',(0,30,26),(0,48,14),9000,40,14,(.25,.5,.9))
else:
    goc.rotation_euler=(math.radians(0),0,math.radians(-20));o.location.z=-1.2
    for k,z in Z0.items():L[k].location.z=z
    mayquay((3,-9,13),(-1.2,4.4,.4),70,13.6,8);den('chinh',(-10,8,16),(-1,4,0),900,8,8,(1,.95,.88));den('vien',(10,14,7),(-1,4,0),700,3,14,(.55,.75,1));den('truoc',(6,-12,10),(-1,4,0),260,10,8,(1,.9,.8))
s.render.filepath=RA;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)

# toạ độ các điểm cần gắn nhãn, đọc trên khung 1080x1920
import json;from bpy_extras.object_utils import world_to_camera_view as wc;from mathutils import Vector as Ve
bpy.context.view_layer.update();D={'lung':(2.9,-2,.08),'sac':(1.9,-1.6,.05),'mic':(*MIC,.25),'camera':(*LENS[1],.5),'mach':(3.1,4,.1),'pin':(-3.1,-1.5,.34),'loa':(-2.9,-6.2,.4),'khung':(3.57,2,0),'man':(-3.4,-5,.03)}
json.dump({k:[round(q[0]*1080),round((1-q[1])*1920)] for k,v in D.items() for q in[wc(s,s.camera,L['camera' if k=='mic' else k].matrix_world@Ve(v))]},open(RA[:-3]+'json','w'))
