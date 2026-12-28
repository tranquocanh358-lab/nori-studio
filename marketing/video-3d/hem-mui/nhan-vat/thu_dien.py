# Clip thử 2 giây: Vịt từ "bay" sang "hoảng", có lấy đà và lố đà. python thu_dien.py THUMUC [--tu 0 --den 47 --buoc 1]
import argparse, os, bpy
import vit, dien

# giữ "bay" -> nhún sâu lấy đà -> bật sang "hoảng", lố đà rồi dội về
NHUN = dict(vit.DANG['bay'], nen=.8, goc=(0, 0, .22, -34), nga=(22, 8), dau=(-8, 10, 14), tayT=(.27, .10, .24), tayP=(-.27, .13, .22), mieng=(.1, .3, .3),
            miT=.45, miP=.45, mayT=-1., mayP=-1.)
DA = [(0, 0), (9, 0), (18, 1.08), (21, 1)]                                        # trộn bay -> nhún
BAT = [(21, 0), (26, 1.22), (31, .9), (35, 1.05), (39, 1), (47, 1)]               # trộn nhún -> hoảng
ROI = 21                                                                          # từ khung này ván rời chân


def muc(moc, i):
    for (a, x), (b, y) in zip(moc, moc[1:]):
        if a <= i <= b:
            return x + (y - x) * dien.muot((i - a) / (b - a))


ap = argparse.ArgumentParser()
ap.add_argument('ra')
ap.add_argument('--tu', type=int, default=0)
ap.add_argument('--den', type=int, default=47)
ap.add_argument('--buoc', type=int, default=1)
ap.add_argument('--mau', type=int, default=12)
a = ap.parse_args()
bpy.ops.wm.read_factory_settings(use_empty=True)
nv = vit.dung()
nv.long(1)
ds = []
for i in range(48):
    if i <= ROI:
        d = dien.thong_so(nv, ('bay', NHUN, muc(DA, i)))
    else:
        d = dien.thong_so(nv, (NHUN, 'hoang', muc(BAT, i)))
    d['tren_van'] = i <= ROI
    d['van'] = None
    ds.append(d)
# ván văng ra khi Vịt bật khỏi nó, bay từ chỗ cũ tới chỗ nằm trong dáng "hoảng"
dau_van = None
dich = vit.DANG['hoang']['van']
for i, d in enumerate(dien.quan_tinh(ds)):
    if not d['tren_van']:
        d['van'] = dau_van.lerp(dich, dien.muot((i - ROI) / 9))
    dien.ap(nv, i, d)
    if d['tren_van']:
        bpy.context.view_layer.update()
        dau_van = nv.van.matrix_world.copy()
    if a.tu <= i <= a.den and i % a.buoc == 0:
        vit.chup(os.path.join(a.ra, '%03d.png' % i), w=270, h=480, mau=a.mau)
