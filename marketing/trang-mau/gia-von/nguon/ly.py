# Ly cà phê sữa đá. python ly.py <ra.png> <tỉ lệ> <số mẫu> [du]   Bỏ trống: tách lớp; du: ly pha xong
import sys;from chung import *
ra,ts,mau=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);DU='du' in sys.argv;S=moi();random.seed(4)
HONG=lin('#FBDFE4' if DU else '#F6BCC8');MUC='#1D2B8C'
# --- nhựa trong
def nhua_trong(t='nhua',nham=.02,mau='#ffffff'):
    m,b,nt=vl(t,mau=mau,nham=nham,trong=1.,ior=1.46);return m
NT=nhua_trong()
H=9.6
def rly(z):return 3.05+z/H*1.35
def ly():
    d=.07;ngoai=[(0,.32),(2.5,.32,.1),(2.62,0,.1),(2.95,0,.12),(rly(.3),.3,.1)]
    for z in(1.1,):ngoai+=[(rly(z),z,.1),(rly(z)+.09,z+.1,.05)]
    ngoai+=[(rly(7.6)+.05,7.6,.1),(rly(7.7)-.05,7.75,.06),(rly(8.0)-.05,8.05,.06),(rly(8.1)+.07,8.2,.1),(rly(H)+.02,H-.28,.08)]
    vanh=[(rly(H)+.24,H-.26,.09),(rly(H)+.28,H+.02,.1),(rly(H)+.02,H+.06,.1)]
    trong=[(x[0]-d,x[1]+(d if x[0]<3 else 0),.08) for x in reversed(ngoai[4:])]+[(2.9,.42,.12),(0,.42)]
    return xoay('ly',bo(ngoai+vanh+trong,.08,6),NT,160)
ly()
# hình in trên ly: vòng tròn dấu cộng
from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGBA',(1024,1024),(29,43,140,0));d=ImageDraw.Draw(im);d.ellipse((62,62,962,962),fill=(29,43,140,255));d.rounded_rectangle((442,250,582,774),26,fill=(255,255,255,255));d.rounded_rectangle((250,442,774,582),26,fill=(255,255,255,255));im.save(D+'/in.png')
m,b,nt=vl('in',nham=.35);t=nut(nt,'ShaderNodeTexImage');t.image=bpy.data.images.load(D+'/in.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha'])
bm=bmesh.new();uv=bm.loops.layers.uv.new();G=[];N=40;zc=4.5;co=1.5;gm=-math.pi/2
for i in range(N+1):
    z=zc+(i/N-.5)*2*co;G.append([bm.verts.new(((rly(z)+.17)*math.cos(a),(rly(z)+.17)*math.sin(a),z)) for a in(gm+(j/N-.5)*2*co/rly(z) for j in range(N+1))])
for i in range(N):
    for j in range(N):
        f=bm.faces.new([G[i][j],G[i][j+1],G[i+1][j+1],G[i+1][j]])
        for l,(a,c) in zip(f.loops,((j,i),(j+1,i),(j+1,i+1),(j,i+1))):l[uv].uv=(a/N,c/N)
vat('in',bm,m)
# --- quai xách: vòng đai và quai ngả sang trái
mq,_,_=vl('quai',mau=MUC,nham=.32,sss=.15,sssr=(.3,.3,.6),ssss=.3)
zq=8.02;rq=rly(zq)+.06
xoay('dai',bo([(rq,zq-.42),(rq+.13,zq-.42,.05),(rq+.13,zq+.42,.05),(rq,zq+.42,.05),(rq,zq-.42)],.05),mq,128)
ds=[]
for i in range(81):
    a=i/80*math.pi;c=math.cos(a);s=math.sin(a);# hai đầu ở trước (-y) và sau (+y), bụng quai ngả ra trái rồi trĩu xuống
    x=-abs(s)**.8*7.1;ds.append(Vector((x,-c*(rq+.2)*(1-.12*s),zq-1.9*s**2-2.3*s**5)))
R=Matrix.Rotation(math.radians(38),3,'Z');ds=[R@p for p in ds]
bm=bmesh.new();V=[]
for i,p in enumerate(ds):
    t=(ds[min(i+1,80)]-ds[max(i-1,0)]).normalized();up=Vector((0,0,1));u=(up-t*up.dot(t)).normalized();v=t.cross(u);V.append([bm.verts.new(p+u*(sy*.42)+v*(sx*.055)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))])
for A,B in zip(V,V[1:]):
    for i in range(4):bm.faces.new([A[i],A[(i+1)%4],B[(i+1)%4],B[i]])
bm.faces.new(V[0]);bm.faces.new(V[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);o=vat('quai',bm,mq);them(o,'BEVEL',width=.04,segments=3);them(o,'WEIGHTED_NORMAL',weight=100)
if not DU:
    # --- sữa đặc: đĩa sánh có giọt chảy
    ms,b,nt=vl('sua',mau='#FFF6E0',nham=.14,sss=1.,sssr=(1.,.8,.55),ssss=.35,bong=.35,phu=.15,phun=.05)
    bm=bmesh.new()
    def cau(bm,p,r,k=(1,1,1),n=24):bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n//2,radius=r,matrix=Matrix.Translation(p)@Matrix.Diagonal((*k,1)))
    n=96
    def dia(bm,rs,zs):
        V=[[bm.verts.new((r*math.cos(a)*(1+.02*math.sin(3*a+1)),r*math.sin(a)*(1+.02*math.sin(2*a)),z)) for a in(i/n*math.tau for i in range(n))] for r,z in zip(rs,zs)]
        for A,B in zip(V,V[1:]):
            for i in range(n):bm.faces.new([A[i],A[(i+1)%n],B[(i+1)%n],B[i]])
        bm.faces.new(V[0]);bm.faces.new(V[-1])
    Zs=11.25
    dia(bm,(2.9,3.4,3.62,3.62,3.3),(0,.15,.5,1.1,1.45))
    for a,l,r in((-1.9,1.7,.36),(-1.2,.75,.42),(-.55,1.15,.3),(-2.6,.8,.36),(.2,.6,.4),(2.6,1.2,.35),(1.4,.9,.4)):
        x,y=3.1*math.cos(a),3.1*math.sin(a)
        for k in range(14):
            t=k/13;cau(bm,(x,y,.35-t*l),r*(1.25-.75*math.sin(math.pi*min(1,t*1.25)/1.25*1.0)*1.0 if t<.8 else .78+.35*(t-.8)/.2),n=16)
    o=vat('sua',bm,ms);o.location=(0,0,Zs);them(o,'REMESH',mode='VOXEL',voxel_size=.07,use_smooth_shade=True);them(o,'SMOOTH',iterations=14,factor=.6)
# --- cà phê: khối nước có mặt sóng, cạnh hắt màu hổ phách
mc=bpy.data.materials.new('cf');mc.use_nodes=True;nt=mc.node_tree;nt.nodes.clear();out=nut(nt,'ShaderNodeOutputMaterial');g=nut(nt,'ShaderNodeBsdfGlass',{'IOR':1.33,'Roughness':0.});nt.links.new(g.outputs[0],out.inputs[0])
va=nut(nt,'ShaderNodeVolumeAbsorption',{'Color':(.70,.50,.05,1),'Density':1.05});nt.links.new(va.outputs[0],out.inputs[1])
if not DU:
    Zc=14.6;Hc=3.3;NA,NR=200,44
    def song(r,a):
        k=r/4.0;p=Vector((math.cos(a)*k*1.3,math.sin(a)*k*1.3,2.2));w=noise.noise(p)*.55+noise.noise(p*2.3)*.18
        g1=math.exp(-((a+2.5)/.42)**2)*2.3+math.exp(-((a-.3)/.33)**2)*1.5+math.exp(-((a+1.25)/.2)**2)*.45
        return Hc+w*.8+k**7*g1
    bm=bmesh.new();T_=[bm.verts.new((0,0,song(0,0)))];V=[]
    for i in range(1,NR+1):
        r=i/NR*4.02;V.append([])
        for j in range(NA):
            a=j/NA*math.tau;a=(a+math.pi)%math.tau-math.pi;V[-1].append(bm.verts.new((r*math.cos(a),r*math.sin(a),song(r,a))))
    for j in range(NA):bm.faces.new([T_[0],V[0][j],V[0][(j+1)%NA]])
    duoi=[]
    for k in range(1,22):
        t=k/21;row=[]
        for j in range(NA):
            a=j/NA*math.tau;aa=(a+math.pi)%math.tau-math.pi;z1=song(4.02,aa);z=z1*(1-t)+(noise.noise(Vector((math.cos(a),math.sin(a),7)))*.15)*t;r=3.62+(z/Hc)*.42;row.append(bm.verts.new((r*math.cos(a),r*math.sin(a),z)))
        V.append(row)
    for k in range(1,30):
        r=3.62*(1-k/30);V.append([bm.verts.new((r*math.cos(a),r*math.sin(a),noise.noise(Vector((math.cos(a)*r/3.6,math.sin(a)*r/3.6,7)))*.15-.12*(1-(r/3.62)**2))) for a in(j/NA*math.tau for j in range(NA))])
    for A,B in zip(V,V[1:]):
        for j in range(NA):bm.faces.new([A[j],A[(j+1)%NA],B[(j+1)%NA],B[j]])
    c0=bm.verts.new((0,0,-.12))
    for j in range(NA):bm.faces.new([c0,V[-1][j],V[-1][(j+1)%NA]])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);o=vat('cf',bm,mc);o.location=(0,0,Zc);them(o,'SMOOTH',iterations=10,factor=.5)
    bm=bmesh.new()
    for p,r,k in(((-4.1,-2.2,5.6),.26,(1,1,1.2)),((-3.4,-2.6,6.3),.15,(1,1,1)),((4.5,.6,4.9),.2,(1,1,1.1)),((-4.9,-1.2,4.6),.12,(1,1,1)),((3.9,-1.6,5.5),.11,(1,1,1))):cau(bm,p,r,k,32)
    mg,_,_=vl('giot',mau='#5A2A10',nham=.04,phu=1.);o=vat('giot',bm,mg);o.location=(0,0,Zc)
    # bọt sát thành
    mb,_,_=vl('bot',mau='#D9A05E',nham=.06,trong=.75,ior=1.25);bm=bmesh.new()
    for i in range(420):
        a=random.uniform(-math.pi,math.pi);r=4.0-abs(random.gauss(0,.16));cau(bm,(r*math.cos(a),r*math.sin(a),song(r,a)+Zc-.02),random.choice((.035,.045,.06,.085)),n=10)
    bm.free()
else:
    # ly pha xong: sữa nằm đáy, cà phê ở trên, chỗ giáp loang vào nhau
    def lop(ten,z0,z1,m,g0,g1,sl):
        bm=bmesh.new();V=[];n=160
        def zz(r,a,z,g):return z+g*(noise.noise(Vector((math.cos(a)*r*.45,math.sin(a)*r*.45,z)))*1.1+noise.noise(Vector((math.cos(a)*r*1.1,math.sin(a)*r*1.1,z+4)))*.5)
        def hang(r,f):V.append([bm.verts.new((r*math.cos(a),r*math.sin(a),f(r,a))) for a in(i/n*math.tau for i in range(n))])
        R0=rly(z0)-.055;R1=rly(z1)-.055
        for k in range(1,24):hang(R0*k/24,lambda r,a:zz(r,a,z0,g0))
        for k in range(sl+1):
            t=k/sl;V.append([])
            for i in range(n):
                a=i/n*math.tau;za=zz(R0,a,z0,g0);zb=zz(R1,a,z1,g1);z=za*(1-t)+zb*t;r=rly(z)-.055;V[-1].append(bm.verts.new((r*math.cos(a),r*math.sin(a),z)))
        for k in range(23,0,-1):hang(R1*k/24,lambda r,a:zz(r,a,z1,g1))
        for A,B in zip(V,V[1:]):
            for i in range(n):bm.faces.new([A[i],A[(i+1)%n],B[(i+1)%n],B[i]])
        bm.faces.new(V[0]);bm.faces.new(V[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return vat(ten,bm,m)
    msd,b,nt=vl('suaday',nham=.3,sss=1.,sssr=(1.,.7,.45),ssss=.4);tc=nut(nt,'ShaderNodeTexCoord');sp=nut(nt,'ShaderNodeSeparateXYZ',{0:tc.outputs['Object']});nz=nut(nt,'ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':.9,'Detail':3,'Distortion':1.2});ad=nut(nt,'ShaderNodeMath',{0:nz.outputs[0],1:2.4,2:0},operation='MULTIPLY');a2=nut(nt,'ShaderNodeMath',{0:sp.outputs[2],1:ad.outputs[0]})
    rp=nut(nt,'ShaderNodeValToRGB',{0:nut(nt,'ShaderNodeMapRange',{0:a2.outputs[0],1:2.4,2:5.6}).outputs[0]});e=rp.color_ramp.elements;e[0].color=(*lin('#FFF1D6'),1);e[1].color=(*lin('#8A5230'),1);k=e.new(.5);k.color=(*lin('#DDB183'),1);nt.links.new(rp.outputs[0],b.inputs['Base Color']);nt.links.new(rp.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.16
    lop('suaday',.40,3.5,msd,0,.55,20);lop('cf',3.46,7.55,mc,.55,.06,24)
# --- đá bi: ống trụ rỗng
md,b,nt=vl('da',mau='#ffffff',nham=.03,trong=.86,ior=1.31);san_sui(nt,b,1.1,.45,.25,2)
mdt,b2,nt2=vl('loi',mau='#ffffff',nham=.55,trong=.7,ior=1.2)
def da(vi,q,h=2.5,R=1.3):
    pr=bo([(.42,0),(.62,-.02,.1),(R-.05,0,.32),(R,h*.5,.6),(R-.04,h,.32),(.58,h+.02,.1),(.4,h,.1),(.3,h*.5,.6),(.42,0)],.2,7);pr=[(x,z-h/2) for x,z in pr]
    o=xoay('da',pr,md,72);o.data.materials.append(mdt);dat(o,vi,q)
    tx=bpy.data.textures.new('t','CLOUDS');tx.noise_scale=1.1;m=them(o,'DISPLACE',strength=.16,texture_coords='LOCAL');m.texture=tx
Z=7.35 if DU else 21.9
for v,q in(((-1.9,-1.55,0),(75,15,25)),((.75,-2.1,-.25),(20,28,0)),((2.2,.1,.1),(62,-20,-40)),((-.4,.5,.35),(80,-30,60)),((-2.0,1.4,.1),(15,20,0)),((.6,2.3,0),(40,0,0))) if DU else (((-2.35,-1.4,0),(70,15,25)),((.35,-2.4,-.55),(20,28,0)),((2.7,-.9,.1),(62,-20,-40)),((-.95,.4,1.55),(35,-30,60)),((1.75,.4,2.25),(80,10,75)),((-2.9,1.6,.2),(10,20,0)),((1.4,2.6,-.2),(40,0,0)),((-.3,1.6,-1.),(0,10,0))):da((v[0],v[1],Z+v[2]),q)
# --- nắp phẳng có gờ và lỗ
Zn=H+.12 if DU else 26.3
nap=[(4.72,-.75),(4.82,-.7,.05),(4.74,-.05,.12),(4.62,.02,.1),(4.3,.02,.1),(4.2,-.35,.12),(3.5,-.35,.15),(3.25,.42,.18),(.75,.42,.1),(.72,.3,.06),(.72,.24,.05),(.8,.34,.05),(3.2,.34,.18),(3.45,-.43,.15),(4.26,-.43,.12),(4.36,-.06,.1),(4.6,-.06,.1),(4.7,-.12,.1),(4.72,-.75)]
o=xoay('nap',bo([(p[0]*.97,*p[1:]) for p in nap],.08,5),NT,160);o.location=(0,0,Zn);o.rotation_euler=(0,0,0) if DU else (math.radians(-5),math.radians(7),0)
# --- ống hút sọc xoắn
mh,b,nt=vl('hut',nham=.28);tc=nut(nt,'ShaderNodeTexCoord');sp=nut(nt,'ShaderNodeSeparateXYZ',{0:tc.outputs['Object']});at=nut(nt,'ShaderNodeMath',{0:sp.outputs[1],1:sp.outputs[0]},operation='ARCTAN2');a1=nut(nt,'ShaderNodeMath',{0:at.outputs[0],1:1/math.tau},operation='MULTIPLY');z1=nut(nt,'ShaderNodeMath',{0:sp.outputs[2],1:.62},operation='MULTIPLY');ad=nut(nt,'ShaderNodeMath',{0:a1.outputs[0],1:z1.outputs[0]});ad2=nut(nt,'ShaderNodeMath',{0:ad.outputs[0],1:20},);fr=nut(nt,'ShaderNodeMath',{0:ad2.outputs[0]},operation='FRACT');gt=nut(nt,'ShaderNodeMath',{0:fr.outputs[0],1:.5},operation='GREATER_THAN');mx=nut(nt,'ShaderNodeMixRGB',{0:gt.outputs[0],1:(.93,.93,.93,1),2:(*lin(MUC),1)});nt.links.new(mx.outputs[0],b.inputs['Base Color'])
o=xoay('hut',bo([(.5,-4.2),(.56,-4.2,.02),(.56,6.6,.02),(.5,6.6,.02),(.5,-4.2)],.02,3),mh,64);o.location=(.1,0,Zn+1.);o.rotation_euler=(math.radians(-6),math.radians(17),0)
# --- ánh sáng, máy
troi(HONG,tuple(x*.3 for x in lin('#D9778E')),1.0)
den((-26,-34,30),(0,0,14),18,28,14000,(1,.97,.94));den((30,-6,18),(0,0,15),5,38,5200,(1,1,1));den((-30,8,12),(0,0,12),4,36,3800);den((6,26,42),(0,0,18),22,12,6500)
W,H_=1400,1960
# VUNG=trái,phải,dưới,trên (tỉ lệ khung): chỉ dựng một ô để dán lại
S.render.use_border=S.render.use_crop_to_border=bool(os.environ.get('VUNG'));VU=[float(x) for x in os.environ.get('VUNG','0,1,0,1').split(',')];S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=VU
if DU:may((0,-118,34),(0,0,7.6),9.2,(-.045,.013));chup(ra,1200,1500,mau,ts)
else:may((0,-118,40),(0,0,15.6),18.1,(.135,.0));chup(ra,W,H_,mau,ts)
