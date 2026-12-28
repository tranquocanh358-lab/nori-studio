"""Tách nền và nhân vật, dùng cho mọi cảnh. Máy đứng yên: nền dựng MỘT lần thật đẹp, mỗi khung chỉ dựng nhân vật kèm bóng rồi ghép.

    nen = xuat_nen(canh, may, 'nen.exr', mau=128)          # cảnh không có nhân vật
    with bat_bong(canh, nhan_vat):                         # nền thành tấm hứng bóng
        lop(canh, may, nhan_vat, 'k0001.exr', mau=24)      # chỉ dựng vùng có nhân vật và bóng
    ghep(canh, 'nen.exr', 'k0001.exr', 'ra0001.png')       # ghép ở ánh sáng tuyến tính rồi mới lên màu

nhan_vat: danh sách vật (con cháu tự tính theo). Vật nền đứng trước tự che nhân vật. Lớp bóng nhân vào nền nên bóng giữ đúng màu trời, và có cả ánh màu nhân vật hắt xuống đất."""
import bpy, contextlib, struct, zlib, numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as chieu
def ca_ho(ds):
    r=[]
    for o in ds: r+= [o]+list(o.children_recursive)
    return list(dict.fromkeys(r))
@contextlib.contextmanager
def _giu(*cap):
    cu=[(o,k,getattr(o,k)) for o,k in cap]
    try: yield
    finally:
        for o,k,v in reversed(cu): setattr(o,k,v)
def _exr(canh,ra,trong):
    f=canh.render.image_settings; f.media_type='MULTI_LAYER_IMAGE'; f.file_format='OPEN_EXR_MULTILAYER'; f.use_exr_interleave=True; f.color_depth='16'; f.exr_codec='ZIP'; canh.render.film_transparent=trong; canh.render.filepath=ra; bpy.ops.render.render(write_still=True)
def _tep(canh): f=canh.render.image_settings; return [(f,'color_depth'),(f,'color_mode'),(f,'use_exr_interleave'),(f,'file_format'),(f,'media_type'),(canh.render,'film_transparent'),(canh.render,'filepath'),(canh,'camera'),(canh.cycles,'samples')]
def _nho(canh): return _giu(*_tep(canh))      # trả lại theo thứ tự ngược: kiểu tệp trước, độ sâu màu sau
def xuat_nen(canh,may,ra,mau=128,an=()):
    A=[o for o in ca_ho(an)]
    with _giu(*[(o,'hide_render') for o in A]),_nho(canh):
        for o in A: o.hide_render=True
        canh.camera=may; canh.cycles.samples=mau; _exr(canh,ra,False)
    return ra
@contextlib.contextmanager
def bat_bong(canh,nhan_vat):
    N=set(ca_ho(nhan_vat)); nen=[o for o in canh.objects if o.type in('MESH','CURVE','FONT','SURFACE') and o not in N]
    with _giu(*[(o,'is_shadow_catcher') for o in nen],(canh.view_layers[0].cycles,'use_pass_shadow_catcher')):
        for o in nen: o.is_shadow_catcher=True
        canh.view_layers[0].cycles.use_pass_shadow_catcher=True
        yield
def vung(canh,may,nhan_vat,nang=None,dat=0.,le=.03):
    """khung chữ nhật (0..1) ôm nhân vật và bóng nắng của nó trên mặt đất. nang: hướng tới mặt trời"""
    canh.view_layers[0].update(); dg=bpy.context.evaluated_depsgraph_get(); P=[]
    for o in ca_ho(nhan_vat):
        if o.type not in('MESH','CURVE'): continue
        e=o.evaluated_get(dg); P+=[e.matrix_world@Vector(c) for c in e.bound_box]
    if nang: d=Vector(nang); P+=[p-d*((p.z-dat)/d.z) for p in P if p.z>dat]
    U=[chieu(canh,may,p) for p in P]; U=[u for u in U if u.z>0]
    if len(U)<len(P) or not U: return 0,0,1,1          # có điểm sau lưng máy thì dựng cả khung cho chắc
    k=lambda v:min(1,max(0,v)); return k(min(u.x for u in U)-le),k(min(u.y for u in U)-le),k(max(u.x for u in U)+le),k(max(u.y for u in U)+le)
def lop(canh,may,nhan_vat,ra,mau=24,nang=None,dat=0.):
    r=canh.render
    with _nho(canh),_giu(*[(r,k) for k in('use_border','use_crop_to_border','border_min_x','border_min_y','border_max_x','border_max_y')]):
        canh.camera=may; canh.cycles.samples=mau; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_min_y,r.border_max_x,r.border_max_y=v=vung(canh,may,nhan_vat,nang,dat); _exr(canh,ra,True)
    return v
def _doc(p):
    """đọc tệp EXR nhiều lớp (nén ZIP, số nửa) mà Blender vừa ghi: trả {tên kênh: mảng cao x rộng}, hàng đầu là mép trên"""
    b=open(p,'rb').read(); i=8; D={}
    def z(i): j=b.index(0,i); return b[i:j].decode(),j+1
    while b[i]: k,i=z(i); t,i=z(i); n,=struct.unpack_from('<i',b,i); D[k]=b[i+4:i+4+n]; i+=4+n
    i+=1; x0,y0,x1,y1=struct.unpack('<4i',D['dataWindow']); X0,Y0,X1,Y1=struct.unpack('<4i',D['displayWindow']); w,h=x1-x0+1,y1-y0+1; nen=D['compression'][0]; assert nen in(2,3),'chỉ đọc EXR nén ZIP'
    c=D['channels']; j=0; K=[]
    while c[j]: e=c.index(0,j); K.append((c[j:e].decode(),struct.unpack_from('<i',c,e+1)[0])); j=e+17
    cao=16 if nen==3 else 1; R={k:np.zeros((Y1-Y0+1,X1-X0+1),np.float32) for k,_ in K}
    for o in struct.unpack_from('<%dQ'%(-(-h//cao)),b,i):
        y,n=struct.unpack_from('<2i',b,o); q=b[o+8:o+8+n]; dong=min(cao,y1-y+1); dai=dong*w*sum(2 if t==1 else 4 for _,t in K)
        if n<dai:
            a=np.frombuffer(zlib.decompress(q),np.uint8); a=(np.cumsum(a.astype(np.int64))-128*np.arange(len(a)))&255; m=(len(a)+1)//2; u=np.empty(len(a),np.uint8); u[0::2]=a[:m]; u[1::2]=a[m:]; q=u.tobytes()
        s=0
        for d in range(dong):
            for k,t in K: g=2 if t==1 else 4; R[k][y+d-Y0,x0-X0:x1-X0+1]=np.frombuffer(q,'<f2' if t==1 else '<f4',w,s); s+=w*g
    return R
def _lop(R,ten,kenh): return np.stack([next(v for k,v in R.items() if k.endswith(ten+'.'+c)) for c in kenh],-1)
def _muot(b,co,vat,n=2):
    """lớp bóng của Cycles không được khử nhiễu: lấy trung vị ô 5x5 trong vùng dựng, mép bóng vẫn sắc"""
    b=b.copy(); w=(~vat).astype(np.float32); b*=w[...,None]      # chân nhân vật: kéo bóng quanh đó lan vào, để chỗ chạm đất không bị hở sáng
    for _ in range(n+1):
        q=lambda x:sum(np.roll(x,d,(0,1)) for d in((0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1))); W,B=q(w),q(b); m=(w==0)&(W>0); b[m]=B[m]/W[m][:,None]; w[m]=1
    b[w==0]=1; Y,X=np.where(co)
    if not len(Y): return b
    s=(slice(Y.min(),Y.max()+1),slice(X.min(),X.max()+1)); v=np.pad(b[s],((n,n),(n,n),(0,0)),'edge'); b=b.copy(); b[s]=np.median(np.lib.stride_tricks.sliding_window_view(v,(2*n+1,2*n+1),(0,1)),axis=(-2,-1)); return b
def doc_nen(p): return _lop(_doc(p),'Combined','RGB')
def ghep(canh,nen,ra_lop,ra):
    """nen: tệp, hoặc mảng từ doc_nen() để khỏi đọc lại mỗi khung"""
    n=doc_nen(nen) if isinstance(nen,str) else nen; R=_doc(ra_lop); v=_lop(R,'Combined','RGBA'); b=_lop(R,'Shadow Catcher','RGB'); h,w=n.shape[:2]
    co=(b.sum(-1)>0)|(v[...,3]>0); d=_muot(np.where(co[...,None],b,1.),co,v[...,3]>.02)      # ngoài vùng dựng thì nền giữ nguyên
    kq=np.ones((h,w,4),np.float32); kq[...,:3]=v[...,:3]+n*d*(1-v[...,3:4])
    im=bpy.data.images.new('ghep',w,h,float_buffer=True); im.colorspace_settings.name='Linear Rec.709'; im.pixels.foreach_set(kq[::-1].ravel())
    f=canh.render.image_settings
    with _giu((f,'color_depth'),(f,'color_mode'),(f,'file_format'),(f,'media_type')): f.media_type='IMAGE'; f.file_format='PNG'; f.color_mode='RGB'; f.color_depth='8'; im.save_render(ra,scene=canh)
    bpy.data.images.remove(im); return ra
