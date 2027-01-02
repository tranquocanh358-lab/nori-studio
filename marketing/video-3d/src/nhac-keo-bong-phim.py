# python3 nhac-keo-bong-phim.py su-kien.json ra.wav
# "Thành phố kẹo bông": 120 nhịp/phút, Đô trưởng, 45 giây, nối vòng (đuôi tiếng gối về đầu phim). Kẹo ngọt tung tăng, mèo thì kèn trầm lạch bạch, qua cổng donut thành nhạc điện tử. Mốc tính bằng giây.
import json, sys, wave
from tieng_hoat_hinh import *

E = json.load(open(sys.argv[1]))
D = E['dai']; T0, T2, T3, T4 = E['T']
N = int(R * D); NN = N + 2 * R
BUS = {q: np.zeros((2, NN)) for q in ('nhac', 'tram', 'trong', 'le')}

# giờ truyện -> giờ phim: đoạn máy quét 24,6 tới 27,6 chạy gấp đôi (xem W trong cảnh)
GP = lambda t: t if t < 24.6 else 24.6 + (t - 24.6) / 2 if t < 27.6 else t - 1.5
GT = lambda s: np.where(s < 24.6, s, np.where(s < 26.1, 24.6 + (s - 24.6) * 2, s + 1.5))

def add(s, t, g=1.0, pan=0.0, bus='le'):
    t = GP(t)
    i = int(round(t * R))
    if i < 0 or i >= NN: return
    s = s[:NN - i] * g; q = BUS[bus]
    q[0, i:i+len(s)] += s * min(1.0, 1.0 - pan); q[1, i:i+len(s)] += s * min(1.0, 1.0 + pan)

nl = lambda *x: tron(*[np.concatenate([np.zeros(int(R * t)), s]) for t, s in x])
B = .5
HOA = [(48, (64, 67, 72)), (45, (64, 69, 72)), (41, (65, 69, 72)), (43, (62, 67, 71))]      # C Am F G, mỗi hợp âm 4 phách
CAU = [(0,79),(.5,76),(1,79),(1.5,84),(2.5,83),(3,79),(4,81),(4.5,76),(5,81),(5.5,84),(6.5,83),(7,81),
       (8,77),(8.5,81),(9,84),(9.5,81),(10.5,77),(11,79),(12,79),(12.5,83),(13,86),(13.5,83),(14,79),(15,74)]
hoa = lambda t: HOA[int(t / 2) % 4]
def trong_(a, b, manh=1.0, hh=.16):
    for t in np.arange(a, b - .01, .25):
        k = round(t / .25)
        if k % 2 == 0: add(bup(52), t, .62 * manh, 0, 'trong')
        else: add(hat(), t, hh, .25, 'trong')
        if k % 4 == 2: add(vo(), t, .42 * manh, -.08, 'trong')
def nen(a, b, chu=1.0):
    for t in np.arange(a, b - .01, .25):
        tr, am_ = hoa(t); k = round(t / .25)
        if k % 2: add(dan_(am_, .18), t, .34 * chu, .18, 'nhac')
        if k % 4 in (0, 3): add(bas(tr, .22), t, .62 * chu, 0, 'tram')
def giai(a, b, f, g, dich=0):
    for r, m in CAU:
        for v in range(4):
            t = v * 8 + r * B
            if a - .01 <= t < b - .01: add(f(m + dich), t, g, .14 * (1 if int(r * 2) % 2 else -1), 'nhac')

# ---------- NHẠC NỀN
giai(0, 5.9, lambda m: hop_(m, .8), .40); nen(0, 5.9); trong_(0, 3.0, .8); trong_(3.5, 5.9, 1.0)
giai(6.5, 10.3, lambda m: banjo(m - 12, .36), .46); giai(6.5, 10.3, lambda m: hop_(m, .5), .18); nen(6.5, 10.3, .9); trong_(6.5, 10.3, .8)
# mèo: kèn trầm lạch bạch, dừng hẳn lúc hai đứa nhìn ống kính
for i, t in enumerate(np.arange(13.5, 16.0, .5)):
    add(bas([36, 43][i % 2], .30), t, .8, 0, 'tram'); add(dan_((60, 64, 67), .12), t + .25, .28, .1, 'nhac')
    add(tic(i % 2), t + .25, .12, .3, 'trong')
# donut: bung nhạc to nhất phim
add(choe(1.2), 20.0, .42, .1, 'trong')
giai(20.0, 22.4, lambda m: hop_(m, .7), .40); giai(20.0, 22.4, lambda m: dan(m - 12, .5), .30); nen(20.0, 22.4, 1.05); trong_(20.0, 22.4, 1.0, .20)
# chợ đêm 2099: cùng hợp âm, tiếng điện tử
for t in np.arange(23.0, 26.75, .5): add(t808(36 if int(t) % 2 else 33, .42), t, .55, 0, 'tram')
for i, t in enumerate(np.arange(23.0, 26.9, .125)): add(fm(hz((72, 76, 79, 84)[i % 4] - (0 if int(t) % 2 else 3)), .16, 15, 2, 2.2, 22), t, .15, .5 * np.sin(i), 'nhac')
for t in np.arange(23.25, 26.9, .25): add(hat(), t, .12, .3, 'trong')

# ---------- TIẾNG ĐỘNG CẢNH 1
for i in range(14): add(tone(1900 + 1500 * rn(i), .10, 40, (1, .4)), .12 + i * .2 + .08 * rn(i + 5), .07, rn(i * 3) - .5)   # kẹo rỉ lách tách
add(rit(240, 620, .42), .28, .22, .1); add(rit(260, 900, .48), .90, .42, .1)                  # kéo giãn kẹo bông
add(nl((0, nut(620)), (.02, loxo(230, .6) * .7)), 1.40, 1.0, .1)                               # phựt
for i, t in enumerate((1.75, 2.0, 2.25, 2.5)): add(khit(.12), t, .30 - .02 * i, -.1)          # nhai nhóp nhép
add(gam_(1.0), 2.05, .48, .2); add(slide(150, 520, .8, 0, (1, .4)), 2.25, .16, .2)             # mây giận phồng lên
add(tron(on(1.4, 3.2, 40, 900), on(.16, 20, 900, 9000) * .7, kick(40, 4, .6)), 3.06, 1.05, .05)   # sấm
for i, t in enumerate(E['trung']): add(nl((0, go_(880 + 130 * i)), (0, bop(1, 260 + 30 * i) * .8)), t, .72, -.15 if i % 2 else .1)
for i in range(70):                                                                             # kẹo rào rào
    t = 3.75 + 1.9 * (i / 70) ** .8; add(tron(tone(1300 + 2200 * rn(i * 7), .06, 60, (1, .5)), on(.02, 150, 1500, 9000) * .4), t, .10 + .12 * rn(i + 3), 1.4 * rn(i * 5) - .7)
add(o_(.28, 430), 5.22, .42, -.2); add(vut(.62, 250, 3600), 5.24, .75)                         # Bé Dê "ơ", mây lao tới
add(tron(phich(1), on(.3, 10, 150, 1800) * .5), 5.84, .85)
# ---------- CẢNH 2
add(vut(.35, 900, 300), 6.15, .30)
liem = lambda d, a, b: tron(rit(a, b, d) * .22, khit(d) * .75, slide(a * .6, b * .7, d, 2, (1, .3)) * .35)
add(liem(.50, 330, 640), 6.95, .80, -.1); add(nut(720), 7.55, .5, -.1)
add(liem(.50, 380, 760), 8.24, .80, 0); add(nut(820), 8.86, .5, 0)
add(liem(.62, 300, 900), 9.54, .95, .15)
add(nl((0, miu(84, .2)), (.14, loxo(520, .35) * .5)), 9.86, .70, .25)                          # Aura nhột, nón nẩy
add(nut(1150), 10.31, .62, .2); add(tic(1), 10.62, .30, -.2); add(tic(0), 10.84, .30, .2)        # mở mắt, im
add(nl((0, nut(430)), (.02, sao(420, 1900, .42))), 11.05, .95, .15); add(cuoi_(1050, 4), 11.22, .42, .35)
add(rung_(1.35, 55), 11.48, .75); add(kick(38, 3, .3), 11.52, .6); add(gam_(1.1), 11.65, .42)   # cả tiệm rung
for i in range(3): add(nut(600 + 120 * i), 11.58 + .05 * i, .28, .3 * (i - 1))
add(ngap_(.7), 11.95, .28); add(tron(khit(.75), slide(140, 430, .75, 1, (1, .5)) * .55), 12.30, .95)
# tiếng nền tiệm kem: luôn có chút rì rầm và lanh canh, lúc nhạc dừng không im như hỏng máy
b_ = loc(rng.standard_normal(int(R * 12.2)), 220, 1100) * np.minimum(1, tt(12.2) / .5) * np.minimum(1, (12.2 - tt(12.2)) / .5) * (.8 + .2 * np.sin(tt(12.2) * 2.3)); add(b_, 6.0, .10)
for i in range(22): add(tone(1700 + 1300 * rn(i * 5 + 1), .22, 14, (1, .3)), 6.5 + .5 * i + .12 * rn(i), .035 + .03 * rn(i + 2), 1.4 * rn(i * 9) - .7)
add(hop_(76, .9), 10.5, .10, -.3); add(hop_(72, .9), 11.0, .10, .3); add(hop_(79, .9), 11.5, .09, -.2)
# ---------- CẢNH 3
add(liem(.60, 200, 520), 13.05, .85, .05); add(nut(520), 13.90, .6, .05)
add(sao(900, 380, .30), 13.94, .26, -.1); add(nl((0, phich(1.2)), (.01, bong_(110)), (.03, tone(1500, .2, 20) * .12)), 14.24, 1.0, -.1)
add(liem(.72, 170, 620), 14.68, .90, .05); add(nut(470), 15.62, .6, .05)
add(sao(1050, 330, .40), 15.66, .28, -.1); add(nl((0, phich(1.4)), (.01, bong_(95)), (.03, tone(1300, .2, 20) * .12)), 16.06, 1.1, -.1)
add(tic(0), 16.50, .24, -.15); add(tic(1), 16.80, .24, .15)
for i, t in enumerate((17.16, 17.50)): add(tho(.34 + .12 * i, 0) * 1.5, t, .8 + .1 * i); add(slide(300, 620 + 160 * i, .34 + .12 * i, 0, (1, .4)), t, .14)
add(tron(on(.9, 5.5, 220, 8000) * 1.3, slide(620, 160, .5, 5, (1, .5, .3)), kick(42, 4, .5)), 17.98, 1.25)   # HẮT XÌ
add(sao(700, 2100, .5), 18.05, .35, -.2); add(vut(.6, 400, 6500), 18.0, .6)
for i in range(26): add(tone(1500 + 2300 * rn(i * 3), .06, 55, (1, .5)), 18.06 + .6 * rn(i), .13, 1.6 * rn(i + 9) - .8)
for i in range(5): add(tron(phich(.8), khit(.14) * .6), 18.44 + .075 * i, .62, .5 * (-1) ** i)   # kem bẹp vào ống kính
# ---------- CẢNH 4
add(slide(520, 180, .6, 1, (1, .3)), 19.08, .16); add(thuy(), 19.2, .30)
add(sao(500, 1700, .5), 19.30, .36, .1); add(nut(900), 19.84, .5, .1)
add(nl((0, phich(1.3)), (.01, bong_(90)), (.02, loxo(150, .45) * .35)), 20.0, 1.0, -.1)
add(movit(620, .16), 20.24, .40, .2)
for i, t in enumerate((20.5, 21.0, 21.5)): add(cuoi_(1100 + 60 * i, 3), t, .30, .25)
add(bing(150, .4), 21.52, .55); add(sao(300, 900, .42), 21.96, .40); add(dep(1), 22.45, .6)
add(sao(420, 1300, .45), 22.46, .40); add(nl((0, hut(.5)), (.48, choe(.9) * .5)), 22.16, .75)      # xuyên cổng
add(loc(rng.standard_normal(int(R * 1.1)), 500, 6000) * (tt(1.1) / 1.1) ** 2.2, 21.9, .34)                       # gió hút qua cổng
add(sao(260, 1500, 1.0) * (tt(1.0) ** 1.5), 22.0, .30); add(nl((0, kick(36, 3, .8)), (0, choe(1.2) * .5), (.02, bong_(60))), 23.0, .85)
add(nl((0, dep(0)), (0, phich(1.1)), (.03, thuy() * .6)), 23.02, .95)
t = tt(18.5); add(loc(np.sign(np.sin(2 * np.pi * 100 * t)) * .5, 90, 1800) * np.minimum(1, t / .2) * np.minimum(1, (18.5 - t) / .3), 22.95, .045)   # đèn nê ông rè
add(loc(rng.standard_normal(int(R * 19.6)), 1800, 9000) * np.minimum(1, tt(19.6) / .4) * np.minimum(1, (19.6 - tt(19.6)) / .4), 22.75, .035)                # mưa
add(vut(.3, 500, 2500), 23.50, .35)
for i in range(3): add(nl((0, cong_tac(1)), (.02, tone(1250 + 200 * i, .12, 20, (1, .3)))), 23.10 + .16 * i, .30, .5 * (i - 1))  # robot quay lại nhìn

# ---------- CHỢ ĐÊM, ĐOẠN DÀI: máy chấm aura
add(sao(1900, 500, .6), 24.38, .34, .1); add(nl((0, cong_tac(1)), (.05, tone(1400, .14, 16))), 25.0, .5)
for i in range(18): add(tone(880 + 90 * (i % 6), .05, 60, (1, .4)), 25.15 + i * .1, .16, .3 * (-1) ** i)          # số chạy
add(sao(500, 1500, .8), 25.2, .20); add(sao(1500, 500, .8), 26.0, .20)                                            # vòng quét
add(tron(movit(150, .55), slide(190, 120, .55, 1, (1, .6, .4)) * .8), 27.0, 1.0)                                # rè: 0 điểm
for i, t in enumerate((27.35, 27.62, 27.95)): add(cuoi2(700 + 160 * i, 4), t, .30, .5 * (i - 1))                     # robot cười
add(tic(0), 28.55, .26, -.2); add(tic(1), 28.95, .26, .2); add(sao(1700, 700, .5), 28.98, .18, .1)
add(nl((0, go_(1120)), (0, moc(260)), (.02, tone(1900, .3, 14, (1, .5)) * .3)), 29.5, 1.0)                          # trúng máy
add(nl((0, go_(880)), (0, bop(1, 300)), (.03, loxo(330, .4) * .4)), 29.84, .95, .1)                                 # trúng đầu
n = 0; t_ = 30.0
while t_ < 31.95:                                                                                                # số leo điên cuồng
    k = (t_ - 30) / 2; add(tone(500 * 2 ** (k * 2.6), .05, 50, (1, .5, .2)), t_, .16 + .12 * k, .4 * (-1) ** n); n += 1; t_ += .125 - .08 * k
add(sao(220, 1800, 1.95), 30.0, .34); add(rung_(1.5, 70), 30.45, .6)
for i in range(16): add(vo(), 31.0 + i * .0625, .10 + .035 * i, 0, 'trong')
add(nl((0, kick(36, 4, .9)), (0, on(.9, 5, 150, 8000)), (.02, thuy())), 32.0, 1.15)                             # nổ
add(choe(1.4), 32.0, .5, .1, 'trong')
# nhảy 32 tới 42: nhạc điện tử trên giai điệu kẹo ở đầu phim
def day2(a, b):
    for t in np.arange(a, b - .01, .25):
        k = round(t / .25); tr, am_ = hoa(t)
        if k % 2 == 0: add(bup(50), t, .85, 0, 'trong')
        else: add(hat(), t, .22, .25, 'trong'); add(dan_(am_, .17), t, .42, .18 * (-1) ** (k // 2), 'nhac')
        if k % 4 == 2: add(vo(), t, .55, -.08, 'trong')
        add(bas(tr - (12 if k % 2 == 0 and tr > 44 else 0), .20), t, .60 if k % 2 else .34, 0, 'tram')
        for v in (0, .125): add(fm(hz(am_[(k + int(v * 8)) % 3] + 12), .13, 14, 2, 2.2, 24), t + v, .11, .5 * np.sin(k + v * 9), 'nhac')
day2(32, 41.5); giai(32, 41.5, lambda m: hop_(m, .6), .34); giai(32, 41.5, lambda m: fm(hz(m), .30, 8, 1, 1.8, 10), .20); giai(36, 41.5, lambda m: banjo(m - 12, .3), .24)
for t in (33.75, 35.75, 37.75, 39.75):
    for i in range(3): add(vo(), t + i * .0833, .28 + .06 * i, .1 * i, 'trong')
for t in (36.1, 37.1): add(vut(.55, 400, 2600), t, .5, .1)
for t in (36.85, 37.85): add(phich(1), t, .7)
add(nl((0, hop_(72, .9)), (0, hop_(76, .9)), (0, hop_(79, .9)), (0, kick(38, 5, .6))), 41.5, .6, 0, 'nhac')       # chốt dáng

# nối vòng: mây giận đuổi tới, ập vào, lùi về chỗ cũ, Bé Dê cắn lại miếng kẹo
add(gam_(.9), 42.92, .42, .1); add(vut(.5, 250, 3600), 43.05, .75); add(tron(phich(1.1), on(.3, 10, 150, 1800) * .5), 43.44, .9)
add(vut(.7, 2600, 300), 43.75, .42); add(khit(.14), 44.54, .5, -.1); add(nl((0, rit(260, 420, .26)), (0, nut(620) * .5)), 44.6, .30, .1)
for i, m in enumerate((67, 71, 74, 77, 79, 83)): add(hop_(m, .5), 44 + i * .1667, .30 + .02 * i, .14 * (-1) ** i, 'nhac')
add(bas(43, .4), 44, .55, 0, 'tram'); add(bas(43, .4), 44.5, .6, 0, 'tram')
for i in range(4): add(vo(), 44.5 + i * .125, .18 + .07 * i, -.08, 'trong')

# ---------- TRỘN: nhạc nhường chỗ cho sấm, lúc im, hắt xì, lúc rơi
bt = np.arange(NN) / R
mo = lambda *p: np.interp(bt, [x for x, _ in p], [y for _, y in p])
bt = GT(bt)
im = mo((0,1),(2.95,1),(3.02,.05),(3.45,.1),(3.5,1),(5.2,1),(5.8,.3),(6.5,1),(10.28,1),(10.31,0),(11.9,0),(13.4,1),(15.95,1),(16.02,0),(19.9,0),(20.0,1),(22.1,1),(22.45,.35),(23.0,1),(26.9,.9),(27.0,0),(29.95,0),(30.1,.6),(31.9,.9),(32,1.1),(41.9,1.1),(42.6,.8),(43.4,.3),(43.9,.5),(44,1),(50,1))
for q in ('nhac', 'tram', 'trong'): BUS[q] *= im
def vang(x, s, w):
    n = int(R * s); m = 1 << int(np.ceil(np.log2(NN + n))); o = np.zeros_like(x)
    for c in (0, 1):
        r = loc(rng.standard_normal(n), 300, 7000) * np.exp(-np.arange(n) / R * (6.9 / s)); r /= np.sqrt((r ** 2).sum())
        o[c] = w * np.fft.irfft(np.fft.rfft(x[c], m) * np.fft.rfft(r, m), m)[:NN]
    return o
rong = mo((0,.5),(5.9,.5),(6.2,.35),(12.8,.35),(13.2,.7),(22.3,.7),(22.9,1.8),(31.9,1.8),(32.1,.6),(43.4,.9),(43.7,.5),(50,.5))
y = BUS['nhac'] * 1.15 + BUS['tram'] * .75 + BUS['trong'] * .8 + BUS['le'] * .95 + (vang(BUS['nhac'], .85, .18) + vang(BUS['le'], .6, .14)) * rong
y += .22 * np.stack([loc(np.tanh(2.8 * c), 170, 900) for c in (BUS['tram'] + BUS['trong'] * .6)])
y += .26 * np.stack([loc(c, 1400, 9000) for c in y])
y[:, :NN - N] += y[:, N:]                                     # đuôi vang cuối phim gối sang đầu phim
z = np.stack([loc(c[:N], 22, 14500) for c in y]).T
z /= np.percentile(np.abs(z), 99.6); z = np.tanh(z * 1.15); z *= .7 / np.abs(z).max()
k = int(.004 * R); z[-k:] *= np.linspace(1, 0, k)[:, None]
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((z * 32767).astype('<i2').tobytes()); w.close()
e = [float(20 * np.log10(np.sqrt((z[int(i*R):int((i+.5)*R)]**2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e))
