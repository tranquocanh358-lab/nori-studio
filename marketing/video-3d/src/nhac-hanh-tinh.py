# python3 nhac-hanh-tinh.py su-kien.json ra.wav
# "Săn Aura: Hành tinh bằng lòng bàn tay": nhạc tự soạn, nhún nhảy vũ trụ, 120 nhịp/phút, 24 ô = 48 giây, nối vòng.
import json, sys
from scipy.io import wavfile
from tieng_hoat_hinh import *
E = json.load(open(sys.argv[1])); D = E['dai']; M = E['T']; N = int(R * D); B = .5
nen = np.zeros((N, 2)); tr = np.zeros((N, 2)); le = np.zeros((N, 2))
def dat(o, s, t, g=1.0, pan=0.0):
    i = (np.arange(len(s)) + int(round(t * R))) % N
    np.add.at(o[:, 0], i, s * g * min(1, 1 - pan)); np.add.at(o[:, 1], i, s * g * min(1, 1 + pan))
add = lambda s, t, g=1.0, pan=0.0: dat(le, s, t, g, pan)
nl = lambda *a: tron(*[np.concatenate([np.zeros(int(R * t)), s]) for t, s in a])
def rang(m, d, sang=1500):
    t = tt(d); x = sum(2 * ((hz(m) * q * t + i * .37) % 1) - 1 for i, q in enumerate((.995, 1, 1.006))) / 3
    return loc(x, 160, sang) * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .1)
HA = [(48, (64, 67, 71, 74)), (45, (64, 67, 72, 76)), (50, (65, 69, 72, 77)), (43, (65, 67, 71, 74))]       # Đô, La thứ, Rê thứ, Sol
CAU = [[(0, 79), (.5, 76), (1, 79), (1.75, 84), (2.5, 83), (3, 79)], [(0, 76), (.5, 72), (1, 76), (1.75, 81), (2.5, 79), (3.25, 76)],
       [(0, 77), (.5, 74), (1, 77), (1.75, 81), (2.5, 79), (3, 77)], [(0, 74), (.75, 76), (1.5, 77), (2, 79), (3, 83), (3.5, 86)]]
for o in range(24):
    t0 = o * 2.0; g_, ha = HA[o % 4]; nua = o % 8 >= 4
    for b in (0, 1.5, 2.5, 3.5) if o % 2 else (.5, 1.5, 2.5, 3.0): [dat(nen, rang(m, .17, 2600) * 1.0, t0 + b * B, .12, .45 * (-1) ** i) for i, m in enumerate(ha)]
    for b, m, d in ((0, 0, .3), (.75, 0, .14), (1.5, 12, .16), (2, 7, .24), (2.75, 7, .14), (3.5, 10 if o % 4 == 3 else 12, .18)): dat(tr, bas(g_ - 12 + m, d), t0 + b * B, .60)
    for b in range(4): dat(tr, kick(54, 8, 1.0), t0 + b * B, .72)
    for b in (1, 3): dat(tr, tron(vo(), .4 * on(.12, 24, 900, 8000)), t0 + b * B, .46)
    for k in range(8): dat(tr, hat(), t0 + k * B / 2, .08 if k % 2 == 0 else .22, .2)
    if o % 4 == 3: [dat(tr, go_(700 + 90 * j), t0 + 3 * B + j * B / 4, .28, -.3 + .2 * j) for j in range(4)]
    for b, m in CAU[o % 4]:
        dat(nen, bam(m, .38) if not nua else tron(bam(m, .38), miu(m, .24) * .35), t0 + b * B, .27, -.15); dat(nen, hop_(m, .5), t0 + b * B + .25, .05, .6)
nh = np.ones(N); tt_ = np.arange(N) / R
for k in range(96): i = np.arange(int(.2 * R)) + int(k * B * R); nh[i % N] = .55 + .45 * np.arange(len(i)) / len(i)
x = nen * nh[:, None] + tr; im = np.ones(N)
def nhuong(a, b, k):
    global im; im = np.minimum(im, 1 - (1 - k) * np.clip((tt_ - a) / .06, 0, 1) * np.clip((b - tt_) / .06, 0, 1))
m1, m2, m3, m4, m5, m6 = M[:6]
for c in M[1:6]: add(vut(.5, 400, 4800), c - .30, .7)
nhe = lambda t, k=0: add(tron(khit(.14) * .5, bong_(150 + 12 * k) * .6, nut(420 + 40 * k) * .25), t, .55, .15 * (-1) ** k)
# 1 hai bước hết một vòng
add(nl((0, nut(260)), (.05, loxo(150, .5) * .5)), -5.95, .7); nhuong(D - 1.95, D - .35, .30)
for i in range(6): add(nut(520 + 40 * i), -5.5 + .5 * i, .4); add(nl((0, moc(200 + 25 * i)), (.01, loxo(230 + 30 * i, .3) * .6)), -5 + .5 * i, .75, .35 * (-1) ** (i + 1))
add(cuoi_(1150, 3), -1.85, .38); add(miu(90, .16), -1.1, .4); add(nut(240), -1.4, .6)
add(sao(1600, 420, .8), -1.25, .30); add(nl((0, phich(1)), (.02, loxo(170, .6))), -.35, .95)
add(nl((0, moc(210)), (.02, loxo(260, .35) * .4)), .95, .9, .3); add(vo8(), 1.0, .4, .3)
for i in range(7): nhe(2.15 + .5 * i, i)
add(sao(300, 900, 3.4), 2.0, .05, .2); add(nl((0, nut(700)), (.05, loxo(320, .4) * .6)), 5.5, .9, .3); nhuong(5.5, 7.0, .30); add(o_(.3, 380), 5.8, .5); add(cuoi_(1100, 4), 6.15, .32, .4); add(miu(76, .25), 6.7, .25)
add(rit(200, 330, .5), 7.7, .25); add(nl((0, loxo(190, .5)), (0, vut(.6, 300, 3800) * .7)), 8.25, .9)
# 2 thạch
bung = lambda f, d=.9: tron(loxo(f, d, 8), loxo(f * 1.5, d, 11) * .4, hut(.16) * .4)
add(sao(1400, 300, .55), m2 + .1, .3); add(nl((0, tron(bop(1, 180), khit(.3))), (.03, bung(95, 1.3))), m2 + .62, 1.1)
nhuong(m2 + .62, m2 + 2.2, .5)
for i, t in enumerate((1.6, 2.4, 3.1)): add(bung(120 + 20 * i, .5), m2 + t, .42, .3 * (-1) ** i)
for i in range(14): add(nut(300 + 380 * rn(i)), m2 + 1.3 + .5 * i + .1 * rn(i + 2), .16, .6 * (-1) ** i)
add(loc(rng.standard_normal(int(R * 7.5)), 400, 2600) * (.5 + .5 * np.sin(tt(7.5) * 1.4 * np.pi)) * np.minimum(1, tt(7.5) / .5) * np.minimum(1, (7.5 - tt(7.5)) / .5), m2 + 1.0, .07)
add(cuoi_(1150, 3), m2 + 3.4, .26, .5); add(rit(230, 360, .6), m2 + 7.5, .3); add(nl((0, tron(nut(260), bung(150, .8))), (.03, vut(.5, 300, 4000) * .7)), m2 + 8.25, 1.0)
# 3 hành tinh ngủ: nhạc nhỏ hẳn cho cảnh đi nhón
nhuong(m3 + .3, m3 + 4.6, .34); nhuong(m3 + 4.5, m3 + 6.5, .06); nhuong(m3 + 6.5, m3 + 8.0, .18); nhuong(m3 + 8.0, m3 + 9.02, 0)
add(tron(phich(.6), khit(.2)), m3 + .35, .6)
for i in range(2): add(ngay(.95, 60), m3 + .55 + 2 * i, .60); add(huyt(.7), m3 + 1.55 + 2 * i, .16)
for i, t in enumerate((1.5, 2.5, 3.5, 4.5)): add(nl((0, tic(i % 2)), (.02, tron(sao(500 + 90 * i, 1100 + 150 * i, .16) * .6, rung_(.18, 220) * .3))), m3 + t, .55, -.45 + .3 * i)
add(rit(900, 1500, .12), m3 + 4.62, .4); add(khit(.25), m3 + 4.75, .5); add(khit(.2), m3 + 5.0, .4); add(nl((0, nut(330)), (.04, tone(1900, .3, 12, (1, .4)))), m3 + 5.32, .8, .3); add(miu(74, .3), m3 + 5.9, .3, .3)
hoi = lambda d, f: loc(rng.standard_normal(int(R * d)), f, f * 4.5) * np.linspace(.1, 1, int(R * d)) ** 1.6
add(tron(hoi(1.3, 420), sao(180, 300, 1.3) * .35), m3 + 6.6, .65); add(tron(hoi(.75, 520), sao(260, 560, .75) * .45), m3 + 8.08, .85)
add(tron(gam_(.5) * .9, on(.9, 5, 300, 7000, .004) * 1.2, slide(420, 70, .7, 4, (1, .6, .4)), bup(45), ha_(330, .2)), m3 + 9.0, 1.5); add(vut(.9, 300, 5200), m3 + 9.02, .8, .3)
# 4 bi da trong vũ trụ
cach = lambda k: tron(tone(2100 + 170 * k, .07, 55, (1, .6, .3)), on(.02, 180, 1800, 9000) * .9, tone(880 + 60 * k, .12, 32, (1, .3)) * .6)
for i, (t, p) in enumerate(((1, -.5), (2, .5), (3, -.5), (3.5, .5), (4.5, .4), (5.5, -.4), (6.5, .5))): add(nl((0, cach(i)), (.01, loxo(240 + 20 * i, .3) * .35)), m4 + t, .95, p); add(vut(.8, 250, 1500), m4 + t - .75, .30, p); add(sao(900, 300, .6), m4 + t + .08, .08, p)
nhuong(m4 + 4.6, m4 + 5.4, .35); add(ngap_(.7), m4 + 4.68, .30)
# 5 lỗ đen
add(loc(rng.standard_normal(int(R * 5.4)), 60, 420) * np.linspace(.1, 1, int(R * 5.4)) * np.minimum(1, (5.4 - tt(5.4)) / .2), m5, .40)
for i in range(6): t = m5 + .5 + .5 * i; add(nl((0, cach(i) * .5), (.10, moc(190 + 18 * i)), (.18, tron(go_(420 - 30 * i), nut(240) * .5))), t, .85, .25 * (-1) ** i)
nhuong(m5 + 4.0, m5 + 5.4, .25); add(slide(1100, 60, .85, 1.1, (1, .4, .2)), m5 + 4.25, .55); add(tron(nut(200), bong_(60)), m5 + 5.0, .9); add(miu(88, .3), m5 + 4.9, .3, .3); add(o2(.45), m5 + 5.45, .85)
le = np.stack([loc(c, 40, 15000) for c in le.T]).T
y = x * im[:, None] * .60 / np.percentile(np.abs(x), 99.7) + le * .42
y /= np.percentile(np.abs(y), 99.6); y = np.tanh(y * 1.1); y *= .7 / np.abs(y).max()
wavfile.write(sys.argv[2], R, (y * 32767).astype('<i2'))
e = [float(20 * np.log10(np.sqrt((y[int(i*R):int((i+.5)*R)] ** 2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e)); print('mối nối', np.abs(y[0] - y[-1]).max())
