# python chup-do.py ra.png tỉ_lệ mẫu : bày mâm, phích, ổ cắm, giày, đèn, ghế lên một bàn để soi cận
import sys,os,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;from mathutils import Vector;bpy.ops.wm.read_factory_settings(use_empty=True);import san,do_san as D,tap2,van
ra,tl,mau=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);S=bpy.context.scene
n=san.vl_nhua;van.vl_kl('thep-ong','#b4b6c0',.25);n('nhua-den','#1d1a24',.45);tr=n('de-trang','#eee6da',.5);k=[n(f'ket{i}',h,.45)for i,h in enumerate(('#ff3f7f','#12b5a4','#ffb41f','#6a35c9'))]
san.tam('ban',[(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],n('nen','#4a4560',.35))
def dat(o,p,r=(0,0,0),s=1):return san.vat(o,p,r,s)
dat(D.mam(),(-.42,.36,.27),(68,0,0));m=dat(D.mam('tray'),(.16,.36,.27),(68,0,0));dat(D.khoi(),(.16,.42,.42))
dat(D.phich([(-.50,-.33,.021),(-.58,-.30,.007),(-.62,-.15,.007),(-.45,-.08,.007),(-.40,.1,.007)]),(-.42,-.33,0),(0,0,-20),1.0);dat(D.o_cam(),(-.14,-.30,0),(0,0,12))
dat(D.giay(k[1],tr,k[2]),(-.25,-.02,0),(0,0,-28));dat(D.giay(k[0],tr,k[3]),(.12,-.02,0),(0,0,205));D.den_roi((.52,.25,.52),(.30,-.8,.15),san.vl_sang('kinh','#ff2f86',3));tap2.ghe(.50,-.14,20,tap2.vl_ghe('g','#e0202c','#c0141f'))
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.10,.11,.17,1)
for p,e,c,s in(((-1.6,-1.2,1.9),60,(1,.86,.7),.8),((1.5,.9,1.4),45,(.6,.75,1),.7),((0,-1.8,.7),10,(1,.9,1),1.)):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.color=c;l.size=s;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector((0,0,.2))-Vector(p)).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c');c.lens=48;C=bpy.data.objects.new('c',c);S.collection.objects.link(C);C.location=(0,-1.75,.80);C.rotation_euler=(Vector((.03,.02,.24))-C.location).to_track_quat('-Z','Y').to_euler();S.camera=C
R=S.render;R.engine='CYCLES';S.cycles.samples=mau;S.cycles.use_denoising=True;S.cycles.max_bounces=6;R.resolution_x=int(1600*tl);R.resolution_y=int(1200*tl);R.threads_mode='FIXED';R.threads=2;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';R.filepath=ra;bpy.ops.render.render(write_still=True)
