# python3 nhac-san-aura-2.py su-kien.json ra.wav
# "Săn aura" tập 2: 120 nhịp/phút, 48 nhịp = 24 giây, Rê thứ / Fa trưởng. Một câu nhạc, 3 thế giới 3 nhạc cụ, khép vòng mượt.
import json, sys, wave
from tieng_hoat_hinh import *

E = json.load(open(sys.argv[1]))
B = E['B']; M = E['M']; D = E['dai']
N = int(R * D); NN = N + 3 * R
BUS = {q: np.zeros((2, NN)) for q in ('nhac', 'tram', 'trong', 'le')}

def add(s, b, g=1.0, pan=0.0, bus='le'):
    i = int(round(b * B * R))
    i = max(0, i) if b > -0.5 else i + N
    s = s[:max(0, NN - i)] * g
    q = BUS[bus]
    q[0, i:i+len(s)] += s * min(1.0, 1.0 - pan)
    q[1, i:i+len(s)] += s * min(1.0, 1.0 + pan)

nl = lambda *x: tron(*[np.concatenate([np.zeros(int(R * t)), s]) for t, s in x])

# Câu nhạc chủ đề (2 ô nhịp = 8 phách, Rê thứ vui tươi)
CAU = [(0,62),(.5,65),(.75,67),(1.25,69),(1.75,67),(2,65),(2.5,62),(3,60),(3.5,62),
       (4,62),(4.5,65),(.75+4,67),(5.25,72),(5.75,69),(6,67),(6.5,65),(7,67),(7.5,69)]
TR = [38, 41, 43, 45]  # D2, F2, G2, A2

# ---------- 1. QUÁN PHỞ MỞ ĐẦU (0..9.0): dây gảy rón rén, tiếng đũa cạch, rơi tõm
for r, m in CAU:
    if r < 6.4:
        add(banjo(m, .36), r, .50, -.12, 'nhac')
for b in (0, .75, 1.5, 2, 2.75, 3.5, 4, 4.75, 5.5, 6):
    add(bas(TR[int(b/2) % 4], .22), b, .55, 0, 'tram')
for b in (1, 3, 5):
    add(ngan_vo(4), b, .32, .22, 'trong')
for b in np.arange(0, 6.2, .5):
    add(hat(), b + .25, .10, .28, 'trong')

# Lần thử 1: đũa dê khép "cạch" (b=2.6) -> Aura trượt "tõm" (b=3.1)
add(nl((0, go_(1650)), (.02, go_(1250))), M['kep'], .85, 0)
add(nl((0, sao(620, 1280, .14)), (.08, tron(on(.42, 9, 450, 7500), .85*slide(480, 120, .24, 12), thuy()))), M['tom'], .85, 0)
add(cuoi_(1020, 4), M['tom'] + .45, .42, .15)
# Aura lặn bong bóng nhỏ dần
add(nl((0, nut(560)), (.16, nut(440)), (.32, nut(340))), M['lan'], .55, 0)
# Bé Dê lấy đà nhảy chúi đầu xuống tô -> CỔNG 1 (b=9.0)
add(bing(125, .45), M['nhay1'], .72, 0)
add(sao(290, 920, .42, .02), M['nhay1'] + .1, .45, 0)
add(tron(on(.85, 5, 220, 6500) * 1.1, kick(44, 6, .5), thuy()), M['nuoc1'], .95, 0)
add(nl((0, loc(on(.85, 3, 70, 520), 60, 440)), (.15, hut(.45))), M['qua1'] - .25, .85, 0)

# ---------- 2. BIỂN PHỞ (9.0..24.4): đàn gảy ấm & chuông nước, bước chân ướt, trượt ngã, xuyên giấy
for rep in (9.6, 17.6):
    for r, m in CAU:
        bb = rep + r
        if 9.6 <= bb < 23.8:
            add(dan(m + 12, .55), bb, .46, .18 if int(bb) % 2 else -.18, 'nhac')
for b in np.arange(10, 23.6, .5):
    if int(b * 2) % 2 == 0:
        add(bup(50), b, .55, 0, 'trong')
        add(bas(TR[int(b/2) % 4], .25), b, .52, 0, 'tram')
    else:
        add(hat(), b, .14, .25, 'trong')

# Đáp xuống bè lá húng ("bịch" ướt)
add(tron(dep(1), on(.38, 10, 350, 5500) * .7, thuy() * .5), M['dapBe'], .90, 0)
# Bước chân ướt chạy sang sợi phở
for b in np.arange(14.8, 17.1, .35):
    add(tron(dep(0) * .45, on(.08, 35, 900, 6500) * .35), b, .52, .1 if int(b*3)%2 else -.1)
# Lần thử 2: trượt trên sợi phở ("soạt") + ngã ngồi ("bịch")
add(nl((0, rit(850, 2100, .35)), (.05, go_(1450))), M['truot'], .75, .15)
add(nl((0, sao(820, 210, .32)), (.12, tron(phich(1.1), dep(-1), thuy() * .45))), M['ngaBe'], .92, .15)
add(cuoi_(980, 4), M['ngaBe'] + .45, .45, .25)
# Chạy đà nhảy vào trang giấy nổi -> CỔNG 2 ("soạt" giấy)
for b in np.arange(20.6, 22.3, .35):
    add(dep(1) * .45, b, .48, 0)
add(bing(140, .4), M['nhay2'], .70, 0)
add(nl((0, giay_(.55)), (.12, vut(.32, 700, 5500)), (.22, choe(.7) * .35)), M['qua2'] - .2, .90, 0)

# ---------- 3. TRANG VỞ Ô LY (24.4..38.4): hộp nhạc / phím trong trẻo, bước chân bút chì, im 1.5s giả thua!
for r, m in CAU:
    bb = 24.8 + r
    if bb < 31.2:
        add(hop_(m + 12, .75), bb, .45, -.15 if int(bb) % 2 else .15, 'nhac')
for b in np.arange(25.0, 31.0, 1.0):
    add(bas(TR[int(b/2) % 4] + 12, .22), b, .36, 0, 'tram')
    add(tic(int(b) % 2), b + .5, .22, .3, 'trong')

# Bước chân nét bút chì "sột soạt"
for b in np.arange(25.3, 28.2, .32):
    add(tron(ban_chai(int(b*3) % 2) * .7, giay_(.12) * .45), b, .55, -.2)
# Lần thử 3 (đã gộp): đâm sầm cục tẩy TẨY 2B ("bộp" + vụn tẩy rơi)
add(nl((0, moc(145)), (.02, phich(1.0)), (.08, vo_() * .65), (.16, loxo(180, .55))), M['damTay'], .95, -.2)
add(cuoi_(1080, 5), M['damTay'] + .85, .45, -.25)

# CẢNH GIẢ THUA (31.4..34.4 = 1.5 giây IM LẶNG hồi hộp, chỉ vài tiếng bước nhỏ của Aura lại gần)
add(phich(.55), M['namIm'], .55, -.1)
for b in (32.8, 33.4, 34.0, 34.6):
    add(tic(0) * .5, b, .35, -.15)
add(movit(660, .14), M['laiGan'], .32, -.1)

# BẮT ĐƯỢC! (b=35.4): "bụp" ôm gọn + hợp âm vui bừng lên
add(nl((0, phich(1.1)), (.04, nut(780)), (.08, dan_([62, 66, 69, 74], .55))), M['om'], .95, 0)
for i, m in enumerate((62, 65, 69, 74, 77)):
    add(hop_(m, .45), M['om'] + .15 + i * .22, .52, (i - 2) * .15, 'nhac')
# Nhảy vào ô cửa sáng -> CỔNG 3 về quán phở (b=38.4)
add(bing(160, .38), M['nhay3'], .70, 0)
add(nl((0, hut(.35)), (.18, thuy() * .6), (.22, choe(.65) * .35)), M['qua3'] - .15, .85, 0)

# ---------- 4. QUÁN PHỞ KẾT & NỐI VÒNG (38.4..48.0): hóa đơn "1 tô: 1 aura", thở dài, Aura lén quay lại!
add(nl((0, go_(980)), (.04, moc(210) * .6)), M['veGhe'], .75, 0)
# Hóa đơn hiện ra (b=39.6): nhạc hẫng, giấy "xoẹt", nốt trầm tụt
add(nl((0, giay_(.38)), (.05, sao(520, 260, .28))), M['hoaDon'], .85, .3)
add(bas(38, .45), M['hoaDon'] + .1, .65, 0, 'tram')
# Trả Aura: thở dài + bước chân chủ quán xa dần
add(tho(.85, 1), M['tra'] - .3, .65, 0)
add(nut(480), M['tra'] + .2, .45, .2)
for i, b in enumerate((44.5, 44.85, 45.2)):
    add(dep(0) * (0.45 - i * 0.12), b, .50, .35 + i * .15)
# Aura lén quay lại ngay sau lưng tay chủ quán (b=45.6..47.4) -> khép vòng!
add(nl((0, movit(760, .12)), (.12, cuoi_(1120, 3) * .55), (.25, sao(460, 1100, .25))), M['lenVe'], .68, .25)
add(nl((0, thuy() * .45), (.08, nut(680))), M['veDau'], .55, 0)
for b in (46.0, 46.5, 47.0, 47.5):
    add(banjo([62, 65, 67, 69][int((b - 46) * 2)], .32), b, .45, -.1, 'nhac')
    if b in (46.0, 47.0):
        add(bas(45 if b == 47.0 else 43, .22), b, .52, 0, 'tram')

# ---------- Trộn & vang theo thế giới, im hẳn đoạn giả thua (31.5..34.3)
bt = np.arange(NN) / R / B
mo = lambda *p: np.interp(bt, [x for x, _ in p], [y for _, y in p])

im = mo((0,1), (6.5,1), (6.65,.15), (6.85,.15), (7.0,1),
        (31.2,1), (31.5,0), (34.8,0), (35.3,1),
        (39.5,1), (39.7,.08), (45.6,.08), (46.0,1), (NN,1))
for q in ('nhac', 'tram', 'trong'):
    BUS[q] *= im

def vang(x, s, w):
    n = int(R * s); m = 1 << int(np.ceil(np.log2(NN + n))); o = np.zeros_like(x)
    for c in (0, 1):
        r = loc(rng.standard_normal(n), 300, 7000) * np.exp(-np.arange(n) / R * (6.9 / s))
        r /= np.sqrt((r ** 2).sum())
        o[c] = w * np.fft.irfft(np.fft.rfft(x[c], m) * np.fft.rfft(r, m), m)[:NN]
    return o

rong = mo((0,.45), (8.6,.45), (9.2,1.65), (24.0,1.5), (24.6,.18), (38.0,.18), (38.6,.45), (NN,.45))
y = BUS['nhac']*1.22 + BUS['tram']*.75 + BUS['trong']*.82 + BUS['le']*.95 + (vang(BUS['nhac'], .85, .18) + vang(BUS['le'], .65, .14)) * rong
y += .22 * np.stack([loc(np.tanh(2.8 * c), 170, 900) for c in (BUS['tram'] + BUS['trong'] * .6)])
y += .30 * np.stack([loc(c, 1400, 9000) for c in y])

# Khép vòng không có tiếng tách
z = y[:, :N].copy()
z[:, :NN - N] += y[:, N:]
z = np.stack([loc(c, 22, 14500) for c in z]).T
z /= np.percentile(np.abs(z), 99.7)
z = np.tanh(z * 1.15)
z *= .7 / np.abs(z).max()

w = wave.open(sys.argv[2], 'wb')
w.setnchannels(2); w.setsampwidth(2); w.setframerate(R)
w.writeframes((z * 32767).astype('<i2').tobytes())
w.close()
e = [float(20 * np.log10(np.sqrt((z[int(i*R):int((i+.5)*R)]**2).mean()) + 1e-6)) for i in np.arange(0, D, .5)]
print('độ to nửa giây:', ' '.join('%.0f' % v for v in e))
