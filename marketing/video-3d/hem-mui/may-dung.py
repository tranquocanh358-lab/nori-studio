#!/usr/bin/env python3
"""Máy dựng phim Hẻm Mùi (Blender thuần, chạy bằng CPU). Cách dùng đầy đủ: MAY-DUNG.md

  python may-dung.py ke   canh.py ra                    xem máy chia cảnh thế nào, chưa dựng gì
  python may-dung.py thu  canh.py ra 12,40,77           dựng vài khung lẻ
  python may-dung.py dung canh.py ra --may 1/5          dựng phần 1 trong 5 máy. Đứt thì gõ lại y vậy, nó làm tiếp
  python may-dung.py dung tap/te47 ra --may 1/5         cả tập: mọi c_*.py trong thư mục, chia đều cho 5 máy
  python may-dung.py goi  canh.py ra --may 1/5          gói phần vừa dựng thành một tệp mkv nhỏ để chuyển máy
  python may-dung.py ghep canh.py phim.mp4 ra ra2 ...   phóng 1080, tỏa sáng, phụ đề, tiếng, dưới 95 MB

File cảnh theo quy ước của tập: KHUNG=(t0,t1), dung(), dat(t) với t là giây thật của phim; nhân vật nằm dưới các vật trống tên cum_*. Hoặc kiểu ngắn gọn:
  DAI, FPS          số giây; khung mỗi giây (không ghi thì 30)
  dung()            dựng sân và nhân vật một lần. Nhân vật dựng qua may.nhan_vat(vit.dung) để máy biết đâu là nhân vật
  canh(t)           đặt nhân vật và máy quay ở giây t. Chỉ phụ thuộc t. Máy quay: may.quay(vị_trí, nhìn_vào, tiêu_cự)
  PHU_DE = [(từ, đến, 'chữ'), ...]      TIENG = 'tieng.wav' hoặc [(giây, 'tep.flac', dB), ...]     (đường dẫn tính từ file cảnh)
"""
import sys,os,argparse,json,hashlib,time,math,glob,importlib.util,subprocess,shutil
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
for _d in('','san','nhan-vat','do-vat/van','hem'):sys.path.insert(0,os.path.join(D,_d))
RONG,CAO=1080,1920
def in_(*a):print(*a,flush=True)

# ---------- phần đưa cho file cảnh ----------
class May:
    """file cảnh thấy cái này dưới tên `may`"""
    def __init__(s):s.vat=[]
    def nhan_vat(s,ham,*a,**k):
        import bpy
        cu=set(bpy.data.objects);r=ham(*a,**k);s.vat+=[o for o in bpy.data.objects if o not in cu];return r
    def quay(s,vi_tri,nhin,tieu_cu=30,nghieng=0.,net=None,khau=2.8):
        """tiêu cự mm trên cảm biến 36 mm (cạnh dài). net: khoảng cách lấy nét (mét), bỏ trống là nét hết"""
        import bpy;from mathutils import Vector,Matrix
        c=bpy.data.objects.get('may-quay')
        if not c:c=bpy.data.objects.new('may-quay',bpy.data.cameras.new('may-quay'));bpy.context.scene.collection.objects.link(c)
        c.matrix_world=Matrix.Translation(vi_tri)@(Vector(nhin)-Vector(vi_tri)).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(math.radians(nghieng),4,'Z')
        d=c.data;d.lens=tieu_cu;d.clip_start=.02;d.clip_end=200;d.dof.use_dof=net is not None
        if net is not None:d.dof.focus_distance=net;d.dof.aperture_fstop=khau
        bpy.context.scene.camera=c;return c
    def cua(s,k=.5):
        """độ nhòe: cửa mở mấy phần của một khung. .5 như máy quay phim, .35 cho cú nhanh mà vẫn đọc được mặt, 0 là không nhòe. Gọi trong canh(t), đổi giữa hai cảnh được"""
        import bpy;bpy.context.scene.render.motion_blur_shutter=max(k,.01)
def nap(p):
    q=importlib.util.spec_from_file_location('canh_phim',os.path.abspath(p));m=importlib.util.module_from_spec(q);m.may=May();q.loader.exec_module(m)
    m.FPS=getattr(m,'FPS',30);m.T0=0;m.tap='KHUNG'in vars(m)
    if m.tap:m.T0=round(m.KHUNG[0]*m.FPS);m.N=round(m.KHUNG[1]*m.FPS)-m.T0;m.DAI=m.N/m.FPS;m.canh=lambda t:m.dat(m.T0/m.FPS+t)
    m.N=round(m.DAI*m.FPS);return m
def khung_cua(p):
    """KHUNG của một file cảnh mà không phải chạy nó: (khung đầu, khung cuối)"""
    import ast
    for n in ast.parse(open(p).read()).body:
        if isinstance(n,ast.Assign)and getattr(n.targets[0],'id','')=='KHUNG':return tuple(round(x*30)for x in ast.literal_eval(n.value))
def ca_tap(d):
    r=[(khung_cua(p),p)for p in glob.glob(os.path.join(d,'c_*.py'))];r=sorted((k,p)for k,p in r if k)
    for(a,p),(b,q)in zip(r,r[1:]):
        if a[1]!=b[0]:in_(f'chú ý: {os.path.basename(p)} hết ở khung {a[1]}, {os.path.basename(q)} bắt đầu ở {b[0]}')
    return r

# ---------- dựng khối, chỉnh máy ----------
def mo(p,A):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True);sys.path.insert(0,os.path.dirname(os.path.abspath(p)));t=time.time();C=nap(p);C.dung();S=bpy.context.scene;chinh(S,A,C);C.canh(0.);S.view_layers[0].update()
    if C.tap:C.may.vat=[o for e in S.objects if e.type=='EMPTY'and e.name.startswith('cum_')for o in e.children_recursive]
    in_(f'dựng khối {time.time()-t:.1f} giây, {len(S.objects)} vật, {len(C.may.vat)} vật của nhân vật');return C,S
def chinh(S,A,C):
    R=S.render;R.engine='CYCLES';y=S.cycles;y.device='CPU';y.samples=A.mau;y.adaptive_threshold=A.nguong or .01;y.adaptive_min_samples=8;y.use_adaptive_sampling=A.nguong>0;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.denoising_input_passes='RGB_ALBEDO_NORMAL'
    y.max_bounces=5;y.diffuse_bounces=2;y.glossy_bounces=3;y.transmission_bounces=4;y.transparent_max_bounces=16;y.sample_clamp_indirect=6;y.caustics_reflective=y.caustics_refractive=False
    if A.gi:y.use_fast_gi=True;y.fast_gi_method='REPLACE';y.ao_bounces=y.ao_bounces_render=1;S.world.light_settings.distance=3.
    S.cycles_curves.shape='RIBBONS';R.use_persistent_data=A.giu;R.fps=C.FPS;R.resolution_x,R.resolution_y=RONG,CAO;R.resolution_percentage=round(A.ti*100)
    if A.luong:R.threads_mode='FIXED';R.threads=A.luong
    v=S.view_settings;v.view_transform='AgX';v.look='AgX - Medium High Contrast'
    if not C.tap or hasattr(C,'PHOI_SANG'):v.exposure=getattr(C,'PHOI_SANG',.1)
    R.motion_blur_position='START';R.motion_blur_shutter=.5;R.use_motion_blur=False;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.image_settings.compression=30

# ---------- chữ ký: cái gì đổi, đổi lúc nào ----------
def _bam(*a):
    h=hashlib.blake2b(digest_size=10)
    for x in a:h.update(x if isinstance(x,bytes)else repr(x).encode())
    return h.hexdigest()
def _co(o):
    """tọa độ đỉnh của vật ở dạng đang đặt"""
    d=o.data
    if o.type=='MESH':a=np.empty(len(d.vertices)*3,'f4');d.vertices.foreach_get('co',a);return a
    if o.type=='CURVES':a=np.empty(len(d.points)*3,'f4');d.points.foreach_get('position',a);return a
def _mt(o):return np.array(o.matrix_world,'f4').round(5).tobytes()
class Dau:
    """chữ ký của từng vật ở dáng đang đặt. Tọa độ đỉnh chỉ đọc lại ở vật Blender báo là có đổi hình.
    Khối của nhân vật chưa hề đổi hình thì ghi 'goc' (đã có chữ ký mã nguồn lo): khoét khối của Blender chạy đa luồng, mỗi lần xếp đỉnh một thứ tự, băm tọa độ sẽ ra khác"""
    def __init__(s,S,vat=()):
        import bpy
        s.S,s.nho,s.doi=S,{o.name:'goc'for o in vat if o.type in('MESH','CURVES')},set();bpy.app.handlers.depsgraph_update_post.append(s.nghe)
    def nghe(s,S,dg):s.doi|={u.id.original for u in dg.updates if u.is_updated_geometry and hasattr(u.id,'matrix_world')}
    def thoi(s):import bpy;bpy.app.handlers.depsgraph_update_post.remove(s.nghe)
    def vat(s):
        r={}
        for o in s.S.objects:
            if o.type in('LIGHT','CAMERA','EMPTY'):continue
            n=o.name
            if n not in s.nho or o in s.doi:a=_co(o);s.nho[n]=_bam(b''if a is None else a.round(5).tobytes())
            r[n]=_bam(_mt(o),o.hide_render,s.nho[n])
        s.doi=set();return r
    def may(s):c=s.S.camera;d=c.data;return _bam(_mt(c),round(d.lens,4),round(s.S.render.motion_blur_shutter,3),d.dof.use_dof and(round(d.dof.focus_distance,3),d.dof.aperture_fstop))
    def den(s,rieng=True):
        """rieng=False: bỏ qua đèn chỉ rọi nhân vật (light linking), vì nó không đụng tới nền"""
        import bpy
        if not hasattr(s,'_n'):s._n=[(n,[i for i in n.inputs if not i.is_linked and i.type in('VALUE','RGBA','VECTOR')])for g in[m.node_tree for m in bpy.data.materials if m.node_tree]+[s.S.world.node_tree]for n in g.nodes]
        r=[(o.name,_mt(o),round(o.data.energy,4),tuple(o.data.color),o.hide_render)for o in s.S.objects if o.type=='LIGHT'and(rieng or not o.light_linking.receiver_collection)]
        if not rieng:return _bam(*r,s._vl())
        return _bam(*r,s._vl())
    def _vl(s):
        r=[]
        for n,I in s._n:
            for i in I:v=i.default_value;r.append(round(v,5)if i.type=='VALUE'else tuple(v))
        return _bam(*r)
def nguon_ma(C,p):
    """mã của sân, nhân vật, đồ vật (không tính file cảnh: sửa một cảnh thì chỉ khung nào đổi mới dựng lại)"""
    F=sorted(f for f in{getattr(m,'__file__',None)or''for m in list(sys.modules.values())}if f.startswith(D)and os.path.abspath(f)not in(os.path.abspath(p),os.path.abspath(__file__)))
    return _bam(*[open(f,'rb').read()for f in F])
def ke_hoach(p,A,ra,C=None,S=None):
    """đọc hết phim bằng cách đặt dáng (không dựng hình), chia thành các đoạn. 'o': máy và đèn đứng yên, nền dựng một lần, mỗi khung chỉ dựng ô có nhân vật. 'thang': dựng cả khung. 'lop': như 'o' nhưng nhân vật tách hẳn bằng tach_nen.py"""
    moc=_bam(open(p,'rb').read(),open(os.path.abspath(__file__),'rb').read(),A.kieu,A.mau,A.nguong,A.mau_nen,A.gi,A.ti,A.nhoe,bpy_ban())
    f=os.path.join(ra,'ke-hoach.json');os.makedirs(ra,exist_ok=True)
    if os.path.exists(f):
        K=json.load(open(f))
        if K['moc']==moc and(C is None or K['ma']==nguon_ma(C,p)):return K
    if C is None:C,S=mo(p,A)
    t0=time.time();d=Dau(S,C.may.vat);V,M,L,O,LN=[],[],[],[],[]
    for k in range(C.N):C.canh(k/C.FPS);S.view_layers[0].update();V.append(d.vat());M.append(d.may());L.append(d.den());LN.append(d.den(False));v=vung(S,S.camera,C.may.vat,0);O.append(round((v[2]-v[0])*(v[3]-v[1]),3))
    d.thoi()
    nv=[o.name for o in C.may.vat];doan=[];k=0
    while k<C.N:
        e=k
        while e<C.N and M[e]==M[k]and LN[e]==LN[k]and V[e].keys()==V[k].keys():e+=1
        n=e-k;dong=[]
        if n>1:dong=[x for x in V[k]if any(V[i][x]!=V[k][x]for i in range(k+1,e))]
        loi=sum(1-min(1,O[i]*1.25)for i in range(k,e))*A.mau-A.mau_nen          # tiết kiệm được bao nhiêu so với tiền dựng nền
        kieu='thang'if n<2 or A.kieu=='thang'or(A.kieu=='tu_dong'and loi<=0)else A.kieu if A.kieu!='tu_dong'else'o'
        if kieu=='thang'and doan and doan[-1]['kieu']=='thang':doan[-1]['den']=e
        else:doan.append(dict(tu=k,den=e,kieu=kieu,dong=sorted(set(dong)|set(nv))if kieu!='thang'else[]))
        k=e
    ma=nguon_ma(C,p);cai=(A.mau,A.nguong,A.gi,A.ti,A.nhoe,getattr(C,'PHOI_SANG',.1))
    # nhòe theo hướng chạy nên khung giống nhau mà vận tốc khác nhau vẫn là hai khung khác nhau: lấy cả dáng khung kế
    ky=[_bam(ma,cai,M[k],L[k],sorted(V[k].items()),M[min(k+1,C.N-1)]if A.nhoe else'',sorted(V[min(k+1,C.N-1)].items())if A.nhoe else'')for k in range(C.N)]
    for q in doan:
        if q['kieu']!='thang':a=q['tu'];g=set(q['dong']);q['nen']=_bam(ma,cai,A.mau_nen,M[a],LN[a],sorted((x,y)for x,y in V[a].items()if x not in g))
    K=dict(moc=moc,ma=ma,fps=C.FPS,n=C.N,doan=doan,ky=ky,o=O);json.dump(K,open(f+f'.{os.getpid()}','w'));os.replace(f+f'.{os.getpid()}',f);in_(f'đọc {C.N} khung trong {time.time()-t0:.1f} giây');return K
def bpy_ban():import bpy;return bpy.app.version_string
def chia(K,A):
    """cắt phim thành các khúc liền nhau nặng bằng nhau; ít máy phải dựng trùng nền"""
    w=np.zeros(K['n'])
    for q in K['doan']:w[q['tu']:q['den']]=1 if q['kieu']=='thang'else[1.5 if q['kieu']=='lop'else min(1,.08+x*1.25)for x in K['o'][q['tu']:q['den']]]
    i,n=(int(x)for x in A.may.split('/'));c=np.cumsum(w)-w/2;return[k for k in range(K['n'])if min(n-1,int(c[k]/w.sum()*n))==i-1]

# ---------- nhòe chuyển động ----------
class Nhoe:
    """lưới và lông: ghi vận tốc từng đỉnh. Vật cứng, máy quay, đèn: ghi chỗ đứng lúc mở và lúc đóng cửa rồi nội suy (gọi lại canh(t) ở mỗi bước thì tốn thêm 10 giây một khung). Cửa mở từ t tới t+nửa khung nên không dính cảnh trước"""
    def __init__(s,C,S,bat):
        import bpy
        s.C,s.S,s.bat=C,S,bat;s.kh=None
        if bat:bpy.app.handlers.frame_change_pre.clear();bpy.app.handlers.frame_change_pre.append(s.goi)
    def goi(s,S,*_):
        if s.kh is None:return
        from mathutils import Matrix
        u=min(1,max(0,(S.frame_current_final-s.kh)/S.render.motion_blur_shutter))
        for o,(a,b,c),(d,e,f)in s.di:o.matrix_basis=Matrix.LocRotScale(a.lerp(d,u),b.slerp(e,u),c.lerp(f,u))
    def cho(s):return{o:o.matrix_basis.copy()for o in s.S.objects}
    def dat(s,k):
        C,S=s.C,s.S;f=C.FPS;S.render.use_motion_blur=s.bat
        def doc(t):C.canh(t/f);S.view_layers[0].update();return s.cho(),{o.name:_co(o)for o in S.objects if o.type in('MESH','CURVES')and o in s.dong}
        s.kh=None
        if not s.bat:C.canh(k/f)
        else:
            P0,A=doc(k);cua=S.render.motion_blur_shutter;P1,B=doc(k+cua);C.canh((k+cua/2)/f)       # Cycles coi lưới là dáng ở giữa cửa sập
            s.di=[(o,m.decompose(),P1[o].decompose())for o,m in P0.items()if o in P1 and m!=P1[o]]
            for n,a in A.items():
                b=B.get(n);d=S.objects[n].data
                if a is None or b is None or len(a)!=len(b):continue
                v=(b-a)/cua*f;co='velocity'in d.attributes
                if not co and np.abs(v).max()<1e-4:continue
                q=d.attributes['velocity']if co else d.attributes.new('velocity','FLOAT_VECTOR','POINT');q.data.foreach_set('vector',v);d.update_tag()
        S.view_layers[0].update()
        if s.bat:s.kh=k
        S.frame_set(k);S.cycles.seed=k
    @property
    def dong(s):
        if not hasattr(s,'_d'):s._d=set(s.C.may.vat)
        return s._d

# ---------- tách lớp ----------
def vung(canh,may,nv,nang=None,dat=0.,le=.02):      # nang=0: chỉ thân nhân vật, không tính bóng
    """ô chữ nhật ôm nhân vật và mọi bóng nó đổ xuống đất từ từng ngọn đèn, thay cho tach_nen.vung (chỉ biết một mặt trời)"""
    import bpy;from mathutils import Vector;import tach_nen as TN
    dg=bpy.context.evaluated_depsgraph_get();P=[]
    for o in(TN.ca_ho(nv)if nang is None else nv):          # may.nhan_vat đã gom đủ con cháu, hỏi lại rất chậm
        if o.hide_render or o.type not in('MESH','CURVE','CURVES'):continue
        e=o.evaluated_get(dg);P+=[e.matrix_world@Vector(c)for c in e.bound_box]
    if not P:return 0,0,1,1
    a=Vector([min(p[i]for p in P)for i in range(3)]);b=Vector([max(p[i]for p in P)for i in range(3)]);H=[Vector((x,y,z))for x in(a.x,b.x)for y in(a.y,b.y)for z in(a.z,b.z)];Q=list(P)
    for o in(canh.objects if nang!=0 else()):
        if o.type!='LIGHT'or o.hide_render or o.data.energy<=0:continue
        L=o.matrix_world.translation;h=o.matrix_world.to_3x3()@Vector((0,0,1))
        for p in H:
            if p.z<=dat:continue
            d=-h if o.data.type=='SUN'else p-L
            if d.z>=-1e-3:continue
            q=p-d*((p.z-dat)/d.z);t=q-p
            if t.length>BONG_XA:q=p+t*(BONG_XA/t.length)
            Q.append(q)
    U=[TN.chieu(canh,may,p)for p in Q]
    if any(u.z<=0 for u in U):return 0,0,1,1
    k=lambda v:min(1,max(0,v));return k(min(u.x for u in U)-le),k(min(u.y for u in U)-le),k(max(u.x for u in U)+le),k(max(u.y for u in U)+le)
BONG_XA=2.2     # bóng xa hơn chừng này (mét) đã nhạt, không đuổi theo nữa
def _tn():
    import tach_nen as TN
    if TN.vung is not vung:TN.vung=vung
    return TN
def lam_nen(S,q,ra,A):
    import bpy
    if q['kieu']=='o':
        f=os.path.join(ra,'nen',q['nen']+'.png')
        if os.path.exists(f):return f
        os.makedirs(os.path.dirname(f),exist_ok=True);t=time.time();R=S.render;y=S.cycles;an=[o for x in q['dong']for o in[S.objects[x]]if not o.hide_render]
        for o in an:o.hide_render=True
        cu=y.samples,R.use_motion_blur;y.samples,R.use_motion_blur=A.mau_nen,False;R.filepath=f[:-4]+f'.{os.getpid()}.png';bpy.ops.render.render(write_still=True);y.samples,R.use_motion_blur=cu
        for o in an:o.hide_render=False
        os.replace(R.filepath,f);in_(f'nền khung {q["tu"]}-{q["den"]-1}: {time.time()-t:.1f} giây');return f
    TN=_tn();f=os.path.join(ra,'nen',q['nen']+'.exr')
    if os.path.exists(f):return f
    os.makedirs(os.path.dirname(f),exist_ok=True);t=time.time();tam=f[:-4]+f'.{os.getpid()}.exr';nb=S.render.use_motion_blur;S.render.use_motion_blur=False
    TN.xuat_nen(S,S.camera,tam,A.mau_nen,[S.objects[x]for x in q['dong']if x in S.objects]);S.render.use_motion_blur=nb;os.replace(tam,f);in_(f'nền khung {q["tu"]}-{q["den"]-1}: {time.time()-t:.1f} giây');return f

class O:
    """ô phải dựng ở từng khung. Bóng và ánh phản chiếu đổ tới đâu thì dựng thử ảnh tí hon, so với nền tí hon mà biết; cứ BUOC khung thử một lần"""
    BUOC,TI=6,.25
    def __init__(s,C,S,q,N,ra):s.C,s.S,s.q,s.N,s.ra,s.m=C,S,q,N,ra,{};s.nv=[S.objects[x]for x in q['dong']];s.nen=s.anh(None)
    def anh(s,k):
        import bpy;from PIL import Image
        S=s.S;R=S.render;y=S.cycles;cu=(R.resolution_percentage,y.samples,R.filepath);R.resolution_percentage=round(cu[0]*s.TI);y.samples=12;R.use_motion_blur=False;R.filepath=os.path.join(s.ra,f'.o{os.getpid()}.png');an=[o for o in s.nv if not o.hide_render]if k is None else[]
        s.N.kh=None;s.C.canh((s.q['tu']if k is None else k)/s.C.FPS);S.view_layers[0].update()
        for o in an:o.hide_render=True
        bpy.ops.render.render(write_still=True)
        for o in an:o.hide_render=False
        a=np.asarray(Image.open(R.filepath).convert('RGB'),'f4');os.remove(R.filepath);R.resolution_percentage,y.samples,R.filepath=cu;return a
    def thu(s,k):
        if k not in s.m:
            from scipy.ndimage import gaussian_filter as G,binary_opening as mo_
            d=mo_(G(np.abs(s.anh(k)-s.nen).max(-1),2)>6,iterations=4);h,w=d.shape;Y,X=np.where(d);s.m[k]=(X.min()/w,1-(Y.max()+1)/h,(X.max()+1)/w,1-Y.min()/h)if len(X)else(.4,.4,.6,.6)
        return s.m[k]
    def cua(s,k):
        """gọi trước khi đặt dáng khung k"""
        a=s.q['tu']+(k-s.q['tu'])//s.BUOC*s.BUOC;V=[s.thu(a),s.thu(min(a+s.BUOC,s.q['den']-1))]
        for t in(k,k+.5):s.C.canh(t/s.C.FPS);V.append(vung(s.S,s.S.camera,s.nv,0))
        le=.025;return max(0,min(v[0]for v in V)-le),max(0,min(v[1]for v in V)-le),min(1,max(v[2]for v in V)+le),min(1,max(v[3]for v in V)+le)
def ghep_o(nen,f,v):
    """chỗ nào khung mới không khác nền thì giữ nền: nền đứng im thật sự, không lộ mép ô"""
    from PIL import Image;from scipy.ndimage import gaussian_filter as G,maximum_filter as X
    a=np.asarray(Image.open(f).convert('RGB'),'f4');h,w=a.shape[:2];x0,y0,x1,y1=round(v[0]*w),round((1-v[3])*h),round(v[2]*w),round((1-v[1])*h);le=lambda g,n:np.clip(np.minimum(np.arange(n)+.5+(g[0]==0)*99,n-np.arange(n)-.5+(g[1])*99)/10,0,1)
    c=slice(y0,y1),slice(x0,x1);A,B=a[c],nen[c];d=np.abs(np.stack([G(A[...,i]-B[...,i],1.6)for i in range(3)],-1)).max(-1);m=G(X(np.clip((d-1.6)/3.5,0,1),5),1.5)
    m=m*le((x0,x1>=w),x1-x0)[None]*le((y0,y1>=h),y1-y0)[:,None];r=nen.copy();r[c]=B+(A-B)*m[...,None];Image.fromarray((r+.5).clip(0,255).astype('u1')).save(f,compress_level=2)

# ---------- dựng ----------
def tep(ra,k):return os.path.join(ra,f'k{k:05d}.png')
def xong(ra,k,ky,tin=False):
    """tin: tin khung đã có dù chữ ký lệch (vừa đổi loại máy, số lẻ của CPU khác nhau chút xíu), ghi lại chữ ký mới"""
    f=tep(ra,k);g=f[:-3]+'ky'
    if tin and os.path.exists(f)and os.path.getsize(f):open(g,'w').write(ky)
    return os.path.exists(f)and os.path.exists(g)and open(g).read()==ky
def _ghi(ra,k,ky,tam):f=tep(ra,k);open(f[:-3]+'ky','w').write('');os.replace(tam,f);open(f[:-3]+'ky','w').write(ky)
def dung(p,A,ra,ds=None):
    C,S=mo(p,A);K=ke_hoach(p,A,ra,C,S);ds=(list(range(A.tu,min(A.den,K['n'])))if A.den else chia(K,A))if ds is None else ds;ky=K['ky'];lam=[k for k in ds if A.lai or not xong(ra,k,ky[k],A.tin)];in_(f'{len(ds)} khung của máy này, đã có {len(ds)-len(lam)}, còn {len(lam)}')
    if not lam:return
    import bpy;N=Nhoe(C,S,A.nhoe);TN=_tn();da={}
    for k in range(K['n']):
        if k not in lam and xong(ra,k,ky[k]):da[ky[k]]=k
    T=[];nen_nho=(None,None)
    for i,k in enumerate(lam):
        t=time.time();tam=os.path.join(ra,f'.{os.getpid()}.png')
        if ky[k]in da and not A.lai:shutil.copy(tep(ra,da[ky[k]]),tam);_ghi(ra,k,ky[k],tam);in_(f'khung {k}: y như khung {da[ky[k]]}, chép lại');continue
        q=next(q for q in K['doan']if q['tu']<=k<q['den']);N._d=set(C.may.vat)|{S.objects[x]for x in q['dong']if x in S.objects}
        if q['kieu']!='thang'and nen_nho[0]!=q['nen']:
            N.kh=None;C.canh(q['tu']/C.FPS);S.view_layers[0].update();f=lam_nen(S,q,ra,A)
            if q['kieu']=='o':from PIL import Image;nen_nho=(q['nen'],np.asarray(Image.open(f).convert('RGB'),'f4'));oo=O(C,S,q,N,ra)
            else:nen_nho=(q['nen'],TN.doc_nen(f))
            t=time.time()
        if q['kieu']=='o':
            R=S.render;v=oo.cua(k);N.dat(k);R.use_border=True;R.use_crop_to_border=False;R.border_min_x,R.border_min_y,R.border_max_x,R.border_max_y=v;R.filepath=tam;bpy.ops.render.render(write_still=True);R.use_border=False;ghep_o(nen_nho[1],tam,v);them=f'trong ô {(v[2]-v[0])*(v[3]-v[1]):.0%}'
        elif q['kieu']=='lop':
            N.dat(k);nv=[S.objects[x]for x in q['dong']];e=os.path.join(ra,f'.{os.getpid()}.exr')
            with TN.bat_bong(S,nv):v=TN.lop(S,S.camera,nv,e,A.mau)
            TN.ghep(S,nen_nho[1],e,tam);os.remove(e);them=f'tách lớp, ô {(v[2]-v[0])*(v[3]-v[1]):.0%}'
        else:N.dat(k);S.render.filepath=tam;bpy.ops.render.render(write_still=True);them='cả khung'
        N.kh=None;_ghi(ra,k,ky[k],tam);da[ky[k]]=k;t=time.time()-t;T.append((q['kieu'],t));con=np.mean([x for _,x in T[-20:]])*(len(lam)-i-1)
        in_(f'khung {k}: {t:.1f} giây, {them}. Còn {len(lam)-i-1} khung, chừng {con/60:.0f} phút');open(os.path.join(ra,'gio.txt'),'a').write(f'{k} {q["kieu"]} {t:.1f}\n')
    for x in('thang','o','lop'):
        v=[t for q,t in T if q==x]
        if v:in_(f'{x}: {len(v)} khung, trung bình {np.mean(v):.1f} giây, lâu nhất {max(v):.1f}')

# ---------- gói, ghép ----------
def ff(*a,**k):return subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True,**k)
def goi(p,A,ra):
    """các khung liền nhau của máy này thành mkv gần như không mất nét, để đẩy qua git hay chép tay"""
    K=json.load(open(os.path.join(ra,'ke-hoach.json')));ds=list(range(A.tu,min(A.den,K['n'])))if A.den else chia(K,A);thieu=[k for k in ds if not xong(ra,k,K['ky'][k])]
    if thieu:sys.exit(f'còn thiếu {len(thieu)} khung: {thieu[:12]}...')
    f=os.path.join(ra,f'doan-{ds[0]:05d}-{ds[-1]:05d}.mkv');ff('-framerate',K['fps'],'-start_number',ds[0],'-i',os.path.join(ra,'k%05d.png'),'-frames:v',len(ds),'-c:v','libx264','-crf',6,'-preset','slow','-pix_fmt','yuv444p',f);in_(f,f'{os.path.getsize(f)/1e6:.1f} MB')
def nguon_khung(ra,n):
    """khung nào nằm ở đâu: PNG trong các thư mục, còn thiếu thì tìm trong doan-*.mkv (tự bung ra)"""
    def tim():
        r={}
        for d in ra:
            for f in glob.glob(os.path.join(d,'k*.png')):r.setdefault(int(os.path.basename(f)[1:6]),f)
        return r
    r=tim()
    for d in ra:
        for f in glob.glob(os.path.join(d,'doan-*.mkv')):
            a,b=(int(x)for x in os.path.basename(f)[5:-4].split('-'))
            if any(k not in r for k in range(a,b+1)):b=os.path.join(d,'bung');os.makedirs(b,exist_ok=True);ff('-i',f,'-start_number',a,os.path.join(b,'k%05d.png'));r={**{int(os.path.basename(g)[1:6]):g for g in glob.glob(os.path.join(b,'k*.png'))},**r}
    thieu=[k for k in range(n)if k not in r]
    if thieu:sys.exit(f'còn thiếu {len(thieu)} khung: {thieu[:12]}...')
    return r
def phong_to(a,W,H,net=.55):
    """phóng Lanczos rồi kéo nét theo tương phản tại chỗ (chỉ ở độ sáng): lông gọn lại mà mép không viền trắng"""
    from PIL import Image
    if a.shape[1]!=W:a=np.stack([np.asarray(Image.fromarray(a[...,i],'F').resize((W,H),Image.LANCZOS))for i in range(3)],-1)
    if net<=0:return a
    y=a@np.array([.2126,.7152,.0722],'f4');q=np.pad(y,1,'edge');N,S_,W_,E=q[:-2,1:-1],q[2:,1:-1],q[1:-1,:-2],q[1:-1,2:]
    lo=np.minimum.reduce([y,N,S_,W_,E]);hi=np.maximum.reduce([y,N,S_,W_,E]);r=np.sqrt(np.clip(np.minimum(lo,1-hi)/np.maximum(hi,1e-3),0,1));w=-r*(.125+.075*net)*min(1,net*1.4)
    z=np.clip((y+w*(N+S_+W_+E))/(1+4*w),lo-.04,hi+.04);return a+(z-y)[...,None]
def toa_sang(a,manh):
    """đèn neon, tia lửa tỏa sáng"""
    from PIL import Image,ImageFilter
    if manh<=0:return a
    h=np.clip(a-.74,0,1)*2.2;t=a.shape[1]/1080;g=Image.fromarray((np.clip(h,0,1)*255).astype('u1')).resize((a.shape[1]//2,a.shape[0]//2));k=0
    for r,w in((8,.5),(30,.45),(90,.4)):k=k+np.asarray(g.filter(ImageFilter.GaussianBlur(r*t/2)).resize((a.shape[1],a.shape[0]),Image.BILINEAR),'f4')/255*w
    return 1-(1-a)*(1-np.clip(k,0,1)*manh)
def lop_chu(chu,W,H,cao=.735):
    """phụ đề: chữ dày, viền tối, tối đa 6 tiếng một dòng, nằm trên vùng nút của app"""
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    F=os.path.join(D,'../src/phong/bevietnam-900.ttf');co=round(W*.058);L=[]
    for x in chu.split('\n'):
        t=x.split()
        while t:n=6 if len(t)!=7 else 4;L.append(' '.join(t[:n]));t=t[n:]
    f=ImageFont.truetype(F,co)
    while max(f.getlength(x)for x in L)>W*.80:co-=2;f=ImageFont.truetype(F,co)
    im=Image.new('RGBA',(W,H),(0,0,0,0));bo=Image.new('L',(W,H),0);y0=H*cao-len(L)*co*1.24/2
    for i,x in enumerate(L):ImageDraw.Draw(bo).text((W/2,y0+(i+.5)*co*1.24+co*.05),x,font=f,fill=190,anchor='mm',stroke_width=co//6)
    im.putalpha(bo.filter(ImageFilter.GaussianBlur(co*.14)));g=ImageDraw.Draw(im)
    for i,x in enumerate(L):g.text((W/2,y0+(i+.5)*co*1.24),x,font=f,fill=(255,250,240,255),anchor='mm',stroke_width=max(2,round(co*.085)),stroke_fill=(24,16,34,255))
    a=np.asarray(im,'f4')/255;return a[...,:3],a[...,3:]
def tieng(C,p,ra_wav):
    T=getattr(C,'TIENG',None);g=os.path.dirname(os.path.abspath(p))
    if not T:return None
    T=[(0,T,0)]if isinstance(T,str)else T;vao=[];loc=[]
    for i,(t,f,*db)in enumerate(T):vao+=['-i',os.path.join(g,f)];loc.append(f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={(db or[0])[0]}dB,adelay={round(t*1000)}:all=1[a{i}]')
    ff(*vao,'-filter_complex',';'.join(loc)+';'+''.join(f'[a{i}]'for i in range(len(T)))+f'amix={len(T)}:normalize=0,apad,atrim=0:{C.DAI},loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[o]','-map','[o]',ra_wav);return ra_wav
def tap(A):
    """cả tập: máy i nhận một dải khung liền nhau, chỉ mở những cảnh dính tới dải đó, mỗi cảnh một tiến trình sạch"""
    X=ca_tap(A.canh);n=sum(b-a for(a,b),_ in X);i,m=(int(x)for x in A.may.split('/'));lo,hi=round(n*(i-1)/m),round(n*i/m);c=0;hong=[];bo=[x for x in sys.argv[4:]]
    in_(f'cả tập {n} khung, {len(X)} cảnh; máy {i}/{m} lo {hi-lo} khung')
    for(a,b),p in X:
        u,v=max(lo-c,0),min(hi-c,b-a);c+=b-a
        if u<v:
            ten=os.path.basename(p)[:-3];in_(f'--- {ten}: khung {u} tới {v-1}')
            if subprocess.run([sys.executable,os.path.abspath(__file__),A.viec,p,os.path.join(A.ra,ten),*bo,'--tu',str(u),'--den',str(v)]).returncode:hong.append(ten)
    if hong:sys.exit('cảnh hỏng, gõ lại lệnh để làm tiếp: '+', '.join(hong))
def ghep(p,A,phim,ra):
    from PIL import Image;from concurrent.futures import ThreadPoolExecutor
    
    if os.path.isdir(p):
        import types
        X=ca_tap(p);C=types.SimpleNamespace(FPS=30);r={};n=0
        for(a,b),q in X:
            for k,f in nguon_khung([os.path.join(d,os.path.basename(q)[:-3])for d in ra],b-a).items():
                if k<b-a:r[n+k]=f
            n+=b-a
        C.N=n;C.DAI=n/30;t0=X[0][0][0]/30
        if A.chu:C.PHU_DE=[(a-t0,b-t0,x)for a,b,x in json.load(open(A.chu))]
        p=os.path.join(os.getcwd(),'x')
    else:C=nap(p);n=C.N;r=nguon_khung(ra,n)
    if A.tieng:C.TIENG=os.path.abspath(A.tieng)
    W,H=A.rong,A.rong*16//9;toa=getattr(C,'TOA_SANG',.6);chu=[(a,b,*lop_chu(x,W,H))for a,b,x in getattr(C,'PHU_DE',[])];w=tieng(C,p,phim+'.wav')
    toi=94e6*8/C.DAI-200e3;br=min(toi,A.mbps*1e6)       # dưới 95 MB kể cả tiếng
    c=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb48le','-s',f'{W}x{H}','-r',str(C.FPS),'-i','-']+(['-i',w,'-c:a','aac','-b:a','192k']if w else[])+['-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf',str(A.crf),'-maxrate',str(int(br)),'-bufsize',str(int(br*2)),'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','-t',str(C.DAI),phim]
    def mot(k):
        a=np.asarray(Image.open(r[k]).convert('RGB'),'f4')/255;a=phong_to(toa_sang(a,toa),W,H,A.net);t=(k+.5)/C.FPS
        if A.hat>0:a=a+np.random.default_rng(k).normal(0,A.hat,(H,W,1)).astype('f4')*(1-.5*a)      # hạt phim rất nhẹ, chống sọc màu ở nền tối
        for x,y,m,al in chu:
            if x<=t<y:al=al*min(1,(t-x)/.08+.3,(y-t)/.08+.3);a=a*(1-al)+m*al
        return(np.clip(a,0,1)*65535+.5).astype('<u2').tobytes()
    t=time.time();q=subprocess.Popen(c,stdin=subprocess.PIPE);b=os.cpu_count()
    with ThreadPoolExecutor(b)as E:
        for i in range(0,n,b):
            for x in E.map(mot,range(i,min(n,i+b))):q.stdin.write(x)
    q.stdin.close()
    if q.wait():sys.exit('ffmpeg hỏng')
    if w:os.remove(w)
    mb=os.path.getsize(phim)/1e6;in_(f'{phim}: {n} khung, {W}x{H}, {mb:.1f} MB, ghép {time.time()-t:.0f} giây');assert mb<95,'quá 95 MB'

def main():
    P=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);P.add_argument('viec',choices=['ke','thu','dung','goi','ghep']);P.add_argument('canh');P.add_argument('ra');P.add_argument('them',nargs='*')
    P.add_argument('--may',default='1/1',help='phần thứ mấy/tổng số máy');P.add_argument('--kieu',choices=['tu_dong','thang','o','lop'],default='tu_dong');P.add_argument('--mau',type=int,default=12);P.add_argument('--mau-nen',type=int,default=48);P.add_argument('--nguong',type=float,default=0.,help='dừng sớm ở chỗ đã sạch hạt, 0 = tắt')
    P.add_argument('--ti',type=float,default=1.,help='1 = 1080x1920, 0.6667 = 720x1280');P.add_argument('--luong',type=int,default=0,help='số luồng CPU, 0 = hết');P.add_argument('--lai',action='store_true',help='dựng lại cả khung đã có');P.add_argument('--tin',action='store_true',help='giữ mọi khung đã có, khỏi so chữ ký')
    for x,y,z in(('nhoe',True,'nhòe chuyển động'),('gi',True,'ánh sáng dội giản lược, nhanh hơn'),('giu',True,'giữ sân trong bộ nhớ giữa các khung')):P.add_argument('--'+x,action=argparse.BooleanOptionalAction,default=y,help=z)
    P.add_argument('--tu',type=int,default=0);P.add_argument('--den',type=int,default=0,help='chỉ các khung từ --tu tới trước --den');P.add_argument('--tieng',help='ghep: tệp tiếng đã trộn');P.add_argument('--chu',help='ghep cả tập: json [[từ, đến, "chữ"], ...] theo giây phim')
    P.add_argument('--rong',type=int,default=1080);P.add_argument('--net',type=float,default=.55);P.add_argument('--hat',type=float,default=.006);P.add_argument('--crf',type=int,default=17);P.add_argument('--mbps',type=float,default=16)
    A=P.parse_args()
    if A.viec in('dung','goi')and os.path.isdir(A.canh):return tap(A)
    if A.viec=='ghep':return ghep(A.canh,A,A.ra,A.them)
    if A.viec=='goi':return goi(A.canh,A,A.ra)
    if A.viec=='thu':return dung(A.canh,A,A.ra,[int(x)for x in','.join(A.them).split(',')])
    if A.viec=='dung':return dung(A.canh,A,A.ra)
    K=ke_hoach(A.canh,A,A.ra)
    for q in K['doan']:in_(f"khung {q['tu']:5d} tới {q['den']-1:5d}  {q['tu']/K['fps']:6.2f} tới {q['den']/K['fps']:6.2f} giây  {q['kieu']}"+(f"  {len(q['dong'])} vật động"if q['kieu']!='thang'else'')+f"  nhân vật chiếm {np.mean(K['o'][q['tu']:q['den']]):.0%} khung")
    in_(f"{K['n']} khung, {K['n']-len(set(K['ky']))} khung trùng")
if __name__=='__main__':main()
