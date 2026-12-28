# 16,5–18 s: Gà giật ván giơ cao "Tránh ra! Coi anh nè!" (16,5–18,4), phóng tới, chân vướng dây loa. Máy lia theo.
from chung_b import *
import ga

KHUNG = (16.5, 18.0)
C = None
P0, P1 = V((-1.25, -2.35, 0)), V((.30, -2.20, 0))
CHAY, VUONG = 17.05, 17.62


def dung():
    global C
    C = CanhB(vit_=False, nen=('trau', 'rua'))
    C.giau('bat')
    for o in bpy.data.objects:                                # cát-sét chắn tiền cảnh
        if o.name.startswith('cat-set'):
            for q in [o, *o.children_recursive]:
                q.hide_render = True
    C.S.view_settings.exposure = .3
    C.dv['ga'] = Dien('ga', ga)
    C.them += C.dv['ga'].vat()
    C._noi()
    for o in C.de.E.children_recursive:                       # Dê quét ở xa phía sau
        o.hide_render = False
    cu = bpy.data.curves.new('day-loa', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', .016, 3
    s = cu.splines.new('BEZIER')
    s.bezier_points.add(3)
    m = bpy.data.materials.new('day-den')
    m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.012, .012, .016, 1)
    m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .35
    cu.materials.append(m)
    o = bpy.data.objects.new('day-loa', cu)
    C.S.collection.objects.link(o)
    C.day = s
    return C


def keo_day(chan):
    """dây từ chồng loa bò trên sàn tới ổ; lúc vướng thì đoạn giữa bị chân Gà kéo căng lên"""
    P = [V((2.3, 3.0, .03)), V((1.3, .2, .03)), chan, V(duong.PHICH + (.03,))]
    for i, p in enumerate(C.day.bezier_points):
        p.co = P[i]
        p.handle_left_type = p.handle_right_type = 'AUTO'


def dat(t):
    g = C.dv['ga']
    n = g.nv
    h = mieng_luc(6, 'ga', t)
    if t < CHAY:                                             # giật ván giơ cao, nhấp nhổm lấy đà
        d = dien.thong_so(n, 'coi-anh-ne')
        d['nen'] = 1.02 + .08 * math.sin(t * 17) - .14 * muot(16.9, CHAY, t)
        cho, huong = P0, 20
    else:
        u = (t - CHAY) / (VUONG - CHAY)
        cho = P0.lerp(P1, min(1, u) ** 1.35)
        d = dien.thong_so(n, ga.di_bo((t - CHAY) * 2.6 % 1))
        d['tayP'], d['mic'], d['van'] = (-.40, -.12, 1.55), False, ga.DANG['coi-anh-ne']['van']
        d['bantayP'] = .85
        d['nguc'] = (14, d['nguc'][1], d['nguc'][2])
        huong = 62
        if t >= VUONG:
            k = muot(VUONG, VUONG + .16, t)
            d = dien.thong_so(n, (d, 'vuong-day', k * (1.18 - .18 * muot(VUONG + .16, VUONG + .34, t))))
            d['van'] = None
            cho = P1 + V((.45 * muot(VUONG, 18.0, t), 0, .10 * math.sin(math.pi * muot(VUONG, 18.0, t))))
            huong = 62 + 14 * k
    d['mieng'] = (.95 * h, .9 * h + .1, 0)
    d['goc'] = (0, 0, d['goc'][2], 0)
    g.dat(int(t * 30), d)
    g.cho_dung(cho, huong)
    if n.van and t >= VUONG:                                 # tuột tay: ván bay vòng lên
        u2 = t - VUONG
        n.van.parent = None
        n.van.matrix_basis = T(P1.x + .2 + 1.6 * u2, P1.y - .2, 1.35 + 2.2 * u2 - 4.9 * u2 * u2) @ Rz(30) @ M.Rotation(u2 * 13, 4, 'X') @ M.Scale(.072 * TI['ga'], 4)
    keo = muot(VUONG - .08, VUONG + .05, t)
    keo_day(V((.5, -2.05, .02)).lerp(cho + V((-.12, 0, .22)), keo))
    q = B.quet_san(t, T=1.3)
    k_, d_ = q.pop('choi')
    q.update(non=1.05, miT=.6, miP=.62, nhin=(.0, -.5))
    G = C.dat_de(t, (-1.15, -.55, 0), (.25, -1), q)
    C.dat_choi(G, k_, np.array(k_) + (np.array(d_) - k_) / np.linalg.norm(np.array(d_) - k_) * 1.22)
    liec = max(-1, min(1, (cho.x + .2) * .8))
    C.nen['trau'].dat(t, nhin=(liec, -.1))
    C.nen['rua'].dat(t, nhin=(-.6 + .4 * liec, -.1), mayP=.9)
    bpy.context.view_layer.update()
    theo = sum((P0.lerp(P1, min(1, max(0, (t - .06 * i - CHAY) / (VUONG - CHAY))) ** 1.35) for i in range(5)), V()) / 5
    rung = math.exp(-max(0, t - VUONG) * 9) * (t >= VUONG)
    C.quay((-.55 + .55 * theo.x, -6.4, .85 + .025 * rung * math.sin(t * 70)), V((theo.x + .12, theo.y, .92)), mm=47, lac=3 * rung * math.sin(t * 55))
    C.roi(cho)
