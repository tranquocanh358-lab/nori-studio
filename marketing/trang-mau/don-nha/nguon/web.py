# Căn nhà có biển hiệu cho trang "Gõ tên tiệm": 6 trạng thái đèn, nền trong suốt. python web.py <mẫu> <rộng px> <thư mục ra> <0,1,2,3,4,5>
import sys,json; AW=sys.argv[:]; sys.argv=['phim.py',AW[1],'100','0']
mm=open('phim.py',encoding='utf-8').read(); mm=mm[:mm.index('import time\nfor f_ in range(-1')]; exec(compile(mm,'phim.py','exec'))
from bpy_extras.object_utils import world_to_camera_view as chieu
for o in BONG+[mp]+list(ph.children): o.hide_render=True
for o in s.objects:
    if o.type=='MESH' and o.data.materials and o.data.materials[0]==giay: o.is_shadow_catcher=True
X0,X1,Z0,Z1,Y=.12,7.5,T+1.1,T+2.86,-.12
sat=vl('#1F6E66',.45,.3); vien=vl('#20383A',.4,.5); mat=vl('#EDE7DC',.35)
hop((X0,Y,Z0),(X1,Y+.26,Z1),vien,bo=.03,doan=4)
hop((X0+.07,Y-.02,Z0+.07),(X1-.07,Y+.02,Z1-.07),mat,bo=.012,doan=3)
for x in (X0+.7,(X0+X1)/2,X1-.7):
    hop((x-.045,Y+.1,T+.0),(x+.045,Y+.19,Z0+.02),sat,bo=.01,doan=2)
    hop((x-.03,Y+.2,T+.02),(x+.03,Y+.95,T+.09),sat,bo=.01,doan=2)
fm=mat.node_tree.nodes['Principled BSDF'] if hasattr(mat,'node_tree') else None
bi=[den((x,Y-.9,(Z0+Z1)/2),(x,Y+3,T-.6),1,1.2,'#FFE9C8') for x in (1.4,3.7,6.)]+[den((x,Y+.7,Z0+.3),(x,Y+2.4,T),1,.9,'#FFE9C8') for x in (1.6,4.6)]
def tt(i):
    # 0 đêm, 1 biển sáng, 2 +khách, 3 +ngủ +tắm, 4 +bếp +thang, 5 ngày
    n=1. if i==5 else 0.; mo=[i>=2,i>=4,i>=3,i>=3,i>=4]
    B.inputs['Emission Strength'].default_value=0; lp.data.energy=.0001
    for (a,L_),v in zip(PH,mo):
        for o in L_: o.data.energy=o['w']*(mix(1.,.78,n) if v else 0)+.0001
    for e_,g_,x,z in BD:
        v=mo[0] if z<2.9 and x<5 else mo[1] if z<2.9 else mo[2]
        e_.default_value=g_*(1 if v else 0)*(.35 if z<2.9 and x>5 and n<1 else 1)
    sg=(i>=1)*(1-n); fm.inputs['Emission Color'].default_value=(1,.93,.82,1); fm.inputs['Emission Strength'].default_value=1.1*sg
    for o in bi: o.data.energy=(26 if o.location.y<Y else 14)*sg+.0001
    trang_.data.energy=mix(760,0,n)+.001; ven.data.energy=mix(340,0,n)+.001; ngayA.data.energy=900*n+.001; ngayB.data.energy=260*n+.001; mt.data.energy=2.6*n; gd.data.energy=GD*n+.001
    m=(.06,.13,.46); bg.inputs[0].default_value=(*[mix(a,b,n) for a,b in zip(m,(1,.93,.88))],1); bg.inputs[1].default_value=mix(.34,.5,n); s.view_settings.exposure=mix(1.0,.05,n)
q=(HN-HV).to_track_quat('-Z','Y'); cam.location=HV; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=q; c.lens=float(os.environ.get('ONG','60')); c.sensor_width=36; c.dof.use_dof=False; c.shift_x=float(os.environ.get('SX','0')); c.shift_y=float(os.environ.get('SY','.05'))
r.resolution_x=int(AW[2]); r.resolution_y=int(int(AW[2])*float(os.environ.get('TL','1.0'))); r.resolution_percentage=100; r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.use_motion_blur=False
RA=AW[3]; os.makedirs(RA,exist_ok=True); bpy.context.view_layer.update()
g=.07; goc=[chieu(s,cam,Vector(p)) for p in ((X0+g,Y-.02,Z1-g),(X1-g,Y-.02,Z1-g),(X1-g,Y-.02,Z0+g),(X0+g,Y-.02,Z0+g))]
json.dump([[round(v.x,5),round(1-v.y,5)] for v in goc],open(RA+'/bien.json','w')); print('BIEN',open(RA+'/bien.json').read())
import time
for i in map(int,AW[4].split(',')):
    t0=time.time(); tt(i); r.filepath=os.path.abspath(f'{RA}/{i}.png'); bpy.ops.render.render(write_still=True); print('ANH',i,round(time.time()-t0,1),flush=True)
