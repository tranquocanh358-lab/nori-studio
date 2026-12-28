# 0–2,5 s: Vịt lao thẳng tới máy, vấp ở 0,5, bay sát ống kính, sấp mặt chổng mông ở 1,5, nón nảy một mình.
from chung47 import *

KHUNG = (0, 2.5)
C = None
VAP, DAT = .5, 1.5
X0 = -.15                                               # đường lao tới, tránh ba ghế (ghế ở x = 0,8)
NHUN = dict(vit.DANG['bay'], nen=.9, goc=(0, 0, 0, 0), nga=(10, 0), hong=(0, 0, 0), bung=(0, 0, 0), nguc=(8, 0, 0), dau=(-8, 8, 0), nhin=(0, 0),
            tayT=(.32, .08, .34), tayP=(-.32, .10, .36), miT=.05, miP=.05, mayT=.6, mayP=.6, mieng=(.85, 1., 0), tren_van=True)
BAY = dict(vit.DANG['te'], goc=(0, 0, 0, 0), van=None, nga=(14, -10), dau=(-6, -10, -6), vuon_chan=1.5, chanT=(.22, .10, .16), chanP=(-.14, .14, .05),
           tayT=(.40, -.20, .66), tayP=(-.38, -.22, .60), miT=0, miP=0, mayT=1, mayP=1, mieng=(1., -.1, .2))
NAM = dict(vit.DANG['te'], goc=(0, 0, 0, 0), nga=(124, 0), hong=(0, 0, 0), nguc=(-4, 0, 0), dau=(-98, 0, 16), nen=1., vuon=1.1, vuon_chan=1.25, van=None,
           tayT=(.34, .18, .30), tayP=(-.34, .20, .28), chanT=(.17, .30, .14), chanP=(-.15, .28, .02), goT=30, goP=10,
           miT=.55, miP=.3, mayT=.6, mayP=.6, mieng=(.55, -.4, .2))


def dung():
    global C, BAN, MAT_DEN
    C = Canh(['vit'])
    C.S.view_settings.exposure = .6
    for o in C.den:
        o.data.energy *= 1.8
    C.giau('bat')
    v = C.dv['vit']
    v.dat(0, dien.thong_so(v.nv, NHUN))
    v.cho_dung((X0, -3.3, .1))
    BAN = []                                            # bản sao nón để nảy một mình
    for o in [v.nv.non, *v.nv.phu_non]:
        q = o.copy()
        C.S.collection.objects.link(q)
        q.parent = None
        BAN.append((q, o))
        C.nhom.objects.link(q)
    l = bpy.data.lights.new('den_mat_gan', 'AREA')      # đèn riêng cho mặt, đi theo máy
    l.size, l.energy, l.color = .5, 110, (1, .9, .8)
    MAT_DEN = bpy.data.objects.new(l.name, l)
    C.S.collection.objects.link(MAT_DEN)
    MAT_DEN.light_linking.receiver_collection = C.nhom
    return C


def _dat_non(v, t):
    """Chạm đất nón tuột ra, nảy ba cái, lăn sang trái, không che mặt."""
    an = t >= DAT
    for o in [v.nv.non, *v.nv.phu_non]:
        o.hide_render = an
    u = max(0, t - DAT)
    x, y, z = 1.2 - .7 * u, -4.8 - .2 * u, .09
    for a, dai, h in [(0, .34, .62), (.34, .26, .30), (.60, .18, .12)]:
        if a <= u < a + dai:
            z = .09 + h * 4 * (u - a) / dai * (1 - (u - a) / dai)
    lac = math.exp(-u * 1.6) * math.sin(u * 17) * 45
    for q, o in BAN:
        q.hide_render = not an
    if an:
        tam = v.nv.non.matrix_world.copy()
        R = tam.to_quaternion().to_matrix().to_4x4()
        nguoc = (T(*tam.translation) @ R @ M.Scale(TI['vit'] * .9, 4)).inverted()
        W = T(x, y, z) @ Euler((math.radians(lac), math.radians(-u * 140 * math.exp(-u)), 0)).to_matrix().to_4x4() @ M.Scale(TI['vit'] * .9, 4)
        for q, o in BAN:
            q.matrix_basis = W @ nguoc @ o.matrix_world


def dat(t):
    v = C.dv['vit']
    n = v.nv
    may0 = V((X0 + .12, -5.45, .34))
    if t < VAP:                                           # lao thẳng tới, máy lùi chậm hơn nên Vịt cứ to dần
        d = dien.thong_so(n, NHUN)
        d['nen'] = .9 + .035 * math.sin(t * 24)
        d['dau'] = (-8, 8 + 3 * math.sin(t * 19), 0)
        v.dat(0, d)
        y = -3.75 - 1.1 * t
        Wv = T(X0, y, .085) @ Rz(-16) @ M.Scale(.072 * TI['vit'], 4)
        v.cho(Wv @ n.van.matrix_world.inverted())
        vi = V((may0.x, y - 1.55, .40))
        theo = V((X0, y, .50))
        C.quay(vi, theo, 50, lac=1.2 * math.sin(t * 40) * t)
    else:
        k = muot(VAP, VAP + .2, t)
        d = dien.thong_so(n, (NHUN, BAY, k * (1.12 - .12 * muot(VAP + .2, VAP + .4, t))))
        if t >= DAT:
            d = dien.thong_so(n, NAM)
            d['nen'] = 1 - .2 * math.exp(-(t - DAT) * 9) * math.cos((t - DAT) * 26)
            giat = max(0, math.sin((t - 1.85) * 26)) * (1.85 < t < 2.1) + max(0, math.sin((t - 2.22) * 26)) * (2.22 < t < 2.36)
            d['chanT'] = (.17, .30, .14 + .16 * giat)
        d['tren_van'], d['van'] = False, None
        v.dat(1, d)
        u = (t - VAP) / (DAT - VAP)
        y0 = -3.75 - 1.1 * VAP
        may_vap = V((may0.x, y0 - 1.55, .40))
        if t < DAT:
            # cung bay: phóng về phía máy, lướt ngang ngay trên ống kính ở giữa đường, rơi sang phải cạnh ghế
            a, b, c = V((X0, y0, .40)), V((X0 + .12, may_vap.y - .10, 1.30)), V((1.55, -4.85, .25))
            p = a.lerp(b, u).lerp(b.lerp(c, u), u)
            tam = V((0, 0, .5)) * TI['vit']
            v.cho(T(*p) @ M.Rotation(math.radians(-20 * math.sin(math.pi * u)), 4, 'Y') @ T(*(-tam)) @ Rz(28 * muot(.45, 1, u)) @ M.Scale(TI['vit'], 4))
        else:
            nay = max(0, math.sin(min(1, (t - DAT) / .22) * math.pi)) * .07
            v.cho_dung((1.55, -4.85, 0), -50)
            v.cham_dat(nay - .015)
        # ván vấp: khựng rồi lật lên, rơi lại phía sau
        u2 = t - VAP
        n.van.parent = None
        n.van.matrix_basis = (T(X0 - .55 * min(u2, .7), y0 + .5 * min(u2, .7), max(.09, .085 + 3.3 * u2 - 4.9 * u2 * u2)) @ Rz(-16 + 80 * min(u2, .7))
                              @ M.Rotation(math.radians(min(u2, .62) / .62 * 540), 4, 'X') @ M.Scale(.072 * TI['vit'], 4))
        bpy.context.view_layer.update()
        rung = math.exp(-max(0, t - DAT) * 8) * (t >= DAT)
        # máy lùi một chút, ngước theo Vịt bay qua rồi xoay sang chỗ rơi
        k2 = muot(VAP + .35, DAT, t)
        vi = may_vap.lerp(V((.72, -6.15, .62)), k2) + V((0, 0, .03 * rung * math.sin(t * 70)))
        theo = v.cum.matrix_world @ V((0, 0, .46))
        if t >= DAT:
            theo = V((1.42, -4.85, .32))
        C.quay(vi, theo, 44 - 16 * muot(VAP, VAP + .3, t) + 14 * muot(VAP + .6, 1.9, t), lac=2.5 * rung * math.sin(t * 55))
    bpy.context.view_layer.update()
    _dat_non(v, t)
    C.roi(theo)
    dau = n._neo.matrix_world @ n.M['dau'] @ V((0, 0, .66))
    huong = (C.may.location - dau).normalized()
    MAT_DEN.location = dau + huong * .75 + V((-.25, 0, .3))
    MAT_DEN.rotation_euler = (dau - MAT_DEN.location).to_track_quat('-Z', 'Y').to_euler()
