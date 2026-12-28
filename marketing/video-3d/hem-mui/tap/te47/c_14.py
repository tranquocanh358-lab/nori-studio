# 14–16,5 s: ba cận. Vịt nheo mắt nghi "Ủa, mày biết trượt hả?" (14,0–15,23); Dê quét, không ngẩng: "Biết quét." (15,45–16,02); bà Rùa hắng giọng.
from chung_b import *
from c_4 import non_roi, VIT_O
from c_7 import dat_vit_ngoi

KHUNG = (14.0, 16.5)
C = None
CAT1, CAT2 = 15.35, 16.05
DE_O, DE_H = V((.05, -5.05, 0)), (-.15, -1)
RUA_O = V((1.55, -1.55, 0))


def dung():
    global C
    C = CanhB(vit_=True, nen=('trau', 'rua'))
    C.giau('bat')
    C.S.view_settings.exposure = .55
    for k in ('phan-vit', 'phan-ten-qua'):
        phan.ve(k, 1)
    dat_vit_ngoi(C, 14.0, -30)
    non_roi(C)
    den_mat_them(C, VIT_O + V((-.6, -1.1, .9)), VIT_O + V((0, 0, .4)), .5, 26)
    return C


def dat(t):
    h = mieng_luc(4, 'vit', t)
    nghi = muot(14.05, 14.4, t)
    dat_vit_ngoi(C, t, -24, miT=.3 + .45 * nghi + .25 * chop(t, (14.75,)), miP=.3 + .12 * nghi + .5 * chop(t, (14.75,)), mayT=-.6 * nghi, mayP=1.1 * nghi,
                 mieng=(.9 * h, -.2 + .3 * (1 - h), .2 * (1 - h)), dau=(-6 + 6 * nghi - 5 * h, 10 * nghi + 3 * math.sin(t * 2), 6 * math.sin(t * 1.1)),
                 nhin=(.25 * math.sin(t * 1.9), .05))
    h2 = mieng_luc(5, 'de', t)
    a = t * 4.2
    q = B.quet_san(t, T=1.2)
    k_, d_ = q.pop('choi')
    q.update(non=1.05, mieng=(.7 * h2, -.05, .2 * (1 - h2) * (h2 > .05)), miT=.6 + .4 * chop(t, (15.4, 16.0)), miP=.62 + .38 * chop(t, (15.4, 16.0)), nhin=(.1 * math.sin(a * .5), -.55),
             dau=(.10, .05, .12 + .04 * math.sin(a)))
    G = C.dat_de(t, DE_O, DE_H, q)
    C.dat_choi(G, k_, np.array(k_) + (np.array(d_) - k_) / np.linalg.norm(np.array(d_) - k_) * 1.22)
    ho = math.exp(-((t - 16.20) / .06) ** 2) + math.exp(-((t - 16.38) / .06) ** 2)       # "e hèm"
    lm = muot(16.22, 16.4, t)
    C.nen['rua'].dat(t, nhin=(-.95 * lm, -.1), miT=min(1, .5 + .5 * ho - .2 * lm), miP=min(1, .5 + .5 * ho - .05 * lm), mieng=(.34 * ho, .5, .8 * ho), cuoi=.1 + .7 * lm,
                     mayT=.5 * ho - .3 * lm, mayP=.5 * ho + .9 * lm, dau=(3 + 9 * ho, 5 * lm, -6 * lm))
    C.nen['trau'].dat(t, nhin=(.5, -.4))
    bpy.context.view_layer.update()
    C.S.view_settings.exposure = 1.1 if t < CAT1 else .55 if t < CAT2 else -1.15        # bà Rùa da nhạt, đèn gần: hạ sáng kẻo cháy
    if t < CAT1:
        v = C.dv['vit']
        dau = v.nv._neo.matrix_world @ v.nv.M['dau'] @ V((0, 0, .66))
        mat = (v.cum.matrix_world.to_3x3() @ V((0, -1, 0))).normalized()
        k = muot(14.0, CAT1, t)
        C.quay(dau + mat * (1.55 - .25 * k) + V((-.1, 0, .12)), dau + V((0, 0, -.05)), mm=50)
        C.roi(VIT_O)
    elif t < CAT2:
        dau = V(tuple(C.de.dau()))
        k = muot(CAT1, CAT2, t)
        C.quay((DE_O.x - .75 + .1 * k, DE_O.y - 2.0, 1.05), V((dau.x, dau.y, dau.z - .28)), mm=50)
        C.roi(DE_O)
    else:
        tam = RUA_O + V((-.02, 0, .86))
        C.quay(RUA_O + V((-.95 + .03 * ho, -2.15, 1.35)), tam, mm=85 + 6 * muot(16.05, 16.5, t))
        C.roi(RUA_O)
