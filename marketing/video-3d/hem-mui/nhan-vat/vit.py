# Vịt Lạch. pip install bpy==5.3.1 numpy pillow
# Thử: python vit.py anh.png [--goc 0] [--long 1] [--mau 40] [--ti 1]; --bang mat|mieng|di|khong với thư mục.
# Mặt hướng -Y, Z lên, mét, chân ở z=0. Đầu dựng trong hệ riêng (tâm (0,0,.825)) rồi đặt xuống HA mét.
import bpy, bmesh, math, os, random, sys, tempfile, time
import numpy as np
from mathutils import Vector as V, Matrix as M, noise
from mathutils.bvhtree import BVHTree

D_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D_, '..', 'do-vat', 'van'))
import goc
import van as VAN
from goc import PI, X, Y, Z, T, Q, lin, vat, khoi, cau, chom, ong, loft, doi_ong, vong_ong, cong, ik, _nuong, MIENG, MAT
from goc import thao, neo, long_mieng

TAM_DAU, CO_DAU = .617, .9    # tâm đầu trong hệ thân, cỡ đầu so với hệ dựng đầu
_VL = {}


def rgb(h):
    return (*lin(h), 1)


def vl(mau, mau2=None, nham=(.45, .75), to=14, san=.25, hat=140, xa=.006, ban=None, sss=0., phu=0., nhung=0., kim=0., ten=None):
    """Vật liệu không bề mặt nào đều: hai tông màu, độ bóng loang, sần, bám bẩn."""
    khoa = (mau, mau2, nham, to, san, hat, xa, ban, sss, phu, nhung, kim, ten)
    if khoa in _VL:
        return _VL[khoa]
    v = VAN.V(ten or mau)
    o = v.toado('Object')
    k = v.on(to, 6, o, .65)
    c = v.tron(v.dai(k, .38, .66), rgb(mau), rgb(mau2 or mau))
    if ban:                                   # (màu bẩn, lượng, cỡ)
        mo = v.dai(v.on(ban[2], 8, o, .7), .52, .72, 0, ban[1])
        c = v.tron(mo, c, rgb(ban[0]))
    nh = v.dai(v.on(to * 2.3, 5, o), .35, .65, *nham)
    a = dict(Base_Color=c, Roughness=nh, Metallic=kim, Sheen_Weight=nhung, Coat_Weight=phu)
    if san:
        a['Normal'] = v.bump(v.on(hat, 4, o, .6), san, xa)
    if sss:
        a.update(Subsurface_Weight=sss, Subsurface_Scale=.025)
    _VL[khoa] = v.dat(**a)
    return _VL[khoa]


def vl_mau(ten, nham=(.4, .65), san=.18, hat=220, sss=.25):
    """Màu lấy theo đỉnh (thuộc tính 'mau'), thêm loang và sần: mỏ, chân."""
    v = VAN.V(ten)
    o = v.toado('Object')
    a = v.n('Attribute', attribute_name='mau').outputs['Color']
    c = v.tron(v.dai(v.on(26, 6, o, .7), .4, .66, 0, .35), a, rgb('A83D05'))
    c = v.tron(v.dai(v.on(70, 3, o), .55, .72, 0, .3), c, rgb('FFD9A0'))
    return v.dat(Base_Color=c, Roughness=v.dai(v.on(11, 5, o), .35, .65, *nham), Subsurface_Weight=sss, Subsurface_Scale=.02,
                 Normal=v.bump(v.toan('ADD', v.on(hat, 3, o), v.toan('MULTIPLY', v.on(30, 4, o), 1.5)), san, .006))


def to_mau(o, f):
    me = o.data
    a = me.attributes.get('mau') or me.attributes.new('mau', 'FLOAT_COLOR', 'POINT')
    a.data.foreach_set('color', np.array([f(v.co) for v in me.vertices], 'f4').ravel())


# ---------- lông tơ: sợi thật, gốc gieo một lần trên tam giác nên không nhảy giữa các khung ----------
def vl_long():
    if 'long' not in _VL:
        v = VAN.V('longto')
        a = v.n('Attribute', attribute_name='mau').outputs['Color']
        _VL['long'] = v.dat(Base_Color=a, Roughness=.55, Sheen_Weight=.25, Subsurface_Weight=.25, Subsurface_Scale=.015)
    return _VL['long']


class To:
    DIEM = 4

    def __init__(s, da, so, dai, xuoi, loc=None, hat=1, mau='FFC21C', mau2='FFDA4A', day=.00085, xu=.45):
        s.da, s.xuoi, s.xu = da, np.array(xuoi, 'f4'), xu
        r = np.random.default_rng(hat)
        me = da.data
        me.calc_loop_triangles()
        s.tri = np.array([t.vertices for t in me.loop_triangles])
        co = s._co()
        A, B, C = (co[s.tri[:, i]] for i in range(3))
        dt = np.linalg.norm(np.cross(B - A, C - A), axis=1)
        t = r.choice(len(dt), so, p=dt / dt.sum())
        u, w = r.random(so), r.random(so)
        lat = u + w > 1
        u[lat], w[lat] = 1 - u[lat], 1 - w[lat]
        b = np.stack([1 - u - w, u, w], 1)
        he = np.ones(so)
        if loc:
            p = (co[s.tri[t]] * b[..., None]).sum(1)
            he = np.array([loc(V(x)) for x in p])
        giu = he > 0
        s.t, s.b, n = t[giu], b[giu], int(giu.sum())
        s.dai = (dai * he[giu] * r.uniform(.6, 1.35, n)).astype('f4')
        s.roi = r.normal(0, .42, (n, 3)).astype('f4')
        cu = bpy.data.hair_curves.new('to')
        cu.add_curves([s.DIEM] * n)
        rad = np.tile(np.array([1, .8, .5, .12]) * day, n) * np.repeat(r.uniform(.7, 1.3, n), s.DIEM)
        a = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT')
        a.data.foreach_set('value', rad.astype('f4'))
        m1, m2 = np.array(lin(mau)), np.array(lin(mau2))
        C = m1 + (m2 - m1) * r.random((n, 1)) ** 1.5
        C = np.minimum(1, C * r.uniform(.9, 1.08, (n, 1)))
        a = cu.attributes.new('mau', 'FLOAT_COLOR', 'CURVE')
        a.data.foreach_set('color', np.c_[C, np.ones(n)].astype('f4').ravel())
        cu.materials.append(vl_long())
        s.cu = cu
        s.o = bpy.data.objects.new('to', cu)
        bpy.context.scene.collection.objects.link(s.o)
        s.n = n
        s.moi()

    def _co(s):
        me = s.da.data
        co = np.empty(len(me.vertices) * 3, 'f4')
        me.vertices.foreach_get('co', co)
        return co.reshape(-1, 3)

    def moi(s):
        co = s._co()
        P = co[s.tri[s.t]]
        g = (P * s.b[..., None]).sum(1)
        n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
        x = s.xuoi - n * (n @ s.xuoi)[:, None]
        x /= np.linalg.norm(x, axis=1, keepdims=True) + 1e-9
        h = n * s.xu + x + s.roi * .55
        h /= np.linalg.norm(h, axis=1, keepdims=True)
        k = np.linspace(0, 1, s.DIEM)[None, :, None]
        d = s.dai[:, None, None]
        pts = g[:, None, :] + h[:, None, :] * d * k + (x - n * .25)[:, None, :] * d * .35 * k ** 2
        s.cu.points.foreach_set('position', pts.astype('f4').ravel())
        s.cu.update_tag()


def long_lon(ten, pts, rong, mau, mau2, phap=V((0, 0, 1))):
    """Một lông vũ lớn: phiến cong theo đường pts, có sống giữa và mép tách."""
    vg = []
    n = len(pts)
    for i, p in enumerate(pts):
        t = i / (n - 1)
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        u = phap.cross(d).normalized()
        w = rong * math.sin(PI * (.12 + .86 * t)) ** .7 * (1 - .3 * t) * (1 - .25 * (i % 3 == 2) * (t > .45))
        v = []
        for k in range(12):
            a = k / 12 * 2 * PI
            c, sn = math.cos(a), math.sin(a)
            day = .0035 * (1 - t) + .0008 + (.0025 * (1 - t) if abs(c) < .2 and sn > 0 else 0)
            v.append(p + u * w * c + phap * (day * sn - w * .22 * abs(c)))
        vg.append(v)
    return loft(ten, vg, vl(mau, mau2, (.5, .7), 40, .5, 400, .002, sss=.2, nhung=.3))


def cung(a, b, c, n=9):
    return cong(V(a), V(b), V(c), n)


# ---------- tranh in: vẽ bằng PIL ----------
def _font(c):
    from PIL import ImageFont
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', c)


def tranh(ten):
    from PIL import Image, ImageDraw, ImageFilter
    f = os.path.join(tempfile.gettempdir(), 'vit-%s.png' % ten)
    r = random.Random(len(ten) * 7 + ord(ten[0]))
    S = 512
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def xit(x, y, bk, mau, n):
        for _ in range(n):
            a, q = r.random() * 2 * PI, abs(r.gauss(0, .55)) * bk
            k = r.random() * 3 + .6
            px, py = x + math.cos(a) * q, y + math.sin(a) * q
            d.ellipse((px - k, py - k, px + k, py + k), fill=(*mau, r.randrange(90, 220)))

    def chu(t, x, y, co, mau, vien=(20, 14, 28), xoay=0):
        lop = Image.new('RGBA', (S, S), (0, 0, 0, 0))
        e = ImageDraw.Draw(lop)
        e.text((x, y), t, font=_font(co), fill=(*mau, 255), anchor='mm', stroke_width=co // 9, stroke_fill=(*vien, 255))
        im.alpha_composite(lop.rotate(xoay, center=(x, y)))
    if ten == 'ao':
        xit(250, 250, 200, (255, 196, 32), 2600)
        xit(350, 300, 110, (255, 80, 150), 900)
        # cái cánh xịt ba nhát và chữ BAY!
        cac = [(250, 240, 220), (255, 196, 32), (255, 122, 31), (255, 80, 150), (250, 240, 220)]
        for i, (goc_l, dai) in enumerate([(172, 170), (198, 205), (222, 185), (318, 190), (345, 150), (8, 120), (246, 120), (292, 135)]):
            g = math.radians(goc_l)
            ux, uy = math.cos(g), math.sin(g)
            x0, y0 = 256 + ux * 35, 235 + uy * 30
            x1, y1 = 256 + ux * dai, 235 + uy * dai * .85
            d.polygon([(x0, y0), ((x0 + x1) / 2 - uy * 30, (y0 + y1) / 2 + ux * 30), (x1, y1), ((x0 + x1) / 2 + uy * 14, (y0 + y1) / 2 - ux * 14)],
                      fill=(*cac[i % 5], 255), outline=(23, 16, 31, 255), width=6)
        chu('BAY!', 265, 330, 150, (250, 240, 220), xoay=9)
        for x, l in [(160, 90), (230, 55), (370, 110)]:
            d.line([(x, 385), (x + 2, 385 + l)], fill=(250, 240, 220, 230), width=9)
            d.ellipse((x - 6, 378 + l, x + 10, 394 + l), fill=(250, 240, 220, 230))
        # bạc màu, nứt mực
        a = np.array(im).astype('f4')
        rs = np.random.default_rng(3)
        nhieu = np.array(Image.fromarray((rs.random((40, 40)) * 255).astype('u1')).resize((S, S), Image.BICUBIC), 'f4') / 255
        hat = rs.random((S, S))
        a[..., 3] *= np.clip(.55 + .65 * nhieu - .5 * (hat < .16), 0, 1)
        im = Image.fromarray(a.astype('u1'))
        d = ImageDraw.Draw(im)
        for _ in range(70):
            x, y = r.randrange(S), r.randrange(S)
            d.line([(x, y), (x + r.randrange(-40, 40), y + r.randrange(-20, 20))], fill=(0, 0, 0, 0), width=2)
    elif ten in ('tem-sao', 'tem-te', 'tem-mat'):
        d.ellipse((20, 20, 492, 492), fill=(250, 245, 235, 255))
        if ten == 'tem-sao':
            d.ellipse((50, 50, 462, 462), fill=(18, 181, 164, 255))
            d.polygon([(256 + math.sin(i * PI / 5) * (200 if i % 2 == 0 else 85), 270 - math.cos(i * PI / 5) * (200 if i % 2 == 0 else 85)) for i in range(10)],
                      fill=(255, 201, 38, 255), outline=(23, 16, 31, 255), width=16)
        elif ten == 'tem-te':
            d.ellipse((50, 50, 462, 462), fill=(255, 63, 127, 255))
            chu('TÉ', 256, 185, 150, (251, 238, 211))
            chu('47', 256, 345, 160, (255, 201, 38))
        else:
            d.ellipse((50, 50, 462, 462), fill=(255, 122, 31, 255))
            for x in (175, 337):
                d.ellipse((x - 70, 150, x + 70, 300), fill=(255, 255, 255, 255), outline=(23, 16, 31, 255), width=14)
                d.ellipse((x - 25, 205, x + 35, 265), fill=(23, 16, 31, 255))
            d.arc((150, 260, 362, 420), 10, 170, fill=(23, 16, 31, 255), width=22)
        for _ in range(160):       # trầy tem
            x, y = r.randrange(S), r.randrange(S)
            if (x - 256) ** 2 + (y - 256) ** 2 < 230 ** 2:
                d.line([(x, y), (x + r.randrange(10, 60), y + r.randrange(-8, 8))], fill=(215, 205, 225, 255), width=r.choice((1, 2, 4)))
    im.save(f)
    return f


def vl_tranh(ten, nen=None, nen2=None, nham=(.3, .6), san=.2, hat=200, nhung=0.):
    """Tranh dán theo UV lên nền vải (nen) hoặc đề can trong suốt (nen=None)."""
    v = VAN.V(ten)
    o = v.toado('Object')
    t = v.n('TexImage', {'Vector': v.n('TexCoord').outputs['UV']}, image=bpy.data.images.load(tranh(ten)), extension='CLIP')
    c, al = t.outputs[0], t.outputs[1]
    if nen:
        g = v.tron(v.dai(v.on(16, 6, o, .65), .38, .66), rgb(nen), rgb(nen2))
        c = v.tron(al, g, c)
        al = 1.
    return v.dat(Base_Color=c, Alpha=al, Roughness=v.dai(v.on(9, 5, o), .35, .65, *nham), Sheen_Weight=nhung,
                 Normal=v.bump(v.on(hat, 4, o, .6), san, .006))


def dat_uv(o, f):
    me = o.data
    u = me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices:
            u.data[li].uv = f(me.vertices[me.loops[li].vertex_index].co, p)


class Vit(goc.Vit):
    DUI, ONG = .078, .078
    CANH, CANG = .125, .115

    def __init__(s):
        s.vang = vl('FFBE14', 'FFD23A', (.5, .7), 12, .3, 160, sss=.3)
        s.mi = vl('F7B20F', 'FFC828', (.45, .65), 30, .35, 260, sss=.3, ten='mi')
        s.ao = vl('12776E', '1B8A7C', (.75, .95), 9, .7, 330, .004, ban=('0A4A47', .7, 5), nhung=.35)
        s.bo = vl('0E5F59', '12776E', (.8, .95), 30, .8, 400, .004, nhung=.3, ten='bogan')
        s.chi = vl('9FD8CB', '6FB6AA', (.7, .9), 60, 0)
        s.den = vl('17130F', '2A2420', (.35, .6), 30, .2)
        s.tim = s._vl_non()
        s.cam = vl_mau('sung')
        s.da_chan = s._vl_chan()
        s.to, s.to_tay = {}, []
        s._than()
        s._dau()
        s._mat()
        s._mo()
        s._non()
        s._tay_chan()
        s.van = VAN.dung()
        s._muc = None
        bpy.context.scene.cycles_curves.shape = 'RIBBONS'
        s.long(1)
        s.dat(0)

    def _vl_non(s):
        v = VAN.V('non-tim')
        o = v.toado('Object')
        k = v.on(7, 6, o, .65)
        c = v.tron(v.dai(k, .38, .66), rgb('7E4FB0'), rgb('9C6CCB'))
        # vệt trầy: nhiễu bị kéo dài, chỉ hiện từng mảng
        x = v.dai(v.on(9, 8, v.toado('Object', (2, 2, 22)), .75), .6, .68)
        mang = v.dai(v.on(5, 4, o), .45, .6)
        tr = v.toan('MULTIPLY', x, mang)
        c = v.tron(v.toan('MULTIPLY', tr, .85), c, rgb('E8D9F5'))
        c = v.tron(v.dai(v.on(4, 8, o, .72), .55, .72, 0, .55), c, rgb('4C3550'))
        nh = v.toan('ADD', v.dai(v.on(15, 5, o), .35, .65, .2, .42), v.toan('MULTIPLY', tr, .4))
        h = v.toan('SUBTRACT', v.on(120, 3, o), v.toan('MULTIPLY', tr, 2.5))
        return v.dat(Base_Color=c, Roughness=nh, Coat_Weight=.25, Normal=v.bump(h, .25, .004))

    def _vl_chan(s):
        v = VAN.V('da-chan')
        o = v.toado('Object')
        k = v.on(18, 6, o, .65)
        c = v.tron(v.dai(k, .38, .66), rgb('F2730C'), rgb('FF9420'))
        o2 = v.n('TexVoronoi', {'Vector': o, 'Scale': 120.}, feature='DISTANCE_TO_EDGE').outputs[0]
        c = v.tron(v.dai(o2, 0, .09, .45, 0), c, rgb('B94A06'))
        phan = v.toan('MULTIPLY', v.dai(v.on(16, 9, o, .75), .53, .68), v.dai(v.on(5, 3, o), .4, .6, .2, 1))
        c = v.tron(v.toan('MULTIPLY', phan, .85), c, rgb('F4EEE2'))       # bụi phấn
        return v.dat(Base_Color=c, Roughness=v.toan('ADD', v.dai(k, .35, .65, .38, .6), v.toan('MULTIPLY', phan, .35)),
                     Subsurface_Weight=.2, Subsurface_Scale=.015, Normal=v.bump(v.dai(o2, 0, .2), .45, .004))

    # --- thân: lê tụt đít, bụng hở, đuôi vểnh; áo ngắn ---
    def _than(s):
        s.mong = khoi('bung', [((0, -.012, .245), (.168, .162, .125)), ((0, .06, .225), (.14, .135, .10)), ((0, .14, .25), (.075, .085, .06)),
                               ((0, .19, .285), (.045, .06, .038)), ((0, .222, .322), (.022, .032, .03)), ((0, 0, .36), (.128, .112, .11))],
                      s.vang, .008, 8, .35)
        s.duoi = [khoi('duoi', [((0, .19, .285), (.05, .055, .04)), ((0, .218, .315), (.034, .04, .032)), ((0, .238, .348), (.018, .022, .022))], s.vang, .006, 4, .4)]
        # áo
        tiet = [(.288, .183, .172, .008), (.300, .185, .174, .008), (.33, .172, .158, .005), (.37, .154, .136, .002), (.41, .150, .122, 0),
                (.445, .135, .108, .003), (.47, .105, .090, .006), (.488, .078, .072, .008)]
        N = 72

        def diem(z, rx, ry, cy, a, phong=0.):
            nep = (.0055 * math.sin(5 * a + 38 * z) * math.exp(-((z - .31) / .045) ** 2)      # nếp ở gấu
                   + .006 * math.sin(26 * z * PI + 2.5 * math.cos(a)) * abs(math.cos(a)) ** 6 * (z < .45)   # nếp nách
                   + .0022 * noise.noise(V((a * 3, z * 30, 0))))
            vong = z + (.016 * max(0, math.sin(a)) - .004 * math.cos(2 * a)) * math.exp(-((z - .29) / .03) ** 2)   # gấu sau bị mông đội lên
            k = 1 + phong
            return V(((rx * k + nep) * math.cos(a), cy + (ry * k + nep) * math.sin(a), vong))

        def noi_suy(z):
            for A, B in zip(tiet, tiet[1:]):
                if z <= B[0]:
                    t = (z - A[0]) / (B[0] - A[0])
                    return [A[i] + (B[i] - A[i]) * t for i in range(1, 4)]
            return list(tiet[-1][1:])
        zs = [.288 + (.488 - .288) * i / 36 for i in range(37)]
        R = [[diem(z, *noi_suy(z), i / N * 2 * PI) for i in range(N)] for z in zs]
        s.thanao = loft('ao', R, vl_tranh('ao', '12776E', '1B8A7C', (.7, .95), .6, 330, .3), False, False)

        def uv(co, p):
            if co.y > -.02:
                return (-1, -1)
            return (.5 + co.x / .2, (co.z - .283) / .19)
        dat_uv(s.thanao, uv)
        _nuong(s.thanao, ('SOLIDIFY', {'thickness': .007, 'offset': -1}))

        def vanh(z, k, r, m, ten, n=N):
            pts = [diem(z, *noi_suy(z), i / n * 2 * PI, k) for i in range(n + 2)]
            return ong(ten, pts, [r] * len(pts), m, 8)
        s.gau = [vanh(.290, .012, .0052, s.ao, 'gau'), vanh(.488, .03, .011, s.bo, 'bocổ')]
        # mũi chỉ gấu và cổ
        for z, k in ((.303, .02), (.472, .025)):
            for i in range(56):
                a = i / 56 * 2 * PI
                p, q = diem(z, *noi_suy(z), a, k), diem(z, *noi_suy(z), a + .065, k)
                s.gau.append(ong('chi', [p, q], [.0014] * 2, s.chi, 5))
        # gân bo cổ
        for i in range(44):
            a = i / 44 * 2 * PI
            p = diem(.488, *noi_suy(.488), a, .03)
            s.gau.append(ong('gan', [p + V((0, 0, .011)), p + V((math.cos(a), math.sin(a), 0)) * .012, p - V((0, 0, .01))], [.0018] * 3, s.bo, 5))
        # đường may sườn: gờ và hàng chỉ
        for a in (.02, PI - .02):
            pts = [diem(z, *noi_suy(z), a, .012) for z in zs[1:30]]
            s.gau.append(ong('may', pts, [.0026] * len(pts), s.bo, 6))
            for i in range(0, 27, 2):
                s.gau.append(ong('chi', [diem(zs[i + 1], *noi_suy(zs[i + 1]), a + .05, .018), diem(zs[i + 2], *noi_suy(zs[i + 2]), a + .05, .018)], [.0013] * 2, s.chi, 5))
        s.cokho = khoi('co', [((0, .004, .462), (.088, .08, .045))], s.vang, .007, 8, .4)

    def _dau(s):
        NEN = [((0, .012, .852), (.196, .178, .178)), ((0, -.004, .80), (.19, .162, .125)),
                             ((-.086, -.062, .776), (.094, .09, .084)), ((.086, -.062, .776), (.094, .09, .084)),
                             ((0, -.10, .775), (.085, .07, .065)), ((0, .012, .71), (.10, .09, .07))]
        s.dau = khoi('dau', NEN, s.vang, .008, 10, .4)
        s.bvh = BVHTree.FromObject(s.dau, bpy.context.evaluated_depsgraph_get())
        # gờ hốc mắt: viền lông nổi quanh nhãn cầu, gộp liền vào đầu
        go = []
        for b in (-1, 1):
            p = s._mat_da(b * .076, .878)
            for i in range(28):
                a = i / 28 * 2 * PI
                x, z = b * .076 + .082 * math.cos(a), .878 + .082 * math.sin(a)
                q = s._mat_da(x, z)
                if q:
                    go.append(((x, min(q.y, p.y + .006) + .006, z), (.017, .015, .017)))
        bpy.data.objects.remove(s.dau)
        s.dau = khoi('dau', NEN + go, s.vang, .007, 8, .4)
        s.mat_nen = s.bvh            # mắt đặt theo mặt chưa có gờ
        s.bvh = BVHTree.FromObject(s.dau, bpy.context.evaluated_depsgraph_get())
        s.chom = []

    def _mat(s):
        trang = vl('F6F1E6', 'EDE3D6', (.08, .2), 30, 0, phu=1)
        nau, nau2 = vl('7A3C10', '4A2208', (.08, .2), 260, 0, phu=1), vl('B5701C', '8A4A10', (.08, .2), 220, 0, phu=1)
        s.mat = []
        for b in (-1, 1):
            r = .074
            p = s.mat_nen.ray_cast(V((b * .076, -1, .878)), Y)[0]
            c = p + Y * r * .86
            e = {'b': b, 'c': c, 'r': r}
            e['trang'] = cau('trang', (r, r, r), trang, c, 40)
            e['trong'] = chom('trongmat', r * 1.008, math.radians(27), nau)
            e['vong2'] = chom('vongmat', r * 1.014, math.radians(20), nau2)
            e['nguoi'] = chom('nguoi', r * 1.021, math.radians(14), vl('0A0705', None, (.05, .1), 10, 0, phu=1))
            e['dom'] = cau('dom', (r * .095,) * 3, vl('FFFFFF', None, (.05, .05), 10, 0))
            e['dom2'] = cau('dom', (r * .048,) * 3, vl('FFFFFF', None, (.05, .05), 10, 0))
            e['mitren'] = chom('mitren', r * 1.085, math.radians(76), s.mi)
            e['miduoi'] = chom('miduoi', r * 1.065, math.radians(60), s.mi)
            R, g = r * 1.09, math.radians(76)
            e['vien'] = ong('vienmi', [(R * math.sin(g) * math.cos(a), R * math.sin(g) * math.sin(a), R * math.cos(g)) for a in (PI + PI * i / 24 for i in range(25))],
                            [.0025 + .0028 * math.sin(PI * i / 24) for i in range(25)], vl('8A4708', '6E3605', (.5, .7), 60, 0), 8)
            R, g = r * 1.07, math.radians(60)
            e['vien2'] = ong('vienmi2', [(R * math.sin(g) * math.cos(a), R * math.sin(g) * math.sin(a), R * math.cos(g)) for a in (PI + PI * i / 24 for i in range(25))],
                             [.0022] * 25, vl('D98A0A', 'C27606', (.5, .7), 60, 0), 8)
            e['may'] = ong('may', [(i * .01, 0, 0) for i in range(9)], [.01] * 9, vl('5A2E08', '3A1C04', (.6, .85), 90, .8, 600, .004, nhung=.3), 12)
            s.mat.append(e)

    # --- mỏ vịt ---
    def _mo(s):
        s.khop = V((0, -.158, .780))
        s.motren = loft('motren', s._vong_mo(1, 0, 0), s.cam)
        s.moduoi = loft('moduoi', s._vong_mo(-1, 0, 0), s.cam)
        for o, phia in ((s.motren, 1), (s.moduoi, -1)):
            to_mau(o, lambda co, phia=phia: s._mau_mo(co, phia))
        s.luoi = khoi('luoi', [((0, -.035, 0), (.052, .045, .016)), ((0, -.070, .002), (.046, .042, .019)), ((0, -.098, .0), (.030, .026, .013))],
                      vl('FF6F86', 'E84A68', (.25, .45), 40, .5, 220, .003, sss=.4, ten='luoi'), .005)
        s.hong_mieng = cau('trongmieng', (1, 1, 1), vl('3A060C', '52101A', (.7, .9), 20, 0, ten='hong'), (0, 0, 0), 40)
        long_mieng(s.moduoi, vl('6A101C', '8A1E2A', (.6, .85), 30, 0, ten='long-mieng'), s.khop, .052, .062)
        lo, gờ = vl('5A2303', '7A3306', (.6, .8), 60, 0), vl('F07A0C', 'FF9218', (.4, .6), 60, .3, ten='go-mui')
        s.mui = []
        for b in (-1, 1):
            p = s._tren_mo(b * .019, .40)
            s.mui.append(cau('lomui', (.0062, .016, .0035), lo, p + V((0, 0, -.0006)), 20))
            s.mui.append(ong('vanhmui', [p + V((b * .0015 + .0085 * math.cos(a), .019 * math.sin(a), .0006 - .001 * math.cos(a) * b)) for a in (i / 24 * 2 * PI for i in range(26))],
                             [.0022] * 26, gờ, 8))
        # khóe mỏ ăn vào má
        s.khoe = [ong('khoe', [(i * .01, 0, 0) for i in range(9)], [.005] * 9, vl('D4620A', 'B94E05', (.5, .7), 50, .3, ten='khoe'), 10) for _ in range(2)]

    def _tren_mo(s, x, t):
        v = s._vong_mo(1, 0, 0)[round(t * 18)]
        ds = [p for p in v if p.z > s.khop.z]
        return min(ds, key=lambda p: abs(p.x - x))

    def _mau_mo(s, co, phia):
        t = max(0, min(1, (s.khop.y + .012 - co.y) / .175))
        a, b, c = V(lin('F76A08')), V(lin('FF9A14')), V(lin('FFB845'))
        m = a.lerp(b, min(1, t * 1.6)).lerp(c, max(0, t - .65) * 2.2)
        if phia > 0 and t > .92 and abs(co.x) < .022:        # móng mỏ
            m = V(lin('D9710E'))
        if phia < 0:
            m = m * .86
        return (*m, 1)

    def _vong_mo(s, phia, ngang, chu):
        ra = []
        k = s.khop
        tren = phia > 0
        for i in range(19):
            t = i / 18
            dai = (.132 if tren else .120) * (1 - .12 * chu)
            y = -t * dai + .016
            # nửa bề ngang: rộng ở gốc, thắt nhẹ, xòe lại như cái xẻng rồi bo tròn
            w = .096 - .040 * t + .008 * math.exp(-((t - .6) / .25) ** 2)
            w *= (1 + .16 * ngang - .4 * chu) * (1 if tren else 1.03)
            day = (.052 * (1 - t) ** 1.2 + .030) if tren else (.040 - .016 * t)
            if t > .6:
                q = (t - .6) / .4
                w *= math.sqrt(max(.03, 1 - q ** 2.2))
                day *= math.sqrt(max(.1, 1 - q ** 3))
            hech = (.020 * max(0, t - .45) ** 2 / .3) if tren else (.004 + .006 * t)
            goc_m = .040 * (1 - t) ** 2 * (.55 + .6 * ngang)
            v = []
            for j in range(40):
                a = j / 40 * 2 * PI
                cx, sn = math.cos(a), math.sin(a)
                x = w * math.copysign(abs(cx) ** .96, cx)
                if sn * phia > 0:
                    z = day * sn * abs(sn) ** -.15 if sn else 0
                    if tren:        # sống mũi và hai rãnh bên
                        z += .007 * math.exp(-(x / .028) ** 2) * max(0, 1 - t / .75)
                else:
                    z = day * .14 * sn + (0 if tren else .015 * abs(cx) ** 4)      # hàm dưới lõm, có viền
                v.append(V((k.x + x, k.y + y, k.z + z + hech + goc_m * abs(cx) ** 3 + phia * (.0035 if tren else .001))))
            ra.append(v)
        return ra

    def _mo_dat(s, D, mieng):
        mo, ngang, chu = mieng
        for o, phia in ((s.motren, 1), (s.moduoi, -1)):
            o.data.vertices.foreach_set('co', [c for v in s._vong_mo(phia, ngang, chu) for p in v for c in p])
            o.data.update()
        k = s.khop
        U = D @ T(*k) @ Q((-14 * mo, 0, 0)) @ T(*(-k))
        for o in [s.motren, *s.mui]:
            o.matrix_world = U
        K = D @ T(*k) @ Q((48 * min(1, mo), 0, 0))
        s.moduoi.matrix_world = K @ T(*(-k))
        s.luoi.matrix_world = K @ T(0, -.006, .004) @ M.Diagonal((.74, .82, 1, 1))
        s.luoi.hide_render = mo < .4         # ngậm hay hé thì giấu lưỡi
        # họng: bầu tối che phần mặt giữa hai hàm, cao theo độ há
        h = .004 + .052 * min(1, mo)
        zc = k.z - h * .9
        mat = s.bvh.ray_cast(V((0, -1, zc)), Y)[0]
        y = min(mat.y if mat else k.y, k.y) - .001
        s.hong_mieng.matrix_world = D @ T(0, y + .012, zc) @ M.Diagonal((.066 * (1 + .2 * ngang - .45 * chu), .022, h, 1))
        s.hong_mieng.hide_render = mo < .1
        for o in s.khoe:
            o.hide_render = o.hide_viewport = True

    # --- nón: vỏ, mút lót, lỗ thông gió, vành, tem, quai và khóa ---
    def _non(s):
        R = .218
        rz = .87
        o = chom('non', 1, math.radians(95), s.tim, 64)
        o.data.transform(M.Diagonal((R, R * .98, R * rz, 1)))
        _nuong(o, ('SOLIDIFY', {'thickness': .016, 'offset': -1, 'use_even_offset': True}), ('SUBSURF', {'levels': 1, 'render_levels': 1}))
        lo = []
        vi_tri = [(25, -112), (25, -68), (50, -135), (50, -45), (55, -178), (55, -2), (52, 55), (52, 125), (24, 90)]
        for th, ph in vi_tri:
            th, ph = math.radians(th), math.radians(ph)
            d = V((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th) * rz))
            c = cau('dao', (.011, .024, .07), s.den, (0, 0, 0), 24)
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
        s.non_M = T(0, .016, .943) @ Q((-14, 4, 0))
        phu = []
        mut = chom('mutlot', 1, math.radians(93), vl('1C181C', '2E282E', (.85, .95), 90, 1, 260, .006), 48)
        mut.data.transform(M.Diagonal((R * .905, R * .885, R * rz * .9, 1)))
        phu.append(mut)

        def vong(z, rx, ry, r, m, n=64):
            return ong('vanh', [(rx * math.cos(a), ry * math.sin(a), z) for a in (i / n * 2 * PI for i in range(n + 2))], [r] * (n + 2), m, 10)
        z0 = R * rz * math.cos(math.radians(95))
        phu.append(vong(z0, R * .994, R * .974, .0075, vl('5B3A80', '6E479A', (.4, .6), 30, .3, ten='vanhnon')))
        phu.append(vong(z0 - .006, R * .94, R * .92, .009, vl('1C181C', '2E282E', (.85, .95), 90, 1, 260, .006, ten='mutvanh')))
        for i in range(10):                                # miếng mút nhô dưới vành
            a = i / 10 * 2 * PI + .2
            phu.append(khoi('mieng-mut', [((R * .93 * math.cos(a), R * .91 * math.sin(a), z0 - .008), (.016, .016, .009))], vl('26212A', '38303C', (.9, 1), 90, 1, 260, .006, ten='mut2'), .003, 3, .5))

        def tem(ten, th, ph, co, xoay):
            th, ph = math.radians(th), math.radians(ph)
            d = V((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)))
            u = Z.cross(d).normalized() if abs(d.z) < .99 else X
            v = d.cross(u)
            u, v = u * math.cos(xoay) + v * math.sin(xoay), v * math.cos(xoay) - u * math.sin(xoay)
            bm = bmesh.new()
            n = 12
            G = []
            for i in range(n + 1):
                G.append([])
                for j in range(n + 1):
                    p = (d * R + u * co * (i / n - .5) * 2 + v * co * (j / n - .5) * 2).normalized()
                    G[i].append(bm.verts.new((p.x * R * 1.006, p.y * R * .986, p.z * R * rz * 1.006)))
            uv = bm.loops.layers.uv.new()
            for i in range(n):
                for j in range(n):
                    f = bm.faces.new([G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]])
                    for l, (a, b) in zip(f.loops, [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]):
                        l[uv].uv = (a / n, b / n)
            me = bpy.data.meshes.new(ten)
            bm.to_mesh(me)
            bm.free()
            me.materials.append(vl_tranh(ten, nham=(.25, .5)))
            for p in me.polygons:
                p.use_smooth = True
            t = bpy.data.objects.new(ten, me)
            bpy.context.scene.collection.objects.link(t)
            phu.append(t)
        tem('tem-sao', 52, -103, .040, .25)
        tem('tem-te', 66, -52, .034, -.3)
        tem('tem-mat', 60, -150, .036, .15)
        s.phu_non = phu
        # quai bám má, gặp nhau ở khóa dưới cằm
        s.quai = []
        day = vl('2B2622', '453C36', (.75, .95), 80, 1, 700, .003)
        for b in (-1, 1):
            def da(x, y, z):
                p, n, *_ = s.bvh.find_nearest(V((b * x, y, z)))
                return p + n * .0085
            moc = [(.20, .03, .91), (.205, .025, .85), (.195, .0, .79), (.17, -.04, .73), (.12, -.08, .695), (.065, -.10, .678), (.028, -.108, .672)]
            pts = []
            for A, B in zip(moc, moc[1:]):
                for k in range(4):
                    t = k / 4
                    pts.append(da(*[A[i] + (B[i] - A[i]) * t for i in range(3)]))
            s.quai.append(ong('quai', pts, [.0042] * len(pts), day, 8))
            pts2 = [da(.19, .09, .92), da(.202, .07, .87), da(.205, .035, .835), da(.198, .0, .80)]
            s.quai.append(ong('quai2', pts2, [.0036] * 4, day, 8))
            s.quai.append(khoi('ngam', [(pts2[-1], (.006, .01, .01))], s.den, .0025, 2, .6))
        y = s._mat_da(0, .69).y - .009
        nhua = vl('141216', '2A272E', (.3, .5), 60, .4, ten='khoa')
        s.quai += [khoi('khoa', [((x, y, .676), r)], nhua, .0022, 2, .6) for x, r in
                   ((-.008, (.009, .006, .008)), (.008, (.008, .0055, .0065)))]
        s.quai += [ong('ngamkhoa', [(x, y - .011, .683), (x, y - .011, .669)], [.0024] * 2, s.den, 6) for x in (-.011, -.007)]

    # --- cánh tay, tay, chân ---
    def _tay_chan(s):
        s.tay, s.chan = [], []
        for b in (-1, 1):
            d = {'b': b}
            d['ao'] = ong('tayao', [(0, 0, i * .02) for i in range(6)], [.055] * 6, s.ao, 24)
            d['gau'] = ong('gautay', [(i * .01, 0, 0) for i in range(34)], [.007] * 34, s.bo, 8)
            d['chi'] = ong('chitay', [(i * .01, 0, 0) for i in range(34)], [.0015] * 34, s.chi, 5)
            d['canh'] = ong('canh', [(0, 0, i * .02) for i in range(12)], [.04] * 12, s.vang, 20)
            d['ngon'] = [ong('ngon', [(0, 0, i * .02) for i in range(6)], [.02] * 6, s.vang, 14) for _ in range(4)]
            d['ban'] = khoi('ban', [((0, 0, 0), (.040, .034, .040))], s.vang, .005)
            d['khuyu'] = []
            d['huong'] = V((0, 0, -1))
            d['diem'] = bpy.data.objects.new('cam_P' if b < 0 else 'cam_T', None)
            bpy.context.scene.collection.objects.link(d['diem'])
            s.tay.append(d)
            f = {'b': b}
            f['ong'] = ong('ongchan', [(0, 0, i * .01) for i in range(11)], [.03] * 11, s.da_chan, 18)
            f['vay'] = [ong('ngan', [(i * .01, 0, 0) for i in range(22)], [.003] * 22, s.da_chan, 6) for _ in range(3)]
            f['ban'] = s._ban_chan()
            s.chan.append(f)
        # băng cá nhân trên gối trái (bên +X)
        bang = vl('E8B48A', 'D89C74', (.6, .85), 120, .8, 500, .002, ban=('9A8070', .5, 60))
        goc_bang = bpy.data.objects.new('bang', None)
        bpy.context.scene.collection.objects.link(goc_bang)
        for r_, ten, m, dy, w, h in ((.0335, 'bang', bang, 0, .9, .011), (.0345, 'gac', vl('F2E3CC', 'D9C4A8', (.8, .95), 200, 1, 600, .002), 0, .36, .0095)):
            bm = bmesh.new()
            hang = [[bm.verts.new((r_ * math.sin(a), -r_ * math.cos(a), z)) for a in (-w * 1.25 + 2.5 * w * i / 20 for i in range(21))] for z in (-h, -h * .4, h * .4, h)]
            for A, B in zip(hang, hang[1:]):
                for i in range(20):
                    bm.faces.new([A[i], A[i + 1], B[i + 1], B[i]])
            o = vat(ten, bm, m)
            _nuong(o, ('SOLIDIFY', {'thickness': .0016, 'offset': 1}))
            o.parent = goc_bang
        for x in (-.024, -.019, .019, .024):
            for z in (-.005, .002):
                o = cau('cham', (.0012,) * 3, vl('B77F5C', None, (.8, .9), 9, 0), (.0352 * math.sin(x / .033), -.0352 * math.cos(x / .033), z), 8)
                o.parent = goc_bang
        s.bang = goc_bang

    def _ban_chan(s):
        """Bàn chân màng: ba ngón có đốt, gân, móng. Gót ở gốc."""
        g = bpy.data.objects.new('banchan', None)
        bpy.context.scene.collection.objects.link(g)
        ngon = [((-.012, -.01), (-.055, -.085), (-.098, -.142)), ((0, -.015), (-.002, -.10), (.0, -.188)), ((.012, -.01), (.055, -.085), (.098, -.142))]
        parts = []
        # màng: căng giữa các ngón, mép lõm
        bm = bmesh.new()
        duong = [[V((*A, .019)).lerp(V((*B, .014)), t * 2) if t < .5 else V((*B, .014)).lerp(V((*C, .009)), t * 2 - 1) for t in (i / 10 for i in range(11))] for A, B, C in ngon]
        for L, Rr in zip(duong, duong[1:]):
            G = []
            for i in range(11):
                t = i / 10
                G.append([bm.verts.new(L[i].lerp(Rr[i], j / 8) + V((0, .034 * t ** 3 * math.sin(PI * j / 8), -.006 * math.sin(PI * j / 8) * t))) for j in range(9)])
            for A, B in zip(G, G[1:]):
                for j in range(8):
                    bm.faces.new([A[j], A[j + 1], B[j + 1], B[j]])
        mang = vat('mang', bm, s.da_chan)
        _nuong(mang, ('SOLIDIFY', {'thickness': .008, 'offset': 0}), ('SUBSURF', {'levels': 1, 'render_levels': 1}))
        parts.append(mang)
        mong = vl('8A4A20', 'C98A55', (.25, .45), 90, .3, ten='mong')
        for k, (A, B, C) in enumerate(ngon):
            D0 = duong[k]
            pts = [V((0, .006, .024))] + [D0[i] + V((0, 0, .004)) for i in (2, 4, 6, 8, 10)]
            parts.append(ong('ngonchan', pts, [.022, .0165, .0125, .0145, .0105, .0095], s.da_chan, 12))
            d = (D0[10] - D0[8]).normalized()
            parts.append(ong('mong', [D0[10] + V((0, 0, .005)) - d * .004, D0[10] + d * .012 + V((0, 0, .006)), D0[10] + d * .026 + V((0, 0, -.001))], [.0075, .0055, .0012], mong, 10))
            for j in (-1, 1):                 # gân màng
                if (k == 0 and j < 0) or (k == 2 and j > 0):
                    continue
                e = duong[k + j]
                gan = [D0[i].lerp(e[i], .06 + .34 * (i - 3) / 7) + V((0, 0, .0052)) for i in (3, 5, 7, 9)]
                parts.append(ong('gan', gan, [.0026, .0022, .0018, .0008], s.da_chan, 6))
        parts.append(khoi('got', [((0, -.008, .022), (.028, .032, .022))], s.da_chan, .004, 4, .5))
        for o in parts:
            o.parent = g
        return g

    # --- lông: 0 không, 1 nhẹ (cảnh toàn), 2 cận mặt ---
    def long(s, muc):
        if muc == s._muc:
            return
        s._muc = muc
        for m, ds in s.to.items():
            for f in ds:
                f.o.hide_render = f.o.hide_viewport = m != muc
        for f in s.to_tay:
            bpy.data.objects.remove(f.o)
        s.to_tay = []
        if not muc:
            return
        k, day, co = {.5: (.35, .0016, 1.05), 1: (.8, .00105, 1), 2: (2.6, .00055, .85)}[muc]
        if muc not in s.to:
            mui = s.khop

            def mat_loc(p):
                if any((p - e['c']).length < e['r'] * 1.08 for e in s.mat):
                    return 0
                if p.y < -.095 and abs(p.x) < .13 and mui.z - .05 < p.z < mui.z + .045:
                    return 0
                if (s.non_M.inverted() @ p).z > -.045:
                    return 0
                if p.y < -.045:          # mặt trước chỉ có tơ măng
                    return 0
                return .5 if p.z > .85 and p.y < .02 else .9 if p.y < .02 else 1.2

            def mang_loc(p):
                if p.y >= -.02 or any((p - e['c']).length < e['r'] * 1.06 for e in s.mat) or (s.non_M.inverted() @ p).z > -.035:
                    return 0
                return 0 if p.y < -.095 and (p.x / .122) ** 2 + ((p.z - mui.z) / .048) ** 2 < 1 else 1

            def bung_loc(p):
                return 0 if .30 < p.z < .46 else (1.25 if p.y > .12 else 1)
            s.to[muc] = [To(s.dau, int(22000 * k), .015 * co, (0, .35, -1), mat_loc, 3, day=day),
                         To(s.mong, int(8000 * k), .019 * co, (0, .5, -1), bung_loc, 4, mau2='FFE27A', day=day),
                         To(s.cokho, int(3500 * k), .019 * co, (0, .1, -1), None, 5, day=day),
                         # tơ măng ở mặt: ngắn, dựng, rất mảnh để má trông mềm
                         To(s.dau, int(32000 * k), .0095 * co, (0, .3, -1), mang_loc, 9, 'FFCC30', 'FFEA98', day * .42, .9)]
            s.to[muc].append(To(s.duoi[0], int(1800 * k), .016 * co, (0, .7, .5), None, 8, day=day))
            for f, o in zip(s.to[muc], (s.dau, s.mong, s.cokho, s.dau, s.duoi[0])):
                f.o.matrix_world = o.matrix_world
        for i, d in enumerate(s.tay):
            h = V(d.get('huong', (0, 0, -1)))
            s.to_tay.append(To(d['canh'], int(1700 * k), .015 * co, h, None, 10 + i, day=day))
            s.to_tay.append(To(d['ban'], int(700 * k), .010 * co, h, None, 12 + i, day=day))
        s._to_tay_dat()

    def _to_tay_dat(s):
        for i, f in enumerate(s.to_tay):
            d = s.tay[i // 2]
            f.xuoi = np.array(d['huong'], 'f4') if i % 2 == 0 else np.array(d['ban'].matrix_world.to_3x3().inverted() @ V(d['huong']), 'f4')
            f.moi()
            f.o.matrix_world = f.da.matrix_world

    def _dat_van_duoi_chan(s):
        """Đặt ván theo hai bàn chân đã tạo dáng, mặt ván đỡ đúng lòng bàn chân."""
        bpy.context.view_layer.update()
        n = sum((f['ban'].matrix_world.to_3x3().normalized() @ V((0, 0, 1)) for f in s.chan), V()).normalized()

        def long_ban(g):
            # tâm lòng bàn chân: giữa phần màng, hạ xuống điểm thấp nhất dọc theo pháp tuyến
            ds = [o.matrix_world @ v.co for o in [g, *g.children_recursive] if o.type == 'MESH' for v in o.data.vertices]
            tam = V([(min(p[i] for p in ds) + max(p[i] for p in ds)) / 2 for i in range(3)])
            return tam + n * (min(p.dot(n) for p in ds) - tam.dot(n))
        a, b = (long_ban(f['ban']) for f in s.chan)
        if a.x > b.x:
            a, b = b, a
        x = (b - a).normalized()
        n = (n - x * n.dot(x)).normalized()
        if s.van is None:
            s.van = VAN.dung()
        bpy.context.view_layer.update()
        nguoc = s.van.matrix_world.inverted()
        cao = max((nguoc @ o.matrix_world @ v.co).z for o in s.van.children_recursive if o.type == 'MESH'
                  for v in o.data.vertices if abs((nguoc @ o.matrix_world @ v.co).x) < 2.5)
        R = M((x, n.cross(x), n)).transposed().to_4x4()
        s.van.matrix_world = T(*((a + b) / 2 - n * (cao * .072 + .004))) @ R @ M.Scale(.072, 4)

    def _keo_ao(s, keo):
        """Ai đó túm gáy: vải quanh gáy bị kéo nhọn lên."""
        if keo == getattr(s, '_keo', 0):
            return
        s._keo = keo
        if not hasattr(s, '_goc_ao'):
            s._goc_ao = {}
            for o in [s.thanao, *s.gau]:
                co = np.empty(len(o.data.vertices) * 3, 'f4')
                o.data.vertices.foreach_get('co', co)
                s._goc_ao[o] = co.reshape(-1, 3)
        dinh, huong = np.array((0, .10, .47), 'f4'), np.array((0, .07, .15), 'f4')
        for o, co in s._goc_ao.items():
            w = np.exp(-(np.linalg.norm(co - dinh, axis=1) / .085) ** 2)
            o.data.vertices.foreach_set('co', (co + w[:, None] * huong * keo).astype('f4').ravel())
            o.data.update()

    # --- đặt dáng ---
    def dat(s, khung, goc=(0, 0, 0, 0), hong=(0, 0, 0), bung=(0, 0, 0), nguc=(0, 0, 0), co=(0, 0, 0), dau=(0, 0, 0), nen=1.,
            tayT=(.215, -.03, .27), tayP=(-.245, -.075, .50), chanT=(.095, -.01, 0), chanP=(-.095, -.01, 0),
            bantayT=.45, bantayP=.75, nhin=(0, 0), miT=.3, miP=.3, mayT=0., mayP=0., nghieng=0., mieng=(0, 0, 0), ma=0.,
            goT=0., goP=0., xoay_chanT=16., xoay_chanP=-16., duoi=(0, 0), van=None, nga=(0, 0), vuon=1., vuon_chan=1., xoe=.3, keo=0., tren_van=False, khoanh=0.):
        """Như mốc 1. duoi = (nhấc, quật ngang) độ, tính sẵn bằng lò xo. van: Matrix đặt ván (đơn vị ván), None = dựng bên tay phải."""
        thao(s)
        G = T(*goc[:3]) @ Q((0, 0, goc[3])) @ T(0, 0, .35) @ Q((nga[0], nga[1], 0)) @ T(0, 0, -.35)

        def khop(cha, p, a):
            return cha @ T(*p) @ Q(a) @ T(*(-V(p)))
        H = khop(G, (0, 0, .17), hong)
        B = khop(H, (0, 0, .28), bung)
        N = khop(B, (0, 0, .37), nguc)
        C = khop(N, (0, 0, .47), co)
        Dg = khop(C, (0, 0, .50), (dau[0], dau[1] + nghieng, dau[2]))
        D = Dg @ T(0, -.012, TAM_DAU) @ M.Scale(CO_DAU, 4) @ T(0, 0, -.825)
        s.M = {'goc': G, 'hong': H, 'bung': B, 'nguc': N, 'co': C, 'dau': Dg, 'lung': N @ T(0, .15, .38), 'dinh': D @ T(0, .016, 1.14)}
        s.mong.matrix_world = H
        s.thanao.matrix_world = B
        s._keo_ao(keo)
        for o in s.gau:
            o.matrix_world = B
        s.cokho.matrix_world = C
        for i, o in enumerate(s.duoi):
            o.matrix_world = H @ T(0, .19, .285) @ Q((duoi[0], 0, duoi[1])) @ T(0, -.19, -.285)
        s.dau.matrix_world = D
        for o in [*s.chom, *s.quai]:
            o.matrix_world = D
        s.non.matrix_world = D @ s.non_M
        for o in s.phu_non:
            o.matrix_world = D @ s.non_M
        s._mat_dat(D, nhin, miT, miP, mayT, mayP, ma)
        for e, may in zip(s.mat, (mayP, mayT)):
            c, r_, b = e['c'], e['r'], e['b']
            pts = []
            for i in range(9):
                t = i / 8
                x = c.x + b * (-.034 + .072 * t)
                z = c.z + r_ * 1.13 + .010 * math.sin(PI * t) + min(0, may) * (.012 + .034 * (1 - t)) + max(0, may) * .014
                p = s.bvh.ray_cast(V((x, -1, z)), Y)[0]
                pts.append(V((x, min(p.y if p else c.y - r_, c.y - math.sqrt(max(0, (r_ * 1.1) ** 2 - (x - c.x) ** 2 - (z - c.z) ** 2))) - .006, z)))
            doi_ong(e['may'], pts, [.0055, .0075, .0088, .009, .0085, .0075, .006, .0045, .003])
        for e in s.mat:                       # mắt hai tầng màu và hai đốm sáng
            e['vong2'].matrix_world = e['trong'].matrix_world
            e['dom2'].matrix_world = T(*(D @ (e['c'] + V((.016, -e['r'] * 1.0, -.016)))))
            e['dom2'].hide_render = e['dom'].hide_render
            a = e['miduoi'].matrix_world
            e['vien2'].matrix_world = a
        s._mo_dat(D, mieng)

        goc_R = G.to_3x3().normalized()
        for d, dich, nam in zip(s.tay, (tayP, tayT), (bantayP, bantayT)):
            b = d['b']
            vai = N @ V((b * .122, .008, .428))
            khuyu, co_tay = ik(vai, G @ V(dich), s.CANH * vuon, s.CANG * vuon, goc_R @ V((b, .5 - 1.3 * khoanh, -.15 - .6 * khoanh)))
            t = (khuyu - vai).normalized()
            mep = vai.lerp(khuyu, .6)
            u = t.orthogonal().normalized()
            w = t.cross(u)
            doi_ong(d['ao'], [vai - t * .02, vai.lerp(mep, .25), vai.lerp(mep, .5), vai.lerp(mep, .75), vai.lerp(mep, .9), mep], [.058, .058, .053, .049, .050, .051])
            vg = [(u * math.cos(a) + w * math.sin(a)) for a in (i / 31 * 2 * PI for i in range(34))]
            doi_ong(d['gau'], [mep + t * .03 + q * .048 for q in vg], [.0062] * 34)
            doi_ong(d['chi'], [mep + t * .012 + q * .0545 for q in vg], [.0014] * 34)
            doi_ong(d['canh'], [vai.lerp(khuyu, i / 4) for i in range(5)] + cong(khuyu, khuyu.lerp(co_tay, .5), co_tay, 6),
                    [.036, .037, .038, .039, .040, .042, .042, .042, .041, .038, .035, .031])
            h = (co_tay - khuyu).normalized()
            d['huong'] = h
            d['ban'].matrix_world = T(*(co_tay + h * .012))
            trong = goc_R @ V((-b, -.6, 0))
            trong = (trong - h * trong.dot(h)).normalized()
            canh = h.cross(trong).normalized()
            for i, o in enumerate(d['ngon']):
                if i == 3:
                    g0 = co_tay + h * .01 + canh * b * -.032 + trong * .012
                    h0, L = (h * .5 + canh * b * -.8 + trong * .3).normalized(), .052
                else:
                    g0 = co_tay + h * .03 + canh * (i - 1) * .025
                    h0, L = (h + canh * (i - 1) * xoe).normalized(), .072 - abs(i - 1) * .008
                p, hh, pts = g0.copy(), h0.copy(), [g0]
                for j in range(5):
                    hh = (hh + trong * nam * .72).normalized()
                    p = p + hh * L / 5
                    pts.append(p)
                doi_ong(o, pts, [.021, .020, .019, .0175, .015, .0105])
            ngoai = goc_R @ V((b * .6, 1, -.2))
            x = (ngoai - t * ngoai.dot(t) * .3).normalized()
            z = t.orthogonal().normalized()
            z = (t - x * t.dot(x)).normalized()
            for o in d['khuyu']:
                o.matrix_world = T(*(khuyu + x * .022)) @ M((x, z.cross(x), z)).transposed().to_4x4()
            d['diem'].matrix_world = T(*(co_tay + h * .045 + trong * .03))
            s.M['bantayP' if b < 0 else 'bantayT'] = d['diem'].matrix_world.copy()

        for f, dich, go, xo in zip(s.chan, (chanP, chanT), (goP, goT), (xoay_chanP, xoay_chanT)):
            b = f['b']
            ben = H @ V((b * .074, .004, .17))
            F = G @ T(*dich) @ Q((0, 0, xo)) @ Q((-go, 0, 0))
            co_chan = F @ V((0, 0, .034))
            goi, that = ik(ben, co_chan, s.DUI * vuon_chan, s.ONG * vuon_chan, G.to_3x3() @ V((b * .25, -1, 0)))
            duong = [ben.lerp(goi, i / 4) for i in range(5)] + [goi.lerp(that, i / 6) for i in range(1, 7)]
            doi_ong(f['ong'], duong, [.045, .042, .038, .034, .034, .031, .027, .025, .0245, .026, .030])
            h = (that - goi).normalized()
            u = h.orthogonal().normalized()
            w = h.cross(u)
            for j, o in enumerate(f['vay']):
                t_ = .5 + .15 * j
                rr = .0272 - .001 * j
                doi_ong(o, [goi.lerp(that, t_) + (u * math.cos(a) + w * math.sin(a)) * rr for a in (i / 19 * 2 * PI for i in range(22))], [.0022] * 22)
            f['ban'].matrix_world = (F if (that - co_chan).length < 1e-3 else T(*(that - co_chan)) @ F) @ M.Scale(1.06, 4)
            if b > 0:
                giua = goi.lerp(that, .12)
                truoc = G.to_3x3() @ V((0, -1, 0))
                truoc = (truoc - h * truoc.dot(h)).normalized()
                len_ = -h
                s.bang.matrix_world = T(*giua) @ M((len_.cross(-truoc).normalized(), -truoc, len_)).transposed().to_4x4() @ Q((0, -22, 0)) @ M.Scale(1.04, 4)

        if van is None:
            van = G @ T(-.278, -.06, .293) @ Q((0, 0, 14)) @ M((Z, X, Y)).transposed().to_4x4() @ M.Scale(.072, 4)
        s.van.matrix_world = van
        if s._muc:
            for f in s.to[s._muc]:                # lông tơ đi theo khối da của nó
                f.o.matrix_world = f.da.matrix_world
            s._to_tay_dat()
        neo(s, goc, nen)
        if tren_van:
            s._dat_van_duoi_chan()


# ---------- bộ có sẵn cho người diễn ----------
def dung_khong(t):
    """Tật đứng không (giây, lặp mỗi 2 giây): gõ chân trái, thở, chớp."""
    go = 24 * max(0, math.sin(t * 4 * PI)) ** .6
    tho = math.sin(t * PI)
    chop = max(0, 1 - abs((t % 2) - 1.3) / .08)
    return dict(goc=(0, 0, 0, -10), hong=(0, -3, 0), dau=(-2 + tho, 6, 14), nen=1 + .01 * tho, goT=go, chanT=(.13, -.05, .004),
                nhin=(-.3, 0), miT=.36 + .64 * chop, miP=.3 + .7 * chop, mayT=.15, mayP=-.8, mieng=(.34, .85, 0), ma=.3, duoi=(5 * go / 24, 0))


def _van_chan(x, y, z, nghieng=0, xoay=0):
    """Ván nằm ngang (trục dài theo X) tại điểm (x, y, z)."""
    return T(x, y, z) @ Q((0, nghieng, xoay)) @ M.Scale(.072, 4)


# năm dáng của tập 2: thân cong một đường, hông lệch vai, đầu ngả ngược, ngón xòe, nén giãn
DANG = {
    'te': dict(goc=(0, 0, .17, 24), nga=(-52, -12), hong=(-14, 10, 0), nguc=(10, -8, 12), dau=(26, -16, -10), nen=1.14, vuon=1.35, vuon_chan=1.9, xoe=.75,
               tayT=(.38, -.04, .60), tayP=(-.34, -.12, .66), bantayT=0, bantayP=0, chanT=(.19, -.27, .20), chanP=(-.07, -.29, .11),
               goT=45, goP=25, nhin=(-.1, -.3), miT=0, miP=0, mayT=1, mayP=1, mieng=(1., .15, .1), van=_van_chan(-.34, -.10, .20, 50, 30)),
    'bay': dict(goc=(0, 0, .30, -34), nga=(14, 8), nen=.83, hong=(-16, 6, 0), bung=(6, 0, 0), nguc=(12, -10, -10), dau=(-30, 12, 22), xoe=.7, vuon=1.4,
                tayT=(.30, .20, .40), tayP=(-.29, .24, .30), bantayT=0, bantayP=0, chanT=(.14, -.06, .01), chanP=(-.13, .03, .01), vuon_chan=1.25,
                miT=.1, miP=.1, mayT=-.7, mayP=-.7, mieng=(.8, 1., 0), ma=.45, duoi=(22, 0), tren_van=True),
    'hoang': dict(goc=(0, 0, .02, -12), nga=(-16, 6), nen=1.22, hong=(8, -12, 0), bung=(-8, 6, 0), nguc=(-10, 14, 10), dau=(6, -18, -8), xoe=.85, vuon=1.6,
                  tayT=(.26, -.14, .72), tayP=(-.40, -.04, .50), bantayT=0, bantayP=0, chanT=(.17, -.09, 0), chanP=(-.14, .04, .035), goP=-26, vuon_chan=1.3,
                  miT=0, miP=0, mayT=1, mayP=1, nhin=(0, .1), mieng=(1., -.15, .2), duoi=(26, 14), van=_van_chan(.36, .12, .05, 0, -40)),
    'moc-ao': dict(goc=(0, 0, .30, 22), nga=(26, -14), nen=.84, hong=(-24, 12, 0), bung=(-10, 0, 0), dau=(20, -18, 6), keo=1., xoe=.55, vuon=1.2,
                   tayT=(.31, -.10, .27), tayP=(-.27, -.16, .20), bantayT=.1, bantayP=.1, chanT=(.16, -.12, .08), chanP=(-.04, -.07, -.01), vuon_chan=1.5,
                   goT=-35, goP=-45, miT=1, miP=1, mayT=-1, mayP=-1, mieng=(.55, 1., 0), ma=1., duoi=(-18, 16), van=T(0, 0, -5)),
    'ngau-ngo': dict(goc=(0, 0, .0, -18), nga=(-7, 0), hong=(0, -9, 0), nguc=(-12, 8, 0), dau=(-22, 12, 16), nen=1.06, vuon=1.5,
                     tayT=(-.135, -.175, .405), tayP=(.13, -.215, .372), bantayT=.7, bantayP=.7, khoanh=1., xoe=.55,
                     miT=.02, miP=.2, mayT=.9, mayP=-.2, nhin=(.6, .4), mieng=(.3, -.25, .5),
                     chanT=(.14, -.05, 0), chanP=(-.11, .0, 0), goT=14, van=_van_chan(.34, .10, .05, 0, 70)),
}


def di_bo(pha):
    w = pha * 2 * PI
    d = dict(goc=(0, 0, .012 * abs(math.cos(w)) - .006, 0), hong=(0, 9 * math.sin(w), 8 * math.sin(w)),
             nguc=(3, -5 * math.sin(w), -9 * math.sin(w)), dau=(-2 * math.cos(2 * w), -4 * math.sin(w), 3 * math.sin(w)),
             duoi=(9 * math.sin(2 * w), -20 * math.sin(w)), miT=.28, miP=.28)
    for ten, b, p in (('T', 1, w), ('P', -1, w + PI)):
        nhac = max(0, math.cos(p))
        d['chan' + ten] = (b * .10, -.055 * math.sin(p), .045 * nhac)
        d['go' + ten] = -20 * nhac * math.sin(p)
        d['tay' + ten] = (b * .24, .09 * math.sin(p), .29 + .025 * max(0, -math.sin(p)))
        d['bantay' + ten] = .25
    return d


def dung():
    goc._VL.clear()
    _VL.clear()
    truoc = set(bpy.data.objects)
    s = Vit()
    s._cua_toi = [o for o in bpy.data.objects if o not in truoc and o.parent is None]
    s._neo = None
    return s


def chup(f, w=720, h=1280, mau=20, ti=1., may=(0, -3.4, .80), nhin=(0, 0, .50), goc_may=22.):
    goc.phong_chup(f, w, h, mau, ti, may, nhin, goc_may, .035)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('ra', help='ảnh, hoặc thư mục khi dùng --bang')
    ap.add_argument('--bang', choices=['mat', 'mieng', 'di', 'khong', 'dang'])
    ap.add_argument('--goc', type=float, help='xoay người: 0 chính diện, -90 nghiêng')
    ap.add_argument('--long', type=float, default=1)
    ap.add_argument('--mau', type=int, default=20)
    ap.add_argument('--ti', type=float, default=1.)
    a = ap.parse_args()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    t0 = time.time()
    vit = dung()
    vit.long(a.long)
    print('DUNG %.1fs' % (time.time() - t0))
    can = dict(w=360, h=360, may=(-.12, -2.2, .76), nhin=(0, -.06, .70), goc_may=15.5)
    than = dict(w=360, h=640)
    if not a.bang:
        dang = dung_khong(.12)
        if a.goc is not None:
            dang.update(goc=(0, 0, 0, a.goc), dau=(-2, 0, 0), nhin=(0, 0), hong=(0, 0, 0))
            if a.goc:
                dang.update(van=T(.40, .12, .293) @ M((Z, X, Y)).transposed().to_4x4() @ M.Scale(.072, 4), tayP=(-.21, -.03, .28), bantayP=.45, chanT=(.095, -.01, 0), goT=0)
        ds = [(a.ra, dang, {})]
    elif a.bang == 'mat':
        ds = [('%s/%s.png' % (a.ra, k), dict(v), can) for k, v in MAT.items()]
    elif a.bang == 'mieng':
        ds = [('%s/%s.png' % (a.ra, k), dict(mieng=v, miT=.25, miP=.25), can) for k, v in MIENG.items()]
    elif a.bang == 'dang':
        ds = [('%s/%s.png' % (a.ra, k), dict(v), dict(may=(0, -3.6, 1.0), nhin=(0, 0, .55), goc_may=23)) for k, v in DANG.items()]
    elif a.bang == 'di':
        ds = [('%s/di%d.png' % (a.ra, i), dict(di_bo(i / 8), goc=di_bo(i / 8)['goc'][:3] + (-40,), van=T(0, 0, -5)), than) for i in range(8)]
    else:
        ds = [('%s/khong%d.png' % (a.ra, i), dung_khong(i / 16), than) for i in range(8)]
    for i, (f, dang, may) in enumerate(ds):
        t1 = time.time()
        vit.dat(i, **dang)
        chup(f, mau=a.mau, ti=a.ti, **may)
        print('KHUNG %d %.1fs' % (i, time.time() - t1))
