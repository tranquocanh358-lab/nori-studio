# 21–24,5 s: Vịt lên dốc, mắt ngó thật xa, bay chậm qua ba ghế, đáp đúng 24,5 có nén người.
from chung47 import *

KHUNG = (21, 24.5)
C = None
NHAY, DAP = 22.35, 24.5
LUOT = dict(vit.DANG['bay'], nen=.88, goc=(0, 0, 0, 0), nga=(8, 0), hong=(0, 0, 0), bung=(0, 0, 0), nguc=(8, -6, -14), dau=(-2, 4, -58), nhin=(-.6, .1),
            tayT=(.30, .08, .33), tayP=(-.31, .06, .36), miT=.35, miP=.35, mayT=-.7, mayP=-.7, mieng=(.05, .3, 0), tren_van=True)
BAY = dict(vit.DANG['bay'], goc=(0, 0, 0, 0), dau=(-12, 8, -38), nen=1.05, tayT=(.33, .12, .52), tayP=(-.33, .14, .56), mieng=(.9, 1., 0), tren_van=True)
CAO_BANH = .075                                      # từ đáy bánh tới tâm ván


def duong_di(t):
    """Giờ phim -> giờ trên đường chạy: lấy đà đúng tốc độ, lúc bay thì quay chậm."""
    tb = duong.VIT.moc('bay')[0]
    th = duong.VIT.moc('lao_toi_loa')[0]
    if t <= NHAY:
        return tb - (NHAY - t) * .36
    return tb + (th - tb) * (t - NHAY) / (DAP - NHAY)


def dat_tren_van(v, cho, d, khung, cao_them=0.):
    """Dáng tự đặt ván dưới chân; xoay cả cụm cho ván nằm đúng chỗ trên đường."""
    n = v.nv
    v.dat(khung, d)
    h, up = V(cho.h).normalized(), V(cho.n).normalized()
    x = -h                                            # đứng ngang ván, mặt quay về phía máy
    y = up.cross(x).normalized()
    z = x.cross(y)
    R = M((x, y, z)).transposed().to_4x4()
    W = T(*(V(cho.p) + up * (CAO_BANH * TI['vit'] + cao_them))) @ R @ M.Scale(.072 * TI['vit'], 4)
    v.cho(W @ n.van.matrix_world.inverted())


def dung():
    global C
    C = Canh(['vit'])
    C.S.view_settings.exposure = .85
    for o in C.den:
        o.data.energy *= 1.5
    return C


def dat(t):
    v = C.dv['vit']
    cho = duong.duong_vit(duong_di(t))
    k = muot(NHAY - .12, NHAY + .35, t)
    d = dien.thong_so(v.nv, (LUOT, BAY, k * (1.1 - .1 * muot(NHAY + .35, NHAY + .6, t))))
    d['tren_van'], d['van'] = True, None
    d['nen'] += .012 * math.sin(t * 19) * (1 - k)
    d['duoi'] = (8 * math.sin(t * 9), 14 * math.sin(t * 7))
    dat_tren_van(v, cho, d, int(t * 30))
    p = V(cho.p)
    # máy thấp bên trái, theo Vịt; ba ghế trôi qua dưới bụng
    vi = mix((-1.55, -6.4, .42), (-1.10, -5.55, .32), muot(21, NHAY, t))
    vi = vi.lerp(V((-1.25, -4.3, .38)), muot(23.0, DAP, t))
    gan = 1 - muot(NHAY - .1, NHAY + .5, t)          # lấy đà: máy bên hông, sát, sau lưng Vịt là cột vẽ và đèn
    vi = vi.lerp(p + V((-1.85, -.75, .16)), gan)
    C.quay(vi, p + V((0, 0, .42)), mm=31 + 5 * muot(NHAY, 23.4, t), lac=-3 * muot(NHAY, 23.2, t) * (1 - muot(24.0, DAP, t)))
    C.roi(p + V((0, 0, 0)))
