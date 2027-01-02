# ảnh đích: python dich.py <thư mục hình> <ra.png> <phần trăm cỡ> <số mẫu> [tach|mo]
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/may')
import bpy,math;from math import *;from dt import *;from oc import mc_oc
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
    Z={'man':0,'khung':1.9,'loa':4.2,'pin':5.9,'mach':7.8,'camera':10.2,'sac':12.4,'lung':15.2}
    for k,z in Z.items():L[k].location.z=z
    L['lung'].rotation_euler=(radians(-9),0,0);L['lung'].location.y=-.4;goc.rotation_euler=(0,0,radians(151));goc.location=(.1,.3,0)
    mayquay((0,-46,31),(.1,0,5.9),68,48,.6);s.view_settings.exposure=.5
    den('chinh',(-20,-10,26),(0,0,7),6800,9,14,(1,.80,.58));den('vien',(20,16,14),(0,0,7),7000,2.5,24,(.42,.85,1));den('truoc',(4,-34,20),(0,0,6),1700,16,14,(1,.93,.86));den('tren',(-4,22,34),(0,0,12),2600,2,24,(1,.9,.78));den('trai',(-22,10,8),(0,0,6),3800,2.5,20,(1,.6,.3));den('tuong',(0,46,8),(0,64,14),3800,26,10,(.1,.75,.7))
elif CANH=='trong':  # thu nhỏ: Bé Dê đứng trong máy, tiếng ồn chui qua lỗ xuống con mic
    Z={'man':0,'khung':0,'loa':.1,'pin':.1,'mach':.15,'camera':.25,'sac':9,'lung':3.5}
    for k,z in Z0.items():L[k].location.z=z
    L['camera'].location.z=Z0['camera']+.12;L['sac'].location.z=60;L['lung'].location.z=Z0['lung']+2.75;L['lung'].rotation_euler=(radians(5),0,0)
    goc.rotation_euler=(0,0,radians(168));bpy.context.view_layer.update()
    M=L['camera'].matrix_world@Ve((*MIC,.33));H=L['lung'].matrix_world@Ve((*MIC,.1))
    e=bpy.data.objects.new('mc',None);s.collection.objects.link(e);e.location=M+Ve((1.1,-1.0,.16));e.rotation_euler.z=radians(8);e.scale=(.32,)*3;mc_oc(e,mat='nhay')
    def soi(P,r,mt_,k=0):
        c=bpy.data.curves.new('soi','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;q=c.splines.new('NURBS');q.points.add(len(P)-1);q.use_endpoint_u=True;q.order_u=4;q.resolution_u=4
        for a_,b_ in zip(q.points,P):a_.co=(*b_,1)
        them(bpy.data.objects.new('soi',c),None,mt_)
    random.seed(4);MAU_=[phat(c,k) for c,k in(((1,.20,.01),1.5),((1,.42,.03),1.5),((1,.07,.05),1.5))]
    for i in range(20):  # sợi tiếng ồn rối ở trên, chụm lại qua lỗ, xuống mic
        a0=random.uniform(0,6.28);f=random.uniform(5,11);b0=random.uniform(.5,1);P=[]
        for j in range(90):
            t=j/89;p_=H.lerp(M,(t-.5)*2) if t>.5 else Ve((H.x-2.6*(1-2*t)**1.5*b0,H.y+1.2*(1-2*t)*cos(a0),H.z+2.4*(1-2*t)**.8*(.6+.5*b0)))
            w=(.03+.62*max(0,1-2.15*t)**1.1) if t<.5 else .03+(.10+.05*b0)*sin(pi*(t-.5)*2)**.8
            P.append((p_.x+w*sin(f*t*5+a0),p_.y+w*cos(f*t*4.3+a0),p_.z+w*.7*sin(f*t*6.1+a0*2)))
        soi(P,random.uniform(.004,.012),MAU_[i%3])
    for i in range(3):
        o=xoay(goc,[(.0,0)],0,0,0,MAU_[1],8) if 0 else None
        K=.13+i*.1;P=[(M.x+K*cos(q/36*6.283),M.y+K*sin(q/36*6.283),M.z+.012) for q in range(38)];soi(P,.007-.0015*i,MAU_[1])
    V=Ve((M.x+.35,M.y+.2,M.z+.95));c=V+Ve((2.9,-7.7,3.0))
    mayquay(c,V,55,(M+Ve((.9,-.9,.9))-c).length,2.2);s.view_settings.exposure=.5
    den('chinh',(-9,-4,7),M,330,3,4,(1,.78,.55));den('vien',(8,9,5),M,700,2,8,(.35,.85,1));den('truoc',(3,-12,6),M,170,6,5,(1,.92,.84));den('ho',(H.x,H.y,H.z+4),M,60,.5,.5,(1,.6,.25));den('tim',(-7,7,4),M,900,3,6,(.45,.35,1));den('bo',(-7,-2,5),(M.x-4,M.y+3,M.z),420,3,3,(.5,.9,1));den('pinsau',(3,16,6),(M.x,M.y+6,M.z),900,8,2,(.3,.85,.85));den('duoi',(H.x+1,H.y-3,M.z+.9),(H.x,H.y,H.z),50,3,.6,(1,.7,.45))
else:
    for k,z in Z0.items():L[k].location.z=z
    goc.rotation_euler=(0,0,radians(158));h=goc.matrix_world
    bpy.context.view_layer.update();q=L['lung'].matrix_world@Ve((*MIC,.2));c=(q.x+.9,q.y-5.0,q.z+4.6)
    mayquay(c,(q.x-.02,q.y+.12,q.z-.05),70,(Ve(c)-q).length,.2);s.view_settings.exposure=.45
    den('chinh',(-9,3,9),q,420,4,6,(1,.78,.55));den('vien',(9,9,5),q,520,1.4,9,(.42,.85,1));den('truoc',(3,-12,9),q,110,7,6,(1,.93,.86));den('tim',(-3,-5,11),q,150,5,3,(.5,.32,1));den('lam',(4,0,12),q,120,3,4,(.25,.8,1));den('tren',(-1,10,13),q,200,1.1,10,(1,.92,.82))
s.render.filepath=RA;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update();D={'mic':('camera',(*MIC,.33)),'lo':('lung',(*MIC,.21)),'micduoi':('loa',(.82,-6.9,.12)),'chip':('mach',(1.75,4.9,.18))}
json.dump({k:[round(q[0]*1080),round((1-q[1])*1920)] for k,(n,v) in D.items() for q in[wc(s,s.camera,L[n].matrix_world@Ve(v))]},open(RA[:-3]+'json','w'))
