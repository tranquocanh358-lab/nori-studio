# 2,5–4 s: cận cột. Móng dê cầm phấn gạch vạch thứ 47 rồi ghi số, chớm rút tay.
from chung_b import *
import bmesh
from mathutils import noise

KHUNG = (2.5, 4.0)
C = None
COT = duong.COT
RA = V((math.cos(math.radians(236)), math.sin(math.radians(236)), 0))
NGANG = V((-RA.y, RA.x, 0))


def cuc(ten, tam, r, m, n=24):
    """khối cầu méo, dài theo trục x của vật"""
    bm = bmesh.new()
    trau.cau(bm, tam, r, n=n)
    return trau.moi_vat(ten, bm, m, TAY)


def dung():
    """Cận cảnh chỉ cần cẳng tay: tay áo hoodie, nắm lông, hai móng kẹp phấn (cả người Dê che mất bảng nếu để đứng thật)."""
    global C, TAY
    C = CanhB(vit_=False)
    C.S.view_settings.exposure = .5
    for o in C.de.E.children_recursive:
        o.hide_render = o.hide_viewport = True
    for o in C.choi.o.children_recursive:
        o.hide_render = True
    ao = trau.vl('tay-ao', '2b2830', .92, hat=90, cao=.7, bien=.25)
    bo = trau.vl('tay-bo', '1d1b22', .95, hat=120, cao=.8)
    da = trau.vl('tay-long', 'e9e0cd', .8, hat=60, cao=.5)
    mong = trau.vl('tay-mong', '5a4033', .35, bien=.2)
    phan_ = trau.vl('phan-cuc', 'f4efe2', .95, hat=200, cao=.5)
    TAY = bpy.data.objects.new('tay-phan', None)
    C.S.collection.objects.link(TAY)
    bm = bmesh.new()
    trau.ong(bm, [(.165, 0, 0, .047), (.25, -.01, -.012, .062), (.34, -.02, -.05, .060), (.46, -.02, -.11, .072), (.75, .0, -.30, .085)], n=32)
    bm.normal_update()
    for v in bm.verts:
        v.co += v.normal * .006 * noise.noise(v.co * 26)
    ds = [trau.moi_vat('tay-ao', bm, ao, TAY)]
    bm = bmesh.new()
    trau.ong(bm, [(.15, 0, 0, .046), (.17, 0, 0, .052), (.20, -.003, -.003, .050)], n=40, k=4)
    ds.append(trau.moi_vat('tay-bo', bm, bo, TAY))
    nam = cuc('tay-nam', (.120, 0, 0), (.062, .048, .050), da)
    ds += [nam, trau.long_ngan(nam, 900, .012, 3, da)]
    ds[-1].parent = TAY
    ds += [cuc('tay-mong', (.066, -.006, .022), (.040, .027, .020), mong), cuc('tay-mong2', (.064, -.004, -.024), (.038, .026, .019), mong)]
    bm = bmesh.new()
    trau.ong(bm, [(.000, 0, 0, .0085), (.006, 0, 0, .0105), (.072, 0, 0, .0115), (.078, 0, 0, .009)], n=16, k=3)
    ds.append(trau.moi_vat('phan-cuc', bm, phan_, TAY))
    C.them += ds
    C._noi()
    return C


def dat(t):
    u = muot(2.72, 3.72, t)
    phan.ve('phan-vach-cuoi', u)
    tip = V(phan.ngoi('phan-vach-cuoi', max(u, .001)))
    rut = muot(3.75, 4.0, t)
    tip = tip + RA * (.004 + .09 * rut) + V((0, 0, -.14 * rut))
    # trục x của tay: từ đầu phấn về vai, chếch ra ngoài, xuống dưới, lệch trái
    x = (RA * .55 - NGANG * .75 + V((0, 0, -.42))).normalized()
    y = V((0, 0, 1)).cross(x).normalized()
    R = M((x, y, x.cross(y))).transposed().to_4x4()
    TAY.matrix_world = T(*tip) @ R @ M.Scale(.95, 4)
    tam = V((COT[0], COT[1], 0)) + RA * COT[2] + V((0, 0, 1.085))
    vi = tam + RA * (1.5 - .2 * muot(2.5, 4, t)) - NGANG * .25 + V((0, 0, .10))
    C.quay(vi, tam + NGANG * .075, mm=57 + 3 * math.exp(-(t - 2.5) * 6), lac=.5 * math.sin(t * 40) * (u > 0 and u < 1))
    C.roi(tam + V((0, 0, -.5)))
