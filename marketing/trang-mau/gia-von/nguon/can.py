# Cân bếp với chén bột cà phê, màn hình báo 24 g. python can.py <ra.png> <tỉ lệ> <số mẫu>
import sys;from chung import *
from PIL import Image,ImageDraw
ra,ts,mau=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);S=moi();random.seed(7)
MUC='#1D2B8C'
def khoi(ten,w,d,h,r,m,bz=.12):
    """Khối chữ nhật bo góc nằm ngang"""
    bm=bmesh.new();P=[]
    for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):
        for k in range(13):
            a=math.radians(a0+k*7.5);P.append(bm.verts.new((cx+r*math.cos(a),cy+r*math.sin(a),0)))
    f=bm.faces.new(P);e=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(0,0,h),verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    o=vat(ten,bm,m);them(o,'BEVEL',width=bz,segments=5,limit_method='ANGLE');them(o,'WEIGHTED_NORMAL');return o
than,_,_=vl('than',mau='#2A3AA6',nham=.33,phu=.25,phun=.15)
inox,b,nt=vl('inox',mau='#C9CBD0',nham=.27,kim=1.)
tc=nut(nt,'ShaderNodeTexCoord');mp=nut(nt,'ShaderNodeMapping',{0:tc.outputs['Object'],'Scale':(.6,60,60)});nz=nut(nt,'ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':3});bu=nut(nt,'ShaderNodeBump',{'Height':nz.outputs[0],'Strength':.05,'Distance':.02});nt.links.new(bu.outputs[0],b.inputs['Normal'])
cao_su,_,_=vl('caosu',mau='#20222B',nham=.7)
khoi('than',17,20,2.,2.2,than,.35).location=(0,0,.35)
for x in(-6.5,6.5):
    for y in(-8,8):xoay('chan',bo([(0,0),(.9,0,.1),(.9,.5,.1),(0,.5)]),cao_su,32).location=(x,y,0)
o=khoi('mat',14.6,12.6,.42,1.5,inox,.12);o.location=(0,2.4,2.72)
o=khoi('dem',12.4,10.4,.4,1.2,cao_su,.05);o.location=(0,2.4,2.34)
# màn hình: số bảy thanh "24 g"
im=Image.new('RGB',(1400,520),'#C9D6C4');d=ImageDraw.Draw(im)
def so(c,x,y,h=330,w=180,t=44,mau='#1B211C'):
    S_={'2':'abged','4':'fgbc','0':'abcdef','3':'abgcd','5':'afgcd','6':'afgecd'}[c];q=h/2;g=7
    def ngang(yy):d.polygon([(x+g,yy),(x+t/2+g,yy-t/2),(x+w-t/2-g,yy-t/2),(x+w-g,yy),(x+w-t/2-g,yy+t/2),(x+t/2+g,yy+t/2)],fill=mau)
    def doc(xx,y0):d.polygon([(xx,y0+g),(xx+t/2,y0+t/2+g),(xx+t/2,y0+q-t/2-g),(xx,y0+q-g),(xx-t/2,y0+q-t/2-g),(xx-t/2,y0+t/2+g)],fill=mau)
    for k in S_:
        if k in'agd':ngang({'a':y,'g':y+q,'d':y+h}[k])
        else:doc({'f':x,'b':x+w,'e':x,'c':x+w}[k],y if k in'fb' else y+q)
so('2',560,95);so('4',840,95)
from PIL import ImageFont
d.text((1110,205),'g',font=ImageFont.truetype(D+'/phong/hk700.ttf',230),fill='#1B211C');im.save(D+'/man.png')
kinh,b,nt=vl('man',nham=.12,phu=.6,phun=.02);t=nut(nt,'ShaderNodeTexImage');t.image=bpy.data.images.load(D+'/man.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Emission Strength'].default_value=.12;nt.links.new(t.outputs[0],b.inputs['Emission Color'])
# mặt trước của thân cân: màn hình nằm trên mép nghiêng, phía trước đĩa cân
vien,_,_=vl('vien',mau='#141B52',nham=.2,phu=.5)
o=khoi('vien',8.6,3.5,.16,.45,vien,.05);o.location=(-2.4,-6.85,2.33)
bm=bmesh.new();uv=bm.loops.layers.uv.new();w,h=7.7,2.86;f=bm.faces.new([bm.verts.new(p) for p in((-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0))])
for l,u in zip(f.loops,((0,0),(1,0),(1,1),(0,1))):l[uv].uv=u
vat('man',bm,kinh).location=(-2.4,-6.85,2.51)
trang,_,_=vl('nut',mau='#F3F4F8',nham=.35)
for x in(3.7,6.2):xoay('nut',bo([(0,0),(.92,0,.05),(.92,.22,.1),(.8,.3,.08),(0,.26)]),trang,64).location=(x,-6.85,2.3)
# chén sứ
su,_,_=vl('su',mau='#FBFAF7',nham=.12,phu=.6,phun=.03)
zc=3.12
xoay('chen',bo([(0,.28),(1.9,.28,.1),(1.95,0,.08),(2.25,0,.08),(2.3,.32,.15),(4.0,1.5,1.),(4.75,3.5,.6),(4.9,3.62,.05),(4.72,3.66,.05),(4.45,3.45,.3),(3.75,1.75,1.),(2.2,.62,.5),(0,.55)],.1,9),su,160).location=(0,2.4,zc)
# bột cà phê: đống có hạt
bot,b,nt=vl('bot',nham=.75,bong=.35);tc=nut(nt,'ShaderNodeTexCoord');nz=nut(nt,'ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':9,'Detail':6});rp=nut(nt,'ShaderNodeValToRGB',{0:nz.outputs[0]});rp.color_ramp.elements[0].position=.35;rp.color_ramp.elements[0].color=(*lin('#2A1409'),1);rp.color_ramp.elements[1].position=.7;rp.color_ramp.elements[1].color=(*lin('#6B3B1D'),1);nt.links.new(rp.outputs[0],b.inputs['Base Color'])
def cao(x,y):
    r=math.hypot(x,y);return 2.35+2.05*math.exp(-(r/2.5)**2)+.22*noise.noise(Vector((x*.7,y*.7,3)))+.08*noise.noise(Vector((x*2.4,y*2.4,5)))
bm=bmesh.new();V=[]
for i in range(1,130):
    r=i/129*4.28;V.append([bm.verts.new((r*math.cos(a),r*math.sin(a),cao(r*math.cos(a),r*math.sin(a))+.05*noise.noise(Vector((r*math.cos(a)*9,r*math.sin(a)*9,1))))) for a in(j/300*math.tau for j in range(300))])
for A,B in zip(V,V[1:]):
    for j in range(300):bm.faces.new([A[j],A[(j+1)%300],B[(j+1)%300],B[j]])
bm.faces.new(V[0]);vat('dong',bm,bot).location=(0,2.4,zc)
hat=[]
for k in range(5):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1)
    for v in bm.verts:v.co*=.65+.6*random.random()
    m=bpy.data.materials.new('h');o=vat('h',bm,bot,False);o.location=(0,0,-500);hat.append(o)
for i in range(16000):
    r=4.2*math.sqrt(random.random());a=random.random()*math.tau;x,y=r*math.cos(a),r*math.sin(a);o=bpy.data.objects.new('hh',hat[i%5].data);S.collection.objects.link(o);s=random.uniform(.03,.075);dat(o,(x,y+2.4,zc+cao(x,y)+.02),[random.random()*360 for _ in range(3)],s)
# muỗng nhôm cắm vào bột và ít hạt cà phê rơi quanh cân
hc,b,nt=vl('hatcf',mau='#4A2411',nham=.3,phu=.35,phun=.2)
def hatcf():
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=32,radius=1)
    for v in bm.verts:
        x,y,z=v.co
        if z>0:z*=.62;z-=.34*math.exp(-((y-.12*math.sin(x*2.6))/.13)**2)*max(0,1-x*x)**.5
        v.co=(x*.62,y*.43,z*.42)
    return vat('hatcf',bm,hc)
g0=hatcf().data;bpy.data.objects.remove(bpy.data.objects['hatcf'])
for x,y,q in((-11.2,-6.2,(0,0,30)),(-12.6,-3.6,(180,0,100)),(-10.9,-3.0,(12,20,-40)),(11.2,-7.6,(0,0,75)),(12.8,-5.2,(180,0,20)),(11.0,1.2,(-10,15,130)),(-12.2,3.8,(0,0,-15)),(13.6,-9.0,(10,0,-60))):
    o=bpy.data.objects.new('g',g0);S.collection.objects.link(o);dat(o,(x,y,.4),q,1.05)
# mặt bàn đón bóng
bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=200);o=vat('ban',bm);o.is_shadow_catcher=True
troi(lin('#E9ECFA'),lin('#8E98C8'),.75)
den((-24,-14,34),(0,0,2),20,24,13000,(1,.97,.93));den((26,18,22),(0,0,3),8,26,4500);den((0,34,26),(0,2,3),26,8,4200)
may((-13,-52,44),(0,-.6,1.6),22.5)
chup(ra,1400,1050,mau,ts)
