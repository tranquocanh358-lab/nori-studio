# python dung-bl.py <thư mục khung json> <thư mục ra> <khung,...> --mau 64 --ti 1 [--may '{"vi":[],"nhin":[],"fov":}'] [--nhoe] [--long 1.0]
import sys,argparse,time;from canh import *;import phong_ngu as PN
p=argparse.ArgumentParser();p.add_argument('vao');p.add_argument('ra');p.add_argument('khung');p.add_argument('--mau',type=int,default=64);p.add_argument('--ti',type=float,default=1);p.add_argument('--may');p.add_argument('--nhoe',action='store_true');p.add_argument('--long',type=float,default=1);p.add_argument('--fps',type=int,default=60);p.add_argument('--nhan',type=int,default=0);p.add_argument('--luu');p.add_argument('--hau',default='');p.add_argument('--doihat',action='store_true');A=p.parse_args()
t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;os.makedirs(A.ra,exist_ok=True);PN.boi_canh();PN.tham_soi(A.long)
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=A.mau;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=32;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1.;c.use_fast_gi=True;c.fast_gi_method='REPLACE';c.ao_bounces_render=1;S.view_settings.exposure=.2;c.seed=0
S.cycles_curves.shape='RIBBONS';S.render.use_persistent_data=False;S.render.fps=A.fps;S.render.resolution_x,S.render.resolution_y=1080,1920;S.render.resolution_percentage=round(A.ti*100);S.render.image_settings.file_format='PNG';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
if A.nhan:S.render.threads_mode='FIXED';S.render.threads=A.nhan
cam=bpy.data.cameras.new('m');co=bpy.data.objects.new('m',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.clip_end=300
kv=lambda v:Vector((v[0],-v[2],v[1]))
def dat_may(q):
    vi,nh=kv(q['vi']),kv(q['nhin']);f=(nh-vi).normalized();u=kv(q.get('up') or[0,1,0]);r=f.cross(u).normalized();u=r.cross(f);co.matrix_world=Matrix.Translation(vi)@Matrix((r,u,-f)).transposed().to_4x4();cam.angle=math.radians(q['fov']);cam.dof.use_dof=True;cam.dof.focus_distance=q.get('net') or (nh-vi).length;cam.dof.aperture_fstop=1.;k=q.get('khau',.05);cam.dof.aperture_fstop=cam.lens/1000/(2*max(k,.001))
VAT,LONG={},{}
LU=json.load(open(A.vao+'/luoi.json'))
def nap(d):
    d={**d,'anh':{**LU['anh'],**d['anh']}}
    for kh,l in LU['luoi'].items():
        t=kh.split(':')[0]
        if kh in VAT or (l['nh']=='phong' and PN.SO(t) in PN.BO) or t not in d['vat'] or d['vat'][t]['n']!=l['n']:continue
        P=f4(d['vat'][t]['p']).reshape(-1,3);v=VAT[kh]=Vat(t,l,P)
        if l['n']>1:v.n=l['n']
        m=PN.chat_lieu(t,l,d);v.me.materials.append(m or PN.tron('#ff00ff',.5))
        for q in l['vl'][1:]:v.me.materials.append(PN.tron('#'+(q.get('mau') or 'ffffff'),.5))
        g=l['long']
        if PN.SO(t) in(54,55):v.o.location.y=-.012
        if PN.SO(t) in(56,57):v.o.location.y=.012*(PN.SO(t)-54.5)
        if g:
            ng=f4(g['ngan']);ten=PN.SO(t)
            if ng.max()<.01:continue
            goc=f4(g['goc']).reshape(-1,3);tay=l['dem']==225;tai=ten in(258,259);ng2=np.maximum(ng,.2) if ten==236 else ng
            LONG[kh]=Long(v,g['dai']*(1.25 if not tai else 1.1),9000*A.long*(1.25 if tai else 1),ng2,goc,mau=g['mau'] if tay else None,chai=(0,-.9,.1) if not tay else (0,-.6,0),hat=ten)
            LONG[kh].cu.materials.append(PN.soi())
    # nhung ngắn: mõm, mi mắt
    for t,v in VAT.items():
        if t in LONG or not t.startswith('de_'):continue
        z={237:(.05,'#fde4c6'),246:(.05,'#fff1dc'),252:(.05,'#d98a4b'),248:(.09,'#4a2a1a'),254:(.09,'#4a2a1a')}.get(PN.SO(v.ten))
        if z:LONG[t]=Long(v,z[0],24000*A.long,np.ones(v.l['dem'],'f4'),v.goc,mau=z[1],chai=(0,-.8,0),bk=.0036,hat=PN.SO(v.ten),lon=200,chum=.12);LONG[t].cu.materials.append(PN.soi())
    if 'chan:1' in VAT and 'chan:1' not in LONG:LONG['chan:1']=Long(VAT['chan:1'],.026,16000*A.long,np.ones(VAT['chan:1'].l['dem'],'f4'),VAT['chan:1'].goc,mau='#ecbb45',chai=(0,-.4,0),bk=.0034,hat=9,lon=300,chum=.1,to=PN.to_chan);LONG['chan:1'].cu.materials.append(PN.soi())
for i,k in enumerate(map(int,A.khung.split(','))):
    t1=time.time();d=json.load(open(f'{A.vao}/{k:05d}.json'));nap(d)
    for t,v in VAT.items():
        r=d['vat'].get(v.ten);h=r is None or (r['n']!=v.l['n']);v.o.hide_render=h
        if t in LONG:LONG[t].o.hide_render=h
        if h:continue
        P=f4(r['p']).reshape(-1,3);V=f4(r['v']).reshape(-1,3) if A.nhoe and 'v' in r else None;v.dat(P,V)
        if t in LONG:LONG[t].dat(P,V,None,d['dt'] or 1/120)
    for u in d['anh']:PN.anh(d,u)
    c.seed=k if A.doihat else 0;S.render.use_motion_blur=A.nhoe
    if A.nhoe and d['may'][0]:
        S.render.motion_blur_shutter=d['dt']*2*A.fps;S.frame_set(k);h=d['dt']*A.fps
        for q,f in zip(d['may'],(k-h,k,k+h)):
            dat_may(q);co.rotation_mode='QUATERNION';[co.keyframe_insert(x,frame=f) for x in('location','rotation_quaternion')]
        for a in co.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            for q in a.keyframe_points:q.interpolation='LINEAR'
        dat_may(d['may'][1]);S.frame_set(k)
    else:dat_may({**d['may'][1],**(json.loads(A.may) if A.may else {})})
    if A.luu:bpy.ops.wm.save_as_mainfile(filepath=A.luu)
    t2=time.time();S.render.filepath=f'{A.ra}/{k:05d}{A.hau}.png';bpy.ops.render.render(write_still=True);print(f'khung {k}: nạp {t2-t1:.1f}s, dựng {time.time()-t2:.1f}s, sợi lông {sum(l.n for l in LONG.values())}, đỉnh {sum(len(v.rep) for v in VAT.values())}',flush=True)
print('tổng',round(time.time()-t0,1))
