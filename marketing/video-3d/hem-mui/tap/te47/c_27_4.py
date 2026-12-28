# 27,4–29 s: Gà vùng dậy, dây quấn chân giật phích toé lửa, cúp điện đúng 27,45, loạng choạng quạt tay, đơ người nhìn phích.
from chung47 import *

KHUNG = (27.4, 29)
C = None
CUP = 27.45
O = V((duong.O_CAM[0], duong.O_CAM[1], .055))
PH = V((duong.PHICH[0] - .04, duong.PHICH[1], .025))
GOC = dict(ga.DANG['vuong-day'], goc=(0, 0, 0, 0), mic=False, vuong=False, van=None, hong=(0, 0, 0), nguc=(0, 0, 0), co=(0, 0, 0))
# A: đang vùng dậy, chân sau bị dây níu
DAY = dict(GOC, goc=(0, 0, -.24, 0), nga=(30, 0), dau=(-26, 6, -24), chanT=(.20, .44, .20), chanP=(-.14, -.22, 0), goT=50,
           tayT=(.42, -.40, .82), tayP=(-.40, -.34, .70), miT=0, miP=0, mayT=1, mayP=1, mieng=(.8, .2, 0))
# B: bổ nhào, hai tay quạt, một chân chổng ra sau
NHAO = dict(GOC, goc=(0, 0, -.14, 0), nga=(46, 8), dau=(-44, -10, -20), chanT=(.22, .52, .62), chanP=(-.08, -.20, 0), goT=70, nen=1.1, vuon=1.35,
            tayT=(.55, -.10, 1.55), tayP=(-.56, -.05, .95), mieng=(1., -.2, .2), miT=0, miP=0, mayT=1, mayP=1, xoe=.9)
# C: đứng đơ, ngoái đầu nhìn cái phích sau lưng
DO = dict(GOC, goc=(0, 0, -.02, 0), nga=(6, 0), dau=(36, 0, -74), co=(14, 0, -20), chanT=(.15, .06, 0), chanP=(-.15, -.04, 0), nen=1.05, vuon=1.1,
          tayT=(.36, -.06, .84), tayP=(-.36, -.06, .84), xoe=.9, miT=0, miP=0, mayT=1, mayP=1, mieng=(.3, -.3, .4), nhin=(-.6, -.5))


def dung():
    global C, DAYDIEN, PHICH
    C = Canh(['ga', 'vit'])
    do_san.nho_vat()                                    # ổ kéo và mâm trên quầy
    cam = san.vl_nhua('day-cam', '#ff7a14', .35)        # dây cam cho đọc được trong tối
    PHICH = do_san.phich()
    PHICH.scale = (1.5,) * 3
    DAYDIEN = san.ong('day-chan', [(i * .01, 0, .01) for i in range(8)], .016, cam)
    return C


def _day(diem):
    cu = DAYDIEN.data
    cu.splines.clear()
    pts = do_san._tron(diem, 8)
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts) - 1)
    for q, p in zip(sp.points, pts):
        q.co = (*p, 1)


def dat(t):
    C.nguon(1 if t < CUP else 0)
    tap2.den_xe(t)
    g, v = C.dv['ga'], C.dv['vit']
    if t < 27.95:
        d = dien.thong_so(g.nv, (DAY, NHAO, muot(27.45, 27.72, t) * (1.14 - .14 * muot(27.72, 27.9, t))))
    else:
        d = dien.thong_so(g.nv, (NHAO, DO, muot(27.95, 28.3, t) * (1.16 - .16 * muot(28.3, 28.5, t))))
    d['mic'], d['van'], d['vuong'] = False, None, False
    quat = muot(27.46, 27.6, t) * (1 - muot(27.95, 28.2, t))       # hai tay quạt giữ thăng bằng
    w = (t - 27.45) * 17
    d['tayT'] = (d['tayT'][0], d['tayT'][1] + .26 * math.sin(w) * quat, d['tayT'][2] + .30 * math.cos(w) * quat)
    d['tayP'] = (d['tayP'][0], d['tayP'][1] + .26 * math.sin(w + 2.4) * quat, d['tayP'][2] + .30 * math.cos(w + 2.4) * quat)
    g.dat(int(t * 30), d)
    if g.nv.van:
        for o in [g.nv.van, *g.nv.van.children_recursive]:
            o.hide_render = True
    x = .80 + .24 * muot(27.45, 27.95, t)
    g.cho_dung((x, -.80, 0), 62)
    g.cham_dat(0)
    bpy.context.view_layer.update()
    # cổ chân sau (bên +x của Gà): dây quấn ba vòng to rồi chạy về phích
    co = g.nv.chan[1]['ban'].matrix_world @ V((0, 0, .14))
    vong = [co + V((math.cos(a) * .095, math.sin(a) * .095, .014 * a / math.pi - .05)) for a in (i / 8 * math.pi for i in range(49))]
    u = muot(CUP - .07, CUP + .30, t)
    p = (O + V((0, -.02, .03))).lerp(PH, u)
    p.z += .34 * math.sin(math.pi * u)
    PHICH.location = p
    PHICH.rotation_euler = (0, math.radians(-90 * (1 - u)), math.radians(158 * u))
    giua = co.lerp(p, .5)
    chung = .10 * muot(27.9, 28.4, t)                  # căng khi đang giật, chùng khi đã đứng yên
    _day([tuple(p), (giua.x, giua.y - .10, max(.02, giua.z - chung)), *[tuple(q) for q in vong[::3]]])
    # tia lửa ở ổ, sáng cả sau khi cúp điện
    manh = max(0, 1 - max(0, t - 27.55) / .3)
    do_san.tia_lua(t, tuple(O + V((0, 0, .02))), (0, 0, -1), n=320, manh=manh)
    # Vịt vẫn lăn về phía loa ở đằng xa
    u2 = (t - 27.4) / 1.6
    cho = duong.duong_vit(duong.HET_VIT - .22 + .2 * u2)
    dv = dien.thong_so(v.nv, dict(vit.DANG['hoang'], goc=(0, 0, 0, 0), van=None, tren_van=True, chanT=(.14, -.06, 0), chanP=(-.13, .02, 0), goP=0))
    dv['tren_van'], dv['van'] = True, None
    from c_21 import dat_tren_van
    dat_tren_van(v, cho, dv, int(t * 30))
    rung = math.exp(-max(0, t - CUP) * 7) * (t >= CUP)
    k = muot(27.95, 29, t)
    C.quay(mix((.62, -2.95, .46), (.70, -2.70, .44), k) + V((0, 0, .012 * rung * math.sin(t * 80))), mix((.86, -.95, .62), (.86, -.95, .58), k),
           mm=30, lac=1.8 * rung * math.sin(t * 66))
    C.roi((x, -.80, .2))
