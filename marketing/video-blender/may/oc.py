# MC "Ốc": khối men vàng, mặt màn hình dòng lệnh, đầu là con ốc vít. Mặt quay về -y, chân ở z=0, cao chừng 4,6
import bpy,bmesh
from math import pi,sin,cos
from mathutils import Matrix as Ma
from dt import chat,hat,them,day,xoay,bsdf
def khoi(cha,cx,kt,m,vat=.3,ten='khoi',doan=8):
    b=bmesh.new();bmesh.ops.create_cube(b,size=1);bmesh.ops.scale(b,vec=kt,verts=b.verts)
    bmesh.ops.bevel(b,geom=b.edges[:],offset=vat,segments=doan,profile=.55,affect='EDGES');d=bpy.data.meshes.new(ten);b.to_mesh(d);b.free();d.shade_smooth();o=bpy.data.objects.new(ten,d);o.location=cx;return them(o,cha,m)
def mc_oc(cha,tayp=(1.9,-.9,1.5),tayt=(-1.95,-.5,3.2),mat='nhay',nghieng=0):
    men=hat(chat('men',(1,.60,.02),0,.24,Coat_Weight=1,Coat_Roughness=.05),60,.03);den=chat('matden',(.004,.006,.008),0,.06,Coat_Weight=1,Coat_Roughness=.0);cs=hat(chat('caosu',(.018,.02,.022),0,.55),140,.2);vang=hat(chat('dongthau',(.95,.60,.26),1,.2),40,.08);kem=chat('kemtrang',(.88,.84,.74),0,.35,Coat_Weight=.4);do=chat('cando',(.75,.05,.02),0,.25,Coat_Weight=1)
    sg=chat('mau_mat',(0,0,0),0,.4,Emission_Strength=5);bsdf(sg).inputs['Emission Color'].default_value=(.25,1,.72,1);h2=chat('ma',(0,0,0),0,.4,Emission_Strength=2.2);bsdf(h2).inputs['Emission Color'].default_value=(1,.22,.1,1)
    T=bpy.data.objects.new('than',None);bpy.context.scene.collection.objects.link(T);T.parent=cha;T.location.z=.75;T.rotation_euler=(0,nghieng,0)
    khoi(T,(0,0,1.25),(2.75,2.0,2.35),men,.52);khoi(T,(0,-.82,1.33),(2.25,.5,1.72),kem,.22);khoi(T,(0,-.9,1.33),(2.02,.5,1.5),den,.2)
    y=-1.175;L=lambda Q,r,m:day(T,[(x,y,z) for x,z in Q],r,m)
    if mat=='nhay':L([(-.62,1.86),(-.28,1.58),(-.62,1.30)],.085,sg);L([(.28,1.34),(.72,1.34)],.085,sg)        # >_  nháy mắt
    elif mat=='mo':L([(-.45,1.82),(-.45,1.38)],.13,sg);L([(.45,1.82),(.45,1.38)],.13,sg)
    else:L([(-.62,1.84),(-.3,1.6),(-.62,1.36)],.085,sg);L([(.62,1.84),(.3,1.6),(.62,1.36)],.085,sg)             # > <  khoái chí
    L([(.16*q/4*1.6,.98-.13*cos(q/4*pi/2)) for q in range(-4,5)],.055,sg)
    for s in(-1,1):
        for i in range(2):khoi(T,(s*(.86-i*.0),y+.02,1.12-i*.1),(.2-.05*i,.03,.045),h2,.012,doan=2)
        o=xoay(T,[(0,.1),(.26,.1),(.3,.06),(.3,-.05)],0,0,0,vang,40);o.matrix_basis=Ma.Translation((s*1.4,0,1.3))@Ma.Rotation(s*pi/2,4,'Y')  # ốc hai bên vai
    khoi(T,(.72,-.86,.24),(.34,.3,.1),do,.04,doan=3)
    # con ốc vít trên đầu
    c=bpy.data.objects.new('mu',None);bpy.context.scene.collection.objects.link(c);c.parent=T;c.location=(0,0,2.38);c.rotation_euler=(.2,.0,.3)
    for i in range(3):xoay(c,[(.3,i*.13),(.42,i*.13+.05),(.3,i*.13+.1)],0,0,0,vang,40)
    xoay(c,[(.3,0),(.3,.42)],0,0,0,vang,40);xoay(c,[(.3,.36),(.84,.4),(.92,.46),(.94,.56),(.88,.68),(.74,.78),(.5,.85),(.3,.87),(0,.875)],0,0,0,vang,80)
    for r in(0,pi/2):khoi(c,(0,0,.845),(.74,.15,.09),den,.02,doan=2).rotation_euler=(0,0,r+.5)
    # tay, chân
    def ong(Q,r,m):
        k=bpy.data.curves.new('ong','CURVE');k.dimensions='3D';k.bevel_depth=r;k.bevel_resolution=6;k.use_fill_caps=True;q=k.splines.new('NURBS');q.points.add(len(Q)-1);q.use_endpoint_u=True;q.order_u=3;q.resolution_u=14
        for a,b in zip(q.points,Q):a.co=(*b,1)
        return them(bpy.data.objects.new('ong',k),cha,m)
    for s,(x,yy,z) in((1,tayp),(-1,tayt)):
        ong([(s*1.38,0,2.05),(s*1.95,.05,2.0+(z-2)*.25),(x+s*.12,yy*.5,(z+2)/2),(x,yy,z)],.13,cs);khoi(cha,(x,yy,z),(.5,.46,.5),kem,.2)
        for q in(-.15,.08):khoi(cha,(x+q,yy-.1,z+.27),(.19,.2,.34),kem,.085,doan=5)
        khoi(cha,(x-s*.29,yy-.1,z+.1),(.3,.19,.19),kem,.085,doan=5)
    for s in(-1,1):
        ong([(s*.62,0,.95),(s*.64,0,.6),(s*.66,-.02,.3)],.16,cs);khoi(cha,(s*.68,-.14,.22),(.72,1.0,.44),men,.19);khoi(cha,(s*.68,-.14,.06),(.78,1.06,.12),cs,.05,doan=3)
    # tua vít cầm tay phải
    v=bpy.data.objects.new('tuavit',None);bpy.context.scene.collection.objects.link(v);v.parent=cha;v.location=(tayp[0],tayp[1]-.12,tayp[2]+.1);v.rotation_euler=(.35,.25,0)
    xoay(v,[(0,-.75),(.17,-.72),(.24,-.6),(.19,-.3),(.24,.1),(.2,.32),(.1,.36)],0,0,0,do,32);xoay(v,[(.07,.3),(.07,1.5),(.045,1.62),(0,1.72)],0,0,0,chat('thepvit',(.7,.72,.74),1,.18),20)
if __name__=='__main__':
    import sys;from dt import *
    don();s=studio(mau=int(sys.argv[3]));s.render.resolution_percentage=int(sys.argv[2])
    nen=chat('nen',(.006,.085,.07),0,.45);e=bpy.data.objects.new('n',None);s.collection.objects.link(e);tam(e,bo(200,200,1),-1,0,nen,.01);w=bpy.data.objects.new('w',None);s.collection.objects.link(w);w.location=(0,26,0);w.rotation_euler=(pi/2,0,0);tam(w,bo(200,120,1),-.2,0,chat('t',(.006,.075,.062),0,.8),.01)
    for x,g,f in((0,-.25,'nhay'),):
        o=bpy.data.objects.new('o',None);s.collection.objects.link(o);o.location=(x,0,0);o.rotation_euler.z=g;mc_oc(o,mat=f)
    mayquay((1.0,-13.5,4.2),(0,0,2.45),50,13,3.2);s.view_settings.exposure=.35
    den('chinh',(-8,-7,9),(0,0,2.4),900,5,6,(1,.86,.7));den('vien',(8,6,6),(0,0,2.5),1300,2,8,(.4,.9,1));den('tren',(0,-3,11),(0,0,2.5),700,3,3,(1,.95,.85));den('truoc',(4,-12,5),(0,0,2),620,6,5,(1,.95,.9));den('nen',(0,8,12),(0,26,6),1500,10,4,(.2,1,.8))
    s.render.filepath=sys.argv[1];s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
