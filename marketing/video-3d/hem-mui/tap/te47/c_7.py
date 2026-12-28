# 7–9 s: trung cảnh Bé Dê trùm nón, ngáp, chống chổi. "Nhấc chân lên. Quét." (7,35–9,08). Sau lưng: Vịt ngồi dậy, Trâu và bà Rùa đứng coi.
from chung_b import *
from c_4 import non_roi, dat_vit_nam, NGUA, VIT_O

KHUNG = (7.0, 9.0)
C = None
DE_O, DE_H = (.22, -4.95, 0), (.22, -1)
CHAN_CHOI, CAN_CHOI = B.CHOI
NGOI = dict(NGUA, nga=(-14, 0), nguc=(8, 0, 0), dau=(-6, 0, 24), tayT=(.30, .12, .12), tayP=(-.30, .12, .12), chanT=(.15, -.30, .09), chanP=(-.15, -.30, .09),
            miT=.3, miP=.3, mayT=.2, mayP=.8)


def dat_vit_ngoi(C, t, huong, **doi):
    """Vịt ngồi bệt, ngóc đầu nghe"""
    v = C.dv['vit']
    d = dien.thong_so(v.nv, NGOI)
    d['miT'] = d['miP'] = .25 + .75 * chop(t, (7.6, 8.7, 10.3, 11.6))
    d['dau'] = (-6 + 3 * math.sin(t * 2.6), 6 * math.sin(t * 1.3), 24 + 6 * math.sin(t * .9))
    d['tren_van'], d['van'] = False, None
    d.update(doi)
    v.dat(int(t * 30), d)
    v.cho_dung(VIT_O, huong)
    v.cham_dat(.004)
    v.nv.van.parent = None
    v.nv.van.matrix_basis = T(duong.XV - .42, -4.22, .085) @ Rz(-62) @ M.Scale(.072 * TI['vit'], 4)


def dung():
    global C
    C = CanhB(vit_=True, nen=('trau', 'rua'))
    C.giau('bat')
    C.S.view_settings.exposure = .55
    dat_vit_ngoi(C, 7.0, -40)
    non_roi(C)
    return C


def dat(t):
    ngap = muot(6.9, 7.05, t) - muot(7.2, 7.36, t)
    h = mieng_luc(1, 'de', t)
    p = dict(B.TU_THE['chong_choi'], **B.tron_net(B.NET['tinh_bo'], B.NET['ngap'], ngap))
    if t >= 7.3:
        p['mieng'] = (.75 * h, -.05, .25 * (1 - h) * (h > .05))
    mo = chop(t, (8.15,))
    p['miT'] = min(1, p.get('miT', .5) + .5 * mo)
    p['miP'] = min(1, p.get('miP', .52) + .5 * mo)
    a = t * 2.4
    quet_ = muot(8.55, 8.85, t)                            # "Quét": hất đầu cán một cái
    p.update(non=1.05, dau=(.02 - .22 * ngap + .06 * h - .05 * quet_, .10 * math.sin(a * .6), -.18 + .06 * math.sin(a)),
             hong=(0, .05 + .025 * math.sin(a), 0), nhin=(-.55 + .9 * muot(7.3, 7.6, t) - .9 * muot(8.5, 8.7, t), -.15), tai=-.1 + .08 * math.sin(a * 1.3))
    C.dat_de(t, DE_O, DE_H, p)
    G = khung4(np.array(DE_O), np.array((*DE_H, 0.)), np.array((0, 0, 1.)))
    C.dat_choi(G, CHAN_CHOI, CAN_CHOI)
    dat_vit_ngoi(C, t, -40)
    C.nen['trau'].dat(t)
    C.nen['rua'].dat(t, nhin=(-.6, 0))
    bpy.context.view_layer.update()
    k = muot(7.0, 9.0, t)
    C.quay((-.32 + .1 * k, -7.55 + .5 * k, .92), (.40, -4.9, .70 + .03 * k), mm=43)
    C.roi(V(DE_O))
