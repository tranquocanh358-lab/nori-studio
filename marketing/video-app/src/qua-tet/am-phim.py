"""node canh.js > events.json && python3 am-phim.py events.json am.wav"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, oaconvolve, sosfilt

from tieng import RATE, STEP, timeline


def unit(x):
    return x / np.sqrt(np.mean(x * x))


def band(rng, size, lo, hi):
    filt = butter(2, [lo, hi], fs=RATE, btype="bandpass", output="sos")
    return unit(sosfilt(filt, rng.standard_normal(size)))


def switch(rng, mouse, space):
    # Cú chạm, tiếng đáy phím, rồi lò xo nhả. Mỗi phím lệch nhẹ
    # tần số và lực gõ, nhưng cùng dùng một mặt bàn.
    t = np.arange(round(.098 * RATE)) / RATE
    pitch = rng.uniform(.945, 1.055) * (.77 if space else 1.)
    hz = np.array([362, 980, 1817, 2850, 4570] if mouse
                  else [218, 479, 738, 1231, 2289]) * pitch

    def hit(u, release):
        dt = np.maximum(u, 0)
        body = 0
        for f, gain, decay in zip(hz, [.57, .77, .64, .41, .24], [.026, .018, .014, .009, .006]):
            body += gain * np.sin(2 * np.pi * f * dt) * np.exp(-dt / decay)
        snap = band(rng, len(t), 1500 if mouse else 850, 8500 if mouse else 5100)
        tap = band(rng, len(t), 240, 1400)
        noise = snap * np.exp(-dt / .003) + .45 * tap * np.exp(-dt / .013)
        return np.minimum(1, dt / .00013) * (body + noise * (1.2 if release else .81))

    down = hit(t, False) + .54 * hit(t - rng.uniform(.003, .006), False)
    up = hit((t - rng.uniform(.042, .056)) * 1.29, True)
    x = down + (.48 if mouse else .28) * up
    x *= np.minimum(1, (t[-1] - t) / .010)
    return unit(x) * (1.34 if mouse else rng.uniform(.90, 1.08))


def mix(data):
    n, cues = timeline(data)
    rng = np.random.default_rng(721)
    out = np.zeros((n, 2))

    def add(start, x, pan=0):
        out[start:start + len(x)] += np.column_stack((x * (1 - pan), x * (1 + pan)))

    # Chỉ lấy mốc gõ và bấm từ canh.js. Giữ tiếng chuột gần giữa
    # để khi ghép hai kênh trên loa điện thoại, lực bấm vẫn đều.
    for (start, kind), event in zip(cues, data["events"]):
        mouse = kind == "click"
        x = switch(rng, mouse, event.get("key") == " ")
        pan = (-.12 if event["target"] == "vang" else .08) if mouse else rng.uniform(-.06, .06)
        add(start, x * .123, pan)

    def sweep(start, length, gain, direction, silk=.045):
        # Từ tiếng gió đục sang tiếng lướt giấy lúc máy đi nhanh nhất.
        u = np.linspace(0, 1, length)
        env = np.sin(np.pi * u) ** 2
        low = band(rng, length, 75, 205)
        mid = band(rng, length, 255, 630)
        high = band(rng, length, 1500, 7200)
        x = low * (.84 + .28 * u) + mid * (1 - u) + high * silk * env
        add(start, x * env * gain, .38 * direction * (2 * u - 1))

    for before, camera in zip(data["MAY"], data["MAY"][1:]):
        zoom = abs(np.log(camera["s"] / before["s"]))
        move = abs(camera["y"] - before["y"]) / 500
        gain = min(.136, .028 + .084 * zoom + .092 * move)
        sweep(round(camera["t"] * RATE), round(camera["d"] * RATE),
              gain, np.sign(camera["ry"] - before["ry"]))

    def tray(frame, gain):
        # Hộp đặt xuống mặt bàn. Đáy gỗ dội nhẹ, nắp lọ chạm nhau.
        t = np.arange(RATE) / RATE
        phase = 2 * np.pi * (86 * t + 4.1 * (1 - np.exp(-t / .035)))
        thud = np.sin(phase) + .39 * np.sin(phase * 2.19)
        x = thud * np.exp(-t / .122) + .51 * band(rng, len(t), 185, 625) * np.exp(-t / .071)
        add(frame * STEP, gain * x * np.minimum(1, t / .007))
        for delay in (.014, .048, .077):
            u = np.maximum(t - delay, 0)
            f = rng.uniform(1460, 2030)
            glass = np.sin(2*np.pi*f*u) + .29 * np.sin(2*np.pi*2.63*f*u)
            add(frame * STEP, gain * .082 * glass * np.exp(-u / .083), rng.uniform(-.4, .4))

    tray(1, .34)
    sweep(13 * STEP, 65 * STEP, .061, 1, .105)
    tray(762, .29)
    sweep(775 * STEP, 70 * STEP, .045, -1, .19)
    sweep(1298 * STEP, 41 * STEP, .104, 1, .093)
    tray(1320, .32)
    sweep(1380 * STEP, 55 * STEP, .040, -1)
    for (start, _), event in zip(cues, data["events"]):
        if event["target"] in ("hong", "vang", "ket"):
            sweep(start, 28 * STEP, .066, -1 if event["target"] == "hong" else 1, .126)

    # Phản xạ ngắn của căn phòng, cộng nền trầm chung hai kênh
    # cùng tiếng không khí rất khẽ ở hai bên.
    t = np.arange(RATE // 2) / RATE
    mono = out.mean(axis=1)
    room = .005 * band(rng, n, 85, 310)
    for side in out.T:
        ir = band(rng, len(t), 190, 4600) * np.exp(-t / .053) * (t > .011)
        ir *= .23 / np.linalg.norm(ir)
        for delay, gain in [(6, .116), (14, -.095), (26, .084)]:
            ir[delay * 48 + rng.integers(46)] += gain
        side += oaconvolve(mono, ir)[:n] + room + .0021 * band(rng, n, 290, 2600)

    out[:STEP] *= np.linspace(0, 1, STEP)[:, None]
    out[-RATE//2:] *= np.linspace(1, 0, RATE//2)[:, None]
    return .656 * np.tanh(out * 1.4 / .656)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path)
    parser.add_argument("wav", type=Path)
    args = parser.parse_args()
    if args.wav.suffix.lower() != ".wav":
        parser.error("Tệp đích phải có đuôi .wav")
    data = json.loads(args.events.read_text(encoding="utf8"))
    audio = mix(data)
    wavfile.write(args.wav, RATE, np.rint(audio * 32767).astype(np.int16))
    print(f'{len(data["events"])} mốc, {len(audio)} mẫu/kênh, {RATE} Hz stereo')
