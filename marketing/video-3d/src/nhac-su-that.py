# python3 nhac-su-that.py su-kien.json ra.wav [lệch giây]   "Tin nhắn nói xạo, màn hình nói thật". Mốc tính theo giây trong cảnh 3D; lệch .95 thì khớp clip khung chat.
# Nhạc lén lút búng dây lúc Bé Dê nói xạo, dồn lên lúc kẹt xe, tắt hẳn thành nhạc hộp ru ngủ lúc thấy sếp, rồi lén lút trở lại. 120 nhịp/phút, 16 giây, nối vòng.
import json, sys
from scipy.io import wavfile
from tieng_hoat_hinh import *
E = json.load(open(sys.argv[1])); D = E['dai']; N = int(R * D); B = .5
nhac = np.zeros((N, 2)); le = np.zeros((N, 2))
def dat(o, s, t, g=1.0, pan=0.0):
    i = (np.arange(len(s)) + int(round(t * R))) % N
    np.add.at(o[:, 0], i, s * g * min(1, 1 - pan)); np.add.at(o[:, 1], i, s * g * min(1, 1 + pan))
add = lambda s, t, g=1.0, pan=0.0: dat(le, s, t, g, pan)
A_, B_, C_ = E['doan']
# ---- lén lút: trầm búng, búng tay, giai điệu nhát gừng. 14 tới 16 là đoạn lấy đà về đầu phim
CAU = {14.: [(0, 67), (.75, 69), (1.5, 72), (3, 74), (3.5, 76)], 0.: [(0, 79), (.5, 79), (.75, 76), (1.5, 72), (2.5, 74), (3, 72)], 2.: [(0, 69), (.5, 69), (.75, 72), (1.5, 74), (2.5, 72), (3, 69)], 4.: [(0, 65), (.5, 69), (1, 72), (1.5, 74), (2, 76), (2.5, 77), (3, 79), (3.5, 81)]}
TR = {14.: (43, 50), 0.: (36, 43), 2.: (41, 48), 4.: (43, 47)}; HA = {14.: (59, 65, 67), 0.: (60, 64, 67), 2.: (60, 65, 69), 4.: (59, 65, 67)}
for t0 in CAU:
    for b, m in CAU[t0]: dat(nhac, dan(m, .5), t0 + b * B, .30, .15); dat(nhac, phim(m - 12, .3), t0 + b * B, .10, -.2)
    for b in range(4):
        t = t0 + b * B; dat(nhac, bas(TR[t0][b % 2], .3), t, .36); dat(nhac, dan_(HA[t0], .12), t + B / 2, .15, -.3)
        if b % 2: dat(nhac, vo(), t, .17, .1)
        for k in (0, .25, .375): dat(nhac, hat(), t + k, (.07, .10, .05)[int(k * 8) % 3], .3)
    if t0 != 14.: dat(nhac, bup(50), t0, .5); dat(nhac, bup(50), t0 + 1.25, .32)
# ---- kẹt xe: cùng nhịp mà dày lên, hợp âm leo
LEO = [(0, 72), (.5, 76), (1, 79), (1.5, 76), (2, 74), (2.5, 77), (3, 81), (3.5, 77)], [(0, 76), (.5, 79), (1, 84), (1.5, 79), (2, 83), (2.5, 79), (3, 77), (3.5, 74)]
for o in range(2):
    t0 = B_ + 2 * o
    for b, m in LEO[o]:
        if t0 + b * B < C_ - .3: dat(nhac, dan(m, .4), t0 + b * B, .28, .15); dat(nhac, hop_(m + 12, .4), t0 + b * B, .05, -.3)
    for b in np.arange(0, 4, .5):
        t = t0 + b * B
        if t > C_ - .3: continue
        if b % 1 == 0: dat(nhac, bup(52), t, .52)
        else: dat(nhac, dan_(((60, 64, 67), (59, 62, 67))[o], .12), t, .18, -.3); dat(nhac, hat(), t, .13, .3)
        dat(nhac, bas((36, 43)[o] + (12 if b % 1 else 0), .2), t, .28)
        if b in (1, 3): dat(nhac, vo(), t, .24)
# ---- ru ngủ: nhạc hộp một mình
for t, m in ((10.25, 84), (10.75, 79), (11.25, 76), (11.75, 79), (12.25, 77), (12.75, 74)): dat(nhac, hop_(m, 1.8), t, .30, .2); dat(nhac, hop_(m - 12, 1.8), t + .02, .10, -.3)
# ---- gõ chữ, gửi, nhận
phim_ = lambda i: tron(tone(1250 + 260 * rn(i), .05, 90, (1, .4)), .35 * on(.02, 200, 3000, 12000))
for a, b, n, g in ((-.30, .45, 20, .20), (4.65, 5.45, 17, .20), (8.35, 8.95, 17, .20), (11.35, 12.9, 13, .13)):
    for i in range(n): add(phim_(i + int(a * 10) + 50), (a + (b - a) * i / n) % D, g, .3 * (-1) ** i)
for t in (.62, 5.75, 9.05): add(vut(.22, 500, 3800), t - .08, .40, .3); add(nut(620), t, .22, .3)
for t in (3.3, 9.85, 12.95, 14.5): add(bam(84, .3), t, .20, -.3); add(bam(91, .4), t + .09, .20, -.3)
# ---- cảnh một: ngáp, đồng hồ réo mà kệ, nhướng mày
add(ngap_(1.25), 1.72, .46, -.1); add(reng(1.15, 1), 1.95, .20, .5); add(loxo(300, .45), 3.38, .26)
# ---- cảnh hai: xe rơi lộp bộp, bóp còi
add(tron(kick(46, 6, 1.2), choe(.9) * .5), B_, .55)
for i in range(12):
    t = B_ + .02 + .045 * ((i * 5) % 12) + .30; p = (-.45, 0, .45)[i % 3]
    add(phich(.8), t, .36, p); add(moc(190 + 22 * i), t, .15, p)
    add(to_((392, 330, 440, 523)[i % 4], 1)[:int(R * .16)], B_ + 1.0 + .17 * (i % 4) + .01 * i, .085, p); add(to_((440, 349, 494, 392, 587)[i % 5], 1)[:int(R * .2)], B_ + 1.9 + .13 * (i % 5) + .01 * i, .075, -p)
# ---- cảnh ba: sếp ngáy, bong bóng mũi vỡ, gấu đổ kềnh
add(tron(kick(44, 5, 1.3), choe(1.2) * .6, chieng(1.2, 180) * .4), C_, .62)
add(ngay_(.95), C_ + .15, .46); add(huyt(.6), C_ + 1.15, .12); add(ngay_(.95), C_ + 2.0 + .05, .50); add(sao(420, 1250, .8, .3), C_ + 2.05, .07)
add(nut(760), C_ + 2.95, .60); add(thuy()[:int(R * .25)], C_ + 2.96, .10); add(rit(520, 900, .30), C_ + 3.32, .11, .4); add(phich(1.1), C_ + 3.75, .50, .4); add(cuoi_(980, 3), C_ + 4.05, .10, -.5); add(ngay_(.7), C_ + 4.05, .26)
add(rung_(.25, 160), 14.5, .12, -.2)
le = np.stack([loc(c, 45, 14500) for c in le.T]).T
y = nhac * .56 / np.percentile(np.abs(nhac), 99.3) + le * .66
y /= np.percentile(np.abs(y), 99.7); y = np.tanh(y * 1.05); y *= .7 / np.abs(y).max()
if len(sys.argv) > 3: y = np.roll(y, -int(round(float(sys.argv[3]) * R)), axis=0)
wavfile.write(sys.argv[2], R, (y * 32767).astype('<i2'))
e = [float(20 * np.log10(np.sqrt((y[int(i*R):int((i+.5)*R)] ** 2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e)); print('mối nối', np.abs(y[0] - y[-1]).max())
