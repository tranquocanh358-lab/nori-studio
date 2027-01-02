# python3 nhac-ao-me-mua.py su-kien.json ra.wav   "Mặc áo mẹ mua, tưởng cả lớp nhìn", 29 giây, nối vòng. Nhạc và tiếng tự làm.
# Mỗi cái đầu một kiểu nhạc: lớp học nín thở, mèo còi báo động, gấu mơ màng, ếch rón rén, mở nắp thì bừng sáng, bảng đen đếm số. Mỗi cảnh chia chẵn 8 hoặc 12 phách nên cắt cảnh đúng phách.
import json, sys
from scipy.io import wavfile
from tieng_hoat_hinh import *
E = json.load(open(sys.argv[1])); D = E['dai']; N = int(R * D)
nhac = np.zeros((N, 2)); le = np.zeros((N, 2))
def dat(o, s, t, g=1.0, pan=0.0):
    i = (np.arange(len(s)) + int(round(t * R))) % N
    np.add.at(o[:, 0], i, s * g * min(1, 1 - pan)); np.add.at(o[:, 1], i, s * g * min(1, 1 + pan))
add = lambda s, t, g=1.0, pan=0.0: dat(le, s, t, g, pan); nh = lambda s, t, g=1.0, pan=0.0: dat(nhac, s, t, g, pan)
A_, B_, C_, D_, E_, F_, G_ = E['doan']; het = [B_, C_, D_, E_, F_, G_, D]; PH = [(b - a) / n for a, b, n in zip(E['doan'], het, (12, 8, 8, 8, 8, 12, 8))]
# ---- A: nín thở (6 phách), rồi rón rén lên kế hoạch, rồi hít đà chui vào
b = PH[0]
for k in range(6):
    nh(bup(40), A_ + k * b, .42); nh(tic(k % 2), A_ + k * b, .16, .35); nh(tic((k + 1) % 2), A_ + (k + .5) * b, .08, .35)
for k, m in ((0, 69), (1, 75), (2, 74), (3, 68), (4, 69), (5, 63)): nh(dan(m, .6), A_ + k * b, .24, -.15); nh(phim(m - 24, .5), A_ + k * b, .22)
for k, m in ((6, 57), (6.5, 60), (7, 64), (7.5, 63), (8, 62), (8.5, 59)): nh(dan(m + 12, .4), A_ + k * b, .30, .1); nh(bas(m - 24, .22), A_ + k * b, .34)
for k in (6.5, 7.5, 8.5): nh(vo(), A_ + k * b, .16, .1)
for i in range(12): nh(hop_(69 + (0, 3, 6, 9)[i % 4] + 12 * (i // 4), .4), A_ + 9 * b + i * b / 4, .05 + .012 * i, .5 * (-1) ** i)
# ---- B: đầu mèo, còi báo động: trầm chạy móc đơn, giai điệu hai nốt như xe cứu thương
b = PH[1]
for k in np.arange(0, 8, .5):
    t = B_ + k * b; r = 45 if k < 4 else 41; nh(bas(r - 12 + (12 if k % 1 else 0), .2), t, .32); nh(hat(), t, .12 if k % 1 else .07, .3)
    if k % 1 == 0: nh(bup(50), t, .46)
    if k % 2 == 1: nh(vo(), t, .24)
for k, m in ((0, 81), (.5, 76), (1, 81), (1.5, 76), (2, 82), (2.5, 77), (3, 82), (3.5, 77)): nh(dan(m, .3), B_ + k * b, .26, .2); nh(dan_((m - 12, m - 9), .12), B_ + k * b, .12, -.3)
for k, m in ((4.5, 72), (5, 69), (5.5, 65), (6, 64), (6.5, 65), (7, 68), (7.5, 71)): nh(dan(m, .35), B_ + k * b, .24, .2)
# ---- C: đầu gấu, mơ màng: điệu lả lướt
b = PH[2]
for k in np.arange(0, 8, .5):
    t = C_ + k * b; h = ((60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (59, 65, 67, 74))[int(k // 2)]
    if k % 2 in (0, 1.5): nh(bas((36, 45, 38, 43)[int(k // 2)], .34), t, .36)
    if k % 2 in (.5, 1, 1.5): nh(dan_(h, .22), t, .15, -.25)
    nh(hat(), t, .07, .3)
for k, m in ((0, 79), (1, 83), (1.5, 81), (2.5, 79), (3, 76), (4, 77), (5, 81), (5.5, 79), (6.5, 77), (7, 74), (7.5, 71)): nh(phim(m, .7), C_ + k * b, .26, .15); nh(hop_(m + 12, .8), C_ + k * b, .05, -.3)
# ---- D: đầu ếch, rón rén sợ lộ: trầm nhón chân, tim đập dồn
b = PH[3]
for k in np.arange(0, 8, 1):
    t = D_ + k * b; nh(bas((33, 40, 32, 39)[int(k) % 4], .16), t, .36); nh(dan_(((57, 60, 64), (56, 59, 64))[int(k // 2) % 2], .1), t + b / 2, .15, -.3)
    nh(bup(44), t, .30); nh(bup(40), t + b * .28, .20)
for k, m in ((0, 69), (.5, 71), (1, 72), (2, 71), (2.5, 68), (3, 64), (4, 69), (4.5, 72), (5, 76), (6, 75), (6.5, 71), (7, 68)): nh(dan(m, .28), D_ + k * b, .28, .15)
# ---- E: mở nắp cả lớp, sáng bừng
b = PH[4]
for k in np.arange(0, 8, .5):
    t = E_ + k * b; h = ((65, 69, 72, 76), (67, 71, 74, 77), (64, 67, 71, 74), (69, 72, 76, 79))[int(k // 2)]; j = int(k * 2) % 4
    nh(hop_(h[j] + 12, .9), t, .16, .3 * (-1) ** j); nh(dan(h[j], .5), t, .18, .1)
    if k % 2 == 0: nh(bas((41, 43, 40, 45)[int(k // 2)], .5), t, .38); [nh(phim(m, 1.1), t, .09, -.2) for m in h]
    if k % 1 == 0: nh(bup(50), t, .44)
    if k % 2 == 1: nh(vo(), t, .24)
    nh(hat(), t, .10, .3)
# ---- F: bảng đen, trò đếm số: 5 phách đầu gõ nhịp chờ, "THẬT" thì vỡ òa
b = PH[5]
for k in np.arange(0, 12, .5):
    t = F_ + k * b; sau = k >= 6
    if not sau: nh(tic(int(k * 2) % 2), t, .17, .3); nh(bas(43, .14), t, .22) if k % 1 == 0 else None
    else:
        q = int((k - 6) // 2); nh(hat(), t, .11, .3); nh(bas((36, 41, 43)[q] + (12 if k % 1 else 0), .2), t, .32); nh(dan_(((60, 64, 67), (60, 65, 69), (59, 65, 67))[q], .14), t, .15 if k % 1 else .05, -.3)
        if k % 1 == 0: nh(bup(52), t, .48)
        if k % 2 == 1: nh(vo(), t, .25)
for k, m in ((6, 76), (6.5, 79), (7, 84), (8, 81), (8.5, 84), (9, 81), (9.5, 77), (10, 79), (10.5, 83), (11, 86), (11.5, 83)): nh(dan(m, .45), F_ + k * b, .28, .15); nh(hop_(m + 12, .6), F_ + k * b, .06, -.3)
# ---- G: huýt sáo thảnh thơi, đèn sập thì tắt ngúm
b = PH[6]; SAP = G_ + 2.48
for k, m in ((0, 84), (1, 79), (1.5, 81), (2, 84), (3, 88), (3.5, 86), (4, 84)): nh(sao(hz(m) * .99, hz(m), .36, .012), G_ + k * b, .10, .2)
for k in range(5): nh(bas((36, 43, 33, 40, 36)[k], .25), G_ + k * b, .34); nh(dan_(((60, 64, 67), (60, 64, 69))[k // 2 % 2], .14), G_ + (k + .5) * b, .15, -.3) if k < 4 else None; nh(vo(), G_ + k * b, .15, .1) if k % 2 else None
add(tron(kick(38, 4, 1.4), choe(.8) * .35, chieng(1.3, 98) * .55), SAP, .74); add(cong_tac(1), SAP - .03, .4)
for m in (45, 51, 57): nh(phim(m, 1.1), SAP + .02, .22); nh(keo_(m + 12, 1.0), SAP + .02, .06)
# ================= TIẾNG ĐỘNG
phim_ = lambda i: tron(tone(1250 + 260 * rn(i), .05, 90, (1, .4)), .35 * on(.02, 200, 3000, 12000))
for a, z, n in ((-.95, -.25, 18), (2.75, 3.4, 15), (7.25, 7.9, 14), (14.65, 15.4, 17), (25.05, 25.6, 14)):
    for i in range(n): add(phim_(i + int(a * 10) + 50), (a + (z - a) * i / n) % D, .17, .3 * (-1) ** i)
for t in (-.1, 3.55, 8.05, 15.55, 25.75): add(vut(.22, 500, 3800), (t - .08) % D, .36, .3); add(nut(620), t % D, .20, .3)
for t in (1.7, 6.0, 9.85, 13.25, 17.55, 20.6, 22.95, 26.8): add(bam(84, .3), t, .20, -.3); add(bam(91, .4), t + .09, .20, -.3)
# A: cả lớp rướn cổ ra rồi thụt về
for j in range(8): add(rit(240 + 50 * ((j * 3) % 8), 520 + 70 * ((j * 3) % 8), .26), .34 + .06 * ((j * 3) % 8), .085, -.7 + .2 * j); add(nut(430 + 40 * j), 2.66 + .03 * j, .16, -.7 + .2 * j)
add(rung_(.7, 90), .9, .07)
# A: nuốt nước bọt, nháy mắt, nắp đầu bật, lấy đà, nhảy, hút vào
add(slide(300, 130, .16, 14, (1, .5, .2)), 1.05, .20); add(nut(420), 1.20, .14)
for t, p in ((.9, -.5), (1.3, .5), (2.4, -.3), (2.7, .3)): add(tone(1900, .04, 90, (1, .3)), t, .07, p); add(tone(1500, .04, 90, (1, .3)), t + .07, .06, p)
add(nut(700), 3.56, .55, -.35); add(loxo(330, .5), 3.60, .24, -.35); add(rit(300, 700, .2), 3.78, .08); add(loxo(190, .6), 4.02, .34); add(sao(500, 2300, .85, .01), 4.06, .15); add(hut(1.0), 4.45, .46); add(choe(1.0), 5.36, .20)
# B: rơi cái bịch, còi hú, chọc mụn
add(sao(1500, 500, .32), B_ + .02, .10, -.4); add(phich(1.3), B_ + .34, .58, -.35); add(loxo(210, .4), B_ + .36, .18, -.35)
for i in range(8):
    t = B_ + i / 2.1 + .02
    if t < C_ - .2: add(to_((560, 740)[i % 2], 1)[:int(R * .2)], t, .065, .1)
add(rit(260, 520, .30), B_ + 1.72, .09); add(nut(300), B_ + 2.02, .62, .3); add(bong_(150), B_ + 2.03, .32, .3); add(loxo(430, .7), B_ + 2.06, .26, .3); add(miu(81, .5), B_ + 2.12, .20, .3)
# C: đồ ăn bay vèo, bụng kêu, chộp bánh, cắn
for i in range(4): add(vut(.3, 300, 1700), C_ + .2 + .78 * i, .10, .6 * (-1) ** i)
add(rung_(.55, 95), C_ + .30, .26, .3); add(dep(0), C_ + 1.10, .36, -.35)
for i in range(4): add(buphoi(.12), C_ + 1.52 + .2 * i, .34, -.35); add(khit(.10), C_ + 1.54 + .2 * i, .10, -.35)
add(nut(880), C_ + 2.2, .10, .3); add(rung_(.5, 80), C_ + 2.6, .20, .3)
# D: mắt mọc ra, mồ hôi, giấy lật phật, vỗ vai
for i in range(11): add(nut(520 + 45 * i), D_ + .04 * i + .12, .13, -.6 + .12 * i)
for i in range(4): add(tone(1500 - 170 * i, .1, 30, (1, .3)), D_ + .5 + .75 * i, .10, .3)
add(giay_(.4), D_ + .2, .12, .3); add(giay_(.4), D_ + 1.9, .12, .3); add(phich(.5), D_ + 1.58, .30); add(phich(.5), D_ + 1.88, .30); add(tho(.6, 1), D_ + 2.35, .10, -.3)
# E: bốn nắp đầu bật, mơ màng, tim bay
for j, p in enumerate((-.25, .25, -.6, .6)): add(nut(600 + 90 * j), E_ + .20 + .1 * j, .46, p); add(hop_(84 + (0, 4, 7, 12)[j], .9), E_ + .36 + .1 * j, .17, p); add(loxo(330 + 50 * j, .3), E_ + .24 + .1 * j, .09, p)
add(vut(.5, 250, 1500), E_ + 1.15, .20)
for i in range(6): add(hop_(88 + (0, 3, 7, 10, 12, 7)[i], .5), E_ + 1.5 + .33 * i, .07, .5)
# F: sáu mặt sáng lên theo nấc thang, lật chữ, ba mặt tắt, gậy gõ bảng
for r in range(6): add(hop_((72, 74, 76, 79, 81, 84)[r], .5), F_ + .62 + .1 * r, .26, -.5 + .2 * r); add(nut(700 + 70 * r), F_ + .60 + .1 * r, .18, -.5 + .2 * r)
add(go_(700), F_ + 1.55, .22, .3); add(go_(700), F_ + 1.72, .22, .3); add(hut(.35), F_ + 2.2, .22); add(vut(.18, 400, 2600), F_ + 2.5, .30); add(tron(kick(46, 6, 1.1), choe(.9) * .5), F_ + 2.62, .50)
for r in range(3): add(nut(520 - 90 * r), F_ + 2.80 + .14 * r, .40, -.3 + .3 * r)
for i, m in enumerate((84, 88, 91)): add(hop_(m, 1.0), F_ + 3.34 + .09 * i, .17, .2)
# G: thở phào, nhìn xuống, dây giày
add(tho(.9, 1), G_ + .30, .20); add(vut(.25, 900, 300), G_ + 1.60, .18); add(loxo(480, .5), G_ + 1.84, .26, .2); add(rit(700, 380, .25), G_ + 2.1, .06, .2)
for j in range(6): add(vut(.10, 700, 2200), SAP + .01 * j, .10, -.7 + .28 * j)
le = np.stack([loc(c, 45, 14500) for c in le.T]).T
y = nhac * .56 / np.percentile(np.abs(nhac), 99.3) + le * .66
y /= np.percentile(np.abs(y), 99.7); y = np.tanh(y * 1.05); y *= .7 / np.abs(y).max()
wavfile.write(sys.argv[2], R, (y * 32767).astype('<i2'))
e = [float(20 * np.log10(np.sqrt((y[int(i*R):int((i+.5)*R)] ** 2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e)); print('mối nối', np.abs(y[0] - y[-1]).max())
