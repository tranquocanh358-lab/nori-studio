"""Tấm ảnh đích (giây 39,6): ánh sáng, nền, mắt, lông mức phim rạp. Mọi thứ ở đây là hàm theo giây nên đem qua dựng phim được.
python dich_hinh.py ra.png [--ti .3] [--mau 32] [--long 2]"""
import argparse,time,random,math
import c_38 as C
from nen47 import *
import nen47
T0=39.6
# ---------- dáng: chéo mạnh, cúi thấp, một tay chém trước một tay vung sau
_ham,_goc=C.ham,C.goc
def goc(t):M=_goc(t).copy();p,h,n,k=cham(t);M[:3,:3]=quay(h,-.20)@M[:3,:3];return M
def ham(t):
    r=_ham(t);r['goc4']=goc(t);r['dich_hong']=(.05,.05,-.13);r['hong']=(.42,-.12,.10);r['bung']=(.12,-.10,0);r['nguc']=(.16,-.16,-.12);r['dau']=(-.44,.30,.10)
    r['tayT']=('nguc',(.66,-.40,1.42));r['tayP']=('nguc',(-.88,.10,.92));r['khuyuT']=(.4,.8,-.5);r['khuyuP']=(-.4,.8,.3);r['bantayT']=.03;r['bantayP']=.03
    r['miT']=.14;r['miP']=.26;r['miduoi']=.55;r['mayT']=.35;r['mayP']=.75;r['mieng']=(.40,.60,0);r['cuoi']=1.25;r['nhin']=(-.22,.02)
    r['taiT']=-1.00-.10*math.sin(t*9);r['taiP']=-1.22-.10*math.sin(t*9-1.1)
    h=cham(t)[1];r['gio']=tuple(-h*.42+A(.30,0,.95));r['gio_tai']=tuple(-h*.10+A(0,0,.04));return r
C.ham,C.goc,C.KHUNG=ham,goc,(38.9,39.8)
# ---------- mắt: tròng lõm bắt sáng ngược phía đèn, giác mạc bóng, bóng mi đổ xuống lòng trắng
def mat_sau(ban=.56,con=.33):
    m=bpy.data.materials['nhan_cau'];nt=m.node_tree;b=nt.nodes['Principled BSDF'];at=lambda a:nut(nt,'ShaderNodeAttribute',attribute_name=a).outputs['Fac'];g,v=at('gocmat'),at('vong')
    y=toan(nt,'MULTIPLY',toan(nt,'SINE',g),toan(nt,'SINE',v));x=toan(nt,'MULTIPLY',toan(nt,'SINE',g),toan(nt,'COSINE',v));do=lambda f,a,c,p,q:nut(nt,'ShaderNodeMapRange',{0:f,1:a,2:c,3:p,4:q},interpolation_type='SMOOTHSTEP').outputs[0]
    day=do(toan(nt,'ADD',y,toan(nt,'MULTIPLY',x,.35)),.34,-.46,.30,2.7);mi=do(y,.95,.10,.38,1.);trong=do(g,ban-.02,ban+.03,1.,0.);he=toan(nt,'ADD',toan(nt,'MULTIPLY',day,trong),toan(nt,'MULTIPLY',mi,toan(nt,'SUBTRACT',1.,trong)))
    c=b.inputs['Base Color'].links[0].from_socket;n=nut(nt,'ShaderNodeVectorMath',{0:c},operation='SCALE');nt.links.new(he,n.inputs['Scale']);nt.links.new(n.outputs[0],b.inputs['Base Color'])
    lom=do(g,con,ban,-1.,0.);bu=nut(nt,'ShaderNodeBump',{'Height':lom,'Strength':.8,'Distance':.05});nt.links.new(bu.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.1;b.inputs['Coat Weight'].default_value=1.;b.inputs['Coat Roughness'].default_value=.015
# ---------- nền: dịu màu, tối hơn nhân vật một bậc
def nen_diu(bh=.62,sang=.85):
    for m in bpy.data.materials:
        if m.get('cua_de') or not m.use_nodes:continue
        nt=m.node_tree
        for b in [n for n in nt.nodes if n.type=='BSDF_PRINCIPLED']:
            s=b.inputs['Base Color'];h=nut(nt,'ShaderNodeHueSaturation',{'Saturation':bh,'Value':sang})
            if s.is_linked:nt.links.new(s.links[0].from_socket,h.inputs['Color'])
            else:h.inputs['Color'].default_value=s.default_value
            nt.links.new(h.outputs[0],s);b.inputs['Emission Strength'].default_value*=.35 if not b.inputs['Emission Strength'].is_linked else 1
def cong_sang(ten,mau,manh,tron=1.,hat=3.,xoay=0.):
    """tấm sáng cộng (khói, sương, luồng đèn): mờ dần ra mép, lợn cợn bằng nhiễu"""
    m=bpy.data.materials.new(ten);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();uv=nut(nt,'ShaderNodeTexCoord').outputs['UV'];p=nut(nt,'ShaderNodeSeparateXYZ',{0:uv}).outputs;f=lambda q:toan(nt,'SINE',toan(nt,'MULTIPLY',q,PI));k=toan(nt,'POWER',toan(nt,'MULTIPLY',f(p[0]),f(p[1])),tron)
    n=nh_(nt,nut(nt,'ShaderNodeMapping',{0:uv,'Location':(xoay,xoay*.7,0)}).outputs[0],hat,5);n=nut(nt,'ShaderNodeMapRange',{0:n,1:.36,2:.72}).outputs[0];e=nut(nt,'ShaderNodeEmission',{'Color':(*lin(mau),1),'Strength':0.});nt.links.new(toan(nt,'MULTIPLY',toan(nt,'MULTIPLY',k,n),manh),e.inputs['Strength'])
    s=nut(nt,'ShaderNodeAddShader');nt.links.new(e.outputs[0],s.inputs[0]);nt.links.new(nut(nt,'ShaderNodeBsdfTransparent').outputs[0],s.inputs[1]);nt.links.new(s.outputs[0],nut(nt,'ShaderNodeOutputMaterial').inputs[0]);return m
def tam4(ten,P,m):
    me=bpy.data.meshes.new(ten);me.from_pydata([tuple(map(float,p)) for p in P],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];o=bpy.data.objects.new(ten,me);me.materials.append(m);bpy.context.scene.collection.objects.link(o)
    for a in('visible_shadow','visible_diffuse','visible_glossy'):setattr(o,a,False)
    return o
def vet_ngoc(t,cam,dai=.95):
    """vệt ngọc kéo sau mâm: năm dải mảnh theo đúng đường đã chạy, tắt dần về sau"""
    m=bpy.data.materials.new('vet_keo');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();a=nut(nt,'ShaderNodeAttribute',attribute_name='tat').outputs['Fac'];e=nut(nt,'ShaderNodeEmission',{'Color':(*lin('#35f5cf'),1)});nt.links.new(toan(nt,'MULTIPLY',a,9.),e.inputs['Strength']);s=nut(nt,'ShaderNodeAddShader');nt.links.new(e.outputs[0],s.inputs[0]);nt.links.new(nut(nt,'ShaderNodeBsdfTransparent').outputs[0],s.inputs[1]);nt.links.new(s.outputs[0],nut(nt,'ShaderNodeOutputMaterial').inputs[0])
    V,F,K=[],[],[];n=60
    for j,(lx,lz,r) in enumerate(((-.15,.05,.022),(-.07,.14,.009),(.02,.09,.028),(.10,.20,.008),(.15,.06,.016))):
        for i in range(n):
            u=i/(n-1);p,h,no,k=cham(t-.03-u*dai);b=chuan(np.cross(h,no));q=p+b*(lx+.05*math.sin(u*7+j)*u)+no*(lz+.22*u+.10*u*math.sin(u*5+j*1.7));w=chuan(np.cross(h,cam-q))*r*(1-.5*u);V+=[q-w,q+w];K+=[(1-u)**1.6*min(1,u*12)]*2
            if i:c=len(V);F.append((c-4,c-3,c-1,c-2))
    me=bpy.data.meshes.new('vet_keo');me.from_pydata([tuple(map(float,v)) for v in V],[],F);me.attributes.new('tat','FLOAT','POINT').data.foreach_set('value',np.array(K,'f4'));me.materials.append(m);o=bpy.data.objects.new('vet_keo',me);bpy.context.scene.collection.objects.link(o);o.visible_shadow=False
def bui(tam,cam,n=130,hat=5):
    R=random.Random(hat);r=chuan(cam-tam);b=chuan(np.cross(r,A(0,0,1)));V,F,K=[],[],[]
    for i in range(n):
        q=tam+r*R.uniform(-1.6,.75)+b*R.uniform(-.9,.9)+A(0,0,R.uniform(-.7,.9));s=R.uniform(.0010,.0028);c=len(V);V+=[q+s*A(*d) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))];F+=[(c+x,c+y,c+z) for x,y,z in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    m=bpy.data.materials.new('bui');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nut(nt,'ShaderNodeEmission',{'Color':(*lin('#ffd9a8'),1),'Strength':5.});nt.links.new(e.outputs[0],nut(nt,'ShaderNodeOutputMaterial').inputs[0]);me=bpy.data.meshes.new('bui');me.from_pydata([tuple(map(float,v)) for v in V],[],F);me.materials.append(m);o=bpy.data.objects.new('bui',me);bpy.context.scene.collection.objects.link(o);o.visible_shadow=o.visible_diffuse=False
def den_rieng(ten,vi,nhin,w,co,mau,nhom):
    l=bpy.data.lights.new(ten,'AREA');l.shape='DISK';l.size=co;l.energy=w;l.color=lin(mau)[:3];o=bpy.data.objects.new(ten,l);bpy.context.scene.collection.objects.link(o);o.location=[float(x) for x in vi];o.rotation_euler=(Vector([float(x) for x in nhin])-o.location).to_track_quat('-Z','Y').to_euler()
    if nhom:o.light_linking.receiver_collection=nhom
    return o
def dung(long,t=T0):
    cu=set();C.dung(long);S=bpy.context.scene;S.frame_set(0)
    for o in C.d.E.children_recursive:
        for q in o.material_slots:
            if q.material:q.material['cua_de']=1
    for o in C.m.children_recursive+[C.m]:
        for q in getattr(o,'material_slots',()):
            if q.material:q.material['cua_de']=1
    for n in('ong-vang',):bpy.data.materials[n]['cua_de']=1
    C.dat(t);nen_diu();mat_sau()
    for m in('tia-lua','tia-lua-trang'):bpy.data.materials[m]['cua_de']=1
    # đèn sân hạ xuống, bỏ hết đèn cũ đi theo Dê
    for o in S.objects:
        if o.type=='LIGHT':o.data.energy*=1.5
    for n in('lua_mat','theo_trang','theo_vien','theo_ngoc'):
        if n in bpy.data.objects:bpy.data.objects[n].data.energy=0
    bpy.data.objects['tia-lua-den'].data.energy=7
    S.world.node_tree.nodes['Background'].inputs[1].default_value*=1.5
    nhom=bpy.data.collections.new('dien_vien')
    for o in [*C.d.E.children_recursive,C.m,*C.m.children_recursive,bpy.data.objects['thanh-truot']]:
        if o.type!='EMPTY':nhom.objects.link(o)
    p,h,n,k=cham(t);f=(C.goc(t)[:3,3]+C.goc(t)[:3,2]*1.15)*CO;dau=C.d.dau();cam=p+A(-.68,-1.56,-.12);nhin=mix(p,dau,.60)+A(.05,0,0)
    may(cam,nhin,34,-.20,net=dau+chuan(cam-dau)*.10,f=1.25)
    r=chuan(cam-dau);b=chuan(np.cross(A(0,0,1),r))      # b: phải khung hình
    den_rieng('chinh',dau+r*.95-b*.85+A(0,0,.75),dau-A(0,0,.12),30,.85,'#ffdcb4',nhom)
    den_rieng('vien',dau-r*.62+b*.95+A(0,0,.45),dau-A(0,0,.15),150,.40,'#4dffe0',nhom)
    den_rieng('nen_toi',dau+r*1.2+b*1.1-A(0,0,.1),dau-A(0,0,.3),4,1.2,'#6f86ff',nhom)
    den_rieng('hat_lua',p+r*.42-b*.05+A(0,0,.02),dau-A(0,0,.35),3.2,.22,'#ff9a45',nhom)
    vet_ngoc(t,cam);bui(dau,cam)
    # sương tách lớp sau lưng, một luồng đèn chéo, khói quanh mâm
    q=dau-r*2.6;u=chuan(np.cross(b,r)*-1);u=A(0,0,1);ts=lambda ten,c,w,hh,m,ngh=0.:tam4(ten,[c+(-b*w-u*hh)*1+b*0,c+b*w-u*hh,c+b*(w+ngh)+u*hh,c+b*(-w+ngh)+u*hh],m)
    ts('suong',q-A(0,0,.3),3.2,1.7,cong_sang('suong','#3f63c8',.22,1.2,2.2))
    ts('luong_cheo',dau-r*1.5-b*.45+A(0,0,.55),.55,1.5,cong_sang('luong_cheo','#9fc4ff',.30,1.5,3.5,1.3),-1.0)
    for i,(x,z,w,hh,g) in enumerate(((.30,.10,.42,.26,.22),(-.28,.02,.36,.20,.16),(.62,.28,.5,.34,.12))):ts(f'khoi{i}',p-h*(.25+.3*i)+b*x+A(0,0,z),w,hh,cong_sang(f'khoi{i}','#8fb8c8',g,1.6,3.4,i*2.1))
    return dau
def hau_ky(f,ra):
    """quầng sáng nhẹ quanh chỗ rực, tối góc nhẹ"""
    from PIL import Image;from scipy.ndimage import gaussian_filter as G
    a=np.asarray(Image.open(f).convert('RGB'),float)/255;H,W=a.shape[:2];s=H/1920;l=a.max(2,keepdims=True);h=a*cl((l-.80)/.20)**1.5;q=sum(np.stack([G(h[...,c],k*s) for c in range(3)],-1)*w for k,w in((6,.22),(22,.20),(70,.18)));a=1-(1-a)*(1-cl(q));y,x=np.mgrid[0:H,0:W];d=((x/W-.5)/.62)**2+((y/H-.47)/.66)**2;a*=(1-.42*ss(.45,1.5,d))[...,None];Image.fromarray((cl(a)*255+.5).astype('u1')).save(ra,quality=95)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('ra');a.add_argument('--ti',type=float,default=.3);a.add_argument('--mau',type=int,default=32);a.add_argument('--long',type=int,default=2);a=a.parse_args();t=time.time();dung(a.long);hinh(a.ti,a.mau);S=bpy.context.scene;y=S.cycles;y.max_bounces=8;y.transparent_max_bounces=16;y.use_adaptive_sampling=True;y.adaptive_threshold=.015;y.sample_clamp_indirect=4;S.view_settings.exposure=.35;print('chuẩn bị',round(time.time()-t,1),flush=True)
    t=time.time();S.render.filepath=a.ra+'.tho.png';bpy.ops.render.render(write_still=True);print('dựng một khung',round(time.time()-t,1),'giây',flush=True);hau_ky(a.ra+'.tho.png',a.ra)
