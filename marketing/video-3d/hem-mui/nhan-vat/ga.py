# Gà Cồ. Cùng bộ điều khiển với vit.py (dat, long). Thử: python ga.py anh.png [--long 1] [--mau 40]
# Đầu dựng cùng hệ tọa độ với Vịt (tâm (0,0,.825)) rồi thu nhỏ đặt lên cổ, nên mắt, mí, mày, miệng dùng chung mã.
import bpy, math, sys, time
from mathutils import Vector as V, Matrix as M
from mathutils.bvhtree import BVHTree
import goc as vit
from goc import (PI, X, Y, Z, T, Q, vl, vat, khoi, cau, ong, loft, doi_ong, cong, ik, phu_long, _nuong, MIENG, MAT)


def bez(a, b, c, d, n):
    return [a * (1 - t) ** 3 + b * 3 * t * (1 - t) ** 2 + c * 3 * t * t * (1 - t) + d * t ** 3 for t in (i / n for i in range(n + 1))]


class Ga(vit.Vit):
    DUI, ONG = .345, .345
    CANH, CANG = .25, .23
    CO_DAU = .9                    # cỡ đầu so với đầu dựng gốc
    CHO_DAU = V((0, -.05, 1.575))  # tâm đầu trong hệ thân

    def __init__(s):
        s.vang = vl('F6B21B', .55, .2, 120, sss=.2)        # mỏ, chân
        s.cam = vl('F2A516', .4, .2, 90, sss=.2)
        s.long_co = vl('F1D9A6', .7, .2, 90, sss=.2, nhung=.3)
        s.long_tay = vl('D9601C', .7, .2, 90, sss=.2, nhung=.3)
        s.do = vl('C81E1E', .55, .25, 80, sss=.25)
        s.mi = vl('D8452A', .55, .2, 100, sss=.2)
        s.ao = vl('7C1730', .85, .5, 260, nhung=.25)
        s.kem = vl('EDE3CF', .85, .4, 260)
        s.trang = vl('F1EEE8', .85, .35, 280)
        s.jean = vl('3F5578', .9, .7, 420, nhung=.2)
        s.lai = vl('7E93B0', .9, .7, 420)
        s.den = vl('17130F', .45)
        s._than()
        s._dau()
        s._mat()
        s._mo()
        s._tay_chan()
        s._duoi_ga()
        s._mic()
        s._muc = None
        s._long = {}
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
        s.cokho = khoi('co', [((0, .012, 1.20), (.085, .075, .07)), ((0, .006, 1.29), (.068, .064, .08)), ((0, -.015, 1.37), (.060, .060, .08)),
                             ((0, -.035, 1.45), (.064, .062, .07))], s.long_co, .009)

    def _dau(s):
        s.dau = khoi('dau', [((0, .01, .85), (.185, .165, .175)), ((0, -.02, .80), (.165, .155, .13)), ((0, -.03, .73), (.10, .11, .09)), ((0, .02, .68), (.085, .085, .08))],
                     s.long_co, .01, 10, .4)
        s.bvh = BVHTree.FromObject(s.dau, bpy.context.evaluated_depsgraph_get())
        # mảng mặt đỏ quanh mắt
        s.matna = []
        for b in (-1, 1):
            p = s._mat_da(b * .082, .875)
            s.matna.append(khoi('matna', [((p.x, p.y + .03, p.z), (.085, .035, .085))], s.do, .006))
        # mào: các múi vuốt ra sau
        mao = []
        for y, z, dy, dz, r in [(-.105, .99, -.03, .09, .040), (-.055, 1.02, -.012, .14, .050), (.01, 1.02, .03, .17, .056), (.075, .995, .075, .14, .050), (.12, .945, .10, .08, .040)]:
            a = V((0, y, z - .03))
            for i in range(6):
                t = i / 5
                p = a + V((0, dy * t * t, dz * t))
                k = r * (1 - .6 * t * t)
                mao.append((p, (k * .7, k * .95, k)))
        mao.append(((0, 0, .99), (.035, .14, .045)))
        s.mao = khoi('mao', mao, s.do, .007, 4, .35)
        s.yem = [khoi('yem', [((b * .032, -.135, .71 - .02 * i), (.022 + .004 * i, .018 + .002 * i, .026)) for i in range(4)] + [((b * .03, -.13, .73), (.02, .02, .03))],
                      s.do, .005) for b in (-1, 1)]

    def _mo(s):
        s.khop = V((0, -.15, .785))
        s.motren = loft('motren', s._vong_mo(1, 0, 0), s.cam)
        s.moduoi = loft('moduoi', s._vong_mo(-1, 0, 0), s.cam)
        s.luoi = khoi('luoi', [((0, -.045, -.012), (.028, .045, .01))], vl('D4525A', .4, sss=.3), .005)
        s.hong_mieng = cau('trongmieng', (.055, .035, .028), vl('4A0E14', .7), (0, -.15, .768))
        s.mui = [cau('lomui', (.006, .01, .004), vl('8A3D05', .6), (b * .028, -.23, .84)) for b in (-1, 1)]

    def _vong_mo(s, phia, ngang, chu):
        ra = []
        k = s.khop
        for i in range(15):
            t = i / 14
            dai = (.21 if phia > 0 else .15) * (1 - .12 * chu)
            w = .09 * (1 - t ** 1.6 * .86) * (1 + .22 * ngang - .35 * chu)
            day = (.070 * (1 - t ** 1.5 * .82)) if phia > 0 else (.034 * (1 - t * .7))
            moc = -.050 * t ** 3 if phia > 0 else .006 * t          # mỏ trên khoằm xuống
            goc = .016 * math.sin(PI * min(1, t * 1.6)) * (ngang - .3)
            v = []
            for j in range(28):
                a = j / 28 * 2 * PI
                cx, sn = math.cos(a), math.sin(a)
                x = w * math.copysign(abs(cx) ** .9, cx)
                z = day * sn if sn * phia > 0 else day * .14 * sn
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
            f['ong'] = ong('ongquan', [(0, 0, i * .05) for i in range(11)], [.06] * 11, s.jean, 24)
            f['lai'] = [ong('laiquan', [(i * .01, 0, 0) for i in range(34)], [.02] * 34, s.lai, 10)]
            f['ban'] = s._giay()
            s.chan.append(f)

    def _giay(s):
        """Giày vải đỏ đế kem; gót ở gốc."""
        g = bpy.data.objects.new('giay', None)
        bpy.context.scene.collection.objects.link(g)
        do = vl('B4202A', .7, .35, 240)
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
            vg = []
            for j, p in enumerate(pts):
                t = j / 16
                d = (pts[min(j + 1, 16)] - pts[max(j - 1, 0)]).normalized()
                n = d.cross(Y).normalized()
                w = .045 * math.sin(PI * (.1 + .88 * t)) ** .8 + .003
                q = Y * (.008 * (1 - t) + .002)
                vg.append([p + n * w * math.cos(k / 10 * 2 * PI) + q * math.sin(k / 10 * 2 * PI) + Y * (.012 * math.cos(k / 10 * 2 * PI) ** 2) for k in range(10)])
            o = loft('longduoi', vg, vl(c, .5, .2, 60, nhung=.3, phu=.15))
            o.parent = s.duoi
            song = ong('song', [p - Y * .012 for p in pts[:15]], [.0035] * 15, vl('F0A030', .5), 6)
            song.parent = s.duoi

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
        if muc and muc not in s._long:
            k, co = (1, 1) if muc == 1 else (2.2, .72)

            def chua(p):
                if any((p - e['c']).length < .115 for e in s.mat):
                    return False
                return not (p.y < -.09 and abs(p.x) < .09 and p.z < .84)
            ds = phu_long(s.cokho, int(420 * k), .075 * co, (0, .15, -1), hat=3, mau=('F1D9A6', 'EBC67E', 'E8A94A'))
            ds += phu_long(s.dau, int(380 * k), .045 * co, (0, .7, -.6), lambda p: .55 if p.y < 0 else 1.2, chua, 4, ('F3DFB2', 'EFD39A', 'EBC67E'))
            for i, d in enumerate(s.tay):
                ds += phu_long(d['ban'], int(40 * k), .034 * co, (0, 0, -1), hat=6 + i, mau=('D9601C', 'E0701F', 'C85217'))
            s._long[muc] = ds
        for m, ds in s._long.items():
            for o in ds:
                o.hide_render = o.hide_viewport = m != muc

    def dat(s, khung, goc=(0, 0, 0, 0), hong=(0, 0, 0), bung=(0, 0, 0), nguc=(0, 0, 0), co=(0, 0, 0), dau=(0, 0, 0), nen=1.,
            tayT=(.215, -.20, 1.34), tayP=(-.20, -.13, .91), chanT=(.13, -.01, 0), chanP=(-.13, .01, 0),
            bantayT=.9, bantayP=.7, nhin=(0, 0), miT=.3, miP=.3, mayT=0., mayP=0., nghieng=0., mieng=(0, 0, 0), ma=0.,
            goT=0., goP=0., xoay_chanT=18., xoay_chanP=-18., duoi=(0, 0), mic=True, day=0.):
        """Như Vit.dat. mic=False thì giấu mic; day: độ búng dây mic, -1..1."""
        G = T(*goc[:3]) @ Q((0, 0, goc[3])) @ M.Diagonal((nen ** -.5, nen ** -.5, nen, 1))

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
        s.cokho.matrix_world = C
        for o in [s.dau, s.mao, *s.matna, *s.yem]:
            o.matrix_world = DD
        s.duoi.matrix_world = H @ T(0, .07, .80) @ Q((duoi[0], 0, duoi[1])) @ T(0, -.07, -.80)
        s._mat_dat(DD, nhin, miT, miP, mayT, mayP, ma)
        s._mo_dat(DD, (mieng[0] * 1.35, mieng[1], mieng[2]))          # mỏ gà ngắn nên há rộng hơn

        goc_R = G.to_3x3().normalized()
        cam = {}
        for d, dich, nam in zip(s.tay, (tayP, tayT), (bantayP, bantayT)):
            b = d['b']
            vai = N @ V((b * .155, .012, 1.125))
            khuyu, co_tay = ik(vai, G @ V(dich), s.CANH, s.CANG, goc_R @ V((b, .35, -.5)))
            h = (co_tay - khuyu).normalized()
            cua = co_tay - h * .025
            doi_ong(d['ao'], [vai.lerp(khuyu, t) for t in (-.06, .12, .3, .5, .7, .88)] + cong(khuyu, khuyu.lerp(cua, .25), khuyu.lerp(cua, .5), 2)[1:] +
                    [khuyu.lerp(cua, t) for t in (.65, .8, .92, 1)], [.064, .062, .058, .054, .052, .052, .052, .050, .048, .046, .043, .040])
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
                    h0, L = (h + canh * (i - 1) * .25).normalized(), .095 - abs(i - 1) * .008
                p, hh, pts = g0.copy(), h0.copy(), [g0]
                for j in range(5):
                    hh = (hh + trong * nam * .72).normalized()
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
            duong = [ben.lerp(goi, i / 4) for i in range(5)] + [goi.lerp(that, i / 6) for i in range(1, 7)]
            doi_ong(f['ong'], duong, [.084, .086, .084, .082, .084, .090, .096, .104, .112, .116, .112])
            h = (that - goi).normalized()
            u = h.orthogonal().normalized()
            w = h.cross(u)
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
        doi_ong(s.daymic, d1 + d2, [.0075] * 40)


def dung():
    vit._VL.clear()
    return Ga()


def dung_khong(t):
    """Đứng không: búng dây mic ra nhịp (2 nhịp/giây)."""
    nhip = max(0, math.sin(t * 4 * PI)) ** .5
    chop = max(0, 1 - abs((t % 2) - 1.3) / .08)
    return dict(goc=(0, 0, 0, 8), hong=(0, 4, 0), nguc=(-4, -3, 0), dau=(-9 + 3 * nhip, -7, -38), day=nhip,
                tayP=(-.21, -.14, .91 + .03 * nhip), chanT=(.17, -.03, 0), chanP=(-.12, .02, 0), miT=.42 + .58 * chop, miP=.42 + .58 * chop,
                mayT=.5, mayP=-.2, nhin=(-.4, 0), mieng=(.75, .7, 0), ma=.2)


def di_bo(pha):
    """Đi khệnh khạng, đầu gà thụt thò."""
    w = pha * 2 * PI
    d = dict(goc=(0, 0, .025 * abs(math.cos(w)) - .015, 0), hong=(0, 5 * math.sin(w), 8 * math.sin(w)), nguc=(-3, -4 * math.sin(w), -10 * math.sin(w)),
             co=(9 * math.sin(2 * w), 0, 0), dau=(-9 * math.sin(2 * w), 0, 4 * math.sin(w)), duoi=(5 * math.sin(2 * w), -9 * math.sin(w)), mic=False)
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
    ap.add_argument('--bang', choices=['mat', 'mieng', 'di', 'khong'])
    ap.add_argument('--long', type=int, default=1)
    ap.add_argument('--mau', type=int, default=40)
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
    elif a.bang == 'di':
        ds = [('%s/di%d.png' % (a.ra, i), dict(di_bo(i / 8), goc=di_bo(i / 8)['goc'][:3] + (-35,)), than) for i in range(8)]
    else:
        ds = [('%s/khong%d.png' % (a.ra, i), dung_khong(i / 16), than) for i in range(8)]
    for i, (f, dang, may) in enumerate(ds):
        t1 = time.time()
        ga.dat(i, **dang)
        vit.phong_chup(f, mau=a.mau, ti=a.ti, **may)
        print('KHUNG %d %.1fs' % (i, time.time() - t1))
