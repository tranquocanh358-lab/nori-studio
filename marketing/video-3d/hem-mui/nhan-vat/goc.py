# Phần chung (đời đầu của Vịt): mắt, mí, mày, phòng chụp. ga.py và vit.py cùng dùng. pip install bpy==5.3.1
# Thử: python vit.py anh.png [--long 1] [--mau 48] [--ti 1]
# Mặt hướng -Y, Z lên, đơn vị mét, chân đứng ở z=0. Đích của tay chân tính trong hệ của `goc`.
import bpy, bmesh, math, random, sys, time
from mathutils import Vector as V, Matrix as M, Euler
from mathutils.bvhtree import BVHTree

PI = math.pi
X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)


_VL = {}


def vl(mau, nham=.6, san=0, tl=60, **k):
    """Vật liệu; san = độ sần (vải, da, nhựa)."""
    khoa = (mau, nham, san, tl, tuple(sorted(k.items())))
    if khoa in _VL:
        return _VL[khoa]
    m = bpy.data.materials.new(mau)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(mau), 1)
    b.inputs['Roughness'].default_value = nham
    ten = {'kim': 'Metallic', 'sss': 'Subsurface Weight', 'phu': 'Coat Weight', 'nhung': 'Sheen Weight'}
    for a, v in k.items():
        b.inputs[ten[a]].default_value = v
    if k.get('sss'):
        b.inputs['Subsurface Scale'].default_value = .02
    if san:
        tc = nt.nodes.new('ShaderNodeTexCoord')
        n = nt.nodes.new('ShaderNodeTexNoise')
        n.inputs['Scale'].default_value = tl
        u = nt.nodes.new('ShaderNodeBump')
        u.inputs['Strength'].default_value = san
        u.inputs['Distance'].default_value = .01
        nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
        nt.links.new(n.outputs[0], u.inputs['Height'])
        nt.links.new(u.outputs[0], b.inputs['Normal'])
    _VL[khoa] = m
    return m


def vat(ten, bm, m, min_=True):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(ten)
    bm.to_mesh(me)
    bm.free()
    if min_:
        for p in me.polygons:
            p.use_smooth = True
    me.materials.append(m)
    o = bpy.data.objects.new(ten, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def _nuong(o, *mods):
    """Áp modifier một lần, để lúc diễn không phải tính lại."""
    for loai, k in mods:
        md = o.modifiers.new(loai, loai)
        for a, v in k.items():
            setattr(md, a, v)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear()
    o.data = me
    return o


def khoi(ten, ds, m, voxel=.012, muot=6, giam=.35):
    """Khối liền từ nhiều elip (tâm, bán kính)."""
    bm = bmesh.new()
    for c, r in ds:
        bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1,
                                   matrix=M.Translation(c) @ M.Diagonal((*r, 1)))
    o = vat(ten, bm, m)
    _nuong(o, ('REMESH', {'mode': 'VOXEL', 'voxel_size': voxel}),
           ('SMOOTH', {'iterations': muot, 'factor': .8}), ('DECIMATE', {'ratio': giam}))
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def cau(ten, r, m, c=(0, 0, 0), seg=32):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1,
                              matrix=M.Translation(c) @ M.Diagonal((*r, 1)))
    return vat(ten, bm, m)


def chom(ten, r, goc, m, seg=40):
    """Chỏm cầu quanh trục +Z, nửa góc mở `goc` (mí mắt, tròng, nón)."""
    bm = bmesh.new()
    vong = [[bm.verts.new((0, 0, r))]]
    for i in range(1, 13):
        a = goc * i / 12
        vong.append([bm.verts.new((r * math.sin(a) * math.cos(t), r * math.sin(a) * math.sin(t), r * math.cos(a)))
                     for t in (j / seg * 2 * PI for j in range(seg))])
    for j in range(seg):
        bm.faces.new([vong[0][0], vong[1][j], vong[1][(j + 1) % seg]])
    for A, B in zip(vong[1:], vong[2:]):
        for j in range(seg):
            bm.faces.new([A[j], B[j], B[(j + 1) % seg], A[(j + 1) % seg]])
    return vat(ten, bm, m)


def loft(ten, vong, m, dau=True, cuoi=True):
    bm = bmesh.new()
    R = [[bm.verts.new(p) for p in v] for v in vong]
    n = len(R[0])
    for A, B in zip(R, R[1:]):
        for i in range(n):
            bm.faces.new([A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]])
    if dau:
        bm.faces.new(R[0])
    if cuoi:
        bm.faces.new(R[-1])
    return vat(ten, bm, m)


def vong_ong(pts, rs, n=16):
    """Các vòng của ống đi qua pts với bán kính rs, hai đầu bo tròn."""
    d0, d1 = (pts[1] - pts[0]).normalized(), (pts[-1] - pts[-2]).normalized()
    P = [pts[0] - d0 * rs[0] * .7, pts[0] - d0 * rs[0] * .4] + list(pts) + [pts[-1] + d1 * rs[-1] * .4, pts[-1] + d1 * rs[-1] * .7]
    R = [rs[0] * .3, rs[0] * .8] + list(rs) + [rs[-1] * .8, rs[-1] * .3]
    u = None
    ra = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        u = t.orthogonal() if u is None else u - t * t.dot(u)
        u.normalize()
        v = t.cross(u)
        ra.append([p + (u * math.cos(a) + v * math.sin(a)) * R[i] for a in (k / n * 2 * PI for k in range(n))])
    return ra


def ong(ten, pts, rs, m, n=16):
    return loft(ten, vong_ong([V(p) for p in pts], rs, n), m)


def doi_ong(o, pts, rs):
    """Đặt lại ống đã có (cùng số điểm) mà không tạo lưới mới."""
    R = vong_ong([V(p) for p in pts], rs, len(o.data.vertices) // (len(pts) + 4))
    o.data.vertices.foreach_set('co', [c for v in R for p in v for c in p])
    o.data.update()


def cong(a, b, c, n=8):
    return [a.lerp(b, t).lerp(b.lerp(c, t), t) for t in (i / n for i in range(n + 1))]


def ik(a, dich, l1, l2, cuc):
    """Khớp giữa của hai đốt; xa quá thì duỗi thẳng."""
    d = dich - a
    L = max(1e-4, min(d.length, (l1 + l2) * .999))
    t = d.normalized()
    x = (l1 * l1 - l2 * l2 + L * L) / (2 * L)
    h = math.sqrt(max(0, l1 * l1 - x * x))
    n = cuc - t * t.dot(cuc)
    return a + t * x + n.normalized() * h, a + t * L


def T(*c):
    return M.Translation(c)


def _vat(s):
    to = getattr(s, 'to', {})
    return getattr(s, '_cua_toi', []) + [f.o for f in getattr(s, 'to_tay', [])] + [f.o for l in (to.values() if isinstance(to, dict) else [to]) for f in l]


def long_mieng(o, m, k, w, dai):
    """Sơn tối lòng hàm dưới (chừa viền và đầu mỏ) để há miệng là thấy họng."""
    o.data.materials.append(m)
    for p in o.data.polygons:
        if p.normal.z > .5 and abs(p.center.x) < w and k.y - p.center.y < dai:
            p.material_index = 1


def thao(s):
    """Tháo neo trước khi đặt dáng (matrix_world của con không giữ được độ xiên)."""
    for o in _vat(s):
        o.parent = None
    bpy.context.view_layer.update()         # không thì lông đọc nhầm ma trận của dáng trước


def neo(s, goc, nen):
    """Nén/dãn cả nhân vật, giữ thể tích. Phải qua vật cha: nhét tỉ lệ lệch vào
    matrix_world từng vật thì Blender bỏ độ xiên, mắt và mỏ lệch khỏi đầu."""
    if getattr(s, '_neo', None) is None:
        s._neo = bpy.data.objects.new('neo', None)
        bpy.context.collection.objects.link(s._neo)
    p = V(goc[:3])
    s._neo.matrix_basis = T(*p) @ M.Diagonal((nen ** -.5, nen ** -.5, nen, 1)) @ T(*(-p))
    for o in _vat(s):
        o.parent = s._neo


def Q(a):
    return Euler([math.radians(x) for x in a]).to_matrix().to_4x4()


# ---------- mảng lông ----------
def mau_long(mau, ten):
    """Một mảng lông: lá cong, gốc ở 0, ngọn về +X, mặt ngoài +Z."""
    bm = bmesh.new()
    R = []
    for i in range(6):
        t = i / 5
        w = .5 * math.sin(PI * (.12 + .86 * t)) ** .8 * (1 - .35 * t)
        z = .07 * math.sin(PI * t) - .02 * t
        R.append([bm.verts.new((t, w * s, z - abs(s) * .04)) for s in (-1, -.5, 0, .5, 1)])
    for A, B in zip(R, R[1:]):
        for j in range(4):
            bm.faces.new([A[j], A[j + 1], B[j + 1], B[j]])
    o = vat(ten, bm, vl(mau, .75, nhung=.3, sss=.15))
    me = o.data
    bpy.data.objects.remove(o)
    return me


def phu_long(da, so, dai, xuoi, lon=None, loc=None, hat=1, mau=('FFC21C', 'FFC520', 'FEBF1A')):
    """Gom mảng lông trên bề mặt `da`; `xuoi` = hướng lông nằm. Trả về các vật (dùng chung 3 lưới)."""
    r = random.Random(hat)
    me = [mau_long(c, 'long') for c in mau]
    da.data.calc_loop_triangles()
    co = [v.co.copy() for v in da.data.vertices]
    tri = [[co[i] for i in t.vertices] for t in da.data.loop_triangles]
    nor = [t.normal.copy() for t in da.data.loop_triangles]
    dt = [t.area for t in da.data.loop_triangles]
    ra = []
    cho = []
    cach = math.sqrt(sum(dt) / so) * .62
    lan = 0
    while len(ra) < so and lan < so * 12:
        lan += 1
        i = r.choices(range(len(tri)), weights=dt)[0]
        a, b = r.random(), r.random()
        if a + b > 1:
            a, b = 1 - a, 1 - b
        A, B, C = tri[i]
        p = A + (B - A) * a + (C - A) * b
        if (loc and not loc(p)) or any((p - q).length_squared < cach * cach for q in cho):
            continue
        n = nor[i]
        x = V(xuoi) - n * n.dot(V(xuoi))
        if x.length < 1e-4:
            x = n.orthogonal()
        x.normalize()
        o = bpy.data.objects.new('m', me[r.randrange(3)])
        bpy.context.scene.collection.objects.link(o)
        s = dai * r.uniform(.75, 1.25) * (lon(p) if lon else 1)
        nghieng = M.Rotation(r.uniform(-.25, .25), 4, n)
        F = M((x, n.cross(x), n)).transposed().to_4x4()
        o.parent = da
        o.matrix_basis = T(*(p - x * s * .35 + n * .001)) @ nghieng @ F @ Q((0, -r.uniform(1, 6), 0)) @ M.Scale(s, 4)
        cho.append(p)
        ra.append(o)
    return ra


class Vit:
    DUI, ONG = .14, .14      # đùi, ống chân
    CANH, CANG = .15, .14      # cánh tay, cẳng tay

    def __init__(s):
        s.vang = s.mi = vl('FFC21C', .65, .15, 120, sss=.2)
        s.cam = vl('F5820F', .45, .25, 90, sss=.2)
        s.ao = vl('12776E', .85, .5, 260, nhung=.25)
        s.tim = vl('8E62B8', .32, .03, 40, phu=.3)
        s.den = vl('17130F', .45)
        s._than()
        s._dau()
        s._mat()
        s._mo()
        s._non()
        s._tay_chan()
        s._van()
        s._muc = None
        s._long = {}
        s.long(1)
        s.dat(0)

    # --- thân ---
    def _than(s):
        o = []
        hong = [((0, 0, .325), (.14, .115, .085))]
        s.mong = khoi('mong', hong, s.vang)
        # áo: thân phình, gấu xòe
        vong = []
        for z, rx, ry, cy in [(.305, .172, .142, .004), (.315, .176, .146, .004), (.37, .162, .136, .002), (.44, .156, .130, 0),
                              (.52, .160, .122, 0), (.58, .150, .108, .004), (.62, .112, .086, .006), (.645, .070, .062, .006)]:
            vong.append([V((rx * math.cos(a), cy + ry * math.sin(a), z + .006 * math.sin(3 * a + z * 40))) for a in (i / 48 * 2 * PI for i in range(48))])
        s.thanao = loft('ao', vong, s.ao, dau=False)
        _nuong(s.thanao, ('SOLIDIFY', {'thickness': .01, 'offset': -1}), ('SUBSURF', {'levels': 1, 'render_levels': 1}))
        s.coao = ong('coao', [(.074 * math.cos(a), .006 + .066 * math.sin(a), .642) for a in (i / 32 * 2 * PI for i in range(34))], [.011] * 34, s.ao, 10)
        s.gau = ong('gau', [(.174 * math.cos(a), .004 + .144 * math.sin(a), .311 + .006 * math.sin(3 * a + .305 * 40)) for a in (i / 48 * 2 * PI for i in range(50))], [.007] * 50, s.ao, 8)
        s.duoi = khoi('duoi', [((0, .03, 0), (.06, .07, .05)), ((0, .09, .03), (.035, .06, .025)), ((0, .13, .06), (.015, .035, .012))], s.vang, .008)
        s.cokho = khoi('co', [((0, 0, .65), (.066, .062, .06))], s.vang)

    # --- đầu ---
    def _dau(s):
        s.tamdau = V((0, 0, .825))
        s.dau = khoi('dau', [((0, .005, .85), (.200, .178, .178)), ((0, -.012, .795), (.205, .165, .128)),
                             ((-.075, -.07, .77), (.09, .09, .075)), ((.075, -.07, .77), (.09, .09, .075)), ((0, .01, .70), (.085, .08, .07))],
                     s.vang, .01, 10, .4)
        s.bvh = BVHTree.FromObject(s.dau, bpy.context.evaluated_depsgraph_get())

    def _mat_da(s, x, z):
        """Điểm trên mặt trước của đầu tại (x, z)."""
        return s.bvh.ray_cast(V((x, -1, z)), Y)[0]

    def _mat(s):
        trang, nau = vl('F4EFE4', .2, phu=1), vl('6B3410', .25, phu=1)
        s.mat = []
        for b in (-1, 1):          # -1 = phải của vịt (trái màn hình)
            r = .072
            p = s._mat_da(b * .083, .88)
            c = p + Y * r * .60
            e = {'b': b, 'c': c, 'r': r}
            e['trang'] = cau('trang', (r, r, r), trang, c)
            e['trong'] = chom('trongmat', r * 1.012, math.radians(34), nau)
            e['nguoi'] = chom('nguoi', r * 1.022, math.radians(20), s.den)
            e['dom'] = cau('dom', (r * .12,) * 3, vl('FFFFFF', .1))
            e['mitren'] = chom('mitren', r * 1.075, math.radians(75), s.mi)
            e['miduoi'] = chom('miduoi', r * 1.06, math.radians(62), s.mi)
            e['vien'] = ong('vienmi', [(r * 1.085 * math.sin(math.radians(75)) * math.cos(a), r * 1.085 * math.sin(math.radians(75)) * math.sin(a), r * 1.085 * math.cos(math.radians(75)))
                                        for a in (PI + PI * i / 20 for i in range(21))], [.0042] * 21, vl('8A4A0A', .6), 8)
            e['may'] = ong('may', [(i * .01, 0, 0) for i in range(9)], [.01] * 9, vl('4A2606', .75), 10)
            s.mat.append(e)

    # --- mỏ: nửa trên gắn đầu, nửa dưới xoay ở khớp hàm ---
    def _mo(s):
        s.khop = V((0, -.155, .775))
        s.motren = loft('motren', s._vong_mo(1, 0, 0), s.cam)
        s.moduoi = loft('moduoi', s._vong_mo(-1, 0, 0), s.cam)
        s.luoi = khoi('luoi', [((0, -.05, -.012), (.04, .05, .012))], vl('D4525A', .4, sss=.3), .006)
        s.hong_mieng = cau('trongmieng', (.085, .04, .03), vl('4A0E14', .7), (0, -.15, .768))
        s.mui = [cau('lomui', (.007, .012, .004), vl('8A3D05', .6), (b * .028, -.262, .818)) for b in (-1, 1)]

    def _vong_mo(s, phia, ngang, chu):
        """Một nửa mỏ. phia=1 trên, -1 dưới; ngang: kéo rộng; chu: chụm lại."""
        ra = []
        k = s.khop
        for i in range(15):
            t = i / 14
            dai = (.168 if phia > 0 else .14) * (1 - .12 * chu)
            y = -t * dai + .015
            w = (.128 - .032 * t + .012 * math.sin(PI * t) ** 2) * (1 + .18 * ngang - .42 * chu)
            day = (.054 - .027 * t) if phia > 0 else (.036 - .018 * t)
            if t > .72:                       # đầu mỏ bo tròn, dẹt
                q = (t - .72) / .28
                w *= math.sqrt(max(.04, 1 - q ** 2.2))
                day *= math.sqrt(max(.12, 1 - q ** 3))
            hech = .024 * t * t if phia > 0 else .008 * t * t
            goc = .020 * math.sin(PI * min(1, t * 1.6)) * (ngang - .3)      # khóe cười
            v = []
            for j in range(28):
                a = j / 28 * 2 * PI
                cx, sn = math.cos(a), math.sin(a)
                x = w * math.copysign(abs(cx) ** .85, cx)
                z = day * sn if sn * phia > 0 else day * .16 * sn
                v.append(V((k.x + x, k.y + y, k.z + z + hech + goc * (abs(cx) ** 3 - .4) * (1 - t) + phia * .004)))
            ra.append(v)
        return ra

    def _non(s):
        R = .212
        o = chom('non', 1, math.radians(94), s.tim, 56)
        o.data.transform(M.Diagonal((R, R * .98, R * .86, 1)))
        _nuong(o, ('SOLIDIFY', {'thickness': .02, 'offset': -1, 'use_even_offset': True}), ('SUBSURF', {'levels': 1, 'render_levels': 1}))
        lo = []
        for th, ph in [(26, -125), (26, -55), (48, -155), (48, -90), (48, -25), (52, 40), (52, 140), (22, 90)]:
            th, ph = math.radians(th), math.radians(ph)
            d = V((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th) * .86))
            c = cau('dao', (.017, .017, .07), s.den, (0, 0, 0), 20)
            c.data.transform(d.normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4())
            c.location = d * R
            md = o.modifiers.new('lo', 'BOOLEAN')
            md.operation, md.object, md.solver = 'DIFFERENCE', c, 'EXACT'
            lo.append(c)
        _nuong(o)
        for c in lo:
            bpy.data.objects.remove(c)
        for p in o.data.polygons:
            p.use_smooth = True
        o.data.set_sharp_from_angle(angle=math.radians(40))
        s.non = o
        s.vanh = ong('vanh', [(.2105 * math.cos(a), .2065 * math.sin(a), -.0135) for a in (i / 56 * 2 * PI for i in range(58))], [.0085] * 58, vl('6E479A', .5), 10)
        s.non_M = T(0, .014, .942) @ Q((-15, 0, 0))
        # quai nón chạy sát má rồi gặp nhau dưới cằm
        s.quai = []
        day = vl('2B2622', .8, .3, 300)
        for b in (-1, 1):
            tren = []
            for x, y, z in [(.19, .045, .915), (.195, .045, .84), (.175, .01, .755), (.125, -.055, .708), (.06, -.095, .685), (0, -.108, .678)]:
                p, n, *_ = s.bvh.find_nearest(V((b * x, y, z)))
                tren.append(p + n * .012)
            s.quai.append(ong('quai', tren, [.0045] * len(tren), day, 8))
        s.khoa = khoi('khoa', [((0, s._mat_da(0, .69).y - .012, .69), (.022, .012, .016))], s.den, .004)

    # --- tay chân ---
    def _tay_chan(s):
        s.tay, s.chan = [], []
        for b in (-1, 1):
            d = {'b': b}
            d['ao'] = ong('tayao', [(0, 0, i * .03) for i in range(5)], [.06] * 5, s.ao, 20)
            d['gauao'] = ong('gautay', [(i * .01, 0, 0) for i in range(34)], [.008] * 34, s.ao, 8)
            d['canh'] = ong('canh', [(0, 0, i * .02) for i in range(12)], [.04] * 12, s.vang, 20)
            d['ngon'] = [ong('ngon', [(0, 0, i * .02) for i in range(6)], [.02] * 6, s.vang, 12) for _ in range(4)]
            d['ban'] = khoi('ban', [((0, 0, 0), (.042, .034, .042))], s.vang, .006)
            d['diem'] = bpy.data.objects.new('cam_P' if b < 0 else 'cam_T', None)
            bpy.context.scene.collection.objects.link(d['diem'])
            s.tay.append(d)
            f = {'b': b}
            f['ong'] = ong('ongchan', [(0, 0, i * .02) for i in range(11)], [.03] * 11, s.cam, 14)
            f['ban'] = s._ban_chan()
            s.chan.append(f)

    def _ban_chan(s):
        """Bàn chân bẹt ba ngón có màng; gót ở gốc tọa độ."""
        bm = bmesh.new()
        ds = [(-.022, .02), (-.045, -.03), (-.082, -.10), (-.098, -.14), (-.078, -.162), (-.048, -.135), (-.024, -.132),
              (-.012, -.175), (.012, -.182), (.032, -.155), (.028, -.132), (.052, -.130), (.082, -.152), (.098, -.135),
              (.082, -.095), (.046, -.028), (.022, .02), (0, .032)]
        v = [bm.verts.new((x, y, 0)) for x, y in ds]
        f = bm.faces.new(v)
        e = bmesh.ops.extrude_face_region(bm, geom=[f])['geom']
        for x in (i for i in e if isinstance(i, bmesh.types.BMVert)):
            x.co.z = .030 if x.co.y > -.06 else .022
        o = vat('banchan', bm, s.cam)
        _nuong(o, ('REMESH', {'mode': 'VOXEL', 'voxel_size': .006}), ('SMOOTH', {'iterations': 5, 'factor': .7}), ('DECIMATE', {'ratio': .4}))
        for p in o.data.polygons:
            p.use_smooth = True
        return o

    # --- ván trượt: trục dài theo X, mặt nhám +Z, bánh ở -Z ---
    def _van(s):
        go = vl('D69A52', .55, .3, 45)
        vien = vl('8A5526', .6)
        g = bpy.data.objects.new('van', None)
        bpy.context.scene.collection.objects.link(g)

        def tam(ten, dai, rong, day, z, m):
            vong = []
            for i in range(41):
                x = -dai + 2 * dai * i / 40
                q = max(0, (abs(x) - (dai - rong)) / rong)
                w = rong * math.sqrt(max(.03, 1 - q * q))
                nhc = z + .055 * max(0, (abs(x) - .2) / (dai - .2)) ** 2
                vong.append([V((x, a, nhc + b)) for a, b in [(-w, 0), (-w * .96, day), (-w * .5, day * .9), (0, day * .85), (w * .5, day * .9), (w * .96, day), (w, 0), (w * .95, -day), (0, -day), (-w * .95, -day)]])
            o = loft(ten, vong, m, True, True)
            o.data.set_sharp_from_angle(angle=math.radians(40))
            o.parent = g
            return o
        tam('mat', .34, .09, .008, 0, go)
        tam('loi', .338, .088, .003, -.011, vien)
        sat, banh = vl('B9BCC2', .3, kim=1), vl('9A66C8', .3, phu=.4)
        for x in (-.2, .2):
            for o in (khoi('gia', [((x, 0, -.022), (.04, .035, .01)), ((x, 0, -.038), (.018, .025, .022))], sat, .004),
                      ong('truc', [(x, -.085, -.052), (x, .085, -.052)], [.009] * 2, sat, 10)):
                o.parent = g
            for y in (-.085, .085):
                w = ong('banh', [(x, y - .022, -.052), (x, y, -.052), (x, y + .022, -.052)], [.036, .040, .036], banh, 28)
                w.parent = g
                t = cau('tambanh', (.013, .006, .013), sat, (x, y * 1.43, -.052), 16)
                t.parent = g
        s.van = g

    # --- lông: 0 không, 1 nhẹ, 2 cận mặt ---
    def long(s, muc):
        if muc == s._muc:
            return
        s._muc = muc
        if muc and muc not in s._long:
            k = 1 if muc == 1 else 2.2
            co = 1 if muc == 1 else .72

            def mat_trong(p):      # chừa mắt, mỏ, chỗ nón che
                if any((p - e['c']).length < e['r'] * 1.25 for e in s.mat):
                    return False
                if p.y < -.055 + .25 * max(0, p.z - .93) and abs(p.x) < .175:
                    return False
                q = s.non_M.inverted() @ p
                return q.z < -.005

            def lon(p):            # mặt lông nhỏ, gáy và má ngoài lông to
                return .55 if p.y < .03 else 1

            ds = phu_long(s.dau, int(900 * k), .040 * co, (0, .45, -1), lon, mat_trong, 3)
            ds += phu_long(s.mong, int(120 * k), .048 * co, (0, .2, -1), hat=4)
            ds += phu_long(s.duoi, int(70 * k), .055 * co, (0, 1, .35), hat=5)
            for i, d in enumerate(s.tay):
                ds += phu_long(d['ban'], int(40 * k), .032 * co, (0, 0, -1), hat=6 + i)
            # chỏm lông chĩa ra hai bên gáy, dưới vành nón
            s._long[muc] = ds
        for m, ds in s._long.items():
            for o in ds:
                o.hide_render = o.hide_viewport = m != muc
        s.da_long_tay(muc)

    def da_long_tay(s, muc):
        """Lông cẳng tay: gieo theo dáng hiện tại, gieo lại mỗi lần dat."""
        for o in getattr(s, '_longtay', []):
            bpy.data.objects.remove(o)
        s._longtay = []
        if not muc or not getattr(s, '_tay_dat', False):
            return
        for i, d in enumerate(s.tay):
            x = V(d['huong'])
            s._longtay += phu_long(d['canh'], 80 if muc == 1 else 180, .042 if muc == 1 else .032, x, hat=20 + i)

    # --- đặt dáng ---
    def dat(s, khung, goc=(0, 0, 0, 0), hong=(0, 0, 0), bung=(0, 0, 0), nguc=(0, 0, 0), co=(0, 0, 0), dau=(0, 0, 0), nen=1.,
            tayT=(.215, -.02, .37), tayP=(-.225, -.03, .40), chanT=(.085, .0, 0), chanP=(-.085, 0, 0),
            bantayT=.3, bantayP=.55, nhin=(0, 0), miT=.3, miP=.3, mayT=0., mayP=0., nghieng=0., mieng=(0, 0, 0), ma=0.,
            goT=0., goP=0., xoay_chanT=14., xoay_chanP=-14., duoi=(0, 0), van=None):
        """nhin: x (+ về bên trái vịt), y (+ lên), -1..1. mi: 0 mở, 1 nhắm. may: + nhướng, - cau.
        goT/goP: độ nhấc mũi bàn chân (tật gõ). van: Matrix đặt ván, None = dựng cạnh tay phải."""
        G = T(*goc[:3]) @ Q((0, 0, goc[3])) @ M.Diagonal((nen ** -.5, nen ** -.5, nen, 1))

        def khop(cha, p, a):
            return cha @ T(*p) @ Q(a) @ T(*(-V(p)))
        H = khop(G, (0, 0, .30), hong)
        B = khop(H, (0, 0, .40), bung)
        N = khop(B, (0, 0, .50), nguc)
        C = khop(N, (0, 0, .63), co)
        D = khop(C, (0, 0, .69), (dau[0], dau[1] + nghieng, dau[2]))
        s.M = {'goc': G, 'hong': H, 'bung': B, 'nguc': N, 'co': C, 'dau': D, 'lung': N @ T(0, .15, .5)}
        s.mong.matrix_world = H
        s.thanao.matrix_world = s.gau.matrix_world = B
        s.coao.matrix_world = N
        s.cokho.matrix_world = C
        s.duoi.matrix_world = H @ T(0, .09, .32) @ Q((duoi[0], 0, duoi[1]))
        s.dau.matrix_world = D
        for o in [s.motren, s.hong_mieng, s.khoa, *s.mui, *s.quai]:
            o.matrix_world = D
        s.non.matrix_world = s.vanh.matrix_world = D @ s.non_M
        s.M['dinh'] = D @ T(0, .012, 1.13)
        s._mat_dat(D, nhin, miT, miP, mayT, mayP, ma)
        s._mo_dat(D, mieng)

        for d, dich, nam in zip(s.tay, (tayP, tayT), (bantayP, bantayT)):
            b = d['b']
            vai = N @ V((b * .125, .005, .565))
            goc_R = G.to_3x3().normalized()
            khuyu, co_tay = ik(vai, G @ V(dich), s.CANH, s.CANG, goc_R @ V((b * 1, .45, -.1)))
            t = (khuyu - vai).normalized()
            mieng_ao = vai.lerp(khuyu, .66)
            doi_ong(d['ao'], [vai - t * .02, vai.lerp(mieng_ao, .3), vai.lerp(mieng_ao, .6), vai.lerp(mieng_ao, .85), mieng_ao], [.062, .060, .056, .054, .054])
            u = t.orthogonal().normalized()
            w = t.cross(u)
            doi_ong(d['gauao'], [mieng_ao + t * .028 + (u * math.cos(a) + w * math.sin(a)) * .050 for a in (i / 31 * 2 * PI for i in range(34))], [.0075] * 34)
            duong = [vai.lerp(khuyu, i / 4) for i in range(5)] + cong(khuyu, khuyu.lerp(co_tay, .5), co_tay, 6)
            doi_ong(d['canh'], duong, [.040, .040, .041, .042, .044, .045, .047, .048, .048, .046, .042, .036])
            h = (co_tay - khuyu).normalized()
            d['huong'] = h
            d['ban'].matrix_world = T(*(co_tay + h * .012))
            trong = goc_R @ V((-b, -.6, 0))
            trong = (trong - h * trong.dot(h)).normalized()
            canh = h.cross(trong).normalized()
            for i, o in enumerate(d['ngon']):
                if i == 3:          # ngón cái
                    g0 = co_tay + h * .01 + canh * b * -.035 + trong * .012
                    h0 = (h * .5 + canh * b * -.8 + trong * .3).normalized()
                    L = .055
                else:
                    g0 = co_tay + h * .035 + canh * (i - 1) * .027
                    h0 = (h + canh * (i - 1) * .28).normalized()
                    L = .082 - abs(i - 1) * .008
                p, hh, pts = g0.copy(), h0.copy(), [g0]
                for j in range(5):
                    hh = (hh + trong * nam * .72).normalized()
                    p = p + hh * L / 5
                    pts.append(p)
                doi_ong(o, pts, [.022, .022, .021, .019, .017, .014])
            d['diem'].matrix_world = T(*(co_tay + h * .045 + trong * .03))
            s.M['bantayP' if b < 0 else 'bantayT'] = d['diem'].matrix_world.copy()

        for f, dich, go, xo in zip(s.chan, (chanP, chanT), (goP, goT), (xoay_chanP, xoay_chanT)):
            b = f['b']
            ben = H @ V((b * .07, .005, .30))
            F = G @ T(*dich) @ Q((0, 0, xo)) @ Q((-go, 0, 0))
            co_chan = F @ V((0, .0, .032))
            goi, dich_that = ik(ben, co_chan, s.DUI, s.ONG, G.to_3x3() @ V((b * .15, -1, 0)))
            doi_ong(f['ong'], [ben.lerp(goi, i / 4) for i in range(5)] + [goi.lerp(dich_that, i / 6) for i in range(1, 7)],
                    [.040, .038, .035, .032, .031, .029, .027, .026, .025, .026, .029])
            f['ban'].matrix_world = F if (dich_that - co_chan).length < 1e-3 else T(*(dich_that - co_chan)) @ F

        if van is None:
            # dựng đứng, đuôi chạm đất, mặt nhám quay ra sau
            van = G @ T(-.285, -.045, .342) @ Q((0, 0, 8)) @ M((Z, X, Y)).transposed().to_4x4()
        s.van.matrix_world = van
        s._tay_dat = True
        s.da_long_tay(s._muc)

    def _mat_dat(s, D, nhin, miT, miP, mayT, mayP, ma):
        for e, mi, may in zip(s.mat, (miP, miT), (mayP, mayT)):
            b, c, r = e['b'], e['c'], e['r']
            e['trang'].matrix_world = D
            h = V((nhin[0] * .45 - b * .06, -1, nhin[1] * .4)).normalized()
            q = h.to_track_quat('Z', 'Y').to_matrix().to_4x4()
            e['trong'].matrix_world = e['nguoi'].matrix_world = D @ T(*c) @ q
            e['dom'].hide_render = mi > .7
            e['dom'].matrix_world = D @ T(*(c + h * r * 1.01 + V((-.016, -.002, .018))))
            # mí trên: trục chỏm ngả từ sau đầu (mở) tới phủ kín (nhắm)
            a = math.radians(-42 + 82 * min(1, mi + ma * .06))   # góc trục kể từ thẳng đứng, + là ngả ra trước
            xeo = math.radians(-b * 16 * max(0, -may))             # cau mày thì mí xếch
            F = D @ T(*c) @ M.Rotation(xeo, 4, 'Y') @ M.Rotation(a, 4, 'X')
            e['mitren'].matrix_world = e['vien'].matrix_world = F
            e['miduoi'].matrix_world = D @ T(*c) @ M.Rotation(math.radians(180 - 16 * ma - 14 * max(0, mi - .6) / .4), 4, 'X')
            # lông mày: dải cong dày ôm trán, đầu trong hạ xuống khi cau
            pts = []
            for i in range(9):
                t = i / 8                                     # 0 = đầu trong
                x = c.x + b * (-.052 + .118 * t)
                z = c.z + r * .97 + .016 * math.sin(PI * t) + min(0, may) * (.014 + .042 * (1 - t)) + max(0, may) * (.012 + .008 * (1 - t))
                p = s._mat_da(x, z)
                y = min(p.y if p else c.y - r, c.y - math.sqrt(max(0, (r * 1.09) ** 2 - (x - c.x) ** 2 - (z - c.z) ** 2))) - .010
                pts.append(V((x, y, z)))
            doi_ong(e['may'], pts, [.011, .0145, .016, .016, .015, .0135, .0115, .009, .006])
            e['may'].matrix_world = D

    def _mo_dat(s, D, mieng):
        mo, ngang, chu = mieng
        for o, phia in ((s.motren, 1), (s.moduoi, -1)):
            R = s._vong_mo(phia, ngang, chu)
            o.data.vertices.foreach_set('co', [c for v in R for p in v for c in p])
            o.data.update()
        K = D @ T(*s.khop) @ Q((40 * mo, 0, 0))          # +X: mũi hàm dưới hạ xuống
        s.moduoi.matrix_world = K @ T(*(-s.khop))
        U = D @ T(*s.khop) @ Q((-11 * mo, 0, 0)) @ T(*(-s.khop))     # mỏ trên hếch theo
        for o in [s.motren, *s.mui]:
            o.matrix_world = U
        s.hong_mieng.matrix_world = D @ T(0, -.15, .766) @ M.Diagonal((1 - .5 * chu, 1, .45 + .9 * mo, 1)) @ T(0, .15, -.766)
        s.luoi.matrix_world = K @ T(0, -.022, .006)
        s.luoi.hide_render = mo < .06


# ---------- chụp thử ----------
def phong_chup(f, w=720, h=1280, mau=48, ti=1., may=(-.42, -3.3, 1.02), nhin=(-.045, 0, .575), goc_may=24.5, nguong=.02):
    """Dựng phòng chụp (một lần mỗi cảnh) rồi chụp."""
    sc = bpy.context.scene

    def den(vi, nhin, co, nl, m=(1, 1, 1)):
        L = bpy.data.lights.new('den', 'AREA')
        L.size, L.energy, L.color = co, nl, m
        o = bpy.data.objects.new('den', L)
        sc.collection.objects.link(o)
        o.location = vi
        o.rotation_euler = (V(nhin) - V(vi)).to_track_quat('-Z', 'Y').to_euler()
    if sc.camera is None:
        _phong(sc, den)
    o = sc.camera
    cam = o.data
    o.location = may
    o.rotation_euler = (V(nhin) - o.location).to_track_quat('-Z', 'Y').to_euler()
    cam.sensor_fit = 'VERTICAL'
    cam.angle = math.radians(goc_may)
    c = sc.cycles
    c.device, c.samples, c.use_adaptive_sampling, c.adaptive_threshold = 'CPU', mau, True, nguong
    c.use_denoising, c.denoiser = True, 'OPENIMAGEDENOISE'
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 6, 3, 3
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, int(ti * 100)
    sc.render.filepath = f
    bpy.ops.render.render(write_still=True)


def _phong(sc, den):
    den((-1.6, -2.0, 2.2), (0, 0, .6), 1.4, 55, (1, .95, .88))
    den((2.0, -1.4, 1.0), (0, 0, .6), 2.0, 18, (.85, .9, 1))
    den((.9, 1.5, 1.8), (0, 0, .8), .8, 45, (1, .9, .85))
    wd = bpy.data.worlds.new('t')
    sc.world = wd
    wd.use_nodes = True
    bg = wd.node_tree.nodes['Background']
    bg.inputs[0].default_value = (*lin('D9CBCB'), 1)
    bg.inputs[1].default_value = .85
    bm = bmesh.new()
    # phông cong: sàn uốn lên thành tường, không có đường chân trời
    pr = [(-8, 0)] + [(1.2 + 2 * math.sin(a), 2 - 2 * math.cos(a)) for a in (i / 16 * PI / 2 for i in range(17))] + [(3.2, 8)]
    V2 = [[bm.verts.new((x, y, z)) for x in (-7, 7)] for y, z in pr]
    for A, B in zip(V2, V2[1:]):
        bm.faces.new([A[0], A[1], B[1], B[0]])
    vat('san', bm, vl('D9CBCB', .9))
    cam = bpy.data.cameras.new('may')
    o = bpy.data.objects.new('may', cam)
    sc.collection.objects.link(o)
    sc.camera = o
    sc.render.engine = 'CYCLES'
    sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'Khronos PBR Neutral'


# ---------- bộ có sẵn cho người diễn ----------
MIENG = {'nghi': (0, .15, 0), 'A': (.9, .35, 0), 'EI': (.35, 1., 0), 'O': (.65, -.1, .7), 'U': (.28, -.2, 1.), 'MBP': (0, -.1, .15)}

MAT = {
    'tinh': dict(miT=.25, miP=.25),
    'venh': dict(miT=.34, miP=.3, mayT=.1, mayP=-.8, mieng=(.45, .8, 0), ma=.3),
    'cuoi': dict(miT=.2, miP=.2, mayT=.4, mayP=.4, mieng=(.75, 1., 0), ma=.9),
    'gian': dict(miT=.32, miP=.32, mayT=-1., mayP=-1., mieng=(.55, .6, 0)),
    'ngac': dict(miT=0., miP=0., mayT=1., mayP=1., mieng=(.6, -.2, .75), nhin=(0, .1)),
    'buon': dict(miT=.45, miP=.45, mayT=.55, mayP=.55, nghieng=9, mieng=(.08, -.5, .2), nhin=(.1, -.7)),
    'nghi_ngo': dict(miT=.55, miP=.15, mayT=-.45, mayP=.8, nhin=(.75, 0), mieng=(0, -.4, .3)),
    'dau': dict(miT=1., miP=1., mayT=-.7, mayP=-.7, mieng=(.7, .9, 0), ma=.8),
}


def dung_khong(t):
    """Tật đứng không (t tính bằng giây, lặp mỗi 2 giây): gõ chân trái, thở, chớp."""
    go = 22 * max(0, math.sin(t * 2 * PI * 2)) ** .6
    tho = math.sin(t * PI)
    chop = max(0, 1 - abs((t % 2) - 1.3) / .08)
    return dict(goc=(0, 0, 0, -6), hong=(0, -3, 0), dau=(-3 + tho, 6, 17), nen=1 + .008 * tho, goT=go,
                chanT=(.135, -.045, .006), tayP=(-.275, -.075, .71), tayT=(.20, -.035, .39), bantayP=.75, bantayT=.7,
                nhin=(-.25, 0), miT=.34 + .66 * chop, miP=.3 + .7 * chop, mayT=.1, mayP=-.8, mieng=(.45, .8, 0), ma=.3)


def di_bo(pha):
    """Một vòng đi bộ lạch bạch tại chỗ, pha 0..1."""
    w = pha * 2 * PI
    d = dict(goc=(0, 0, .014 * abs(math.cos(w)) - .006, 0), hong=(0, 7 * math.sin(w), 6 * math.sin(w)),
             nguc=(4, -4 * math.sin(w), -8 * math.sin(w)), dau=(-2 * math.cos(2 * w), -3 * math.sin(w), 3 * math.sin(w)),
             duoi=(6 * math.sin(2 * w), -14 * math.sin(w)), miT=.28, miP=.28)
    for ten, b, p in (('T', 1, w), ('P', -1, w + PI)):
        nhac = max(0, math.cos(p))
        d['chan' + ten] = (b * .095, -.075 * math.sin(p), .06 * nhac)
        d['go' + ten] = -22 * nhac * math.sin(p)
        d['tay' + ten] = (b * .235, .10 * math.sin(p), .39 + .025 * max(0, -math.sin(p)))
        d['bantay' + ten] = .25
    return d


def dung():
    """Dựng Vịt vào cảnh hiện tại."""
    _VL.clear()
    return Vit()


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('ra', help='ảnh, hoặc thư mục khi dùng --bang')
    ap.add_argument('--bang', choices=['mat', 'mieng', 'di', 'khong'])
    ap.add_argument('--long', type=int, default=1)
    ap.add_argument('--mau', type=int, default=48)
    ap.add_argument('--ti', type=float, default=1.)
    a = ap.parse_args()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    t0 = time.time()
    vit = dung()
    vit.long(a.long)
    print('DUNG %.1fs' % (time.time() - t0))
    can = dict(w=360, h=360, may=(-.1, -2.2, .93), nhin=(0, -.05, .865), goc_may=15.5)
    than = dict(w=360, h=640)
    if not a.bang:
        ds = [(a.ra, dung_khong(.12), {})]
    elif a.bang == 'mat':
        ds = [('%s/%s.png' % (a.ra, k), dict(v), can) for k, v in MAT.items()]
    elif a.bang == 'mieng':
        ds = [('%s/%s.png' % (a.ra, k), dict(mieng=v, miT=.25, miP=.25), can) for k, v in MIENG.items()]
    elif a.bang == 'di':
        ds = [('%s/di%d.png' % (a.ra, i), dict(di_bo(i / 8), goc=di_bo(i / 8)['goc'][:3] + (-35,), van=T(0, 0, -5)), than) for i in range(8)]
    else:
        ds = [('%s/khong%d.png' % (a.ra, i), dung_khong(i / 16), than) for i in range(8)]
    for i, (f, dang, may) in enumerate(ds):
        t1 = time.time()
        vit.dat(i, **dang)
        phong_chup(f, mau=a.mau, ti=a.ti, **may)
        print('KHUNG %d %.1fs' % (i, time.time() - t1))
