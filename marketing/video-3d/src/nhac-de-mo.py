# Nhạc & SFX Tập 6 "Bé Dê Rớt Vào Quả Cầu Giấc Mơ" (Lucid Dream)
# 100% tổng hợp bằng code (không dính bản quyền). 120 BPM (1 nhịp = 0.5s), 88 nhịp = 44.0s, -14 LUFS.
import json, sys, wave, numpy as np
from tieng import *
from tieng_hoat_hinh import *

sk = json.load(open(sys.argv[1]))
B = sk.get('B', 0.5)
N = sk.get('N', 88)
DAI = sk.get('dai', 44.0)
NS = int(round(DAI * R))

L = np.zeros(NS + R*2, dtype=np.float64)
RR = np.zeros(NS + R*2, dtype=np.float64)

def add(t_sec, sig, g=1.0, pan=0.0):
    i = int(round(t_sec * R))
    if i < 0 or i >= len(L): return
    n = min(len(sig), len(L) - i)
    pl = np.sqrt(0.5 * (1.0 - pan))
    pr = np.sqrt(0.5 * (1.0 + pan))
    L[i:i+n] += sig[:n] * g * pl
    RR[i:i+n] += sig[:n] * g * pr

def shimmer_reverb(xL, xR, wet=0.28):
    # Stereo multi-tap dreamy reverb
    delays = [0.073, 0.119, 0.173, 0.241, 0.337, 0.461]
    decays = [0.45, 0.38, 0.31, 0.24, 0.18, 0.13]
    oL = xL.copy(); oR = xR.copy()
    for idx, (d, g) in enumerate(zip(delays, decays)):
        s = int(d * R)
        if idx % 2 == 0:
            oL[s:] += xR[:-s] * g * wet
            oR[s:] += xL[:-s] * g * wet * 0.85
        else:
            oL[s:] += xL[:-s] * g * wet * 0.85
            oR[s:] += xR[:-s] * g * wet
    return oL, oR

def supersaw_chord(notes, dur=1.8, swell=0.08):
    t = tt(dur)
    out = np.zeros_like(t)
    for m in notes:
        f = hz(m)
        for det in (-0.012, -0.004, 0.004, 0.012):
            p = (f * (1 + det) * t) % 1.0
            out += (2.0 * p - 1.0)
    out /= (len(notes) * 4.0)
    out = loc(out, 180, 4800)
    # Sidechain pump feel at 120 BPM
    pump = 0.35 + 0.65 * np.minimum(1.0, ((t % B) / (B * 0.35))**1.5)
    e = np.minimum(1.0, t / swell) * np.minimum(1.0, (dur - t) / 0.15)
    return out * e * pump

def crystal_chime(midi, d=0.9):
    f = hz(midi); t = tt(d)
    s = (np.sin(2*np.pi*f*t) + 0.45*np.sin(2*np.pi*f*2.0*t)*np.exp(-t*5) + 0.25*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*9))
    return s * env(d, 0.004, 3.8)

def sub_drop(f0=95, f1=34, d=1.6):
    t = tt(d)
    f = f1 + (f0 - f1) * np.exp(-t * 5.5)
    p = 2 * np.pi * np.cumsum(f) / R
    return np.tanh(1.8 * np.sin(p)) * env(d, 0.008, 1.4)

def riser(d=2.0, f0=180, f1=1800):
    t = tt(d)
    f = f0 * (f1 / f0) ** (t / d)
    p = 2 * np.pi * np.cumsum(f) / R
    nz = loc(rng.standard_normal(len(t)), 400, 7500) * (t / d)**2
    return (0.55 * np.sin(p) * (t / d)**1.8 + 0.45 * nz) * np.minimum(1.0, (d - t) / 0.05)

# ---------- 1. FUNK / FUTURE-BASS BED (120 BPM)
# Dreamy city-pop / future-bass progression: Fmaj7 -> G6 -> Em7 -> Am7 (4 beats each)
chords = [
    ([53, 57, 60, 64], 41), # Fmaj7, bass F2
    ([55, 59, 62, 64], 43), # G6, bass G2
    ([52, 55, 59, 62], 40), # Em7, bass E2
    ([57, 60, 64, 67], 45), # Am7, bass A2
]

# Active music sections: 2..56 (main funk groove), 60..88 (wormhole + payoff + loop out)
# Beat 56..59.5 is DRAMATIC SILENCE DROP!
for bar in range(N // 4):
    b0 = bar * 4
    if b0 >= 56 and b0 < 60:
        continue  # Silence drop!
    notes, bass_m = chords[bar % 4]
    is_worm = (b0 >= 60 and b0 < 72)
    is_pay = (b0 >= 72 and b0 < 84)
    is_intro = (b0 == 0)

    # Lush Future-Bass Supersaw Pad
    pad_g = 0.24 if is_pay else (0.19 if is_worm else (0.13 if is_intro else 0.16))
    add(b0 * B, supersaw_chord(notes, 4 * B, 0.06), pad_g, 0.0)

    # Sparkling Dreamy Celesta / Chime Arpeggio (8th notes)
    for step in range(8):
        b = b0 + step * 0.5
        if b < 1.5 or (b >= 55.8 and b < 60.0): continue
        m = notes[step % len(notes)] + (12 if step % 2 == 1 else 0)
        pan = -0.35 if step % 2 == 0 else 0.35
        add(b * B, crystal_chime(m, 0.42), 0.12 if is_pay else 0.09, pan)

    # Funky Syncopated Bassline
    if b0 >= 4:
        bass_pat = [(0, 0, 0.38), (0.75, 0, 0.22), (1.5, 12, 0.22), (2.0, 0, 0.35), (2.75, 7, 0.22), (3.5, 0, 0.25)]
        for off, semi, dur in bass_pat:
            b = b0 + off
            if b >= 55.8 and b < 60.0: continue
            g_bass = 0.42 if (is_pay or is_worm) else 0.34
            add(b * B, t808(bass_m + semi, dur, 0.02), g_bass, 0.0)

    # Punchy Drums (Kick, Snare, 16th Hat)
    for beat in range(4):
        b = b0 + beat
        if b < 2 or (b >= 55.8 and b < 60.0): continue
        if beat in (0, 2) or (is_worm and beat in (0, 1, 2, 3)) or (is_pay and beat in (0, 2, 3)):
            add(b * B, kick(50 if is_pay else 54, 7.5, 1.0), 0.58 if is_pay else 0.48, 0.0)
        if beat in (1, 3):
            add(b * B, snare(), 0.36 if (is_worm or is_pay) else 0.30, 0.05)
        # Crisp funk hi-hats
        for sub in (0.0, 0.25, 0.5, 0.75):
            if b + sub >= 55.8 and b + sub < 60.0: continue
            add((b + sub) * B, hat(), 0.11 if sub in (0.0, 0.5) else 0.06, -0.25 if sub < 0.5 else 0.25)

# ---------- 2. ACTION-SYNCED ETHEREAL SFX
# Opening dive whoosh (0.0s -> 1.0s)
add(0.0, vut(0.95, 350, 3200), 0.36, 0.0)
add(1.0, tron(bop(1.1, 155), crystal_chime(77, 0.65)*0.6), 0.45, 0.0) # Beat 2 landing!

# Jump / Parkour boings + magic sparkles
for idx, jb in enumerate(sk.get('jumps', [])):
    if jb in (2, 40, 56, 60, 72): continue
    pan = -0.3 if idx % 2 == 0 else 0.3
    add(jb * B, loxo(160 + (idx % 4)*25, 0.32, 14), 0.24, pan)
    add(jb * B + 0.02, crystal_chime(72 + (idx % 5)*2, 0.45), 0.18, -pan)

# Zero-G Lucid Unlock ethereal swell (Beat 16)
add(16 * B, riser(1.5, 260, 1200), 0.22, 0.0)
for k, m in enumerate([72, 76, 79, 84, 88]):
    add(16 * B + k * 0.08, crystal_chime(m, 0.9), 0.20, (k - 2) * 0.25)

# Prism Ring Dive whoosh (Beat 24-28)
add(24 * B, vut(1.1, 500, 4800), 0.30, 0.2)
for k, m in enumerate([79, 83, 86, 91]):
    add(26 * B + k * 0.06, crystal_chime(m, 0.7), 0.18, -0.2 + k * 0.15)

# Beat 40: BONK! Humiliation!
add(40 * B, tron(bop(1.4, 210), loxo(130, 0.45, 18)*0.7, dia(0.32, 3.0)*0.65), 0.58, 0.0)
# Descending aura-drain chimes (Beat 41-47)
for k, m in enumerate([76, 72, 69, 65, 62, 57]):
    add((41 + k * 1.1) * B, crystal_chime(m, 0.45), 0.22, -0.3 if k%2 else 0.3)

# Beat 48-55: Vortex swirl whoosh
add(48 * B, vut(3.2, 220, 2600), 0.28, 0.0)

# Beat 56-60: SILENCE DROP! Heartbeat + echoing crystal drip + sub riser!
add(56.0 * B, bop(0.8, 95), 0.40, 0.0) # flat squish
add(56.6 * B, kick(44, 14, 0.0), 0.38, 0.0) # heartbeat 1
add(57.1 * B, kick(40, 14, 0.0), 0.30, 0.0) # heartbeat 2
add(57.6 * B, crystal_chime(88, 1.1), 0.22, 0.2) # lonely echoing drip
add(58.4 * B, kick(44, 14, 0.0), 0.36, 0.0)
# Beat 59.0-60.0: Eyes flash -> explosive riser!
add(58.9 * B, riser(0.58, 140, 2400), 0.48, 0.0)
add(59.2 * B, crystal_chime(84, 0.6), 0.28, 0.0)

# Beat 60: WORMHOLE LAUNCH!
add(60.0 * B, tron(sub_drop(110, 42, 0.9), vut(1.2, 400, 6000)*0.8), 0.56, 0.0)
add(63.0 * B, vut(1.6, 500, 5500), 0.26, -0.3)
add(66.0 * B, tron(crystal_chime(79, 0.5), bell(784)*0.4), 0.34, 0.0) # 3...
add(68.0 * B, tron(crystal_chime(83, 0.5), bell(988)*0.4), 0.36, 0.0) # 2...
add(70.0 * B, tron(crystal_chime(86, 0.5), bell(1175)*0.45), 0.40, 0.0) # 1...
add(70.5 * B, riser(0.75, 220, 3200), 0.46, 0.0)

# Beat 72: EXPLOSIVE MAX-AURA +1.000.000 PAYOFF!!
add(72.0 * B, sub_drop(105, 32, 1.9), 0.72, 0.0)
add(72.0 * B, choe(1.4), 0.38, 0.0)
for k, m in enumerate([72, 76, 79, 84, 88, 91, 96]):
    add(72.0 * B + k * 0.045, crystal_chime(m, 1.3), 0.24, (k - 3) * 0.22)

# Beat 84-88: Seamless loop return whoosh
add(85.5 * B, vut(1.25, 280, 2800), 0.30, 0.0)

# Apply dreamy stereo shimmer reverb & wrap tail seamlessly onto start!
L, RR = shimmer_reverb(L, RR, wet=0.28)
tail = len(L) - NS
L[:tail] += L[NS:]
RR[:tail] += RR[NS:]
L = L[:NS]; RR = RR[:NS]

# Soft-clip + normalize to ~ -14.2 LUFS with true peak <= -2.0 dB
st = np.stack([L, RR], axis=1)
st = np.tanh(st * 1.15)
rms = np.sqrt(np.mean(st**2)) + 1e-9
# Target RMS around 0.175 -> approx -14.2 LUFS for dense pop/future-bass
st = st * (0.175 / rms)
peak = np.max(np.abs(st))
if peak > 0.78:
    st = st * (0.78 / peak)

# Tiny 5ms seamless crossfade at boundaries
cf = int(0.005 * R)
ramp = np.linspace(0, 1, cf)[:, None]
st[:cf] = st[:cf] * ramp + st[-cf:] * (1 - ramp)

w = wave.open(sys.argv[2], 'wb')
w.setnchannels(2); w.setsampwidth(2); w.setframerate(R)
w.writeframes((np.clip(st, -1, 1) * 32767).astype('<i2').tobytes())
w.close()
print(f"Generated {sys.argv[2]}: {DAI}s, peak={20*np.log10(np.max(np.abs(st))+1e-9):.2f} dB")
