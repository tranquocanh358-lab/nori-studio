# Thử chung cảnh: Trâu, bà Rùa, Vịt trong sân đêm tập 2. Cần san/ (nhánh claude/awesome-ramanujan-x072nr) và vit.py, goc.py (nhánh dung-tam/giat-a) cạnh đó.
#   python chung_canh.py ra.png [mẫu] [đơn vị mét trên cao của Dê không đổi: 1,15]
import sys,os,math,time,resource
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,os.path.join(D,'../san')]
import bpy
from mathutils import Vector
t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True)
import san,vit,trau,rua
san.dung('dem',tap=2);S=bpy.context.scene
# chiều cao thống nhất (mét), Dê 1,15: Trâu 1,85 > Dê 1,15 > Rùa 1,12 (đang còng) > Vịt 0,85
TI=dict(trau=1.85/3.73,rua=1.12/2.44,vit=.82)
def nguoi(ten,tao,vi,xoay,**p):
    truoc=set(bpy.data.objects);n=tao()
    n.dat(0,**p) if ten!='vit' else n.dat(0,**vit.dung_khong(.12))
    moi=[o for o in bpy.data.objects if o not in truoc]
    e=bpy.data.objects.new('cum_'+ten,None);S.collection.objects.link(e)
    for o in moi:
        if o.parent is None:o.parent=e
    e.location=vi;e.rotation_euler=(0,0,math.radians(xoay));e.scale=(TI[ten],)*3
    return n
nguoi('trau',trau.dung,(.55,-2.45,0),-8,**trau.DANG['chinh'])
nguoi('rua',rua.dung,(-.50,-2.75,0),14,**{k:v for k,v in rua.DANG['chinh'].items() if k!='goc'})
nguoi('vit',vit.dung,(.02,-3.45,0),-6)
print(f'dựng {time.time()-t0:.1f}s, {len(S.objects)} vật')
# đèn mặt riêng cho diễn viên: sân đêm chỉ soi nền, không có nó thì cả hội chìm
def den(vi,den_,cx,w,mau):
    l=bpy.data.lights.new('den_dv','AREA');l.size=cx;l.energy=w;l.color=mau;o=bpy.data.objects.new('den_dv',l);S.collection.objects.link(o);o.location=vi
    o.rotation_euler=(Vector(den_)-Vector(vi)).to_track_quat('-Z','Y').to_euler()
den((-1.9,-5.6,2.7),(0,-2.7,.9),1.1,85,(1,.86,.72));den((2.2,-4.8,1.4),(0,-2.7,.9),1.6,28,(.75,.85,1));den((1.6,-.9,2.8),(0,-2.7,1.2),.7,70,(1,.55,.8))
c=bpy.data.cameras.new('c');c.lens=38;C=bpy.data.objects.new('c',c);S.collection.objects.link(C);C.location=(-.1,-7.4,1.05);C.rotation_euler=(Vector((.02,-2.6,.98))-C.location).to_track_quat('-Z','Y').to_euler();S.camera=C
R=S.render;R.engine='CYCLES';y=S.cycles;y.device='CPU';y.samples=int(sys.argv[2]) if len(sys.argv)>2 else 32;y.use_denoising=True;y.max_bounces=5;y.diffuse_bounces=3;y.sample_clamp_indirect=6
R.resolution_x,R.resolution_y=720,1280;R.hair_type='STRAND';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.1
R.filepath=os.path.abspath(sys.argv[1]);t=time.time();bpy.ops.render.render(write_still=True)
print(f'khung {time.time()-t:.1f}s, RAM đỉnh {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1048576:.2f} GB')
