"""Đồ chung cho các cảnh của Bé Dê và cả hội (máy B): 2,5–21 và 46 tới hết.

Đứng trên chung47 (sân đêm, đèn mặt đi theo, máy) và nen47 (Bé Dê đặt vào sân, chổi). Thêm Trâu, bà Rùa làm nền và nhép miệng theo đúng file tiếng.
Gộp nhánh: chung.py, be_de.py, do_thu.py lấy của dung-tam/domino (mới hơn); vit, ga, goc, dien của giat-a; trau, rua của giat-b."""
import math, os, subprocess, json
import numpy as np
from chung47 import *
from nen47 import De, Choi, khung4, CO
from chung import NhanVat
import be_de as B
import trau, rua, phan

TI_NEN = dict(trau=1.85 / 3.73, rua=1.12 / 2.44)
TIENG = os.path.join(H, 'tieng/te-47')
_EV = {}


def mieng_luc(cau, nguoi, t):
    """Độ há miệng 0..1 theo biên độ thật của lượt đọc đã chọn; cau: số câu trong phu-de.json"""
    if cau not in _EV:
        chon = json.load(open(os.path.join(TIENG, 'chon.json')))
        gio = {c[0]: (c[2], c[3]) for c in json.load(open(os.path.join(TIENG, 'phu-de.json')))}
        f = os.path.join(TIENG, '%02d-%s-%d.flac' % (cau, nguoi, chon[str(cau)]))
        a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4')
        n = 16000 // FPS
        e = np.sqrt(np.array([np.mean(a[i:i + n] ** 2) for i in range(0, len(a) - n, n)]))
        co = np.nonzero(e > .06 * e.max())[0]                       # bỏ khoảng lặng đầu cuối file
        _EV[cau] = (np.clip(e[co[0]:co[-1] + 1] / np.percentile(e, 92), 0, 1), gio[cau])
    e, (t0, t1) = _EV[cau]
    if not t0 <= t < t1:
        return 0.
    return float(np.interp((t - t0) / (t1 - t0) * (len(e) - 1), np.arange(len(e)), e))


def chop(t, moc, dai=.09):
    """1 lúc nhắm mắt: chớp tại các giây trong moc"""
    return max([0.] + [1 - abs(t - m) / dai for m in moc if abs(t - m) < dai])


def _tren_san():
    """Hình phấn trên sàn vẽ lại: ba ghế đẩu nhìn chếch (mặt ngồi dày, bốn chân, thanh ngang), mũi tên to từ mắt vịt."""
    goc_ = phan.GOC
    f = lambda x, y: ((goc_[0] + x * phan.RONG, goc_[1] + y * phan.DAY, .0045), (0, 0, 1))
    th, sm = phan._th, phan._sm
    vit_ = [sm([(.335, .30), (.355, .355), (.325, .405), (.265, .415), (.220, .380), (.215, .325), (.205, .280), (.150, .262), (.085, .275), (.030, .310), (.040, .215), (.085, .135), (.165, .100), (.250, .105), (.315, .150), (.335, .215), (.318, .262)], True),
            sm([(.352, .372), (.400, .372), (.440, .352), (.400, .334), (.350, .330)]), th((.352, .352), (.415, .352)), sm([(.110, .215), (.165, .170), (.235, .185), (.245, .225), (.180, .232)]),
            sm([(.282, .368), (.296, .380), (.306, .366), (.292, .356), (.282, .368)]), th((.165, .100), (.160, .035), (.205, .030)), th((.240, .104), (.238, .035), (.285, .030))]
    for i in range(3):
        x, r, d = .61 + i * .245, .072, .045              # tâm, nửa rộng mặt trước, độ lệch mặt sau
        vit_ += [th((x - r, .150), (x + r, .150), (x + r, .182), (x - r, .182), (x - r, .150)),                       # thành mặt ngồi
                 th((x - r, .182), (x - r + d, .232), (x + r + d, .232), (x + r, .182)), th((x + r, .150), (x + r + d, .200), (x + r + d, .232)),
                 th((x - r + .008, .150), (x - r - .012, .025)), th((x + r - .008, .150), (x + r + .012, .025)),      # hai chân trước xòe
                 th((x + r + d - .008, .200), (x + r + d + .006, .080)), th((x - r + d + .010, .150), (x - r + d + .004, .085)),
                 th((x - r - .004, .075), (x + r + .004, .075)), th((x + r + .004, .075), (x + r + d + .003, .120))]
    phan.net('phan-vit', vit_, f, .019, phan.vl('phan-vit'))
    phan.net('phan-ten-ghe', [sm([(.315, .420), (.370, .500), (.470, .515), (.555, .450), (.600, .300)]), th((.530, .355), (.601, .282), (.640, .372))], f, .042, phan.vl('phan-ten-ghe'))
    phan.net('phan-ten-qua', [sm([(.320, .450), (.450, .560), (.750, .600), (1.000, .580), (1.200, .500), (1.320, .350), (1.360, .140)], n=12), th((1.280, .215), (1.365, .100), (1.425, .235))], f, .042, phan.vl('phan-ten-qua'))
    for k in ('phan-vit', 'phan-ten-ghe', 'phan-ten-qua'):
        phan.ve(k, 0)


phan.tren_san = _tren_san


def den_mat_them(C, vi, nhin, co=.5, w=18, mau=(1, .9, .8)):
    """đèn mặt phụ cho cận cảnh, chỉ rọi diễn viên"""
    l = bpy.data.lights.new('den_them', 'AREA')
    l.size, l.energy, l.color = co, w, mau
    o = bpy.data.objects.new('den_them', l)
    C.S.collection.objects.link(o)
    o.location = vi
    o.rotation_euler = (V(nhin) - V(vi)).to_track_quat('-Z', 'Y').to_euler()
    o.light_linking.receiver_collection = C.nhom
    return o


class Nen:
    """Trâu hoặc bà Rùa đứng ở hậu cảnh, vẫn thở, dồn chân, liếc, chớp."""

    def __init__(s, ten, mod, vi, huong):
        cu = set(bpy.data.objects)
        s.ten, s.nv = ten, mod.dung()
        s.cum = bpy.data.objects.new('cum_' + ten, None)
        bpy.context.scene.collection.objects.link(s.cum)
        for o in set(bpy.data.objects) - cu - {s.cum}:
            if o.parent is None:
                o.parent = s.cum
        s.vi, s.huong = V(vi), huong
        s.pha = 0. if ten == 'trau' else 2.1

    def dat(s, t, nhin=(0, 0), **p):
        a = t * 1.9 + s.pha
        c = chop(t % 2.9, (1.1 + s.pha * .3,))
        nghi = .2 if s.ten == 'trau' else .5
        q = dict(dict(trau.TUI) if s.ten == 'trau' else {}, hong=(0, 2.2 * math.sin(a), 0), dau=(3 + 2 * math.sin(a * 1.7), -4 * math.sin(a), 6 * math.sin(a * .7)),
                 miT=nghi + (1 - nghi) * c, miP=nghi + (1 - nghi) * c, nhin=(nhin[0] + .3 * math.tanh(4 * math.sin(a * .8)), nhin[1]))
        q.update(p)
        s.nv.dat(int(t * 60), **q)
        s.cum.matrix_basis = T(*s.vi) @ Rz(s.huong) @ M.Scale(TI_NEN[s.ten], 4)

    def vat(s):
        return [o for o in s.cum.children_recursive if o.type != 'EMPTY']


class CanhB(Canh):
    def __init__(s, vit_=True, nen=()):
        s.them = []                                   # vật được đèn mặt rọi ngoài dàn Vịt, Gà
        super().__init__(['vit'] if vit_ else [])
        cu = set(bpy.data.objects)
        s.de = De(1)
        s.de_vat = list(set(bpy.data.objects) - cu)
        cu = set(bpy.data.objects)
        s.choi = Choi()
        s.them += s.de_vat + [o for o in set(bpy.data.objects) - cu]
        for o in bpy.data.objects:                    # bỏ cây chổi dựng sẵn của sân: Dê đang cầm nó
            if o.name == 'choi' or (o.parent and o.parent.name == 'choi'):
                o.hide_render = True
        cho = dict(trau=((-.95, -1.25, 0), 14), rua=((1.55, -1.55, 0), -22))
        s.nen = {n: Nen(n, dict(trau=trau, rua=rua)[n], *cho[n]) for n in nen}
        for n in s.nen.values():
            n.dat(0.)
            s.them += n.vat()
        s._noi()

    def _noi(s):
        if s.nhom is None:
            return
        for o in s.them:
            try:
                if o.type != 'EMPTY' and o.name not in s.nhom.objects:
                    s.nhom.objects.link(o)
            except ReferenceError:
                pass

    def _den(s, muc):
        super()._den(muc)
        s._noi()

    # ---- Bé Dê ----
    def dat_de(s, t, vi, huong, p):
        """vi: chỗ đứng (mét), huong: hướng mặt (x,y); p: thông số be_de. Trả ma trận gốc (đơn vị Dê)"""
        G = khung4(np.array(vi, float), np.array((huong[0], huong[1], 0.)), np.array((0, 0, 1.)))
        s.de.d.dat(int(t * FPS), **{**B.MAC47, **p, 'goc4': G})
        return G

    def ve_de(s, G, w):
        """điểm trong sân (mét) -> hệ của Dê"""
        return np.linalg.inv(G)[:3, :3] @ (np.asarray(w, float) / CO) + np.linalg.inv(G)[:3, 3]

    def dat_choi(s, G, a, b):
        """chổi nối chân a tới đầu cán b (hệ của Dê)"""
        a, b = np.asarray(a, float), np.asarray(b, float)
        R = np.array(V((0, 0, 1)).rotation_difference(V(tuple(b - a))).to_matrix())
        s.choi.dat(G, a, R)
