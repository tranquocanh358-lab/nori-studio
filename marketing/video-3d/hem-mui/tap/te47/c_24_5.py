# 24,5–27,4 s: đáp nén người, sướng một giây, thấy tường loa, "Ê, thắng sao? Thắng sao?" (25,4–26,6), máy dí gần, loa tràn khung.
from chung47 import *
from c_21 import dat_tren_van, duong_di, LUOT

KHUNG = (24.5, 27.4)
C = None
NEN = dict(vit.DANG['bay'], goc=(0, 0, 0, 0), nen=.8, nga=(14, 0), dau=(8, 0, -40), tayT=(.31, .04, .24), tayP=(-.31, .06, .26), mieng=(.25, .6, 0),
           miT=.9, miP=.9, mayT=-.5, mayP=-.5, tren_van=True)
SUONG = dict(vit.DANG['hoang'], goc=(0, 0, 0, 0), nga=(-6, 4), nen=1.08, dau=(-6, 8, -28), nhin=(0, .2), miT=.75, miP=.75, ma=1., mayT=.4, mayP=.4,
             mieng=(.8, 1., 0), tayT=(.24, -.10, .74), tayP=(-.30, -.10, .62), chanT=(.14, -.06, 0), chanP=(-.13, .02, 0), goT=0, goP=0, van=None, tren_van=True)
HOANG = dict(SUONG, nen=1.16, dau=(4, -8, 8), miT=0, miP=0, ma=0, mayT=1, mayP=1, nhin=(0, 0), tayT=(.40, -.06, .62), tayP=(-.40, -.02, .46), xoe=.9)
LOI = [(25.42, .16), (25.62, .14), (25.80, .20), (26.10, .18), (26.32, .22)]   # nhịp các tiếng trong câu thoại


def _bao():
    """Độ to của câu thoại theo từng khung hình (0..1), đọc từ đúng lượt thu đã chọn."""
    import json, numpy as np, soundfile as sf
    T_ = os.path.join(H, 'tieng/te-47')
    chon = json.load(open(os.path.join(T_, 'chon.json')))
    k = chon['8'] if isinstance(chon, dict) else chon[8]
    ten = k if isinstance(k, str) else '08-vit-%d.flac' % k
    x, r = sf.read(os.path.join(T_, os.path.basename(ten)))
    x = x.mean(1) if x.ndim > 1 else x
    co = np.abs(x) > .02 * np.abs(x).max()
    x = x[np.argmax(co):len(x) - np.argmax(co[::-1])]             # cắt lặng hai đầu như am47
    n = max(1, int(r / FPS))
    e = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in range(0, len(x), n)])
    return np.clip(e / np.percentile(e, 92), 0, 1) ** .8


BAO = []


def ha(t):
    if not len(BAO):
        BAO.extend(_bao())
    i = int(round((t - 25.4) * FPS))
    return float(BAO[i]) if 0 <= i < len(BAO) else 0.


def dung():
    global C
    C = Canh(['vit'])
    return C


def cho_tren_duong(t):
    """Đáp xong lao thẳng về chồng loa; 27,4 còn cách mặt loa một quãng ngắn."""
    td = duong_di(24.5)
    het = duong.HET_VIT - .22
    u = (t - 24.5) / (27.4 - 24.5)
    return duong.duong_vit(td + (het - td) * (u * .55 + .45 * u * u))


def dat(t):
    v = C.dv['vit']
    cho = cho_tren_duong(t)
    if t < 25.0:
        d = dien.thong_so(v.nv, (NEN, SUONG, muot(24.62, 24.95, t) * (1.15 - .15 * muot(24.9, 25.0, t))))
    else:
        d = dien.thong_so(v.nv, (SUONG, HOANG, muot(25.18, 25.38, t) * (1.2 - .2 * muot(25.38, 25.55, t))))
    if 25.4 <= t < 26.65:
        h = ha(t)
        d['mieng'] = (.25 + .75 * h, -.1 + .3 * (1 - h), .25 * (1 - h))
    elif t >= 26.65:
        d['mieng'] = (1., -.2, .4)
    d['tren_van'], d['van'] = True, None
    lay = muot(25.3, 25.6, t)
    d['tayT'] = (d['tayT'][0], d['tayT'][1], d['tayT'][2] + .05 * lay * math.sin(t * 24))
    d['tayP'] = (d['tayP'][0], d['tayP'][1], d['tayP'][2] - .05 * lay * math.sin(t * 24))
    d['duoi'] = (10 * math.sin(t * 21) * lay, 16 * math.sin(t * 15))
    dat_tren_van(v, cho, d, int(t * 30))
    bpy.context.view_layer.update()
    p = V(cho.p)
    h = V(cho.h).normalized()
    dau = v.nv._neo.matrix_world @ v.nv.M['dau'] @ V((0, 0, .66))
    mat = (v.cum.matrix_world.to_3x3() @ V((0, -1, 0))).normalized()           # hướng mặt Vịt
    C.cam.clip_start = .48 if 25.32 <= t < 26.7 else .03    # cận mặt: cắt bỏ quầy, sào chắn giữa máy và Vịt
    if t < 25.32:                                  # đáp: nén rồi sướng, máy trước mặt
        vi = p + mat * (2.5 - .4 * muot(24.5, 25.32, t)) + h * .5 + V((0, 0, .45))
        C.quay(vi, p + V((0, 0, .46)), mm=36, lac=3 * math.exp(-(t - 24.5) * 9) * math.sin(t * 60))
    elif t < 26.7:                                 # dí sát mặt lúc kêu
        k = muot(25.32, 26.6, t)
        ngang = (mat + h * (.55 - .2 * k)).normalized()
        vi = dau + ngang * (1.55 - .65 * k) + V((0, 0, .02 - .08 * k))
        rung = V((0, 0, .006 * math.sin(t * 55)))
        C.quay(vi + rung, dau + V((0, 0, -.02)), mm=34, lac=5 * math.sin(t * 9) * k)
    else:                                          # nhìn qua đầu Vịt: tường loa tràn khung
        k = muot(26.7, 27.4, t)
        vi = dau - h * (.95 - .35 * k) + V((-.12, 0, .30))
        C.quay(vi, V((duong.LOA[0], duong.LOA[1], 1.0 + .4 * k)), mm=28 + 24 * k)
    C.roi(p)
