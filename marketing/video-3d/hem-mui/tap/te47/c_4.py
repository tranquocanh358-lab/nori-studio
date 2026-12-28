# 4–7 s: từ trên xuống. Vịt nằm ngửa dang tay cạnh ba ghế còn nguyên; cây chổi thò vô khung quét vòng quanh. Vịt: "Thôi, nghỉ! Cái ván này nó ghét tao." (4,25–5,84)
from chung_b import *
from c_00 import NAM

KHUNG = (4.0, 7.0)
C = None
NGUA = dict(NAM, nga=(-80, 8), nguc=(4, 0, 0), dau=(30, 6, 0), nen=1., tayT=(.44, .02, .50), tayP=(-.44, -.02, .44), chanT=(.19, -.20, .06), chanP=(-.17, -.24, .12),
            miT=.55, miP=.55, mayT=.6, mayP=.6, mieng=(0, -.2, 0), bantayT=0, bantayP=0, tren_van=False, van=None)
VIT_O = V((1.45, -3.95, 0))


def dat_vit_nam(C, t, d):
    """Vịt nằm ngửa, đầu quay về phía trên khung (xa máy); ván nằm bên, nón văng gần đó."""
    v = C.dv['vit']
    d = dict(d, tren_van=False, van=None)
    v.dat(int(t * 30), d)
    v.cho_dung(VIT_O, -18)
    v.cham_dat(.004)
    n = v.nv
    n.van.parent = None
    n.van.matrix_basis = T(duong.XV - .42, -4.22, .085) @ Rz(-62) @ M.Scale(.072 * TI['vit'], 4)


def non_roi(C):
    """nón tuột khỏi đầu, nằm trên sàn chỗ nó lăn tới ở cảnh 0"""
    n = C.dv['vit'].nv
    goc_ = [n.non, *n.phu_non]
    bpy.context.view_layer.update()
    R = n.non.matrix_world.to_quaternion().to_matrix().to_4x4()
    nguoc = (T(*n.non.matrix_world.translation) @ R @ M.Scale(TI['vit'] * .9, 4)).inverted()
    W = T(2.18, -4.55, .09) @ Euler((math.radians(12), math.radians(20), 0)).to_matrix().to_4x4() @ M.Scale(TI['vit'] * .9, 4)
    ra = []
    for o in goc_:
        q = o.copy()
        C.S.collection.objects.link(q)
        q.parent = None
        q.matrix_basis = W @ nguoc @ o.matrix_world
        q.hide_render = False
        ra.append(q)
        o.hide_render = True
    C.them += ra
    C._noi()


def dung():
    global C
    C = CanhB(vit_=True)
    C.giau('bat')
    C.S.view_settings.exposure = .7
    dat_vit_nam(C, 4.0, dien.thong_so(C.dv['vit'].nv, NGUA))
    non_roi(C)
    for o in [*C.de.E.children_recursive]:                   # cảnh này chỉ thấy cây chổi
        o.hide_render = o.hide_viewport = True
    C.choi = Choi(dai=2.0)
    for o in bpy.data.objects:
        if o.name.startswith(('van', 'Van')) and o.parent is None and o != C.dv['vit'].nv.van and abs(o.matrix_world.translation.x - 1.79) < .1:
            for q in [o, *o.children_recursive]:
                q.hide_render = True                      # ván trang trí của sân: trong khung này nhìn thành ván thứ hai
    for o in C.choi.o.children_recursive:
        o.name = 'choi-dai'
    C.them += list(C.choi.o.children_recursive)
    C._noi()
    den_mat_them(C, VIT_O + V((-.7, -.8, 1.3)), VIT_O + V((0, 0, .2)), .6, 22)
    return C


def dat(t):
    v = C.dv['vit']
    d = dien.thong_so(v.nv, NGUA)
    h = mieng_luc(0, 'vit', t)
    noi = muot(4.15, 4.35, t) - muot(5.9, 6.3, t)
    d['mieng'] = (.9 * h, -.2 + .3 * (1 - h), .2 * (1 - h))
    mi = .55 - .35 * noi + .45 * chop(t, (4.1, 5.1, 6.45)) + .4 * muot(5.9, 6.3, t)
    d['miT'] = d['miP'] = min(1, max(0, mi))
    d['dau'] = (30 - 8 * noi * h, 6 + 7 * math.sin(t * 2.3), 9 * math.sin(t * 1.4))
    # giơ một cánh lên trời lúc "nghỉ!", đập phịch xuống lúc hết câu
    len_ = muot(4.2, 4.5, t) - muot(5.55, 5.8, t)
    d['tayT'] = (.44 - .12 * len_, .02 - .30 * len_, .50 + .04 * math.sin(t * 13) * len_)
    d['chanT'] = (.19, -.20, .06 + .05 * max(0, math.sin(t * 5.1)))
    vao = muot(4.3, 5.0, t)
    goc_ = math.radians(-150 + 190 * muot(4.9, 7.0, t))
    da = math.exp(-((math.degrees(goc_) + 92) / 24) ** 2)                  # chổi tới chân: hất chân đi một cái
    d['chanT'] = (d['chanT'][0] + .14 * da, d['chanT'][1] + .05 * da, d['chanT'][2] + .06 * da)
    d['chanP'] = (d['chanP'][0] + .10 * da, d['chanP'][1] + .04 * da, d['chanP'][2] + .04 * da)
    nhin_ = muot(5.3, 5.9, t)                                              # liếc theo đầu chổi
    d['nhin'] = (-.9 * math.cos(goc_) * nhin_, .7 * math.sin(goc_) * nhin_)
    dat_vit_nam(C, t, d)
    # chổi: thò vô từ mép dưới rồi vòng sát quanh người Vịt như quét đống rác, mỗi nhịp một cú đẩy; cán chạy ra ngoài khung
    nhip = math.sin((t - 4.3) * 7.5)
    r = .43 + .055 * nhip + .8 * (1 - vao)
    tam = VIT_O + V((0, .08, 0))
    chan = tam + V((math.cos(goc_) * r, math.sin(goc_) * r, .012 + .03 * max(0, nhip)))
    can = V((tam.x + .55 + .5 * math.cos(goc_), tam.y - 2.0, 1.7))
    G = np.eye(4)
    C.dat_choi(G, np.array(chan) / CO, np.array(chan) / CO + (np.array(can - chan) / np.linalg.norm(can - chan)) * 2.0)
    C.choi.o.matrix_world = C.choi.o.matrix_world @ M.Scale(1.0, 4)
    mw = C.choi.o.matrix_world.copy()
    C.choi.o.matrix_world = mw @ M.Diagonal((1.9, 1.9, 1, 1))          # nhìn từ trên: chổi phải to mới ra cây chổi
    bpy.context.view_layer.update()
    tam_may = V((1.43, -3.92, 0))
    k = muot(4.0, 7.0, t)
    C.quay(tam_may + V((-.04, -.70 + .06 * k, 2.25 - .25 * k)), tam_may + V((.01, .02, .14)), mm=40, lac=-6 + 9 * k)
    C.roi(VIT_O, may=VIT_O + V((0, -2, 2)))
