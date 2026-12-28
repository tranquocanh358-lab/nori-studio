# Gà Cồ. Cùng bộ điều khiển với vit.py (dat, long). Thử: python ga.py anh.png [--long 1] [--mau 40]
# Đầu dựng cùng hệ tọa độ với Vịt (tâm (0,0,.825)) rồi thu nhỏ đặt lên cổ, nên mắt, mí, mày, miệng dùng chung mã.
import bpy, math, random, sys, time
import numpy as np
import chung
from mathutils import Vector as V, Matrix as M
from mathutils.bvhtree import BVHTree
import goc as vit
import vit as moi                      # đồ nghề đời mới: vật liệu loang, lông tơ sợi thật
from goc import (PI, X, Y, Z, T, Q, vl, vat, khoi, cau, ong, loft, doi_ong, cong, ik, _nuong, MIENG, MAT)


def bez(a, b, c, d, n):
    return [a * (1 - t) ** 3 + b * 3 * t * (1 - t) ** 2 + c * 3 * t * t * (1 - t) + d * t ** 3 for t in (i / n for i in range(n + 1))]


def lo_xo(muc_tieu, cung=.22, can=.72):
    """Chuỗi góc theo từng khung -> chuỗi trễ nhịp rồi nảy (đuôi, mào)."""
    x, v, ra = muc_tieu[0], 0., []
    for t in muc_tieu:
        v = (v + (t - x) * cung) * can
        x += v
        ra.append(x)
    return ra


def _luoi_moi(ten, m):
    o = bpy.data.objects.new(ten, bpy.data.meshes.new(ten))
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(m)
    return o


def _dai(V_, F_, a, b, rong, phap):
    """Một nét dẹt từ a tới b, nhọn dần."""
    n = (b - a).cross(phap).normalized() * rong
    i = len(V_)
    V_ += [a - n, a + n, b + n * .25, b - n * .25]
    F_.append((i, i + 1, i + 2, i + 3))


def net(o, duongs, buoc, dai, rong, tam):
    """Đường chỉ: nét đứt chạy theo từng đường, mặt quay ra khỏi trục `tam`."""
    Vs, Fs = [], []
    for pts in duongs:
        du = 0.
        for a, b in zip(pts, pts[1:]):
            L = (b - a).length
            h = (b - a) / max(L, 1e-6)
            while du < L:
                p = a + h * du
                _dai(Vs, Fs, p, p + h * dai, rong, tam(p))
                du += buoc
            du -= L
    o.data.clear_geometry()
    o.data.from_pydata(Vs, [], Fs)
    o.data.update()


def long_vu(pts, rong, mau, mau_song, hat):
    """Lông đuôi: sống lông nổi, tơ ngang xiên về ngọn, mép tưa, vài khe và sợi gãy."""
    r = random.Random(hat)
    n = len(pts) - 1

    def diem(s):
        i = min(n - 1, int(s * n))
        return pts[i].lerp(pts[i + 1], s * n - i), (pts[i + 1] - pts[i]).normalized()
    Vs, Fs, N = [], [], 90
    for j in range(N):
        s = .03 + .97 * j / N
        p, d = diem(s)
        ngang = d.cross(Y).normalized()
        w = rong * math.sin(PI * (.1 + .86 * s)) ** .7
        for b in (-1, 1):
            if r.random() < .05:
                continue                                   # khe tưa
            L = w * r.uniform(.78, 1.18) * (.6 if r.random() < .06 else 1)
            cuoi = p + ngang * b * L + d * L * r.uniform(.9, 1.5) + Y * r.uniform(-.006, .006)
            _dai(Vs, Fs, p + Y * r.uniform(-.002, .002), cuoi, .0058, Y)
    for j in range(9):                                     # sợi gãy chĩa ra
        p, d = diem(r.uniform(.25, .97))
        ngang = d.cross(Y).normalized() * r.choice((-1, 1))
        giua = p + ngang * rong * r.uniform(.8, 1.5) + d * .05
        _dai(Vs, Fs, p, giua, .0028, Y)
        _dai(Vs, Fs, giua, giua + (ngang * r.uniform(-.2, .8) + d).normalized() * .05, .0012, Y)
    o = _luoi_moi('longduoi', vl(mau, .55, .2, 60, nhung=.3, phu=.1))
    o.data.from_pydata(Vs, [], Fs)
    song = ong('song', [p - Y * .009 for p in pts], [.0062 * (1 - .8 * i / n) for i in range(n + 1)], vl(mau_song, .45), 8)
    return o, song


def ong_quan(o, duong, rs, ben, goi, that, truoc, hat):
    """Ống quần mịn: gối uốn tròn, nếp dồn ở gối và gấu (cuon của chung.py)."""
    moc = [duong[0]] * 1 + list(duong) + [duong[-1]]
    min_ = []
    for i in range(41):                                   # nội suy Catmull-Rom qua 11 mốc
        x = i / 40 * 10
        j = min(9, int(x))
        t = x - j
        p0, p1, p2, p3 = moc[j], moc[j + 1], moc[j + 2], moc[j + 3]
        min_.append(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    for _ in range(6):                                    # làm tròn chỗ gập
        min_[1:-1] = [(a + b * 2 + c_) / 4 for a, b, c_ in zip(min_, min_[1:-1], min_[2:])]
    r = [float(np.interp(i / 4, range(11), rs)) for i in range(41)]
    doi_ong(o, min_, r)
    n = len(o.data.vertices)
    co = np.empty(n * 3, 'f4')
    o.data.vertices.foreach_get('co', co)
    P = co.reshape(-1, 3).astype(float)
    canh = len(o.data.vertices) // 45
    tam = np.array(min_)
    gan = tam[np.argmin(((P[:, None] - tam[None]) ** 2).sum(-1), 1)]
    ra = chung.chuan(P - gan)
    w = np.zeros(n)
    for a, b, ds in ((ben, goi, [(.80, 0, 2.4, .05, .030, .006), (.93, PI, 2.8, .07, .032, .008), (.99, 0, 2.2, -.04, .028, .007)]),
                     (goi, that, [(.10, PI, 2.6, -.06, .032, .008), (.74, 0, 4, .05, .034, .007), (.86, 1.6, 4, -.06, .030, .008)])):
        x = np.array(b - a)
        u = (P - np.array(a)) @ x / (x @ x)
        w += chung.cuon(P, np.array(a), np.array(b), np.array(truoc), ds, hat) * chung.ss(-.05, .1, u) * chung.ss(1.08, .95, u)
    P += ra * w[:, None]
    o.data.vertices.foreach_set('co', P.astype('f4').ravel())
    o.data.update()


class Ga(vit.Vit):
    DUI, ONG = .345, .345
    CANH, CANG = .25, .23
    CO_DAU = .98                    # cỡ đầu so với đầu dựng gốc
    CHO_DAU = V((0, -.05, 1.52))  # tâm đầu trong hệ thân

    def __init__(s):
        v = moi.vl
        s.vang = v('F6B21B', 'FFC93A', (.4, .65), 24, .4, 130, .005, sss=.25, ten='ga-chan')
        s.cam = v('F2A516', 'FFBE35', (.3, .55), 22, .3, 160, .004, ban=('A85A08', .6, 30), sss=.25, ten='ga-mo')
        s.long_co = v('F1D9A6', 'F8E8C2', (.6, .85), 18, .4, 200, sss=.2, nhung=.3)
        s.long_tay = v('D9601C', 'E8772A', (.6, .85), 18, .4, 200, sss=.2, nhung=.3)
        s.do = v('C81E1E', 'E0352A', (.4, .65), 20, .7, 110, .006, ban=('7A0E12', .7, 16), sss=.3, ten='ga-mao')
        s.mi = v('E59A62', 'EFAE76', (.45, .7), 30, .4, 200, .004, sss=.2, ten='ga-mi')
        s.ao = v('7C1730', '962140', (.7, .95), 10, .8, 300, .005, ban=('4A0C1C', .7, 6), nhung=.35, ten='ga-ao')
        s.kem = v('EDE3CF', 'DCCFB2', (.6, .9), 14, .8, 320, .004, ban=('A8957A', .5, 9), ten='ga-kem')
        s.trang = v('F1EEE8', 'E4DED2', (.75, .95), 12, .6, 340, .003, ban=('B9AC98', .45, 6), ten='ga-thun')
        s.jean = v('2F4668', '56739A', (.8, .98), 7, .9, 420, .004, ban=('7C92B0', .3, 9), nhung=.2, ten='ga-jean')
        s.lai = v('7E93B0', '9DB0C8', (.8, .95), 18, .9, 420, .004, ten='ga-lai')
        s.chi = v('E0A23C', 'C98A2E', (.6, .8), 60, 0, ten='ga-chi')
        s.kl = v('B9BCC2', '8E9096', (.2, .45), 30, .2, kim=1., ten='ga-kl')
        s.den = vl('17130F', .45)
        bpy.context.scene.cycles_curves.shape = 'RIBBONS'
        s._than()
        s._dau()
        s._mat()
        s._mo()
        s._tay_chan()
        s._duoi_ga()
        s._mic()
        s._chi_tiet()
        s._nep_may()
        s.van = None
        s._muc = None
        s.to = {}
        s.long(1)
        s.dat(0)

    # --- thân: áo khoác mở trước, áo thun trắng, quần rộng ---
    def _than(s):
        def vong(ds, mo=0., n=56):
            ra = []
            for z, rx, ry, cy in ds:
                a0, a1 = -PI / 2 + mo, 3 * PI / 2 - mo
                ra.append([V((rx * math.cos(a), cy + ry * math.sin(a), z)) for a in (a0 + (a1 - a0) * i / (n - 1) for i in range(n))])
            return ra

        def ho(ten, R, m, day):
            bm = vit.bmesh.new()
            vs = [[bm.verts.new(p) for p in v] for v in R]
            for A, B in zip(vs, vs[1:]):
                for i in range(len(A) - 1):
                    bm.faces.new([A[i], A[i + 1], B[i + 1], B[i]])
            o = vat(ten, bm, m)
            _nuong(o, ('SOLIDIFY', {'thickness': day, 'offset': -1}), ('SUBSURF', {'levels': 1, 'render_levels': 1}))
            return o
        than = [(.775, .150, .112, 0), (.80, .154, .116, 0), (.90, .148, .112, 0), (1.02, .170, .122, .004), (1.12, .182, .118, .008),
                (1.19, .150, .098, .012), (1.23, .085, .072, .012)]
        s.thanao = ho('aokhoac', vong(than, .34), s.ao, .012)
        s.aothun = loft('aothun', [[V((x * .9, y * .86 + c * .14, z)) for x, y, z, c in ((p.x, p.y, p.z, 0) for p in v)] for v in vong(than)], s.trang)
        # nẹp kem hai bên và bo gấu sọc
        s.nep = []
        for b in (-1, 1):
            a = -PI / 2 + b * .34
            s.nep.append(ong('nep', [(rx * math.cos(a) * 1.005, cy + ry * math.sin(a) * 1.01, z) for z, rx, ry, cy in than], [.012] * len(than), s.kem, 10))
        s.bo = [ong('bo', [(rx * math.cos(a), ry * math.sin(a), z) for a in (-PI / 2 + .34 + (2 * PI - .68) * i / 40 for i in range(41))], [r] * 41, m, 10)
                for z, rx, ry, r, m in ((.778, .154, .116, .022, s.ao), (.778, .171, .134, .0045, s.kem), (.762, .168, .131, .0045, s.kem))]
        s.coao = ong('coao', [(.088 * math.cos(a), .012 + .078 * math.sin(a), 1.228) for a in (-PI / 2 + .55 + (2 * PI - 1.1) * i / 30 for i in range(31))], [.017] * 31, s.ao, 10)
        s.mong = khoi('mong', [((0, .005, .73), (.135, .10, .09))], s.jean, .01)
        s.that = ong('that', [(.138 * math.cos(a), .005 + .103 * math.sin(a), .775) for a in (i / 40 * 2 * PI for i in range(42))], [.012] * 42, vl('2E3F5C', .9, .6, 400), 8)
        s.cokho = khoi('co', [((0, .012, 1.20), (.108, .092, .07)), ((0, .006, 1.28), (.088, .082, .075)), ((0, -.014, 1.35), (.074, .072, .07)),
                             ((0, -.035, 1.42), (.074, .072, .06))], s.long_co, .009)

    def _dau(s):
        s.dau = khoi('dau', [((0, .01, .85), (.185, .165, .175)), ((0, -.02, .80), (.165, .155, .13)), ((0, -.03, .73), (.10, .11, .09)), ((0, .02, .68), (.085, .085, .08))],
                     s.long_co, .01, 10, .4)
        s.bvh = BVHTree.FromObject(s.dau, bpy.context.evaluated_depsgraph_get())
        # mảng mặt đỏ quanh mắt
        s.matna = []
        for b in (-1, 1):
            p = s._mat_da(b * .082, .875)
            s.matna.append(khoi('matna', [((p.x, p.y + .03, p.z), (.077, .032, .077))], s.do, .006))
        # mào: các múi vuốt ra sau
        mao = []
        for j, (y, z, dy, dz, r) in enumerate([(-.105, .99, -.03, .09, .044), (-.055, 1.02, -.012, .135, .055), (.01, 1.02, .03, .165, .062),
                                                (.075, .995, .075, .135, .055), (.12, .945, .10, .08, .044)]):
            lech = (-1) ** j * .026
            a = V((lech * .4, y, z - .03))
            for i in range(6):
                t = i / 5
                p = a + V((lech * 1.7 * t, dy * t * t, dz * t))
                k = r * (1 - .52 * t * t)
                mao.append((p, (k * 1.05, k * .95, k)))
        mao.append(((0, 0, .99), (.055, .14, .048)))
        s.mao = khoi('mao', mao, s.do, .007, 4, .35)
        s.yem = [khoi('yem', [((b * .032, -.135, .71 - .02 * i), (.022 + .004 * i, .018 + .002 * i, .026)) for i in range(4)] + [((b * .03, -.13, .73), (.02, .02, .03))],
                      s.do, .005) for b in (-1, 1)]

    def _mat(s):
        super()._mat()
        for e in s.mat:
            for k in ('trong', 'nguoi'):
                bpy.data.objects.remove(e[k])
            e['trong'] = vit.chom('trongmat', e['r'] * 1.012, math.radians(27), moi.vl('8A4A10', 'C07A1E', (.08, .2), 260, 0, phu=1))
            e['nguoi'] = vit.chom('nguoi', e['r'] * 1.022, math.radians(14), s.den)

    def _chi_tiet(s):
        """Đường chỉ, khuy bấm, miếng vá chữ G tự vẽ."""
        s.may_ao = []
        for b in (-1, 1):
            a = -PI / 2 + b * .46
            for i in range(20):
                z = .80 + i * .019
                rx = .152 + .03 * max(0, math.sin((z - .9) * 6))
                ry = .118
                p = V((rx * math.cos(a), ry * math.sin(a) - .006, z))
                s.may_ao.append(ong('chi', [p, p + V((0, 0, .011))], [.0017] * 2, s.chi, 5))
        for z in (.83, .91, .99, 1.07):
            a = -PI / 2 + .34
            s.may_ao.append(cau('khuy', (.011, .007, .011), s.kl, (.168 * math.cos(a), .12 * math.sin(a) - .006, z), 20))
        x, z = -.105, 1.075
        y = -.112
        s.may_ao.append(cau('va', (.042, .011, .046), s.kem, (x, y, z), 32))
        s.may_ao.append(ong('chu-g', [(x + .022 * math.cos(t), y - .012, z + .025 * math.sin(t)) for t in (math.radians(40 + 290 * i / 18) for i in range(19))] + [(x + .004, y - .012, z - .002)],
                            [.0058] * 20, s.ao, 8))

    def _mo(s):
        s.khop = V((0, -.15, .785))
        s.motren = loft('motren', s._vong_mo(1, 0, 0), s.cam)
        s.moduoi = loft('moduoi', s._vong_mo(-1, 0, 0), s.cam)
        s.luoi = khoi('luoi', [((0, -.03, 0), (.032, .04, .013)), ((0, -.065, .002), (.026, .035, .014)), ((0, -.092, 0), (.015, .02, .009))],
                      moi.vl('FF6F86', 'E84A68', (.25, .45), 40, .5, 220, .003, sss=.4, ten='luoi'), .004)
        s.hong_mieng = cau('trongmieng', (1, 1, 1), moi.vl('3A060C', '52101A', (.7, .9), 20, 0, ten='hong'), (0, 0, 0), 40)
        vit.long_mieng(s.moduoi, moi.vl('5A0E18', '7A1A24', (.6, .85), 30, 0, ten='long-mieng'), s.khop, .062, .085)
        s.mui = [cau('lomui', (.006, .01, .004), vl('8A3D05', .6), (b * .028, -.23, .84)) for b in (-1, 1)]

    def _vong_mo(s, phia, ngang, chu):
        ra = []
        k = s.khop
        for i in range(15):
            t = i / 14
            dai = (.20 if phia > 0 else .16) * (1 - .12 * chu)
            w = .09 * (1 - t ** 1.6 * .86) * (1 + .22 * ngang - .35 * chu)
            day = (.070 * (1 - t ** 1.5 * .82)) if phia > 0 else (.034 * (1 - t * .7))
            moc = -.050 * t ** 3 if phia > 0 else .006 * t          # mỏ trên khoằm xuống
            goc = .016 * math.sin(PI * min(1, t * 1.6)) * (ngang - .3)
            v = []
            for j in range(28):
                a = j / 28 * 2 * PI
                cx, sn = math.cos(a), math.sin(a)
                x = w * math.copysign(abs(cx) ** .9, cx)
                z = day * sn if sn * phia > 0 else day * .14 * sn + (0 if phia > 0 else .012 * abs(cx) ** 4)
                v.append(V((k.x + x, k.y - t * dai + .02, k.z + z + moc + goc * (abs(cx) ** 3 - .4) * (1 - t) + phia * .004)))
            ra.append(v)
        return ra

    def _tay_chan(s):
        s.tay, s.chan = [], []
        for b in (-1, 1):
            d = {'b': b}
            d['ao'] = ong('tayao', [(0, 0, i * .03) for i in range(12)], [.05] * 12, s.ao, 20)
            d['bo'] = [ong('botay', [(i * .01, 0, 0) for i in range(34)], [.008] * 34, m, 8) for m in (s.ao, s.kem, s.ao, s.kem)]
            d['canh'] = ong('canh', [(0, 0, i * .02) for i in range(4)], [.03] * 4, s.long_tay, 14)
            d['ngon'] = [ong('ngon', [(0, 0, i * .02) for i in range(6)], [.02] * 6, s.long_tay, 12) for _ in range(4)]
            d['ban'] = khoi('ban', [((0, 0, 0), (.038, .030, .038))], s.long_tay, .006)
            d['diem'] = bpy.data.objects.new('cam_P' if b < 0 else 'cam_T', None)
            bpy.context.scene.collection.objects.link(d['diem'])
            s.tay.append(d)
            f = {'b': b}
            f['ong'] = ong('ongquan', [(0, 0, i * .012) for i in range(41)], [.06] * 41, s.jean, 48)
            f['lai'] = [ong('laiquan', [(i * .01, 0, 0) for i in range(34)], [.02] * 34, s.lai, 10)]
            f['ban'] = s._giay()
            s.chan.append(f)

    def _giay(s):
        """Giày vải đỏ đế kem; gót ở gốc."""
        g = bpy.data.objects.new('giay', None)
        bpy.context.scene.collection.objects.link(g)
        do = moi.vl('B4202A', 'D0333C', (.6, .9), 20, .8, 300, .004, ban=('6E5048', .65, 25), ten='giay')
        ds = [khoi('than', [((0, .0, .062), (.062, .065, .05)), ((0, -.07, .048), (.064, .085, .038)), ((0, -.125, .042), (.056, .05, .03))], do, .006),
              khoi('de', [((0, .005, .02), (.074, .072, .022)), ((0, -.07, .02), (.078, .09, .022)), ((0, -.135, .022), (.064, .055, .024))], s.kem, .005),
              khoi('mui', [((0, -.14, .045), (.050, .040, .026))], s.kem, .004)]
        ds += [ong('day', [(-.032, y, z - .008), (0, y - .004, z + .006), (.032, y, z - .008)], [.006] * 3, s.kem, 8)
               for y, z in ((-.045, .093), (-.07, .087), (-.095, .078))]
        for o in ds:
            o.parent = g
        return g

    def _duoi_ga(s):
        """Chùm lông đuôi liềm, vồng lên rồi rủ về bên phải của gà."""
        s.duoi = bpy.data.objects.new('duoi', None)
        bpy.context.scene.collection.objects.link(s.duoi)
        mau = ['B3261E', 'D34A17', '7A1420', 'C2381A', '8E1B22', 'E0661A', '5E1024', 'A82A1C', 'D9561B']
        for i, c in enumerate(mau):
            u = i / (len(mau) - 1)
            a = V((-.02, .07, .80))
            dinh = V((-.22 - .30 * u, .16 + .10 * math.sin(3 * u), 1.40 - .50 * u))
            cuoi = V((-.40 - .22 * math.sin(2.6 * u), .22, 1.02 - .66 * u))
            pts = bez(a, a.lerp(dinh, .6) + V((.04, .05, .14)), dinh + V((-.14, .02, .08)), cuoi, 16)
            for o in long_vu(pts, .058, c, 'F0A030' if i % 2 else 'E8781C', 40 + i):
                o.parent = s.duoi

    def _nep_may(s):
        for f in s.chan:
            f['chi'] = _luoi_moi('chiquan', s.chi)
            f['tua'] = _luoi_moi('tuagau', s.lai)
        for d in s.tay:
            d['nep'] = [ong('nepao', [(i * .01, 0, 0) for i in range(9)], [.008] * 9, s.ao, 8) for _ in range(3)]

    def _nep(s, o, tam, h, truoc, bk, goc, day, lech):
        """Một nếp gấp: cung tròn ôm ống quần/tay áo, phình giữa, vuốt hai đầu."""
        u = (truoc - h * truoc.dot(h)).normalized()
        w = h.cross(u)
        pts = []
        for i in range(9):
            t = i / 8 - .5
            a = t * goc
            pts.append(tam + (u * math.cos(a) + w * math.sin(a)) * bk + h * (lech * t + .006 * math.sin(3 * PI * t)))
        doi_ong(o, pts, [day * math.sin(PI * (.06 + .88 * i / 8)) for i in range(9)])

    def _mic(s):
        s.mic = bpy.data.objects.new('mic', None)
        bpy.context.scene.collection.objects.link(s.mic)
        for o in (khoi('daumic', [((0, 0, .075), (.042, .042, .045))], vl('2B2B30', .35, .6, 500, kim=.8), .004, 2, .5),
                  ong('vanhmic', [(.032 * math.cos(a), .032 * math.sin(a), .045) for a in (i / 24 * 2 * PI for i in range(26))], [.006] * 26, vl('AEB2BA', .3, kim=1), 8),
                  ong('canmic', [(0, 0, -.075), (0, 0, -.02), (0, 0, .04)], [.015, .019, .026], vl('1C1C20', .4), 16)):
            o.parent = s.mic
        s.daymic = ong('daymic', [(i * .02, 0, 0) for i in range(40)], [.008] * 40, vl('141416', .5), 8)

    def long(s, muc):
        if muc == s._muc:
            return
        s._muc = muc
        for m, ds in s.to.items():
            for f in ds:
                f.o.hide_render = f.o.hide_viewport = m != muc
        if not muc or muc in s.to:
            return
        k, day = {.5: (.35, 1.7), 1: (.8, 1.1), 2: (2.4, .6)}[muc]

        def mat_loc(p):
            if any((p - e['c']).length < .09 for e in s.mat) or (p.y < -.09 and abs(p.x) < .095 and p.z < .85):
                return 0
            return .5 if p.y < 0 else 1.3
        ds = [moi.To(s.cokho, int(9000 * k), .06, (0, .12, -1), None, 3, 'E8A23C', 'FFF0C4', .00115 * day, .3),
              moi.To(s.dau, int(14000 * k), .02, (0, .7, -.6), mat_loc, 4, 'F0CE88', 'FFF4D4', .00075 * day, .4)]
        for i, d in enumerate(s.tay):
            ds.append(moi.To(d['ban'], int(1200 * k), .016, (0, 0, -1), None, 6 + i, 'C85217', 'FF9A3C', .0008 * day))
        ds.append(moi.To(s.thanao, int(7000 * k), .006, (0, 0, -1), None, 20, '6E1228', 'A8304E', .00045 * day, .9))
        s.to[muc] = ds

    def dat(s, khung, goc=(0, 0, 0, 0), hong=(0, 0, 0), bung=(0, 0, 0), nguc=(0, 0, 0), co=(0, 0, 0), dau=(0, 0, 0), nen=1.,
            tayT=(.215, -.20, 1.34), tayP=(-.20, -.13, .91), chanT=(.13, -.01, 0), chanP=(-.13, .01, 0),
            bantayT=.9, bantayP=.7, nhin=(0, 0), miT=.3, miP=.3, mayT=0., mayP=0., nghieng=0., mieng=(0, 0, 0), ma=0.,
            goT=0., goP=0., xoay_chanT=18., xoay_chanP=-18., duoi=(0, 0), mic=True, day=0.,
            nga=(0, 0), vuon=1., xoe=.25, cai=False, vuong=False, van=None, mao=0.):
        """Như Vit.dat. mic=False thì giấu mic; day: độ búng dây mic, -1..1."""
        vit.thao(s)
        G = T(*goc[:3]) @ Q((0, 0, goc[3])) @ T(0, 0, .9) @ Q((nga[0], nga[1], 0)) @ T(0, 0, -.9)

        def khop(cha, p, a):
            return cha @ T(*p) @ Q(a) @ T(*(-V(p)))
        H = khop(G, (0, 0, .73), hong)
        B = khop(H, (0, 0, .88), bung)
        N = khop(B, (0, 0, 1.03), nguc)
        C = khop(N, (0, 0, 1.22), co)
        D = khop(C, (0, -.03, 1.45), (dau[0], dau[1] + nghieng, dau[2]))
        s.M = {'goc': G, 'hong': H, 'bung': B, 'nguc': N, 'co': C, 'dau': D, 'lung': N @ T(0, .14, 1.05), 'dinh': D @ T(0, 0, 1.76)}
        DD = D @ T(*s.CHO_DAU) @ M.Scale(s.CO_DAU, 4) @ T(0, 0, -.825)
        s.mong.matrix_world = s.that.matrix_world = H
        for o in [s.thanao, s.aothun, *s.nep, *s.bo]:
            o.matrix_world = B
        s.coao.matrix_world = N
        for o in s.may_ao:
            o.matrix_world = B
        s.cokho.matrix_world = C
        for o in [s.dau, *s.matna, *s.yem]:
            o.matrix_world = DD
        s.mao.matrix_world = DD @ T(0, 0, .99) @ Q((mao * .5, mao, 0)) @ T(0, 0, -.99)      # mao: độ nghiêng (độ)
        s.duoi.matrix_world = H @ T(0, .07, .80) @ Q((duoi[0], 0, duoi[1])) @ T(0, -.07, -.80)
        s._mat_dat(DD, nhin, miT, miP, mayT, mayP, ma)
        mo = min(1, mieng[0])
        s._mo_dat(DD, (mo * 1.45, mieng[1], mieng[2]))          # hàm dưới xoay tới gần 50 độ
        k = s.khop
        h = .004 + .048 * mo
        zc = k.z - h * .9
        mat = s.bvh.ray_cast(V((0, -1, zc)), Y)[0]
        y = min(mat.y if mat else k.y, k.y) - .002
        s.hong_mieng.matrix_world = DD @ T(0, y + .012, zc) @ M.Diagonal((.046 * (1 + .2 * mieng[1] - .4 * mieng[2]), .022, h, 1))
        s.hong_mieng.hide_render = mo < .1
        s.luoi.hide_render = mo < .4

        goc_R = G.to_3x3().normalized()
        cam = {}
        for d, dich, nam in zip(s.tay, (tayP, tayT), (bantayP, bantayT)):
            b = d['b']
            vai = N @ V((b * .155, .012, 1.125))
            khuyu, co_tay = ik(vai, G @ V(dich), s.CANH * vuon, s.CANG * vuon, goc_R @ V((b, .35, -.5)))
            h = (co_tay - khuyu).normalized()
            cua = co_tay - h * .025
            doi_ong(d['ao'], [vai.lerp(khuyu, t) for t in (-.06, .12, .3, .5, .7, .88)] + cong(khuyu, khuyu.lerp(cua, .25), khuyu.lerp(cua, .5), 2)[1:] +
                    [khuyu.lerp(cua, t) for t in (.65, .8, .92, 1)], [.064, .062, .058, .054, .052, .052, .052, .050, .048, .046, .043, .040])
            tr = (cua - khuyu).normalized()
            gap = ((vai - khuyu).normalized() + tr).normalized() + V((0, -.35, 0))
            for j, (o, l) in enumerate(zip(d['nep'], (-.035, .0, .038))):
                tam = khuyu + (tr if l > 0 else (khuyu - vai).normalized()) * l
                s._nep(o, tam, tr, gap, .050, 3.4 - .5 * j, .0085, (.035, -.03, .025)[j])
            u = h.orthogonal().normalized()
            w = h.cross(u)
            for j, o in enumerate(d['bo']):
                doi_ong(o, [cua + h * (j * .011 - .022) + (u * math.cos(a) + w * math.sin(a)) * .038 for a in (i / 31 * 2 * PI for i in range(34))], [.0065] * 34)
            doi_ong(d['canh'], [cua - h * .02, cua, co_tay, co_tay + h * .02], [.028, .030, .030, .028])
            d['huong'] = h
            d['ban'].matrix_world = T(*(co_tay + h * .02))
            trong = goc_R @ V((-b, -.5, .1))
            trong = (trong - h * trong.dot(h)).normalized()
            canh = h.cross(trong).normalized()
            for i, o in enumerate(d['ngon']):
                if i == 3:
                    g0 = co_tay + h * .012 + canh * b * -.03 + trong * .012
                    h0, L = (h * .5 + canh * b * -.8 + trong * .3).normalized(), .06
                else:
                    g0 = co_tay + h * .04 + canh * (i - 1) * .025
                    h0, L = (h + canh * (i - 1) * xoe).normalized(), .095 - abs(i - 1) * .008
                cong_ = nam
                if cai and b > 0 and i == 3:          # giơ ngón cái
                    h0, L, cong_ = (goc_R @ V((0, -.15, 1))).normalized(), .12, 0
                p, hh, pts = g0.copy(), h0.copy(), [g0]
                for j in range(5):
                    hh = (hh + trong * cong_ * .72).normalized()
                    p = p + hh * L / 5
                    pts.append(p)
                doi_ong(o, pts, [.019, .019, .018, .016, .013, .009])
            cam[b] = co_tay + h * .045 + trong * .032
            d['diem'].matrix_world = T(*cam[b])
            s.M['bantayP' if b < 0 else 'bantayT'] = d['diem'].matrix_world.copy()

        for f, dich, go, xo in zip(s.chan, (chanP, chanT), (goP, goT), (xoay_chanP, xoay_chanT)):
            b = f['b']
            ben = H @ V((b * .075, .005, .73))
            F = G @ T(*dich) @ Q((0, 0, xo)) @ Q((-go, 0, 0))
            co_chan = F @ V((0, .0, .10))
            goi, that = ik(ben, co_chan, s.DUI, s.ONG, G.to_3x3() @ V((b * .1, -1, 0)))
            duong = [ben.lerp(goi, i / 4) for i in range(4)] + cong(ben.lerp(goi, .84), goi, goi.lerp(that, .16), 2) + [goi.lerp(that, t) for t in (.36, .57, .78, 1)]
            ong_quan(f['ong'], duong, [.084, .088, .084, .082, .087, .087, .096, .100, .114, .110, .115], ben, goi, that, G.to_3x3() @ V((b * .1, -1, 0)), 3 + b)
            h = (that - goi).normalized()
            u = h.orthogonal().normalized()
            w = h.cross(u)
            bk = [.084, .088, .084, .082, .087, .087, .096, .100, .114, .110, .115]
            truoc = G.to_3x3() @ V((b * .1, -1, 0))
            d1, d2 = (goi - ben).normalized(), (that - goi).normalized()
            chi = []
            for goc_chi in (-1.45 * b, -.12, .12, PI):              # sườn ngoài, hai ly trước, đường sau
                pts = []
                for j, p in enumerate(duong):
                    hh = (duong[min(j + 1, 10)] - duong[max(j - 1, 0)]).normalized()
                    uu = (truoc - hh * truoc.dot(hh)).normalized()
                    ww = hh.cross(uu)
                    pts.append(p + (uu * math.cos(goc_chi) + ww * math.sin(goc_chi)) * (bk[j] + .0035))
                chi.append(pts)
            uu = (truoc - d2 * truoc.dot(d2)).normalized()
            ww = d2.cross(uu)
            vong = lambda l, r_: [that - d2 * l + (uu * math.cos(a) + ww * math.sin(a)) * r_ for a in (i / 40 * 2 * PI for i in range(41))]
            chi.append(vong(.030, .122))
            net(f['chi'], chi, .022, .014, .0028, lambda p, a_=ben, c_=that: p - (a_ + c_) / 2)
            r_ = random.Random(7 + b)
            Vs, Fs = [], []
            for i in range(130):
                a = r_.uniform(0, 2 * PI)
                ra = uu * math.cos(a) + ww * math.sin(a)
                p = that - d2 * .004 + ra * .112
                _dai(Vs, Fs, p, p + d2 * r_.uniform(.008, .032) + ra * r_.uniform(0, .014), .0016, ra)
            f['tua'].data.clear_geometry()
            f['tua'].data.from_pydata(Vs, [], Fs)
            doi_ong(f['lai'][0], [that - h * .006 + (u * math.cos(a) + w * math.sin(a)) * .104 for a in (i / 31 * 2 * PI for i in range(34))], [.022] * 34)
            f['ban'].matrix_world = F if (that - co_chan).length < 1e-3 else T(*(that - co_chan)) @ F

        # mic ở tay trái (bên +X), đầu mic chĩa về mỏ; dây vòng xuống qua tay kia
        mo = DD @ V((0, -.24, .77))
        huong = (mo - cam[1]).normalized()
        s.mic.matrix_world = T(*cam[1]) @ huong.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        for o in [s.mic, s.daymic, *s.mic.children]:
            o.hide_render = o.hide_viewport = not mic
        a, p = cam[1] - huong * .08, cam[-1]
        ra = G.to_3x3() @ V((day * .12, -.10, 0))
        d1 = bez(a, a - huong * .22, p + G.to_3x3() @ V((.20, -.05, .22)) + ra, p, 20)
        d2 = bez(p, p + G.to_3x3() @ V((-.10, -.02, -.20)), G @ V((-.30 + day * .06, -.12, .30)), G @ V((-.04, .06, .55)), 19)[1:]
        if vuong:                    # dây quấn hai vòng quanh cổ chân trái rồi kéo căng ra sau
            f = s.chan[1]
            co_chan = f['ban'].matrix_world @ V((0, -.01, .16))
            vong = [co_chan + V((.10 * math.cos(t), .10 * math.sin(t), -.05 + .10 * i / 23)) for i, t in enumerate(i / 23 * 4 * PI for i in range(24))]
            dau_ = bez(a, a + V((.15, -.25, -.2)), vong[0] + V((.25, -.2, .1)), vong[0], 7)
            cuoi = bez(vong[-1], vong[-1] + V((-.2, .1, 0)), V((-.7, .2, .03)), V((-1.1, .35, .02)), 8)[1:]
            d1, d2 = dau_ + vong, cuoi
            doi_ong(s.daymic, (d1 + d2)[:40], [.0085] * 40)
        else:
            doi_ong(s.daymic, d1 + d2, [.0075] * 40)
        if van is not None:
            if s.van is None:
                s.van = moi.VAN.dung()
            s.van.matrix_world = van
        for f in s.to.get(s._muc, []):
            f.o.matrix_world = f.da.matrix_world
        vit.neo(s, goc, nen)


def dung():
    vit._VL.clear()
    moi._VL.clear()
    truoc = set(bpy.data.objects)
    s = Ga()
    s._cua_toi = [o for o in bpy.data.objects if o not in truoc and o.parent is None]
    s._neo = None
    return s


def _van(x, y, z, q, ty=.085):
    return T(x, y, z) @ Q(q) @ M.Scale(ty, 4)


# bốn dáng của tập 2
DANG = {
    # giật ván giơ cao: "coi anh nè"
    'coi-anh-ne': dict(goc=(0, 0, 0, -10), nga=(-8, 4), nen=1.08, hong=(0, 12, 0), nguc=(-10, -12, 8), co=(8, 0, 0), dau=(-14, 14, -20), xoe=.6, vuon=1.2,
                       tayP=(-.40, -.12, 1.62), tayT=(.10, -.30, 1.02), bantayP=.85, bantayT=.75, chanT=(.22, -.12, 0), chanP=(-.20, .05, 0),
                       mic=False, miT=.35, miP=.1, mayT=-.6, mayP=.7, mieng=(.9, 1., 0), ma=.3, van=_van(-.46, -.14, 1.72, (12, -22, 0))),
    'te-soai': dict(goc=(-.05, .0, -.62, 58), nga=(-80, 6), hong=(0, 10, 0), dau=(30, -14, 10), xoe=.8, vuon=1.15,
                    tayT=(.55, -.05, 1.32), tayP=(-.50, -.20, .90), bantayT=0, bantayP=0, chanT=(.30, -.42, .42), chanP=(-.12, -.20, .12),
                    goT=30, goP=10, mic=False, miT=1, miP=.85, mayT=.8, mayP=.8, mieng=(.85, -.1, 0), duoi=(30, 0), van=_van(.75, -.35, .06, (0, 0, 40))),
    'vuong-day': dict(goc=(0, 0, .02, -30), nga=(20, -10), nen=1.12, hong=(-10, 14, 10), nguc=(12, -14, -12), co=(10, 0, 0), dau=(-24, 16, 8), xoe=.85, vuon=1.3,
                      tayT=(.44, -.30, 1.45), tayP=(-.52, .02, 1.28), bantayT=.6, bantayP=0, chanT=(.34, .34, .34), chanP=(-.10, -.18, 0),
                      goT=-30, vuong=True, miT=0, miP=0, mayT=1, mayP=1, mieng=(1., -.1, .2), duoi=(22, 16)),
    'khong-sao': dict(goc=(0, 0, 0, 14), hong=(0, -10, 0), nguc=(-6, 9, -6), dau=(-6, -12, -22), xoe=.2, cai=True, mic=False,
                      tayT=(.30, -.34, 1.16), tayP=(-.24, .02, .90), bantayT=1., bantayP=.3, chanT=(.20, -.08, 0), chanP=(-.14, .02, 0),
                      miT=.55, miP=.15, mayT=.6, mayP=-.3, nhin=(-.3, 0), mieng=(.6, .9, 0), ma=.5),
}


def dung_khong(t):
    """Đứng không: búng dây mic ra nhịp (2 nhịp/giây)."""
    nhip = max(0, math.sin(t * 4 * PI)) ** .5
    chop = max(0, 1 - abs((t % 2) - 1.3) / .08)
    return dict(goc=(0, 0, 0, 8), hong=(0, 4, 0), nguc=(-4, -3, 0), dau=(-9 + 3 * nhip, -7, -38), day=nhip,
                tayP=(-.21, -.14, .91 + .03 * nhip), chanT=(.17, -.03, 0), chanP=(-.12, .02, 0), miT=.42 + .58 * chop, miP=.42 + .58 * chop,
                mayT=.5, mayP=-.2, nhin=(-.4, 0), mieng=(.75, .7, 0), ma=.2)


def _tre(ham, pha, cung=.22):
    """Giá trị lò xo của một nhịp tuần hoàn tại pha (0..1): chạy trước 3 vòng cho ổn định."""
    N = 16
    ra = lo_xo([ham(2 * PI * i / N) for i in range(4 * N)], cung, .70)
    return ra[3 * N + int(round(pha * N)) % N]


def di_bo(pha):
    """Đi khệnh khạng, đầu gà thụt thò."""
    w = pha * 2 * PI
    d = dict(goc=(0, 0, .025 * abs(math.cos(w)) - .015, 0), hong=(0, 5 * math.sin(w), 8 * math.sin(w)), nguc=(-3, -4 * math.sin(w), -10 * math.sin(w)),
             co=(9 * math.sin(2 * w), 0, 0), dau=(-9 * math.sin(2 * w), 0, 4 * math.sin(w)), mic=False,
             duoi=(_tre(lambda q: 6 * math.sin(2 * q), pha), _tre(lambda q: -10 * math.sin(q), pha)), mao=_tre(lambda q: 7 * math.sin(2 * q), pha, .4))
    for ten, b, p in (('T', 1, w), ('P', -1, w + PI)):
        nhac = max(0, math.cos(p))
        d['chan' + ten] = (b * .10, -.20 * math.sin(p), .13 * nhac)
        d['go' + ten] = -18 * nhac * math.sin(p)
        d['tay' + ten] = (b * .27, .18 * math.sin(p), .87 + .05 * max(0, -math.sin(p)))
        d['bantay' + ten] = .4
    return d


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('ra', help='ảnh, hoặc thư mục khi dùng --bang')
    ap.add_argument('--bang', choices=['mat', 'mieng', 'di', 'khong', 'dang'])
    ap.add_argument('--long', type=float, default=1)
    ap.add_argument('--mau', type=int, default=20)
    ap.add_argument('--ti', type=float, default=1.)
    a = ap.parse_args()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    t0 = time.time()
    ga = dung()
    ga.long(a.long)
    print('DUNG %.1fs' % (time.time() - t0))
    can = dict(w=360, h=360, may=(-.1, -2.3, 1.62), nhin=(0, -.08, 1.555), goc_may=14.5)
    than = dict(w=360, h=640, may=(-.5, -4.7, 1.45), nhin=(-.12, 0, .93), goc_may=26)
    mat_bang = dict(mic=False, tayT=(.27, 0, .87), tayP=(-.27, 0, .87))
    if not a.bang:
        ds = [(a.ra, dung_khong(.1), dict(than, w=720, h=1280))]
    elif a.bang == 'mat':
        ds = [('%s/%s.png' % (a.ra, k), dict(mat_bang, **v), can) for k, v in MAT.items()]
    elif a.bang == 'mieng':
        ds = [('%s/%s.png' % (a.ra, k), dict(mat_bang, mieng=v, miT=.25, miP=.25), can) for k, v in MIENG.items()]
    elif a.bang == 'dang':
        ds = [('%s/%s.png' % (a.ra, k), dict(v), dict(w=720, h=1280, may=(-.3, -5.6, 1.7), nhin=(-.05, 0, .95), goc_may=25)) for k, v in DANG.items()]
    elif a.bang == 'di':
        ds = [('%s/di%d.png' % (a.ra, i), dict(di_bo(i / 8), goc=di_bo(i / 8)['goc'][:3] + (-35,)), than) for i in range(8)]
    else:
        ds = [('%s/khong%d.png' % (a.ra, i), dung_khong(i / 16), than) for i in range(8)]
    for i, (f, dang, may) in enumerate(ds):
        t1 = time.time()
        ga.dat(i, **dang)
        vit.phong_chup(f, mau=a.mau, ti=a.ti, **may)
        print('KHUNG %d %.1fs' % (i, time.time() - t1))
