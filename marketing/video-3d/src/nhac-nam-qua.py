# python3 nhac-nam-qua.py su-kien.json ra.wav
# "Săn Aura qua năm quả": nhạc Tết tự soạn (nhac-tet.py --lap, 120 nhịp/phút, 48 giây, nối vòng) cộng tiếng động theo mốc của cảnh.
import json, sys, subprocess, tempfile, os
from scipy.io import wavfile
from scipy.signal import resample_poly
from tieng_hoat_hinh import *
E = json.load(open(sys.argv[1])); D = E['dai']; M = E['T']; N = int(R * D); BAY = .62
tam = os.path.join(tempfile.mkdtemp(), 'n.wav'); subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nhac-tet.py'), '--lap', tam], check=True)
r0, x = wavfile.read(tam); x = x.astype(float); x /= np.abs(x).max()
if r0 != R: x = resample_poly(x, R, r0, axis=0)
x = np.resize(x[:N], (N, 2)) if len(x) >= N else np.pad(x, ((0, N - len(x)), (0, 0)))
le = np.zeros((N, 2))
def add(s, t, g=1.0, pan=0.0):
    i = np.arange(len(s)) + int(round(t * R)); i %= N
    np.add.at(le[:, 0], i, s * g * min(1, 1 - pan)); np.add.at(le[:, 1], i, s * g * min(1, 1 + pan))
nl = lambda *a: tron(*[np.concatenate([np.zeros(int(R * t)), s]) for t, s in a])
im = np.ones(N); tt_ = np.arange(N) / R
def nhuong(a, b, k):                       # nhạc nhường chỗ cho trò cười
    global im; im = np.minimum(im, 1 - (1 - k) * np.clip((tt_ - a + .15) / .30, 0, 1) * np.clip((b + .15 - tt_) / .30, 0, 1))
# bay lên, treo, rơi xuống ở mọi mối nối
for i in range(5):
    a, b = M[i], M[i + 1]
    add(vut(.55, 300, 4200), b - BAY, .75); add(nl((0, loxo(210, .5) * .7), (0, nut(520))), b - BAY, .85)
    add(huyt(.55), a + .06, .34, .1); add(vut(.35, 2600, 500), a + .24, .4)
m1, m2, m3, m4, m5 = M[:5]
cham = lambda t, f=110, g=.95: add(nl((0, phich(1.2)), (.01, bong_(f)), (.03, loxo(f * 2.2, .4) * .4)), t, g, -.05)
# 1 mãng cầu
cham(m1 + .62, 105)
for i, t in enumerate((1.5, 2.5, 3.5)): add(nl((0, loxo(230 + 60 * i, .35) * .6), (0, sao(380, 900 + 260 * i, .32))), m1 + t, .55, -.1)
for i, t in enumerate((2.5, 3.5, 5)): cham(m1 + t, 120 + 15 * i, .8)
add(sao(700, 1700, .6), m1 + 3.9, .18); nhuong(m1 + 6.2, m1 + 9.35, .40)
add(miu(81, .2), m1 + 6.45, .6, .2); add(nut(900), m1 + 6.8, .5, .2)
for i, t in enumerate((6.9, 7.6, 8.3)): add(nl((0, rit(420 - 70 * i, 250 - 40 * i, .4) * .6), (0, tic(i % 2))), m1 + t, .75, -.05)
add(tic(0), m1 + 8.9, .5)
# 2 sung
cham(m2 + .62, 95)
for i, t in enumerate((3.0, 4.0, 4.5, 6.5)):
    add(nl((0, go_(820 + 90 * i)), (0, bop(1, 250 + 30 * i) * (1.3 if i == 3 else .8))), m2 + t, .85, .1 * (-1) ** i); add(sao(1500, 800, .4), m2 + t - .42, .12)
for i in range(30): add(tron(moc(240 + 120 * rn(i)), tic(i % 2) * .4), m2 + 1 + .24 * i, .10 + .05 * rn(i + 4), .9 * rn(i * 3) - .6)
add(cuoi_(1050, 4), m2 + 4.95, .35, -.4); nhuong(m2 + 5.6, m2 + 6.5, .35); add(rit(300, 190, .6), m2 + 7.9, .4)
# 3 dừa
nuoc = lambda d, g, t: add(loc(rng.standard_normal(int(R * d)), 500, 7500) * np.minimum(1, tt(d) / .05) * np.exp(-tt(d) * 2.6 / d), t, g)
cham(m3 + .62, 80); nuoc(1.1, .55, m3 + .62)
add(loc(rng.standard_normal(int(R * 9)), 300, 2200) * (.6 + .4 * np.sin(tt(9) * 3.1)) * np.minimum(1, tt(9) / .5) * np.minimum(1, (9 - tt(9)) / .6), m3 + .7, .07)
nhuong(m3 + 4.4, m3 + 7.0, .55)
for i, t in enumerate((2.3, 3.0, 3.7, 4.6, 5.1, 5.6)): add(tron(slide(260, 520 + 40 * i, .28, 1, (1, .5)) * .5, hut(.3) * .6), m3 + t, .5, .15)
add(gam_(.35), m3 + 6.45, .55); add(cuoi_(1100, 3), m3 + 6.9, .3, -.4)                  # ợ một cái
for t in (7.0, 7.5): add(rit(260, 420, .3), m3 + t, .3); nuoc(.5, .25, m3 + t)
nuoc(.9, .55, m3 + 9.2); add(vut(.6, 200, 5200), m3 + 9.15, .5)
# 4 đu đủ
cham(m4 + .62, 90); nuoc(.9, .5, m4 + .62)
add(loc(rng.standard_normal(int(R * 8)), 700, 6000) * (.6 + .4 * np.sin(tt(8) * np.pi)) * np.minimum(1, tt(8) / .5) * np.minimum(1, (8 - tt(8)) / .5), m4 + .7, .08)
for i in range(7): add(vut(.5, 500, 2300), m4 + 1.1 + i, .30, .45 * (-1) ** i)
for i, t in enumerate((1.5, 2.5, 3.5, 5.5, 6.5)): add(cuoi2(600 + 110 * (i % 3), 3), m4 + t, .26, .5 * (-1) ** i)
# 5 xoài
cham(m5 + .62, 100)
for i, t in enumerate((1.5, 2.5)): add(nl((0, loxo(200 + 50 * i, .35) * .6), (0, sao(360, 900 + 300 * i, .34))), m5 + t, .55, -.1)
for i, t in enumerate((2.5, 3.5)): cham(m5 + t, 110 + 15 * i, .8)
nhuong(m5 + 3.75, m5 + 5.4, .45); add(miu(74, .25), m5 + 3.95, .4, .2); add(tic(0), m5 + 4.9, .4)
for i, t in enumerate((5.6, 6.1)): add(rit(300 - 60 * i, 200 - 40 * i, .4), m5 + t, .5)
add(nl((0, loxo(160, .6)), (0, vut(.7, 300, 5000) * .8)), m5 + 6.5, .95, .1)
add(nl((0, hut(.35)), (.3, tron(thuy(), phich(1), choe(.8) * .4))), m5 + 7.1, .9, .35)
nhuong(m5 + 7.6, m5 + 9.1, .34)
add(tic(0), m5 + 7.95, .45, -.1); add(tic(1), m5 + 8.35, .45, .1); add(miu(78, .3), m5 + 8.6, .55)      # Aura nhìn quanh, im
add(tron(thuy(), phich(1.1)), m5 + 9.3, .8, .3)
y = x * .62 * im[:, None]; le = np.stack([loc(c, 40, 15000) for c in le.T]).T
y = y + le * .50
y /= np.percentile(np.abs(y), 99.6); y = np.tanh(y * 1.1); y *= .7 / np.abs(y).max()
wavfile.write(sys.argv[2], R, (y * 32767).astype('<i2'))
e = [float(20 * np.log10(np.sqrt((y[int(i*R):int((i+.5)*R)] ** 2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e)); print('mối nối', np.abs(y[0] - y[-1]).max())
