# python chup-van.py ra.png gốc tỉ_lệ mẫu    góc: duoi | can | tren
import sys,math,time;sys.path.insert(0,__file__.rsplit('/',1)[0]if'/'in __file__ else'.')
import bpy;from mathutils import Vector;bpy.ops.wm.read_factory_settings(use_empty=True)
import van;from van import V,lin;ra,goc,tl,mau=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);S=bpy.context.scene
def be_tong(ten,a,b,son=False):
    v=V(ten);o=v.toado('Object',(1,1,1));k=v.on(.8,10,o,.62);c=v.tron(v.dai(k,.3,.7),lin(a),lin(b));r=v.n('TexVoronoi',{'Vector':v.n('Mapping',{'Vector':v.tron(.12,o,v.n('TexNoise',{'Vector':o,'Scale':2.5,'Detail':6.}).outputs[1])}).outputs[0],'Scale':.3},feature='DISTANCE_TO_EDGE').outputs[0];nut=v.dai(r,0,.006,1,0)
    if son:
        z=v.n('SeparateXYZ',{0:o});m=v.dai(v.toan('ADD',z.outputs[2],v.toan('MULTIPLY',v.on(1.3,8,o,.7),1.6)),3.1,3.14);c=v.tron(m,lin('#7f8f86'),c);bong=v.dai(v.on(1.7,10,o,.7),.55,.585);c=v.tron(bong,c,lin('#a89c8a'))
        q=v.n('TexNoise',{'Vector':v.n('Mapping',{'Vector':o,'Scale':(.25,.25,.25),'Location':(3.2,0,1)}).outputs[0],'Scale':1.6,'Detail':1.}).outputs[0];c=v.tron(v.dai(q,.5,.75,0,.35),c,lin('#c98a4e'))
    c=v.tron(v.toan('MULTIPLY',nut,.8),c,lin('#2a2420'));c=v.tron(v.dai(v.on(6,8,o,.7),.55,.8,0,.45),c,lin('#4b423b'),'MULTIPLY')
    return v.dat(Base_Color=c,Roughness=v.dai(k,.3,.7,.62,.92),Normal=v.bump(v.toan('SUBTRACT',v.toan('ADD',v.toan('MULTIPLY',v.on(9,10,o,.7),.6),v.on(.9,4,o)),v.toan('MULTIPLY',nut,.7)),.55,.09))
def mp(ten,m,rot,loc):
    import bmesh;bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=2,y_segments=2,size=30);o=van.xong(ten,bm,m,False);o.rotation_euler=rot;o.location=loc;return o
san=mp('san',be_tong('san','#8f8880','#b7ada1'),(0,0,0),(0,0,0));mp('tuong',be_tong('tuong','#8d8272','#a89a86',True),(math.pi/2,0,0),(0,3.2,0))
G=van.dung()
if goc!='tren':   # dựng ván, đuôi chống đất, lưng dựa tường, tranh quay ra
    G.rotation_mode='XYZ';from mathutils import Matrix
    M=Matrix.Rotation(math.radians(-13),4,'X')@Matrix(((0,1,0,0),(0,0,1,0),(1,0,0,0),(0,0,0,1)));G.matrix_world=Matrix.Translation((0,1.35,4.02))@Matrix.Rotation(math.radians(5),4,'Y')@M
else: G.location=(0,0,.112+.5+.275);G.rotation_euler=(0,0,math.radians(66))
bpy.context.view_layer.update()
def nhin(o,a,b):o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler()
sun=bpy.data.lights.new('nang','SUN');sun.energy=5;sun.angle=.02;sun.color=(1,.79,.55);o=bpy.data.objects.new('nang',sun);S.collection.objects.link(o);nhin(o,(-6,-8,7.5),(0,0,0))
S.world=bpy.data.worlds.new('troi');S.world.use_nodes=True;bg=S.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.42,.44,.72,1);bg.inputs[1].default_value=.62
for a,b,e,sz,cl in(((5,-5,4),(0,0,3.5),260,3,(1,.45,.68)),((-1.5,-7,8.5),(0,1,4),180,4,(1,.95,.88))):
    l=bpy.data.lights.new('d','AREA');l.energy=e;l.size=sz;l.color=cl;o=bpy.data.objects.new('d',l);S.collection.objects.link(o);nhin(o,a,b)
cam=bpy.data.cameras.new('c');C=bpy.data.objects.new('c',cam);S.collection.objects.link(C);S.camera=C
for k,(a,b,f,fs)in{'duoi':((-4.2,-7.9,1.35),(.05,1.0,4.05),46,4.5),'can':((-2.6,-1.9,1.05),(.1,.75,1.75),58,4),'tren':((-3.4,-6.4,4.9),(.1,0,.55),50,5.6)}.items():
    if k==goc:nhin(C,a,b);cam.lens=f;cam.dof.use_dof=True;cam.dof.focus_distance=(Vector(a)-Vector(b)).length-.35;cam.dof.aperture_fstop=fs/9
R=S.render;R.engine='CYCLES';S.cycles.samples=mau;S.cycles.use_denoising=True;S.cycles.max_bounces=5;R.resolution_x=int(1080*tl);R.resolution_y=int(1920*tl);R.threads_mode='FIXED';R.threads=3;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.25
R.filepath=ra;t=time.time();bpy.ops.render.render(write_still=True);print('dựng',round(time.time()-t,1),'giây')
