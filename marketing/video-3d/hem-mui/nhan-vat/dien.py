"""Lớp diễn chung cho Vịt và Gà (và ai có .dat cùng kiểu).

    dat(nv, khung, dang, net=None, mieng=None, vi_tri=(0, 0, 0), xoay=0)

dang: tên trong DANG của nhân vật, dict thông số, hoặc (dáng_a, dáng_b, k) để trộn.
net: tên nét mặt trong MAT. mieng: tên trong MIENG, số 0..1 hoặc bộ (há, rộng, chu).
Đuôi, mào, lông cổ theo quán tính: gọi quan_tinh() cho cả đoạn trước khi dựng.
"""
import inspect, sys
import numpy as np
from mathutils import Vector as V, Matrix as M
import goc
from goc import T, Q, MAT, MIENG


def muot(k):
    k = min(1, max(0, k))
    return k * k * (3 - 2 * k)


def _mac_dinh(nv):
    return {p.name: p.default for p in list(inspect.signature(nv.dat).parameters.values())[1:]}


def _day_du(nv, dang):
    mod = sys.modules[type(nv).__module__]
    if type(nv).__module__ == '__main__':
        mod = sys.modules['__main__']
    if isinstance(dang, str):
        dang = mod.DANG[dang]
    if isinstance(dang, tuple):
        return tron(nv, *dang)
    return dict(_mac_dinh(nv), **dang)


def tron(nv, a, b, k):
    """Trộn hai dáng; k ngoài 0..1 là lấy đà (âm) hoặc lố đà (quá 1)."""
    a, b = _day_du(nv, a), _day_du(nv, b)
    ra = {}
    for ten in a:
        x, y = a[ten], b[ten]
        if isinstance(x, bool) or isinstance(y, bool) or x is None or y is None:
            ra[ten] = y if k > .5 else x
        elif isinstance(x, M):
            ra[ten] = x.lerp(y, min(1, max(0, k)))
        elif isinstance(x, (tuple, list)):
            ra[ten] = tuple(p + (q - p) * k for p, q in zip(x, y))
        else:
            ra[ten] = x + (y - x) * k
    for ten in ('miT', 'miP', 'ma', 'xoe', 'bantayT', 'bantayP', 'keo'):
        if ten in ra:
            ra[ten] = min(1, max(0, ra[ten]))
    if 'nen' in ra:
        ra['nen'] = min(1.25, max(.8, ra['nen']))
    return ra


def thong_so(nv, dang, net=None, mieng=None, vi_tri=(0, 0, 0), xoay=0):
    d = _day_du(nv, dang)
    if net is not None:
        d.update(MAT[net] if isinstance(net, str) else net)
    if mieng is not None:
        if isinstance(mieng, str):
            mieng = MIENG[mieng]
        elif not isinstance(mieng, (tuple, list)):
            mieng = (mieng, d['mieng'][1], d['mieng'][2])
        d['mieng'] = tuple(mieng)
    x, y, z, q = d['goc']
    R = Q((0, 0, xoay))
    p = R @ V((x, y, z)) + V(vi_tri)
    d['goc'] = (p.x, p.y, p.z, q + xoay)
    if isinstance(d.get('van'), M):
        d['van'] = T(*vi_tri) @ R @ d['van']
    return d


def lo_xo(muc_tieu, cung=.22, can=.70):
    """Chuỗi giá trị theo khung -> chuỗi trễ nhịp rồi nảy."""
    x, v, ra = muc_tieu[0], 0., []
    for t in muc_tieu:
        v = (v + (t - x) * cung) * can
        x += v
        ra.append(x)
    return ra


def quan_tinh(ds):
    """Thêm độ trễ cho đuôi, mào, lông cổ vào cả chuỗi thông số (mỗi khung một dict từ thong_so)."""
    cao = [d['goc'][2] - (d['nen'] - 1) * -.3 for d in ds]
    nghieng = [d['nga'][1] + d['hong'][1] + d['goc'][3] * .3 for d in ds]
    dau = [d['dau'][1] + d['goc'][3] * .3 + d['nga'][1] for d in ds]
    tre = lambda x, c, k: [a - b for a, b in zip(lo_xo(x, c, k), x)]
    dz, dx, dd = tre(cao, .25, .72), tre(nghieng, .20, .72), tre(dau, .35, .65)
    for i, d in enumerate(ds):
        kep = lambda v, m: max(-m, min(m, v))
        d['duoi'] = (d['duoi'][0] + kep(dz[i] * 160, 30), d['duoi'][1] + kep(dx[i] * 1.2, 30))
        if 'mao' in d:
            d['mao'] = d['mao'] + kep(dd[i] * .8, 18)
        d['long_co'] = (kep(dx[i] * .02, .6), kep(-dz[i] * 3, .6))
    return ds


def ap(nv, khung, d):
    d = dict(d)
    lac = d.pop('long_co', None)
    nv.dat(khung, **d)
    if lac is not None:
        for f in nv.to.get(nv._muc, []):
            if f.da == nv.cokho:
                if not hasattr(f, 'xuoi0'):
                    f.xuoi0 = f.xuoi.copy()
                f.xuoi = f.xuoi0 + np.array((lac[0], 0, lac[1]), 'f4')
                f.moi()


def dat(nv, khung, dang, net=None, mieng=None, vi_tri=(0, 0, 0), xoay=0):
    ap(nv, khung, thong_so(nv, dang, net, mieng, vi_tri, xoay))
