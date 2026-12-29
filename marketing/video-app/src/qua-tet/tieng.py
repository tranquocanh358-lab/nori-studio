"""python3 tieng.py events.json [tieng.wav] — bỏ đường dẫn WAV để chỉ kiểm mốc."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter

RATE = 48_000
FPS = 60
STEP = RATE // FPS  # 800 mẫu mỗi khung, khung đầu mang số 0.
LIMIT = 0.70


def timeline(data):
    frames = data["frames"]
    if data["fps"] != FPS or type(frames) is not int or frames <= 0:
        raise ValueError("Cần 60 fps và số khung nguyên dương")
    cues = []
    for event in data["events"]:
        frame, kind = event["frame"], event["type"]
        if type(frame) is not int or not 0 <= frame < frames:
            raise ValueError(f"Mốc ngoài phim hoặc lẻ khung: {frame}")
        if kind not in ("click", "key"):
            raise ValueError(f"Chưa có hiệu ứng: {kind}")
        cues.append((frame * STEP, kind))
    return frames * STEP, cues


def sound(kind, rng):
    # Xung cơ học ngắn và tiếng vỏ nhựa tắt dần. Chỉ đổi âm sắc,
    # giữ nguyên mốc chạm. Chuột có thêm tiếng nhả sau 45 ms.
    mouse = kind == "click"
    t = np.arange(int(RATE * (0.085 if mouse else 0.058))) / RATE
    noise = rng.standard_normal(len(t))
    pitch = rng.uniform(0.92, 1.08)
    contact = np.diff(noise, prepend=0) * np.exp(-t / 0.0016)
    body = lfilter([0.18], [1, -0.82], noise) * np.exp(-t / 0.009)
    hz = (2450 if mouse else 650) * pitch
    hit = contact + body + 0.65 * np.sin(2 * np.pi * hz * t) * np.exp(-t / 0.004)
    if mouse:
        delay = int(0.045 * RATE)
        hit[delay:] += 0.42 * contact[:-delay]
    hit *= np.minimum(1, t / 0.00025)
    return hit * (0.52 if mouse else rng.uniform(0.18, 0.26)) / np.max(np.abs(hit))


def mix(samples, cues):
    rng = np.random.default_rng(2026)
    track = np.zeros(samples)
    for start, kind in cues:
        hit = sound(kind, rng)
        part = track[start:start + len(hit)]
        part += hit[:len(part)]
    fade = min(samples, RATE // 200)
    track[-fade:] *= np.linspace(1, 0, fade)
    track *= LIMIT / max(LIMIT, np.max(np.abs(track)))
    return np.rint(track * 32767).astype(np.int16)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path)
    parser.add_argument("wav", type=Path, nargs="?")
    args = parser.parse_args()
    samples, cues = timeline(json.loads(args.events.read_text(encoding="utf-8")))
    print(f"{len(cues)} mốc, {samples} mẫu, {RATE} Hz")
    if args.wav:
        if args.wav.suffix.lower() != ".wav":
            parser.error("Tệp đích phải có đuôi .wav")
        wavfile.write(args.wav, RATE, mix(samples, cues))
