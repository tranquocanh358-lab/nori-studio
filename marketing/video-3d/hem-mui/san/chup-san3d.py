# python chup-san3d.py ra.png tỉ_lệ mẫu [chieu|dem|cup_dien] [góc trong may.py] [tap: 2 hoặc bỏ trống] [diễn: xem DIEN]
import sys,math,time,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;from mathutils import Vector;bpy.ops.wm.read_factory_settings(use_empty=True);import san
import may;from may import MAY
V=(sys.argv[1:]+['']*8)[:8];ra,tl,mau=V[0],float(V[1]),int(V[2]);gio=V[3]or'chieu';goc=V[4]or'toan';tap=2 if V[5]=='2'or goc in may.TAP2 else None;S=bpy.context.scene;t=time.time();san.dung(gio,tap)
for x in may.AN.get(goc,[]):import tap2;tap2.an(x)
# diễn thử bằng hình nhân: mỗi mục "vịt:giây" hoặc "dê:giây" là đứng trên đường chạy ở giây đó; "xe:giây" là đèn xe quét
for q in V[6].split():
    import nguoi,duong;k,x=q.split(':')
    if k=='xe':import tap2;tap2.den_xe(float(x))
    elif k=='vit':d=duong.duong_vit(float(x));nguoi.vit(d.p,d.h,d.n)
    elif k=='de':d=duong.duong_de(float(x));nguoi.de(d.p,d.h,d.n,mam=True)
    elif k=='phich':import do_san;do_san.vang_phich()
    elif k=='vet':import tap2;tap2.vet(float(x),'ngoc')
    elif k=='lua':import do_san;d=duong.duong_de(float(x));do_san.tia_lua(float(x),(d.p[0],d.p[1],d.p[2]+.01),d.h)
    elif k=='bac':import tap2;tap2.vet(float(x),'bac')
    elif k=='an':import tap2;tap2.an(x)
    elif k=='phan':import phan;a,b=x.split('=');phan.ve('phan-'+a,float(b))
    elif k=='cho':
        for ai in(x.split(',')if x else may.CHO[goc]):
            X,Y,h=may.CHO[goc][ai];h=math.radians(h);getattr(nguoi,ai)((X,Y,0),(-math.sin(h),math.cos(h),0))
    elif k=='dung':nguoi.de([float(e)for e in x.split(',')])
print('dựng khối',round(time.time()-t,1),len(bpy.data.objects))
a,b,f=MAY[goc];c=bpy.data.cameras.new('c');c.lens=f;C=bpy.data.objects.new('c',c);S.collection.objects.link(C);C.location=a;C.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.camera=C
if goc in may.NET:c.dof.use_dof=True;c.dof.focus_distance,c.dof.aperture_fstop=may.NET[goc]
R=S.render;R.engine='CYCLES';y=S.cycles;y.samples=mau;y.use_denoising=True;y.max_bounces=5;y.diffuse_bounces=3;y.sample_clamp_indirect=6;R.resolution_x=int(1080*tl);R.resolution_y=int(1920*tl);R.threads_mode='FIXED';R.threads=2;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.1
R.filepath=ra;t=time.time();bpy.ops.render.render(write_still=True);
import numpy as np;from PIL import Image,ImageFilter
im=Image.open(ra).convert('RGB');a=np.asarray(im,float)/255;h=np.clip(a-.72,0,1)*2.2;k=sum(np.asarray(Image.fromarray((np.clip(h,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(q*tl)),float)/255*w for q,w in((8,.5),(30,.45),(90,.4)));Image.fromarray((255*(1-(1-a)*(1-np.clip(k,0,1)*.75))).clip(0,255).astype('uint8')).save(ra);print('dựng hình',round(time.time()-t,1),'giây')
