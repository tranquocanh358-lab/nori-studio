# 9–12 s: cán chổi vẽ lên bụi con vịt que rồi mũi tên từ mắt tới ghế. "Mày toàn ngó cái ghế." (9,6–11,1). Máy từ sát đất ngước lên mặt Dê.
from chung_b import *
from c_4 import non_roi
from c_7 import dat_vit_ngoi

KHUNG = (9.0, 12.0)
C = None
# (đầu, cuối, hình, u đầu, u cuối)
NET_VE = [(9.15, 10.35, 'phan-vit'), (10.45, 11.1, 'phan-ten-ghe')]
HUONG = V((-1, -.75, 0)).normalized()
XA = .50          # chân Dê cách đầu chổi (mét)


def dau_ve(t):
    """đầu chổi đang ở đâu trên sàn lúc t"""
    P = []
    for a, b, ten in NET_VE:
        P += [(a, V(phan.ngoi(ten, .001))), (b, V(phan.ngoi(ten, 1.)))]
        if a <= t <= b:
            return V(phan.ngoi(ten, max(.001, (t - a) / (b - a))))
    if t < P[0][0]:
        return P[0][1]
    for (t0, p0), (t1, p1) in zip(P, P[1:]):
        if t0 <= t <= t1:
            return p0.lerp(p1, muot(t0, t1, t)) + V((0, 0, .09 * math.sin(math.pi * (t - t0) / (t1 - t0))))
    return P[-1][1] + V((0, 0, .12 * muot(11.1, 11.4, t)))


def dung():
    global C
    C = CanhB(vit_=True, nen=('trau', 'rua'))
    C.giau('bat')
    C.S.view_settings.exposure = .55
    dat_vit_ngoi(C, 9.0, -70)
    non_roi(C)
    return C


def dat(t):
    for a, b, ten in NET_VE:
        phan.ve(ten, (t - a) / (b - a))
    tip = dau_ve(t)
    tre = sum((dau_ve(t - .08 * i) for i in range(6)), V()) / 6          # thân đi theo đầu chổi, trễ nửa nhịp
    chan = V((tre.x, tre.y, 0)) - HUONG * XA
    h = mieng_luc(2, 'de', t)
    ngan = muot(11.15, 11.5, t)                                         # vẽ xong thì ngước nhìn Vịt
    p = dict(B.TU_THE['quet'], **B.NET['tinh_bo'])
    G = khung4(np.array(chan), np.array((HUONG.x, HUONG.y, 0.)), np.array((0, 0, 1.)))
    a_ = C.ve_de(G, tip)
    d_ = np.array((.04, -.30, 1.06)) - a_
    d_ /= np.linalg.norm(d_)
    b_ = a_ + d_ * 1.22
    mo = chop(t, (10.2, 11.55))
    p.update(namT=tuple(a_ + (b_ - a_) * .86), namP=tuple(a_ + (b_ - a_) * .62), non=1.05,
             nguc=(.26 - .14 * ngan, .03 * math.sin(t * 3), -.15), dau=(.02 - .16 * ngan + .05 * h, .05, .55 * muot(9.5, 9.75, t) * (1 - .4 * muot(10.5, 10.8, t)) + .25 * ngan),
             mieng=(.7 * h, -.05, .25 * (1 - h) * (h > .05)), miT=min(1, .42 + .55 * mo), miP=min(1, .44 + .55 * mo),
             nhin=(.5 * ngan, -.5 + .55 * muot(9.5, 9.7, t)), mayT=.1 + .3 * h, mayP=.12 + .3 * h)
    C.dat_de(t, chan, (HUONG.x, HUONG.y), p)
    C.dat_choi(G, a_, b_)
    dat_vit_ngoi(C, t, -72, nhin=(.2 * math.sin(t * 3), -.7 + .7 * ngan), dau=(16 - 14 * ngan + 3 * math.sin(t * 2), 5 * math.sin(t * 1.3), 8))
    C.nen['trau'].dat(t, nhin=(.2, -.7))
    C.nen['rua'].dat(t, nhin=(-.5, -.5))
    bpy.context.view_layer.update()
    k = muot(11.3, 11.95, t)                                             # cận đất rồi ngước
    dau = V(tuple(C.de.dau()))
    vi = mix((-.95, -8.25, 2.05), (-1.6, -7.25, .80), k)
    nhin = mix((-.45, -5.80, .28), V((dau.x - .08, dau.y, dau.z - .20)), k)
    C.quay(vi, nhin, mm=40 + 10 * k)
    C.roi(chan.lerp(V((dau.x, dau.y, 0)), k))
