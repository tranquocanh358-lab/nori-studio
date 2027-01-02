# python3 nhac-led-hai.py su-kien.json ra.wav
# "Nhầm màn hình": hành khúc ra vẻ, khựng lại lúc sếp thấy ảnh, bấm nút thì nhạc Tết tự soạn bung ra, Bé Dê ngủ gật đè nút thì tắt ngúm. 120 nhịp/phút, 16 giây, nối vòng.
import json, sys
from scipy.io import wavfile
from tieng_hoat_hinh import *
E = json.load(open(sys.argv[1])); D = E['dai']; N = int(R * D); B = .5
nen = np.zeros((N, 2)); tr = np.zeros((N, 2)); le = np.zeros((N, 2))
def dat(o, s, t, g=1.0, pan=0.0):
    i = (np.arange(len(s)) + int(round(t * R))) % N
    np.add.at(o[:, 0], i, s * g * min(1, 1 - pan)); np.add.at(o[:, 1], i, s * g * min(1, 1 + pan))
add = lambda s, t, g=1.0, pan=0.0: dat(le, s, t, g, pan)
nl = lambda *a: tron(*[np.concatenate([np.zeros(int(R * t)), s]) for t, s in a])
B1, B2, B3 = E['bam']; QU, SO, GI = E['quay'], E['soi'], E['giat']
# ---- hành khúc phòng họp: 14 tới 16 rồi nối 0 tới 3,2 giây
ken = lambda m, d: loc(np.tanh(2.2 * fm(hz(m), d, 2.2, 1, 2.4, 3)), 200, 4200) * np.minimum(1, tt(d) / .02)
HK = [(0, 67, .9), (1, 67, .35), (1.5, 67, .35), (2, 72, .9), (3, 76, .9)], [(0, 74, .6), (1.5, 72, .3), (2, 71, .9), (3, 67, .9)], [(0, 72, .6), (1, 76, .35), (1.5, 76, .35), (2, 79, 1.0), (3, 76, .5)]
for t0, cau, ha in ((14., HK[0], (48, 55, 64)), (0., HK[1], (43, 55, 62)), (2., HK[2][:3], (48, 55, 64))):
    for b, m, d in cau: dat(nen, ken(m, d * B), t0 + b * B, .17, .1); dat(nen, ken(m - 12, d * B), t0 + b * B, .09, -.2)
    for b in range(4):
        if t0 + b * B > 3.1: continue
        dat(tr, fm(hz(ha[0] - (12 if b % 2 == 0 else 5)), .36, 6, 1, 1.2, 8), t0 + b * B, .40); dat(tr, phim(ha[1], .25), t0 + b * B + .25, .12, .3); dat(tr, phim(ha[2], .25), t0 + b * B + .25, .12, -.3)
        for k in (0, .25, .375): dat(tr, on(.07, 42, 1600, 8500), t0 + b * B + k, (.12, .07, .07)[int(k * 8) % 3], .15)
# ---- nhạc Tết tự soạn, ngũ cung Đô: 7,0 tới 13,4
TR = [36, 41, 43, 36]; HA = [(60, 64, 67), (60, 65, 69), (59, 62, 67), (60, 64, 67)]
CA = [[(0, 79), (.5, 81), (1, 84), (1.5, 81), (2, 79), (2.5, 76), (3, 79)], [(0, 81), (.5, 84), (1, 86), (2, 84), (2.5, 81), (3, 79), (3.5, 76)], [(0, 74), (.5, 76), (1, 79), (1.5, 81), (2, 79), (3, 74), (3.5, 76)], [(0, 79), (.5, 84), (1, 88), (1.5, 86)]]
for o in range(4):
    t0 = B1 + o * 2.0
    for b in np.arange(0, 4, .5):
        t = t0 + b * B
        if t >= B3 - .04: continue
        if b % 1 == 0: dat(tr, bup(52), t, .62); 
        else: dat(tr, hat(), t, .14, .3); dat(tr, dan_(HA[o], .17), t, .17, -.25)
        if b in (1, 3): dat(tr, vo(), t, .26); dat(tr, dep(0), t, .13, .2)
        dat(tr, bas(TR[o] + (12 if b % 1 else 0), .21), t, .30)
    for b, m in CA[o]:
        if t0 + b * B < B3 - .05: dat(nen, dan(m, .8), t0 + b * B, .30, .2); dat(nen, hop_(m, .7), t0 + b * B, .11, -.3)
    if t0 > B1: dat(tr, choe(.9), t0, .12)
nhac = nen + tr; ts = np.arange(N) / R; nhac *= np.where((ts > B3 + .01) & (ts < 14), 0, 1)[:, None]; nhac *= np.where((ts > 3.22) & (ts < B1), 0, 1)[:, None]
# ---- khách: khúc khích, chụp ảnh
chup_ = lambda: nl((0, on(.018, 180, 2200, 11000)), (.055, on(.025, 130, 1500, 9000) * .8))
for i, (t, f, n) in enumerate(((.35, 930, 3), (1.1, 760, 4), (2.05, 1010, 3), (2.75, 840, 4), (13.75, 800, 5), (14.35, 980, 4), (15.2, 870, 4))): add(cuoi_(f, n), t, .17, (-.6, .5, -.2, .6, -.5, .4, -.3)[i])
for i, t in enumerate((.62, 1.52, 1.64, 2.42, 2.95, 13.95, 14.7, 15.62)): add(chup_(), t, .20, .6 * (-1) ** i)
# sếp nói qua mic: kèn bịt miệng, không có lời
lop_ = lambda f, d: loc(2 * ((np.cumsum(f * (1 + .18 * np.sin(np.pi * tt(d) / d))) / R) % 1) - 1, 380, 1250) * np.sin(np.pi * tt(d) / d) ** .6
for i, (t, f, d) in enumerate(((.05, 150, .16), (.26, 170, .13), (.45, 140, .22), (.95, 165, .14), (1.14, 185, .15), (1.36, 150, .26), (1.95, 160, .12), (2.12, 175, .14), (2.34, 190, .30), (14.2, 150, .16), (14.42, 170, .14), (14.64, 145, .25), (15.1, 165, .15), (15.32, 180, .15), (15.55, 155, .28))): add(lop_(f, d), t, .30, -.25)
add(lop_(150, .2), 2.95, .30, -.25); add(slide(190, 120, .35, 4, (1, .4)), 3.25, .22, -.25)
# khựng
add(dia(.34, 2.2), 3.16, .55); add(rit(190, 330, .55), QU + .02, .16, -.2); add(cuoi2(620, 4), 3.55, .12, .6)
add(ngay_(.95), 4.25, .34, .1); add(loxo(330, .6), SO, .50, -.2)
add(vut(.3, 400, 3200), GI - .02, .45); add(to_(330, 1), GI + .12, .40, -.2); add(phich(.9), GI + .36, .5, -.2); add(ngay_(.5), 5.7, .18, .2)
add(vut(.5, 300, 2400), 5.88, .42); add(nut(520), 6.36, .30)
for t in (6.15, 6.40, 6.65): add(tic(0), t, .22)
add(sao(500, 1500, .26), 6.60, .16, .3)
# bấm
for i, t in enumerate((B1, B2)): add(cong_tac(1), t - .01, .9, .1); add(phich(1), t, .7)
add(nl((0, kick(44, 5, 1.3)), (0, choe(1.5)), (.02, on(.5, 7, 120, 5000) * .8)), B1, .75)
for i in range(9): add(nl((0, on(.05, 70, 300, 7000)), (0, bong_(150 + 20 * i) * .35)), B1 + .06 + .07 * i + .03 * rn(i), .38, .8 * (-1) ** i)
for i, m in enumerate((72, 76, 79, 84, 88, 91)): add(hop_(m, 1.2), B1 + .05 * i, .15, -.6 + .24 * i)
def he(t, g=.3):
    for i, f in enumerate((215, 268, 330, 392, 300)): add(lop_(f, .34 + .03 * i), t + .008 * i, g, -.7 + .35 * i)
for t in (B1 + .5, 8.5, 9.5, 10.5, 11.5): he(t, .20)
vt_ = on(.03, 110, 900, 9000)
for i in range(110): add(vt_, 7.3 + 2.4 * rn(i * 3), .05 + .05 * rn(i), 1.6 * (rn(i + 9) - .5))
add(vut(.6, 500, 6000), B2, .5); add(thuy(), B2 + .1, .16, .3)
# ngủ gật đè nút
add(ngap_(1.0), 12.1, .42, .2); add(cong_tac(0), B3 - .01, 1.0, .2); add(phich(1.1), B3, .7, .2); add(slide(620, 48, .6, 3, (1, .5, .3)), B3 + .01, .45); add(nut(700), 13.86, .45, .2); add(ngay_(.5), 13.28, .22, .2)
le = np.stack([loc(c, 45, 14500) for c in le.T]).T
y = nhac * .58 / np.percentile(np.abs(nhac), 99.3) + le * .62
y /= np.percentile(np.abs(y), 99.7); y = np.tanh(y * 1.05); y *= .7 / np.abs(y).max()
wavfile.write(sys.argv[2], R, (y * 32767).astype('<i2'))
e = [float(20 * np.log10(np.sqrt((y[int(i*R):int((i+.5)*R)] ** 2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e)); print('mối nối', np.abs(y[0] - y[-1]).max())
