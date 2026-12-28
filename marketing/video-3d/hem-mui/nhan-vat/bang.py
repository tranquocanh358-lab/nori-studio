# bảng nét mặt, miệng, đi bộ, đứng: ảnh nhỏ ghép lại
import bpy,sys,os,math,time
from mathutils import Vector as V
from PIL import Image,ImageDraw
sys.path.insert(0,os.getcwd());import trau
S=os.environ.get('RA','.');R='/tmp/bang';os.makedirs(R,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);trau.san_khau();t=trau.dung()
c=bpy.context.scene.camera;goc_,xoay_,lens=c.location.copy(),c.rotation_euler.copy(),c.data.angle
sc=bpy.context.scene
def chup(f,w,h,mau=16):
    sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=mau;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.view_settings.view_transform='Khronos PBR Neutral'
    sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.filepath=f;sc.render.image_settings.file_format='JPEG';bpy.ops.render.render(write_still=True)
def ghep(ten,anh,cot):
    w,h=anh[0][1].size;G=Image.new('RGB',(w*cot,h*math.ceil(len(anh)/cot)),'white')
    for i,(n,a) in enumerate(anh):
        d=ImageDraw.Draw(a);d.rectangle((0,0,w,18),fill=(30,28,32));d.text((6,3),n,fill=(245,230,200));G.paste(a,((i%cot)*w,(i//cot)*h))
    G.save(f'{S}/{ten}.jpg',quality=88)
def can(vi,nhin,a):
    c.location=V(vi);c.rotation_euler=(V(nhin)-V(vi)).to_track_quat('-Z','Y').to_euler();c.data.angle=math.radians(a)
def bang(ten,ds,w,h,cot):
    anh=[]
    for n,p in ds:
        t.dat(0,**p);f=f'{R}/{ten}-{n}.jpg';chup(f,w,h);anh.append((n,Image.open(f)))
    ghep(ten,anh,cot)
ca=sys.argv[1].split(',')
if 'mat' in ca:
    can((-1.6,-8,3.1),(0,-.5,2.95),13)
    bang('mieng',[(n,dict(trau.TUI,mieng=m,cuoi=.3)) for n,m in trau.MIENG.items()],360,360,6)
    bang('net-mat',[(n,dict(trau.TUI,**p)) for n,p in trau.NET.items()],360,360,4)
if 'vong' in ca:
    can((-7,-11.5,3.0),(0,0,1.9),17)
    bang('di-bo',[(str(i),trau.di_bo(i*66/8)) for i in range(8)],270,400,8)
    bang('dung',[(str(i),trau.dung_khong(i*312/6+0)) for i in range(6)],270,400,6)
if 'dang' in ca:
    can(goc_,(0,0,1.95),18.6);c.location=goc_;c.rotation_euler=xoay_
    anh=[]
    for n,p in trau.DANG.items():
        t.dat(0,**p)
        if n=='om-cot':trau.cot()
        f=f'{R}/{n}.jpg';chup(f,540,960,24);anh.append((n,Image.open(f)))
        for o in list(sc.objects):
            if o.name.startswith('cot'):bpy.data.objects.remove(o)
    ghep('dang-tap2',anh,6)
