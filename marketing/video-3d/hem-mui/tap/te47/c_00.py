# 0–2,5 s: Vịt phóng tới, vấp, bay trật ván qua ống kính, chạm đất 1,5, nón nảy một mình.
from chung47 import *

KHUNG = (0, 2.5)
C = None
VAP, DAT = .55, 1.5
NHUN = dict(vit.DANG['bay'], nen=.86, goc=(0, 0, 0, 0), dau=(-6, 6, -40), tayT=(.29, .06, .30), tayP=(-.29, .10, .30), mieng=(.7, 1., 0), tren_van=True)
BAY = dict(vit.DANG['te'], goc=(0, 0, 0, 0), van=None, nga=(-20, -12), dau=(34, -12, -8), vuon_chan=1.6, chanT=(.22, -.24, .15), chanP=(-.12, -.22, .03), mieng=(1., -.1, .2), mayT=1, mayP=1)
NAM = dict(vit.DANG['te'], goc=(0, 0, 0, 0), nga=(70, 6), hong=(0, 0, 0), nguc=(-8, 0, 0), dau=(-62, 14, 10), nen=1., vuon_chan=1.25, van=None,
           tayT=(.36, -.26, .18), tayP=(-.38, -.20, .14), chanT=(.17, .12, .16), chanP=(-.15, .16, .06), miT=.62, miP=.45, mayT=1, mayP=1, mieng=(.75, -.4, .1))


def dung():
    global C
    C = Canh(['vit'])
    C.S.view_settings.exposure = .95
    C.giau('bat')                               # ván bật che máy sát đất (may.py: AN['te'])
    v = C.dv['vit']
    v.dat(0, dien.thong_so(v.nv, NHUN))
    v.cho_dung((duong.XV, -6.6, .1))
    global BAN
    BAN = []                                        # bản sao nón để nảy một mình
    for o in [v.nv.non, *v.nv.phu_non]:
        q = o.copy()
        C.S.collection.objects.link(q)
        q.parent = None
        BAN.append((q, o))
    return C


def _dat_non(v, t):
    """Lúc chạm đất nón tuột ra, nảy ba cái, lăn về phía ống kính."""
    an = t >= DAT
    for o in [v.nv.non, *v.nv.phu_non]:
        o.hide_render = an
    u = max(0, t - DAT)
    x = 1.75 + .55 * u + .28 * min(u, .7)
    y = -3.7 - .95 * u
    cao = [(0, .34, .72), (.34, .26, .34), (.60, .18, .14)]
    z = .09
    for a, dai, h in cao:
        if a <= u < a + dai:
            z = .09 + h * 4 * (u - a) / dai * (1 - (u - a) / dai)
    lac = math.exp(-u * 1.6) * math.sin(u * 17) * 45
    for q, o in BAN:
        q.hide_render = not an
    if an:
        tam = v.nv.non.matrix_world.copy()           # hệ của chỏm nón (đã nhân bán kính)
        R = tam.to_quaternion().to_matrix().to_4x4()
        nguoc = (T(*tam.translation) @ R @ M.Scale(TI['vit'] * .9, 4)).inverted()
        W = T(x, y, z) @ Euler((math.radians(lac), math.radians(u * 140 * math.exp(-u)), 0)).to_matrix().to_4x4() @ M.Scale(TI['vit'] * .9, 4)
        for q, o in BAN:
            q.matrix_basis = W @ nguoc @ o.matrix_world


def dat(t):
    v = C.dv['vit']
    n = v.nv
    if t < VAP:                                   # phóng tới trên ván
        d = dien.thong_so(n, NHUN)
        d['nen'] = .86 + .03 * math.sin(t * 22)
        v.dat(0, d)
        y = -6.9 + 3.0 * t
        Wv = T(duong.XV, y, .085) @ Rz(-90) @ M.Scale(.072 * TI['vit'], 4)
        v.cho(Wv @ n.van.matrix_world.inverted())
        W_van = Wv
    else:
        k = muot(VAP, VAP + .28, t)
        d = dien.thong_so(n, (NHUN, BAY, k * (1.12 - .12 * muot(VAP + .28, VAP + .5, t))))
        u = (t - VAP) / (DAT - VAP)
        if t >= DAT:
            d = dien.thong_so(n, NAM)
            e = math.exp(-(t - DAT) * 9) * math.cos((t - DAT) * 26)
            d['nen'] = 1 - .2 * e
        d['tren_van'] = False
        d['van'] = None
        v.dat(1, d)
        if t < DAT:
            # tâm người bay cung tròn từ trên ván tới giữa ba ghế, lộn nửa vòng, mặt quay ra máy
            p = mix((duong.XV, -5.25, .42), (1.35, -4.05, .22), u)
            p.z += 1.05 * 4 * u * (1 - u)
            huong = 62 + 8 * u
            tam = V((0, 0, .5)) * TI['vit']
            lon = M.Rotation(math.radians(-24 * math.sin(math.pi * u) - 8 * u), 4, 'Y')
            v.cho(T(*p) @ lon @ T(*(-tam)) @ Rz(huong) @ M.Scale(TI['vit'], 4))
        else:
            nay = max(0, math.sin(min(1, (t - DAT) / .22) * math.pi)) * .07
            v.cho_dung((1.45, -3.95, 0), 50)
            v.cham_dat(nay)
        # ván bị vấp: khựng lại, lật lộn về phía trước rồi rơi sấp
        u2 = t - VAP
        y = -5.25 + 1.15 * min(u2, .9)
        z = max(.09, .085 + 3.3 * u2 - 4.9 * u2 * u2)
        lat = min(u2, .62) / .62 * 540
        n.van.parent = None
        n.van.matrix_basis = T(duong.XV - .5 * min(u2, .7), y, z) @ Rz(-90 + 40 * min(u2, .7)) @ M.Rotation(math.radians(lat), 4, 'X') @ M.Scale(.072 * TI['vit'], 4)
    bpy.context.view_layer.update()
    _dat_non(v, t)
    # máy sát đất, lia theo, rung lúc chạm đất
    rung = math.exp(-max(0, t - DAT) * 8) * (t >= DAT)
    vi = V((2.75, -5.30, .30)) + V((0, 0, .03 * rung * math.sin(t * 70)))
    theo = V((duong.XV, -6.9 + 3.0 * t, .5)) if t < VAP else v.cum.matrix_world @ V((0, 0, .45))
    nhin = mix((.3, -3.0, .95), theo, .97 - .25 * muot(VAP, VAP + .4, t) - .3 * muot(DAT, 2.2, t))
    C.quay(vi, nhin, 31 + 4 * muot(1.6, 2.5, t), lac=2.5 * rung * math.sin(t * 55))
    C.roi(theo)
