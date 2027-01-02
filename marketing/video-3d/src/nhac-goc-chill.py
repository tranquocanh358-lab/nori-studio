# python3 nhac-goc-chill.py su-kien.json ra.wav
# "Góc chill giả trân": nhạc phòng trà tự soạn, 120 nhịp/phút, 16 giây, nối vòng. Máy lùi ra thì nhạc teo lại thành tiếng loa điện thoại; vớ rớt thì nhạc tắt ngúm; mẹ tắt đèn thì còn tiếng dế.
import json, sys
from scipy.io import wavfile
from tieng_hoat_hinh import *
E = json.load(open(sys.argv[1])); D = E['dai']; N = int(R * D); B = .5
nen = np.zeros((N, 2)); tr = np.zeros((N, 2)); le = np.zeros((N, 2)); dem = np.zeros((N, 2))
def dat(o, s, t, g=1.0, pan=0.0):
    i = (np.arange(len(s)) + int(round(t * R))) % N
    np.add.at(o[:, 0], i, s * g * min(1, 1 - pan)); np.add.at(o[:, 1], i, s * g * min(1, 1 + pan))
add = lambda s, t, g=1.0, pan=0.0: dat(le, s, t, g, pan)
nl = lambda *a: tron(*[np.concatenate([np.zeros(int(R * t)), s]) for t, s in a])
ts = np.arange(N) / R; BAT, TAT, VO, SAP = E['bat'], E['tat'], E['vo'], E['sap']
# ---- nhạc: Fa trưởng 7, Mi thứ 7, Rê thứ 9, Sol 13
HA = [(41, (57, 60, 64, 69)), (40, (55, 59, 62, 67)), (38, (53, 57, 60, 64)), (43, (53, 59, 64, 69))]
GIAI = [[(0, 76), (.75, 79), (1.5, 81), (3, 79)], [(0, 78 + 1), (.75, 76), (1.5, 74), (2.5, 71), (3.25, 72)], [(0, 74), (1, 77), (1.5, 76), (2.5, 72)], [(0, 71), (.5, 74), (1, 76), (2, 79), (3, 83)], [(0, 84), (1.5, 81), (2, 79), (3, 76)]]
for o in range(5):
    t0 = o * 2.0; g_, ha = HA[o % 4]
    for b in ((1,) if o == 0 else (0, 1.5, 2.5)):
        for i, m in enumerate(ha): dat(nen, phim(m, 1.1 if b != 1.5 else .6), t0 + b * B + .012 * i, .15, .35 * (-1) ** i)
    if o: 
        for b, m in GIAI[o]: dat(nen, hop_(m, 1.5), t0 + b * B, .17, .25); dat(nen, hop_(m, .9), t0 + b * B + .375, .05, -.5)
        for b, m in ((0, g_), (1, g_ + 7), (1.75, g_ + 12), (2, g_), (3, g_ + 7), (3.5, g_ + 10)): dat(tr, fm(hz(m), .42, 6, 1, 1.3, 9), t0 + b * B, .42)
        for b in (0, 2.25): dat(tr, kick(50, 9, .6), t0 + b * B, .50)
        for b in (1, 3): dat(tr, vo(), t0 + b * B, .20); dat(tr, on(.22, 14, 2500, 9000, .05), t0 + b * B, .09)
        for k in range(8): dat(tr, hat(), t0 + k * B / 2 + (.035 if k % 2 else 0), .10 if k % 2 else .06, .3)
nhac = nen + tr
# máy lùi ra: nhạc thành tiếng loa điện thoại, lệch phải
loa = np.stack([loc(nhac.sum(1), 650, 3300)] * 2, 1) * np.array([.30, .62]); k = np.clip((ts - 6.0) / 1.9, 0, 1); k = k * k * (3 - 2 * k)
nhac = nhac * np.cos(k * np.pi / 2)[:, None] + np.tanh(loa * 2.2) * .62 * np.sin(k * np.pi / 2)[:, None]
nhac *= np.clip((VO - .02 - ts) / .03, 0, 1)[:, None]
# ---- đêm: dế, tiếng phòng
de_ = lambda f: nl(*[(.055 * i, tone(f, .04, 30, (1, .2), .008)) for i in range(4)])
for i in range(6): dat(dem, de_(4150 + 90 * (i % 2)), (14.15 + .44 * i) % D, .15, .6 * (-1) ** i)
phong_ = loc(rng.standard_normal(N), 90, 420); dem += (phong_ * .030 * np.clip((ts - 7) / 1, 0, 1))[:, None]
# ---- bấm điều khiển, đèn chạy
bip = lambda f: nl((0, on(.012, 260, 1500, 9000) * .8), (.01, tone(f, .08, 26, (1, .3))))
for i, t in enumerate(E['bam']): add(bip(1568 if i == 0 else 1320), t, .42, -.2)
for i in range(13): add(hop_((65, 69, 72, 76, 79, 81, 84)[i % 7] + 12 * (i // 7), .9), BAT + .06 + .078 * i, .13, -.7 + 1.4 * i / 12)
add(loc(rng.standard_normal(int(R * 1.3)), 2500, 12000) * np.sin(np.pi * tt(1.3) / 1.3) ** 2, BAT, .05)
for i in range(7): add(tone(hz(88 + (0, 3, 7, 12)[i % 4]), .35, 9), 3.05 + .32 * i, .045, .7 * (-1) ** i)
# nhấp nước cam
add(nl((0, tone(2637, .5, 7, (1, .4, .2)))), 1.62, .07, .5); add(nl(*[(.10 * i, slide(420 + 60 * i, 760 + 60 * i, .07, 16, (1, .3))) for i in range(4)]), 4.35, .20, .15); add(tho(.7, 1), 5.0, .30)
# liếc qua bãi chiến trường: con ruồi
ruoi = lambda d: loc(2 * ((np.cumsum(205 + 28 * np.sin(2 * np.pi * 1.7 * tt(d)) + 9 * np.sin(2 * np.pi * 7 * tt(d))) / R) % 1) - 1, 180, 2600) * np.sin(np.pi * tt(d) / d) ** .8
r_ = ruoi(1.5); g = np.linspace(-.8, .7, len(r_)); i0 = int(8.1 * R); le[i0:i0 + len(r_), 0] += r_ * .10 * np.minimum(1, 1 - g); le[i0:i0 + len(r_), 1] += r_ * .10 * np.minimum(1, 1 + g)
# vớ rớt
add(sao(1750, 520, VO - 9.27), 9.25, .22, -.1); add(nl((0, phich(1.2)), (.01, nut(420) * .6)), VO, .95, -.1); add(dia(.22, 1.5), VO - .06, .35, .4)
# im. núi đồ cọt kẹt
for t, a, b, d in ((10.48, 210, 260, .30), (10.86, 250, 200, .28), (11.17, 220, 330, .30)): add(rit(a, b, d), t, .26, .55)
add(o_(.24, 480), 11.42, .5)
add(loc(rng.standard_normal(int(R * 1.5)), 60, 900) * np.minimum(1, tt(1.5) / .25) * np.exp(-np.maximum(0, tt(1.5) - .7) * 4), SAP, .85, .2); add(vut(.8, 200, 2600), SAP - .05, .8, .4)
for i, t in enumerate(E['bay']): add(phich(.8 + .5 * rn(i)), t, .55, .6 * (rn(i + 3) - .5)); add(giay_(.18), t - .12, .10, .5 - rn(i + 7))
for i, t in enumerate((11.9, 12.12, 12.31, 12.5)): add(bop(.7, 190 + 60 * i), t, .38, .5 - .35 * i)
add(bong_(70), SAP + 1.22, .7)
add(nl((.0, tone(1900, .25, 14, (1, .5))), (.16, tone(1700, .2, 16, (1, .5)))), 12.72, .10, .7)
add(nl((0, nut(560)), (.03, loxo(260, .4) * .5)), 12.95, .70)
# tay mẹ
add(vut(.5, 250, 1800), 13.0, .45, -.6); add(nl((0, tone(2350, .5, 8, (1, .5, .3))), (.07, tone(2790, .4, 9, (1, .4)))), 13.46, .13, -.6); add(o2(.34), 13.60, .42, -.5)
add(cong_tac(0), TAT, 1.0, -.3); add(slide(520, 46, .55, 3.2, (1, .5, .3)), TAT + .01, .42)
for t in (14.62, 15.28): add(nut(900) * .7, t - .02, .22)
le = np.stack([loc(c, 45, 14500) for c in le.T]).T
y = nhac * .60 / np.percentile(np.abs(nhac[:int(7 * R)]), 99.5) + le * .62 + dem
y /= np.percentile(np.abs(y), 99.7); y = np.tanh(y * 1.05); y *= .7 / np.abs(y).max()
wavfile.write(sys.argv[2], R, (y * 32767).astype('<i2'))
e = [float(20 * np.log10(np.sqrt((y[int(i*R):int((i+.5)*R)] ** 2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e)); print('mối nối', np.abs(y[0] - y[-1]).max())
