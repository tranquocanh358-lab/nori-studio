# 12–14 s: chổi xóa mũi tên đâm vô ghế, vẽ mũi tên vòng qua khỏi ghế. "Ngó đâu, tới đó." (12,0–13,35)
from chung_b import *
from c_4 import non_roi
from c_7 import dat_vit_ngoi
from c_9 import HUONG, XA

KHUNG = (12.0, 14.0)
C = None
A0, A1 = 12.35, 13.35


def dau_ve(t):
    p0 = V(phan.ngoi('phan-ten-ghe', 1.))
    q0, q1 = V(phan.ngoi('phan-ten-qua', .001)), V(phan.ngoi('phan-ten-qua', 1.))
    if t < A0:                                               # hai nhát chổi xóa rồi nhấc sang điểm đầu
        k = muot(12.0, 12.28, t)
        lac = V((.10 * math.sin(t * 38), .06 * math.cos(t * 38), 0)) * (1 - k)
        return (p0 + lac).lerp(q0, muot(12.18, A0, t))
    if t <= A1:
        return V(phan.ngoi('phan-ten-qua', max(.001, (t - A0) / (A1 - A0))))
    return q1 + V((0, 0, .10 * muot(A1, A1 + .25, t)))


def dung():
    global C
    C = CanhB(vit_=True, nen=('trau', 'rua'))
    C.giau('bat')
    C.S.view_settings.exposure = .55
    phan.ve('phan-vit', 1)
    dat_vit_ngoi(C, 12.0, -72)
    non_roi(C)
    return C


def dat(t):
    phan.ve('phan-vit', 1)
    phan.ve('phan-ten-ghe', 0 if t > 12.14 else 1)
    phan.ve('phan-ten-qua', (t - A0) / (A1 - A0))
    tip = dau_ve(t)
    tre = sum((dau_ve(t - .08 * i) for i in range(6)), V()) / 6
    chan = V((tre.x, tre.y, 0)) - HUONG * XA
    h = mieng_luc(3, 'de', t)
    ngang = muot(13.45, 13.75, t)
    p = dict(B.TU_THE['quet'], **B.NET['tinh_bo'])
    G = khung4(np.array(chan), np.array((HUONG.x, HUONG.y, 0.)), np.array((0, 0, 1.)))
    a_ = C.ve_de(G, tip)
    d_ = np.array((.04, -.30, 1.06)) - a_
    d_ /= np.linalg.norm(d_)
    b_ = a_ + d_ * 1.22
    mo = chop(t, (13.55,))
    p.update(namT=tuple(a_ + (b_ - a_) * .86), namP=tuple(a_ + (b_ - a_) * .62), non=1.05, nguc=(.24 - .10 * ngang, .03 * math.sin(t * 3), -.15),
             dau=(.02 - .12 * muot(12.0, 12.2, t), .05 + .03 * math.sin(t * 2), .5 - .1 * math.sin(t * 1.7)), mieng=(.7 * h, -.05, .25 * (1 - h) * (h > .05)),
             miT=min(1, .42 + .55 * mo), miP=min(1, .44 + .55 * mo), nhin=(.5 * ngang, -.45 + .5 * muot(12.0, 12.15, t) - .4 * muot(12.7, 12.9, t) + .4 * ngang), mayT=.1 + .3 * h, mayP=.12 + .3 * h)
    C.dat_de(t, chan, (HUONG.x, HUONG.y), p)
    C.dat_choi(G, a_, b_)
    dat_vit_ngoi(C, t, -72, nhin=(.5 * muot(12.4, 13.3, t) - .25, -.7 + .5 * muot(13.3, 13.7, t)), dau=(14 - 10 * muot(13.3, 13.7, t), 5 * math.sin(t * 1.3), 8 - 14 * muot(12.4, 13.3, t)))
    C.nen['trau'].dat(t, nhin=(.2, -.7))
    C.nen['rua'].dat(t, nhin=(-.5, -.5))
    bpy.context.view_layer.update()
    k = muot(12.0, 14.0, t)
    dau = V(tuple(C.de.dau()))
    lia = sum(dau_ve(t - .1 * i).x for i in range(8)) / 8                  # máy lia theo đầu chổi, trễ cho êm
    C.quay(mix((-1.0, -8.25, 1.65), (-.55, -8.05, 1.5), k), V((.80 * lia + .15, -5.75, .44)), mm=45 + 2 * k)
    C.roi(chan)
