# python3 nhac-cho-dem.py su-kien.json ra.wav
# "Săn Aura: Chợ đêm 2099": nhạc tự soạn, hip hop đèn màu, 120 nhịp/phút đánh nửa nhịp, 24 ô = 48 giây, nối vòng. Cúp điện thì nhạc cũng cúp.
import json, sys
from scipy.io import wavfile
from tieng_hoat_hinh import *
E = json.load(open(sys.argv[1])); D = E['dai']; M = E['T']; N = int(R * D); B = .5
nen = np.zeros((N, 2)); tr = np.zeros((N, 2)); le = np.zeros((N, 2)); vg = np.zeros((N, 2)); co = np.zeros((N, 2))
def dat(o, s, t, g=1.0, pan=0.0):
    i = (np.arange(len(s)) + int(round(t * R))) % N
    np.add.at(o[:, 0], i, s * g * min(1, 1 - pan)); np.add.at(o[:, 1], i, s * g * min(1, 1 + pan))
add = lambda s, t, g=1.0, pan=0.0: dat(le, s, t, g, pan)
nl = lambda *a: tron(*[np.concatenate([np.zeros(int(R * t)), s]) for t, s in a])
def rang(m, d, sang=1500):                       # lớp phím răng cưa dày, lệch nhẹ
    t = tt(d); x = sum(2 * ((hz(m) * q * t + i * .37) % 1) - 1 for i, q in enumerate((.994, 1, 1.007))) / 3
    return loc(x, 120, sang) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .12)
def chop(m, d=.22): t = tt(d); x = np.sign(np.sin(2*np.pi*hz(m)*t)) * .5 + (2*((hz(m)*1.005*t) % 1) - 1) * .5; return loc(x, 200, 5200) * np.exp(-t * 11) * np.minimum(1, t / .003)
HA = [(50, (62, 65, 69, 72)), (46, (62, 65, 70, 74)), (53, (60, 65, 69, 72)), (48, (60, 64, 67, 74))]          # Rê thứ, Si giáng, Fa, Đô
CAU = [[(0, 74), (.75, 77), (1.5, 79), (2, 81), (3, 79), (3.5, 77)], [(0, 74), (.75, 72), (1.5, 74), (2.5, 77), (3, 74)],
       [(0, 81), (.75, 84), (1.5, 81), (2, 79), (3, 77), (3.5, 79)], [(0, 79), (1, 76), (1.5, 74), (2, 72), (3, 69), (3.5, 72)]]
TAT = (39.0, 43.2)                                # cúp điện
for o in range(24):
    t0 = o * 2.0; g_, ha = HA[o % 4]; manh = o >= 4; giai = o % 4 == 3
    for i, m in enumerate(ha): dat(nen, rang(m, 2.1, 1100 + 500 * (o // 4 % 3)), t0, .10, .5 * (-1) ** i)
    for k in range(16):                          # rải phím lấp lánh
        if rn(o * 16 + k) < .62: dat(nen, chop(ha[(k * 3 + o) % 4] + 12 * (k % 4 == 2), .2), t0 + k * B / 4, .085, .7 * np.sin(k * 1.7))
    for b, d in ((0, .8), (1.5, .35), (2.5, .7)) if o % 2 == 0 else ((0, .8), (1.75, .3), (2.5, .4), (3.25, .35)): dat(tr, t808(g_ - 12 + (12 if b == 3.25 else 0), d, 0), t0 + b * B, .62)
    for b in (0, 1.5, 2.5) if o % 2 == 0 else (0, .75, 2.5): dat(tr, kick(52, 8, 1.0), t0 + b * B, .85)
    dat(tr, tron(vo(), on(.16, 20, 900, 8000) * .5), t0 + 2 * B, .62)
    if giai: dat(tr, vo(), t0 + 3.5 * B, .35)
    for k in range(8): dat(tr, hat(), t0 + k * B / 2, .20 if k % 2 == 0 else .13, .2)
    if o % 2: [dat(tr, hat(), t0 + 3 * B + j * B / 6, .09 + .015 * j, -.3) for j in range(6)]
    if manh or o < 2:
        for b, m in CAU[o % 4]:                  # câu hát đàn dây, có lớp sáo ở nửa sau phim
            dat(nen, dan(m, .8), t0 + b * B, .30, -.2); dat(nen, dan(m, .5), t0 + b * B + .1875, .09, .6)
            if 12 <= o < 18: dat(nen, am(m + 0, .26), t0 + b * B, .16, .25)
nh = np.ones(N); tt_ = np.arange(N) / R
for o in range(24):                              # lớp nền nhún theo trống
    for b in (0, 2): i = np.arange(int(.22 * R)) + int((o * 2 + b * B) * R); nh[i % N] = np.minimum(nh[i % N], .55 + .45 * np.arange(len(i)) / len(i))
x = nen * nh[:, None] + tr
im = np.ones(N)
def nhuong(a, b, k):
    global im; im = np.minimum(im, 1 - (1 - k) * np.clip((tt_ - a) / .05, 0, 1) * np.clip((b - tt_) / .05, 0, 1))
m1, m2, m3, m4, m5, m6 = M[:6]
for c in M[1:6]: add(vut(.5, 400, 5200), c - .30, .75); add(choe(.9), c + .02, .16); 
# ---- 1 cổng quét (giờ tính từ giây 0; đoạn -3..0 nằm ở 45..48)
bip = lambda f: tone(f, .09, 22, (1, .4)); hong = lambda: tron(movit(190, .30), movit(143, .34) * .8)
quet = lambda d: tron(sao(240, 900, d) * .35, loc(rng.standard_normal(int(R * d)), 900, 6000) * .25 * np.sin(np.pi * tt(d) / d))
for a, b in ((-2.1, -.75), (1.55, 2.55), (3.45, 4.3)): add(quet(b - a), a, .55)
add(nl((0, bip(880)), (.09, bip(1174)), (.18, bip(1568))), -2.8, .4)
add(hong(), -.70, .7); add(rit(700, 300, .22), -.55, .35, -.4); add(rit(640, 280, .2), -.48, .3, .4); nhuong(-.7 % D, D, .55); nhuong(0, .5, .55)
add(hong(), 2.65, .75); add(cuoi_(1100, 4), 2.9, .32, .3)
nhuong(4.3, 5.5, .12); add(tron(hong(), bong_(70), phich(1.2)), 4.4, 1.0)
for i in range(5): add(movit(330 - 26 * i, .11), 4.55 + .16 * i, .34, .3 * (-1) ** i)
add(tron(bong_(80), khit(.2)), 4.85, .6); add(nl((0, bip(1174)), (.1, bip(1568))), 5.55, .5); add(o_(.3, 380), 5.6, .22, -.5); add(vut(.4, 500, 2500), 6.3, .4, .4)
for a, b, g in ((.45, 1.0, .8), (2.72, 3.2, 1.0)): add(nl((0, loxo(190, .4)), (.02, vut(.35, 400, 2200) * .5)), a, .55 * g); add(tron(phich(1.1), bong_(72), khit(.2) * .6), b, 1.0 * g); add(tron(rung_(.25, 90), go_(420) * .5), b + .05, .5 * g, .3)
# ---- 2 xe bay
add(loc(rng.standard_normal(int(R * 9.6)), 90, 700) * np.minimum(1, tt(9.6) / .3) * np.minimum(1, (9.6 - tt(9.6)) / .4) * (.8 + .2 * np.sin(tt(9.6) * 60)), m2, .22, .25)
add(sao(1400, 300, .7), m2 + .1, .35, .3); add(nl((0, phich(1.1)), (.02, loxo(150, .6) * .7)), m2 + .75, .8, .2)
for i in range(16): add(moc(420 + 60 * (i % 3)), m2 + 1.25 + .25 * i, .20, .1)                      # dao thớt
for i in range(8): add(vut(.16, 600, 1800), m2 + 1.1 + .25 * i, .12, .5)
add(tron(*[np.concatenate([np.zeros(int(R * .25 * i)), tone(1760, .6, 7, (1, .5, .3))]) for i in range(3)]), m2 + 3.1, .30, .4)
add(sao(300, 1100, .7), m2 + 4.1, .30, -.1); add(nut(500), m2 + 4.95, .6, -.1)
nhuong(m2 + 5.7, m2 + 7.0, .35); add(nl((0, nut(700)), (.05, loxo(300, .5) * .7)), m2 + 6.17, .9, -.1); add(miu(84, .28), m2 + 6.45, .5); add(cuoi_(1050, 4), m2 + 7.1, .34); add(sao(500, 1900, .7), m2 + 8.5, .3, .4)
# ---- 3 bảng hiệu
for i, t in enumerate((.9, 1.4, 1.9)): add(nl((0, nut(620 + 130 * i)), (.03, rung_(.16, 200) * .3), (.06, tone(1300 + 250 * i, .15, 18))), m3 + t, .7, -.4 + .25 * i)
add(tron(nut(330), bong_(85), loxo(140, .4) * .5), m3 + 2.5, .9, .3)
nhuong(m3 + 3.6, m3 + 5.3, .45); add(tone(2637, .5, 8, (1, .4)), m3 + 3.78, .45, .3); add(tic(0), m3 + 3.78, .6, .3)
for i in range(3): add(rit(900, 1300, .09), m3 + 4.05 + .05 * i, .22, -.4 + .3 * i)
nhuong(m3 + 5.3, m3 + 6.85, .6)
add(nl((0, hut(.25)), (.2, tron(thuy(), phich(1), sao(400, 1700, .4) * .5))), m3 + 6.65, .9, .2); add(miu(86, .3), m3 + 7.1, .45, .1); add(rit(900, 500, .12), m3 + 7.0, .25, -.3); 
for i in range(5): add(tron(khit(.14) * .5, bong_(140 + 12 * (i % 2)) * .6), m3 + .05 + .5 * i, .45, -.3 + .06 * i)
add(nl((0, sao(1500, 400, .35)), (.10, tron(movit(150, .22), loxo(120, .5) * .7))), m3 + 7.42, .6, .1); add(tron(khit(.12), nut(360)), m3 + 8.0, .6, .1); add(nl((0, loxo(210, .35)), (.02, vut(.6, 300, 4200)), (.05, sao(300, 1700, .6) * .7)), m3 + 8.28, .8)
# ---- 4 đu mì
for i in range(5): add(vut(.75, 260, 1900), m4 + .35 + 1.75 * i, .55, .5 * (-1) ** i); add(loxo(95, .5) * .5, m4 + .9 + 1.75 * i, .25)
for i in range(3): add(nl((0, nut(560 + 120 * i)), (.03, go_(800 + 120 * i))), m4 + 3.0 + .5 * i, .75, -.4 + .4 * i); add(tone(1568 * [1, 1.26, 1.122][i], .5, 7, (1, .5)), m4 + 3.05 + .5 * i, .32, -.4 + .4 * i)
add(vo_(), m4 + 4.6, .3); add(cuoi_(980, 4), m4 + 5.0, .26, .5)
nhuong(m4 + 7.55, m4 + 8.35, .25); add(nut(300), m4 + 7.72, .9); add(sao(1500, 260, .85), m4 + 7.85, .42)
# ---- 5 phích cắm
add(tron(phich(1.3), bong_(75)), m5 + .28, 1.0)
for i in range(4): add(rit(260 - 15 * i, 420, .28), m5 + 1.35 + .40 * i, .34)
add(tron(bup(40), on(.3, 14, 1500, 9000), phich(1.2)), m5 + 3.0, 1.1, .2)
add(slide(330, 30, 1.1, 1.8, (1, .5, .3)), m5 + 3.02, .8)                                        # cả phố tắt dần
mua_ = loc(rng.standard_normal(int(R * 4.6)), 1200, 7000); add(mua_ * np.minimum(1, tt(4.6) / .4) * np.minimum(1, (4.6 - tt(4.6)) / .4), m5 + 3.0, .035)
for i, (t, m) in enumerate(((.95, 86), (1.45, 84), (1.95, 81), (2.45, 79), (3.2, 81))): add(hop_(m, 1.5), m5 + 2.95 + t, .20, .2 * (-1) ** i)
add(nl((0, miu(88, .18)), (.2, miu(88, .18)), (.42, miu(91, .34))), m5 + 4.5, .55, .15)
for i in range(4): add(tic(i % 2), m5 + 5.55 + .27 * i, .35, .1 + .1 * i)
add(tron(phich(1), on(.35, 12, 1500, 9000), choe(.6) * .4), m5 + 7.12, 1.0, .25); add(slide(40, 420, .9, .6, (1, .5, .3)) * np.minimum(1, (.9 - tt(.9)) / .1), m5 + 7.15, .55)
for i in range(3): add(tron(rung_(.12, 120), bip(660 * (1, 1.26, 1.5)[i])), m5 + 7.2 + .46 * i, .45, .3 * (-1) ** i)
im *= 1 - np.clip((tt_ - TAT[0]) / .04, 0, 1) * np.clip((TAT[1] - tt_) / .04, 0, 1)
# nhạc chậm dần như tắt máy, rồi bật lại
def lui(x, a, d): i0 = int(a * R); n = int(d * R); u = np.arange(n) / R; s = a + u - u * u / (2 * d); k = np.clip((s * R).astype(int), 0, N - 1); return x[k] * (1 - u / d)[:, None] ** .5
duoi = lui(x, TAT[0], .9)
y = x * im[:, None]; i0 = int(TAT[0] * R); y[i0:i0 + len(duoi)] += duoi * .8
le = np.stack([loc(c, 40, 15000) for c in le.T]).T
y = y * .62 / np.percentile(np.abs(x), 99.7) + le * .40
y /= np.percentile(np.abs(y), 99.6); y = np.tanh(y * 1.1); y *= .7 / np.abs(y).max()
wavfile.write(sys.argv[2], R, (y * 32767).astype('<i2'))
e = [float(20 * np.log10(np.sqrt((y[int(i*R):int((i+.5)*R)] ** 2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e)); print('mối nối', np.abs(y[0] - y[-1]).max())
