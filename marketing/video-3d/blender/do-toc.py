# Đo tốc độ từng cách cấu hình trên cùng một khung: python do-toc.py <thư mục khung> <khung> <ra> <may.json>
import sys,time
a=sys.argv;TI=sys.argv[5] if len(a)>5 else '.35';sys.argv=['x',a[1],a[3],a[2],'--mau','16','--ti',TI,'--may',open(a[4]).read()]
exec(open('dung-bl.py').read());R=S.render
def do(ten,f=None,g=None):
    if f:f()
    t=time.time();R.filepath=a[3]+'/do_'+ten+'.png';bpy.ops.render.render(write_still=True);print('%-14s %.1fs'%(ten,time.time()-t),flush=True)
    if g:g()
do('goc')
def x(**k):
    cu={q:getattr(c,q) for q in k};return(lambda:[setattr(c,q,v) for q,v in k.items()],lambda:[setattr(c,q,v) for q,v in cu.items()])
do('1mau',*x(samples=1))
do('bounce2',*x(max_bounces=2,diffuse_bounces=2,glossy_bounces=1))
do('fastgi',*x(use_fast_gi=True,fast_gi_method='REPLACE',ao_bounces_render=1))
do('khongtree',*x(use_light_tree=False))
H=[l.o for l in LONG.values()]
do('khonglong',lambda:[setattr(o,'hide_render',True) for o in H],lambda:[setattr(o,'hide_render',False) for o in H])
gm=PN.tron('#999999',.6);vl0=S.view_layers[0]
do('xamhet',lambda:setattr(vl0,'material_override',gm),lambda:setattr(vl0,'material_override',None))
do('khongkhu',*x(use_denoising=False))
