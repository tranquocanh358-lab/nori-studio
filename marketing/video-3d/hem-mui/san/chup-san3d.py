# python chup-san3d.py ra.png tỉ_lệ mẫu [chieu|dem] [góc]
import sys,math,time,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;from mathutils import Vector;bpy.ops.wm.read_factory_settings(use_empty=True);import san
ra,tl,mau=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);gio=(sys.argv+['']*2)[4]or'chieu';goc=(sys.argv+['']*3)[5]or'toan';S=bpy.context.scene;t=time.time();san.dung(gio);print('dựng khối',round(time.time()-t,1),len(bpy.data.objects))
MAY={'toan':((.75,-8.1,1.05),(-.12,2.5,2.2),25),'dj':((-1.5,-1.3,1.15),(.1,3.6,1.85),30),'doc':((1.9,-5.6,.45),(-2.2,-.2,1.35),27),'dat':((.4,-5.9,.28),(.1,1.5,1.55),24)}
a,b,f=MAY[goc];c=bpy.data.cameras.new('c');c.lens=f;C=bpy.data.objects.new('c',c);S.collection.objects.link(C);C.location=a;C.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.camera=C
R=S.render;R.engine='CYCLES';y=S.cycles;y.samples=mau;y.use_denoising=True;y.max_bounces=5;y.diffuse_bounces=3;y.sample_clamp_indirect=6;R.resolution_x=int(1080*tl);R.resolution_y=int(1920*tl);R.threads_mode='FIXED';R.threads=2;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.1
R.filepath=ra;t=time.time();bpy.ops.render.render(write_still=True);
import numpy as np;from PIL import Image,ImageFilter
im=Image.open(ra).convert('RGB');a=np.asarray(im,float)/255;h=np.clip(a-.72,0,1)*2.2;k=sum(np.asarray(Image.fromarray((np.clip(h,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(q*tl)),float)/255*w for q,w in((8,.5),(30,.45),(90,.4)));Image.fromarray((255*(1-(1-a)*(1-np.clip(k,0,1)*.75))).clip(0,255).astype('uint8')).save(ra);print('dựng hình',round(time.time()-t,1),'giây')
