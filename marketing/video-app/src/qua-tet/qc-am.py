"""python3 qc-am.py ../../qua-tet/am-v2 — kiểm riêng phần âm thanh X2."""
import argparse
import json
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile
from scipy.signal import butter, correlate, sosfilt, welch

from tieng import RATE, STEP, FPS

SECONDS, CTA = 26, 22
N = RATE * SECONDS


def stem(path):
    rate, data = wavfile.read(path)
    if rate != RATE or data.shape != (N, 2) or data.dtype != np.int16:
        raise ValueError(f"Sai định dạng {path}: {rate}, {data.shape}, {data.dtype}")
    return data.astype(float) / 32768


def decode(path):
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
        "stream=codec_name,sample_rate,channels,start_time,duration", "-of", "json", path
    ]))["streams"][0]
    if (info["codec_name"] != "aac" or int(info["sample_rate"]) != RATE
            or info["channels"] != 2 or abs(float(info["start_time"])) > .00001
            or abs(float(info["duration"]) - SECONDS) > .001):
        raise ValueError(f"Sai thông số AAC: {info}")
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-xerror", "-nostdin", "-vn", "-i", path,
        "-map", "0:a:0", "-f", "f32le", "-"])
    data = np.frombuffer(raw, dtype="<f4").reshape(-1, 2)
    if not N <= len(data) < N + 1024 or not np.isfinite(data).all():
        raise ValueError(f"Sai dữ liệu giải mã: {len(data)} mẫu/kênh")
    return data[:N].astype(float), len(data) - N


def db(value):
    return round(float(20 * np.log10(max(value, 1e-9))), 2)


def rms(data):
    return db(np.sqrt(np.mean(data ** 2)))


def levels(data):
    mono = data.mean(axis=1)
    prev = rms(data[(2 * CTA - SECONDS) * RATE:CTA * RATE])
    end = rms(data[CTA * RATE:])
    freq, psd = welch(mono, fs=RATE, nperseg=8192)
    edges = [0, 60, 250, 1000, 4000, 10000, 24001]
    bands = {f"{lo}-{min(hi, RATE//2)}": db(np.sqrt(
        psd[(freq >= lo) & (freq < hi)].sum() * freq[1]))
        for lo, hi in zip(edges, edges[1:])}
    return dict(peak_dbfs=db(np.max(np.abs(data))), rms_dbfs=rms(data),
                lr_correlation=round(float(np.corrcoef(data.T)[0, 1]), 5),
                mono_delta_db=round(rms(mono) - rms(data), 2),
                mono_bands_hz_dbfs=bands, rms_18_22s_dbfs=prev,
                rms_22_26s_dbfs=end, cta_delta_db=round(end - prev, 2))


def alignment(decoded, reference, margin):
    # Dương khi âm giải mã trễ. Trượt mẫu tham chiếu trong khoảng ±margin.
    scores = correlate(decoded, reference, mode="valid", method="fft")
    i = int(np.argmax(scores))
    window = decoded[i:i+len(reference)]
    norm = np.sqrt(np.sum(window ** 2) * np.sum(reference ** 2))
    return i - margin, round(float(scores[i] / max(norm, 1e-12)), 4)


def check_cues(events, mix, sfx, music):
    plan = json.loads(subprocess.check_output(["node", Path(__file__).with_name("canh.js")]))
    def identity(rows):
        return [(e["frame"], e["type"], e["target"]) for e in rows]
    if len(events) != 37 or identity(events) != identity(plan["events"]):
        raise ValueError("Danh sách mốc khác 37 lần bấm/gõ trong canh.js")
    # Lọc cùng cách cho cả ba đường để tách tiếng gõ khỏi nền trầm.
    filt = butter(3, [1200, 8500], fs=RATE, btype="bandpass", output="sos")
    a, b, c = [sosfilt(filt, x.mean(axis=1)) for x in (mix, sfx, music)]
    result = []
    for frame, kind, target in identity(events):
        t = frame * STEP
        hit = b[t:t+STEP]
        lag, corr = alignment(a[t-STEP:t+2*STEP], hit, STEP)
        rise = round(rms(hit) - rms(b[t-STEP:t]), 2)
        above = round(rms(hit) - rms(c[t:t+STEP]), 2)
        result.append(dict(frame=frame, type=kind, target=target, lag_samples=lag,
                           correlation=corr, sfx_rise_db=rise, sfx_over_music_db=above,
                           ok=abs(lag) <= 48 and corr >= .5 and rise >= 3))
    return result


def waveform(path, tracks, cues):
    width, left = 1560, 100
    img = Image.new("RGB", (width + 140, 574), "#101b24")
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype("DejaVuSans.ttf", 17)
    def label(x, y, name, color="#cee1ea"):
        draw.text((x, y), name, fill=color, font=font)
    label(left, 15, "Biên độ đỉnh hai kênh theo từng khung   /   60 fps")
    label(930, 15, "Bấm chuột", "#ffc568")
    label(1070, 15, "Gõ phím", "#71dbe3")
    label(1200, 15, "Cần kiểm", "#ff5353")
    draw.rectangle((left + CTA * FPS, 54, left + width, 526), "#313036")
    label(left + CTA * FPS, 15, "Thẻ kết")
    for sec in range(SECONDS + 1):
        x = left + sec * FPS
        draw.line((x, 54, x, 526), "#384450")
        label(x-7, 535, str(sec))
    for cue in cues:
        x = left + cue["frame"]
        color = "#ffc568" if cue["type"] == "click" else "#71dbe3"
        draw.line((x, 55, x, 79), color if cue["ok"] else "#ff5353", 3)
    for i, (name, data) in enumerate(tracks.items()):
        y = 154 + i * 150
        label(12, y-10, name)
        draw.line((left, y, left+width, y), "#556470")
        for j, block in enumerate(data.reshape(width, -1)):
            x = left + j
            draw.line((x, y-70*block.max(), x, y-70*block.min()),
                      ["#86bafe", "#e7b86d", "#7be4c5"][i])
    img.save(path)


def main(root):
    music, sfx = (stem(root / f"{key}.wav") for key in ("music", "sfx"))
    mix, padding = decode(root / "qua-tet-am.mp4")
    events = json.loads((root / "moc.json").read_text(encoding="utf8"))
    cues = check_cues(events, mix, sfx, music)
    margin = RATE // 4
    lag, corr = alignment(mix.mean(axis=1), (music+sfx).mean(axis=1)[margin:-margin], margin)
    tracks = dict(music=music, sfx=sfx, AAC=mix)
    summary = dict(sample_rate=RATE, decoded_padding_samples=padding,
                   lag_samples=lag, correlation=corr,
                   cues_ok=sum(e["ok"] for e in cues), cue_band_hz=[1200, 8500],
                   tracks={name: levels(data) for name, data in tracks.items()})
    waveform(root / "waveform.png", tracks, cues)
    (root / "qc.json").write_text(json.dumps(dict(**summary, cues=cues),
        ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf8")
    print(json.dumps(summary, indent=2))
    if abs(lag) > 48 or corr < .8 or summary["cues_ok"] != 37:
        raise SystemExit("Cần kiểm lại độ đồng bộ hoặc các mốc trong qc.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    main(parser.parse_args().root)
