# 27,4–29 s: Gà lồm cồm dậy, dây quấn chân giật phích khỏi ổ, cúp điện đúng 27,45.
from chung47 import *

KHUNG = (27.4, 29)
C = None
CUP = 27.45
O = (duong.O_CAM[0], duong.O_CAM[1])
PH = (duong.PHICH[0], duong.PHICH[1])
CHO_GA = V((1.02, -.62, 0))
NAM = dict(ga.DANG['te-soai'], goc=(0, 0, -.62, 0), mic=False, van=None, miT=.6, miP=.6, mieng=(.35, -.2, .3))
DAY = dict(ga.DANG['vuong-day'], goc=(0, 0, -.30, 0), nga=(44, -10), dau=(-44, 14, 6), mic=False, vuong=False, van=None, chanT=(.26, -.34, .10), chanP=(-.16, .12, .02),
           tayT=(.34, -.62, .46), tayP=(-.52, -.10, 1.30), mieng=(1., -.1, .2))


def dung():
    global C, DAYDIEN, PHICH, DU, VIT_XA
    C = Canh(['ga', 'vit'])
    do_san.nho_vat()                                    # ổ kéo và mâm trên quầy
    m = bpy.data.materials['cao-su-den']
    PHICH = do_san.phich()
    DAYDIEN = san.ong('day-chan', [(i * .01, 0, .01) for i in range(8)], .009, m, cyc=False)
    VIT_XA = None
    return C


def _day(diem):
    """Đặt lại đường dây điện theo các điểm mới."""
    pts = do_san._tron(diem, 8)
    cu = DAYDIEN.data
    cu.splines.clear()
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts) - 1)
    for q, p in zip(sp.points, pts):
        q.co = (*p, 1)


def dat(t):
    C.nguon(1 if t < CUP else 0)
    tap2.den_xe(t)
    g, v = C.dv['ga'], C.dv['vit']
    k = muot(27.4, 27.75, t)
    d = dien.thong_so(g.nv, (NAM, DAY, k * (1.15 - .15 * muot(27.75, 28.1, t))))
    d['mic'], d['van'] = False, None
    lac = math.exp(-max(0, t - 28.1) * 2.5) * math.sin((t - 28.1) * 13) if t > 28.1 else 0
    d['nga'] = (d['nga'][0] + 8 * lac, d['nga'][1])
    d['tayP'] = (d['tayP'][0], d['tayP'][1], d['tayP'][2] + .18 * lac)
    g.dat(int(t * 30), d)
    if g.nv.van:
        for o in [g.nv.van, *g.nv.van.children_recursive]:
            o.hide_render = True
    truot = -.10 * muot(27.45, 28.3, t)
    g.cho_dung((CHO_GA.x + truot, CHO_GA.y, 0), 14 - 66 * muot(27.4, 27.75, t))
    g.cham_dat(0)
    bpy.context.view_layer.update()
    # cổ chân trái của Gà (bên +x): dây quấn hai vòng rồi chạy về phích
    co = g.nv.chan[1]['ban'].matrix_world @ V((0, 0, .13))
    vong = [co + V((math.cos(a) * .085, math.sin(a) * .085, .012 * a / math.pi - .02)) for a in (i / 9 * math.pi for i in range(36))]
    # phích: cắm trong ổ tới khi bị giật, rồi văng tới chỗ PHICH
    u = muot(CUP - .04, CUP + .32, t)
    p = V((O[0] - .02, O[1], .055)).lerp(V((PH[0], PH[1], .02)), u)
    p.z += .28 * math.sin(math.pi * u)
    PHICH.location = p
    PHICH.rotation_euler = (0, math.radians(-90 * (1 - u)), math.radians(158 * u))
    giua = co.lerp(p, .5)
    chung = max(0, .06 - .1 * u)
    _day([tuple(p), tuple(V((giua.x + .06, giua.y - .12, .012 + chung))), tuple(V((co.x - .02, co.y - .16, max(.012, co.z - .12)))), *[tuple(q) for q in vong[::4]]])
    # Vịt vẫn lăn về phía loa ở đằng xa
    u2 = (t - 27.4) / 1.6
    cho = duong.duong_vit(duong.HET_VIT - .22 + .2 * u2)
    dv = dien.thong_so(v.nv, dict(vit.DANG['hoang'], goc=(0, 0, 0, 0), van=None, tren_van=True, chanT=(.14, -.06, 0), chanP=(-.13, .02, 0), goP=0))
    dv['tren_van'], dv['van'] = True, None
    from c_21 import dat_tren_van
    dat_tren_van(v, cho, dv, int(t * 30))
    rung = math.exp(-max(0, t - CUP) * 7) * (t >= CUP)
    C.quay((.62, -2.50 + .10 * muot(27.4, 29, t), .34 + .012 * rung * math.sin(t * 80)), (.66, 1.0, .82), mm=25, lac=1.6 * rung * math.sin(t * 66))
    C.roi((CHO_GA.x, CHO_GA.y, .2))
