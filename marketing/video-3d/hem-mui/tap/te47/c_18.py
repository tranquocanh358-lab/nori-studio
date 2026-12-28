# 18–21 s: RẦM sau lưng (không thấy), lông gà bay. Mâm nhôm bay tới, Dê không ngoái: hất gót, mâm lộn một vòng sau lưng rồi nằm gọn trong tay.
# Khựng nửa nhịp, liếc quanh, thả rớt cho giống đứa vụng: "Ui. Rớt." (20,35–21,3). Bà Rùa đứng sau thấy hết.
from chung_b import *
import random

KHUNG = (18.0, 21.0)
C = None
DE_O = V((.05, -5.0, 0))
BAT, THA = 19.25, 20.22          # lúc bắt, lúc buông
GIU = V((.57, -4.93, .70))       # tâm mâm trong tay: ngang hông trái của Dê, hơi lùi sau
CHOI_C = (np.array((-.52, -.16, .02)), np.array((-.30, -.30, 1.05)))


def dung():
    global C
    C = CanhB(vit_=False, nen=('trau', 'rua'))
    C.giau('bat', 'ghe')
    C.S.view_settings.exposure = .3
    C.nen['rua'].vi, C.nen['rua'].huong = V((.80, -4.40, 0)), -24
    C.mam = do_san.mam('sach')
    C.them.append(C.mam)
    R = random.Random(4)
    C.long = []
    for i in range(34):
        bm = [(-.038, 0, 0), (-.012, .013, .004), (.040, .002, 0), (-.012, -.013, .004)]
        o = san.tam('long-ga', bm, san.vl_nhua('long-ga-%d' % (i % 3), ['#f7f2ea', '#e2562b', '#f0a531'][i % 3], .8))
        C.long.append((o, R.uniform(-.2, .25), R.uniform(-1.5, -.5), R.uniform(-4.6, -3.9), R.uniform(.7, 1.7), R.uniform(.5, 1.6), R.uniform(0, 6.3)))
    C.them += [x[0] for x in C.long]
    C._noi()
    den_mat_them(C, V((1.3, -5.9, 1.3)), V((1.0, -4.05, .9)), .5, 7)
    return C


def mam_dat(t):
    """(tâm, pháp tuyến mặt mâm) theo giây"""
    TAM = V((.05, -4.70, .80))
    R = .56
    huong_may = V((0, -1, .12)).normalized()
    if t < 18.62:                                            # bay tới từ sau, bên trái khung
        k = muot(18.12, 18.62, t)
        p0 = V((-1.55, -4.2, 1.55))
        p1 = TAM + V((R * math.cos(math.radians(155)), 0, R * math.sin(math.radians(155))))
        return p0.lerp(p1, k) + V((0, 0, .18 * math.sin(math.pi * k))), V((.3, -.4, 1)).lerp(huong_may, k)
    if t < BAT:                                              # một vòng tròn lớn sau lưng, chậm dần về tay
        u = (t - 18.62) / (BAT - 18.62)
        u = 1 - (1 - u) ** 1.5
        goc_ = math.radians(155 - 525 * u)
        p = TAM + V((R * math.cos(goc_), 0, R * math.sin(goc_)))
        return p.lerp(GIU, muot(.82, 1, u)), huong_may
    if t < THA:
        rung = math.exp(-(t - BAT) * 9) * math.sin((t - BAT) * 45)
        return GIU + V((.025 * rung, 0, .02 * rung)), huong_may
    u = t - THA                                              # rớt, nảy, lắc tròn như đồng xu
    z = GIU.z - 4.9 * u * u * 1.6
    if z > .03:
        return V((GIU.x + .12 * u, GIU.y - .28 * u, z)), huong_may.lerp(V((0, -.2, 1)), min(1, u / .3))
    s = u - math.sqrt((GIU.z - .03) / 7.84)
    bien = .5 * math.exp(-s * 4)
    return V((GIU.x + .05, GIU.y - .11, .03 + .09 * bien)), V((bien * math.sin(s * 34), bien * math.cos(s * 34), 1)).normalized()


def dat(t):
    p_, n_ = mam_dat(t)
    Q = V((0, 0, 1)).rotation_difference(n_.normalized()).to_matrix().to_4x4()
    C.mam.matrix_world = T(*p_) @ Q @ M.Rotation(min(t, BAT) * 17, 4, 'Z')
    for o, cham, x, y, z, v, pha in C.long:
        u = t - 18.02 - max(0, cham)
        o.hide_render = u < 0
        if u >= 0:
            o.matrix_world = T(x + v * .55 * (1 - math.exp(-u * 1.8)) + .07 * math.sin(u * 7 + pha), y, max(.015, z + .5 * (1 - math.exp(-u * 6)) - .55 * u)) @ Euler((math.sin(u * 8 + pha), math.sin(u * 5 + pha) * .8, pha)).to_matrix().to_4x4()
    G = khung4(np.array(DE_O), np.array((0., -1, 0)), np.array((0., 0, 1)))
    gat = muot(BAT - .28, BAT - .02, t)                      # tay đưa ra đón đúng lúc
    da = muot(18.42, 18.62, t) - muot(18.78, 19.02, t)       # hất gót ra sau
    khung_ = muot(BAT, BAT + .08, t)
    liec = muot(19.55, 19.66, t) - 2 * muot(19.84, 19.96, t) + muot(20.08, 20.18, t)
    sau = muot(THA, THA + .12, t)
    h = mieng_luc(7, 'de', t)
    quet_ = math.sin((t - 18) * 6.5) * (1 - muot(18.35, 18.55, t))
    a_ = CHOI_C[0] + np.array((.14 * quet_, -.05 * abs(quet_), 0))
    b_ = a_ + (CHOI_C[1] - a_) / np.linalg.norm(CHOI_C[1] - a_) * 1.22
    nghi = np.array((.40, -.10, .66))
    giu = C.ve_de(G, p_ + V((-.19, -.04, -.17))) if BAT - .3 < t < THA else nghi
    xoe = np.array((.55, -.25, .80))
    tayT = nghi + (C.ve_de(G, GIU + V((-.19, -.04, -.17))) - nghi) * gat
    if t >= THA:
        tayT = tayT + (xoe - tayT) * sau
    p = dict(B.tron_net(B.NET['tinh_bo'], B.NET['bat_ngo'], .75 * khung_ * (1 - muot(19.5, 19.62, t))))
    mi = .55 + .4 * muot(18.2, 18.45, t) * (1 - khung_)       # nhắm mắt làm, không thèm nhìn
    if t >= BAT:
        mi = .55 - .4 * muot(BAT, BAT + .06, t) + .2 * muot(19.5, 19.6, t) - .25 * muot(THA, THA + .1, t)
    p.update(namP=tuple(a_ + (b_ - a_) * .86), bantayP=.85, namT=tuple(tayT), bantayT=.85 if BAT - .03 < t < THA else .1,
             chanT=(.215 + .05 * da, .0 + .30 * da, .10 + .34 * da, 0, .30), chanP=(-.215, 0, .10, 0, -.24), non=1.05,
             hong=(.06 * da, .08 * da - .03 * khung_, -.12 * da), nguc=(.05, -.10 * da + .02 * math.sin(t * 2), .10 * da),
             miT=min(1, mi + .5 * chop(t, (20.55,))), miP=min(1, mi + .02 + .5 * chop(t, (20.55,))), nhin=(.95 * liec, -.25 * sau * (1 - muot(20.6, 20.75, t))),
             dau=(.05 + .16 * sau * (1 - muot(20.6, 20.8, t)) - .06 * khung_, .03 * math.sin(t * 2.2) - .10 * da, -.34 * liec))
    if t >= THA:
        p.update(mayT=.8, mayP=.8, nghieng=.7, mieng=(.75 * h, .1, .5 * (1 - h) * (h > .05) + .25 * (h <= .05)), cuoi=-.1)
    C.dat_de(t, DE_O, (0, -1), p)
    C.dat_choi(G, a_, b_)
    thay = muot(19.0, 19.3, t)
    nhuong = muot(19.45, 19.75, t)
    giau = muot(20.6, 20.85, t)
    C.nen['rua'].dat(t, nhin=(-.75, -.2 * sau), miT=.55 - .38 * thay + .35 * giau + .45 * chop(t, (18.7,)), miP=.55 - .38 * thay + .35 * giau + .45 * chop(t, (18.7,)),
                     mayT=-.15 + .5 * thay, mayP=.25 + .8 * nhuong, cuoi=.3 + .7 * giau, dau=(2 - 6 * thay, 7 * nhuong, -10 * thay))
    C.nen['trau'].dat(t, nhin=(-.6, .1), mayT=1., mayP=1., miT=.05, miP=.05)
    bpy.context.view_layer.update()
    ram = math.exp(-(t - 18.02) * 6)
    k = muot(18.0, 21.0, t)
    C.quay((.10 + .02 * ram * math.sin(t * 70), -8.25 + .55 * k, 1.05 + .02 * ram * math.cos(t * 61)), (.24, -4.85, .76), mm=50, lac=2.5 * ram * math.sin(t * 45))
    C.roi(DE_O)
