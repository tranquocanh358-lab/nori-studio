# ảnh đích: python dich.py <thư mục hình> <ra.png> <phần trăm cỡ> <số mẫu> [tach|mo]
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/may')
import bpy,math;from math import *;from dt import *;from de import be_de
from bpy_extras.object_utils import world_to_camera_view as wc;from mathutils import Vector as Ve
A,RA,PT,MAU=sys.argv[1]+'/',sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);CANH=sys.argv[5] if len(sys.argv)>5 else 'tach'
don();L,m=dienthoai(A);s=studio(mau=MAU);s.render.resolution_percentage=PT
goc=bpy.data.objects.new('goc',None);s.collection.objects.link(goc)
for e in L.values():e.parent=goc
def khoi(p,w,m_,r=0,v=.05,bg=.1):
    e=bpy.data.objects.new('k',None);s.collection.objects.link(e);e.location=p;e.rotation_euler.z=r;tam(e,bo(w[0],w[1],bg,0,0,6,2),0,w[2],m_,v);return e
# bàn bọc da xanh rêu, phông tối có đốm đèn ấm, chồng sách
da=chat('da',(.008,.058,.056),0,.42,Coat_Weight=.25,Coat_Roughness=.3);N=da.node_tree.nodes;t=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=9;noi(da,t.outputs['Object'],v.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.22;b.inputs['Distance'].default_value=.02;noi(da,v.outputs['Distance'],b.inputs['Height']);noi(da,b.outputs[0],bsdf(da).inputs['Normal'])
ZB=-2.6 if CANH=='tach' else -.46
khoi((0,20,ZB-1),(160,90,1),da,0,.2,1)
tg=chat('tuong',(.006,.05,.05),0,.8);w=khoi((0,64,ZB-5),(200,2,90),tg)
def phat(c,k):
    x=chat('phat',(0,0,0),0,.5,Emission_Strength=k);bsdf(x).inputs['Emission Color'].default_value=(*c,1);return x
if CANH=='tach':
    am=phat((1,.55,.2),14);lan=phat((.15,.75,.7),5);random.seed(11)
    for i in range(11):
        d=bpy.data.meshes.new('dom');P=tron(random.uniform(.35,.8),0,0,20);d.from_pydata([(x,0,y) for x,y in P],[],[tuple(range(20))]);o=bpy.data.objects.new('dom',d);o.location=(random.uniform(-22,22),random.uniform(46,60),random.uniform(1,22));them(o,None,am if i%3 else lan)
    for i,(c,ww) in enumerate((((.16,.03,.02),9),((.015,.09,.10),8.2),((.20,.11,.03),8.6))):
        khoi((13.5-i*.4,21,ZB+i*1.5),(ww,6.4,1.4),chat('bia',c,0,.55),.25-i*.12,.1,.2);khoi((13.5-i*.4,20.8,ZB+.15+i*1.5),(ww-.3,6.5,1.1),chat('ruot',(.6,.5,.35),0,.9),.25-i*.12,.03)
    Z={'man':0,'khung':1.7,'loa':3.9,'pin':5.1,'mach':6.5,'camera':8.2,'sac':10.9,'lung':14.6}
    for k,z in Z.items():L[k].location.z=z
    L['lung'].rotation_euler=(radians(-9),0,0);L['lung'].location.y=-1.4;goc.rotation_euler=(0,0,radians(151));goc.location=(-.3,2.5,0)
    e=bpy.data.objects.new('de',None);s.collection.objects.link(e);e.location=(3.95,-9.4,ZB);e.rotation_euler.z=radians(-16);e.scale=(1.22,)*3;be_de(e,(-1.55,-.55,4.0) if 0 else (1.35,-.5,1.5),(-2.15,-.5,3.5),(-.7,.9),.16)
    mayquay((0,-46,31),(.1,0,5.75),67,50.5,.13);s.view_settings.exposure=.5
    den('chinh',(-20,-10,26),(0,0,7),6800,9,14,(1,.80,.58));den('vien',(20,16,14),(0,0,7),7000,2.5,24,(.42,.85,1));den('truoc',(4,-34,20),(0,0,6),1700,16,14,(1,.93,.86));den('tren',(-4,22,34),(0,0,12),2600,2,24,(1,.9,.78));den('trai',(-22,10,8),(0,0,6),3800,2.5,20,(1,.6,.3));den('mat',(9,-26,13),(4.7,-9.6,3),900,6,6,(1,.88,.75));den('tuong',(0,46,8),(0,64,14),3800,26,10,(.1,.75,.7))
else:
    for k,z in Z0.items():L[k].location.z=z
    goc.rotation_euler=(0,0,radians(158));h=goc.matrix_world
    bpy.context.view_layer.update();q=L['lung'].matrix_world@Ve((*MIC,.2));c=(q.x+.9,q.y-5.0,q.z+4.6)
    mayquay(c,(q.x-.02,q.y+.12,q.z-.05),70,(Ve(c)-q).length,.2);s.view_settings.exposure=.45
    den('chinh',(-9,3,9),q,420,4,6,(1,.78,.55));den('vien',(9,9,5),q,520,1.4,9,(.42,.85,1));den('truoc',(3,-12,9),q,110,7,6,(1,.93,.86));den('tim',(-3,-5,11),q,150,5,3,(.5,.32,1));den('lam',(4,0,12),q,120,3,4,(.25,.8,1));den('tren',(-1,10,13),q,200,1.1,10,(1,.92,.82))
s.render.filepath=RA;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update();D={'mic':('camera',(*MIC,.33)),'lo':('lung',(*MIC,.21)),'micduoi':('loa',(.82,-6.9,.12)),'chip':('mach',(1.75,4.9,.18))}
json.dump({k:[round(q[0]*1080),round((1-q[1])*1920)] for k,(n,v) in D.items() for q in[wc(s,s.camera,L[n].matrix_world@Ve(v))]},open(RA[:-3]+'json','w'))
