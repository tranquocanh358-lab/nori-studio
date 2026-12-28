# Phác DÁNG Trâu Đô để duyệt trước khi làm chất liệu. Chạy: python trau_dang.py
# Màu phẳng, mỗi mảng một lưới đúc liền (voxel). Chụp ba góc: chính diện, 3/4, nghiêng.
import bpy, bmesh, math, os
from mathutils import Vector as V
import trau as T

def mau(ten,hex_,nham=.85):return T.vl(ten,hex_,nham,bien=.04)
def khoi_vat(ten,m,cha,co=.03,lan=4):
    bm=bmesh.new()
    def xong(ve):
        ve(bm);return T.duc(T.moi_vat(ten,bm,m,cha),co,lan)
    return xong

def dung():
    da=mau('da','685a5e');mom=mau('mom','8e767a');reu=mau('reu','3d4a33');kem=mau('kem','d6c8a6');bo=mau('bo','2f3928')
    quan=mau('quan','45454c');lai=mau('lai','716c66');giay=mau('giay','2f4130');de=mau('de','d3c7ab');sung=mau('sung','564a41',.6);mong=mau('mong','2b2322',.5)
    goc=T.chot('goc',None,(0,0,0))
    def vat(ten,m,ve,co=.03,lan=4):
        bm=bmesh.new();ve(bm);o=T.moi_vat(ten,bm,m,goc)
        return T.duc(o,co,lan) if co else o
    def ao(bm): # thân chữ V: ngực và vai rộng, hông thon hơn, lưng và cổ liền nhau
        T.khoi(bm,[(1.36,.66,.46,0),(1.55,.76,.53,-.05),(1.82,.79,.54,-.06),(2.12,.84,.52,-.01),(2.40,.90,.50,.04),(2.64,.84,.48,.08),(2.82,.60,.40,.10),(2.94,.34,.30,.07)],mu=.9)
        for k in(-1,1):
            T.cau(bm,(k*.74,.06,2.54),(.36,.36,.34),(0,k*28,0))
            T.ong(bm,[(k*.74,.06,2.56,.31),(k*1.04,.08,2.22,.31),(k*1.14,.03,1.84,.28),(k*.97,-.26,1.60,.23),(k*.70,-.47,1.57,.17)])
    vat('ao',reu,ao,.035,6)
    vat('lai_ao',bo,lambda bm:T.khoi(bm,[(1.29,.65,.45,0),(1.34,.70,.50,0),(1.46,.70,.51,-.02)],mu=.9),0)
    A=next(o for o in goc.children if o.name.startswith('ao'))
    m=reu.copy();nt=m.node_tree;bs=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord');x=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],x.inputs[0])
    def t(op,a,b):
        n=nt.nodes.new('ShaderNodeMath');n.operation=op
        for i,v in enumerate((a,b)):
            if isinstance(v,float):n.inputs[i].default_value=v
            else:nt.links.new(v,n.inputs[i])
        return n.outputs[0]
    d=t('ADD',x.outputs['Z'],t('MULTIPLY',x.outputs['X'],.85))
    f=t('MULTIPLY',t('GREATER_THAN',d,2.55),t('LESS_THAN',d,3.20))
    mix=nt.nodes.new('ShaderNodeMix');mix.data_type='RGBA';nt.links.new(f,mix.inputs['Factor'])
    mix.inputs['A'].default_value=(*T.lin('3d4a33'),1)
    mix.inputs['B'].default_value=(*T.lin('d6c8a6'),1);nt.links.new(mix.outputs['Result'],bs.inputs['Base Color']);A.data.materials[0]=m
    for k in(-1,1):
        vat('bo_tay',bo,lambda bm:T.ong(bm,[(k*.84,-.36,1.585,.20),(k*.70,-.47,1.57,.205),(k*.58,-.54,1.565,.17)]),0)
        def tay(bm): # lòng bàn tay, ba ngón dày, một ngón cái
            T.cau(bm,(k*.48,-.59,1.54),(.15,.13,.14))
            for i in range(3):
                z=1.62-i*.095
                T.ong(bm,[(k*.46,-.63,z,.056),(k*.35,-.66,z-.035,.053),(k*.29,-.61,z-.10,.046)],n=14)
            T.ong(bm,[(k*.52,-.60,1.64,.064),(k*.40,-.66,1.70,.048)],n=14)
        vat('ban_tay',da,tay,.014,3)
        for i in range(3):
            z=1.62-i*.095
            vat('mong',mong,lambda bm:T.cau(bm,(k*.287,-.608,z-.108),(.040,.040,.046)),0)
    def cot_co(bm): # cổ dày nối liền lưng
        T.ong(bm,[(0,.20,2.66,.36),(0,.02,2.90,.31),(0,-.10,3.08,.26)])
    vat('co',da,cot_co,.03,4)
    def so(bm):
        T.cau(bm,(0,-.14,3.19),(.30,.28,.30));T.cau(bm,(0,-.19,3.03),(.30,.25,.20))
        for k in(-1,1):T.cau(bm,(k*.13,-.34,3.27),(.15,.11,.085),(0,k*-12,0))
    vat('so',da,so,.022,5)
    def mm(bm):
        T.cau(bm,(0,-.40,2.99),(.27,.19,.17));T.cau(bm,(0,-.42,3.07),(.19,.17,.12))
        for k in(-1,1):T.cau(bm,(k*.14,-.47,3.00),(.13,.13,.12))
    vat('mom',mom,mm,.016,4)
    for k in(-1,1):
        vat('lo_mui',mong,lambda bm:T.cau(bm,(k*.11,-.585,3.04),(.048,.03,.032),(0,k*28,k*20)),0)
        vat('mat',de,lambda bm:T.cau(bm,(k*.125,-.385,3.19),(.064,.05,.058)),0)
        vat('trong',mong,lambda bm:T.cau(bm,(k*.115,-.433,3.19),(.033,.012,.033)),0)
        vat('mi',da,lambda bm:T.cau(bm,(k*.125,-.40,3.242),(.078,.055,.030),(0,k*8,0)),0)
        vat('tai',da,lambda bm:T.ong(bm,[(k*.25,-.08,3.17,.05),(k*.42,-.10,3.11,.11),(k*.57,-.12,3.02,.075),(k*.67,-.13,2.98,.008)],det=.42),0)
        # sừng chỉ rộng hơn vai một chút: vai ngoài ±1.3, đầu sừng ±1.38
        vat('sung',sung,lambda bm:T.ong(bm,[(k*.12,-.06,3.40,.175),(k*.46,-.04,3.45,.165),(k*.84,-.04,3.37,.13),(k*1.15,-.06,3.43,.09),(k*1.34,-.08,3.62,.045),(k*1.27,-.10,3.82,.004)],n=28),0)
    rnd=__import__('random').Random(4)
    def toc(bm):
        T.cau(bm,(0,-.13,3.45),(.19,.18,.09))
        for i in range(26):
            x=rnd.uniform(-.17,.17);y=rnd.uniform(-.24,-.02);L=rnd.uniform(.12,.30)
            T.ong(bm,[(x,y,3.47,.040),(x+L*.45,y-.09,3.54+rnd.uniform(-.02,.05),.030),(x+L,y-.14,3.45-rnd.uniform(0,.09),.003)],n=8,k=5,det=.6)
    vat('toc',mau('toc','4a3d40'),toc,0)
    def qu(bm):
        T.cau(bm,(0,.02,1.28),(.55,.40,.24))
        for k in(-1,1):T.ong(bm,[(k*.30,.02,1.30,.34),(k*.39,-.02,.92,.36),(k*.43,0,.60,.38),(k*.45,.02,.44,.34)])
    vat('quan',quan,qu,.028,3)
    for k in(-1,1):
        vat('lai',lai,lambda bm:T.ong(bm,[(k*.45,.02,.50,.36),(k*.45,.02,.48,.40),(k*.45,.02,.34,.39),(k*.45,.02,.32,.34)],n=40),0)
        vat('than_giay',giay,lambda bm:(T.cau(bm,(k*.45,-.10,.20),(.25,.37,.16)),T.cau(bm,(k*.44,.06,.25),(.23,.23,.17))),.018,3)
        vat('mui_giay',de,lambda bm:T.cau(bm,(k*.46,-.36,.14),(.21,.16,.10)),0)
        o=vat('de_giay',de,lambda bm:T.khoi(bm,[(.0,.25,.41,-.10),(.01,.27,.43,-.10),(.075,.28,.44,-.10),(.10,.26,.42,-.10)],mu=.82),0)
        o.location.x=k*.45
    bpy.context.view_layer.update()
    dau=T.chot('dau',goc,(0,0,0));tam=V((0,-.10,2.95));tl=1.16
    for o in list(goc.children):
        if o.name.split('.')[0] in('so','mom','lo_mui','mat','trong','mi','tai','sung','toc'):
            o.parent=dau
    dau.scale=(tl,)*3;dau.location=tam*(1-tl)
    return goc

def san_khau():
    T.san_khau()
    c=bpy.context.scene.camera
    c.location=(0,-13.5,2.7);c.rotation_euler=(V((0,0,1.95))-c.location).to_track_quat('-Z','Y').to_euler();c.data.angle=math.radians(17.4)

if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);san_khau();g=dung()
    d=os.path.dirname(os.path.abspath(__file__))
    for ten,q in(('a',0),('b',35),('c',90)):
        g.rotation_euler=(0,0,math.radians(q));T.chup(os.environ.get('RA',d)+f'/dang-{ten}.jpg',24,.75)
