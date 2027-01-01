#!/usr/bin/env python3
"""Trích từ phim cuối khung hình bìa giống ảnh tạm nhất.
Cách dùng: python3 trich-bia.py phim.mp4 [thu-muc-ra] [--anh bia-tam.jpg]
Chỉ tìm trong 1,85 giây đầu để không lộ kết phim.
"""
import argparse, io, json, pathlib, subprocess
import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
p = argparse.ArgumentParser()
p.add_argument("video")
p.add_argument("out", nargs="?", default="bia-chinh-thuc")
p.add_argument("--anh", default=str(HERE / "bia-tam.jpg"))
a = p.parse_args()
out = pathlib.Path(a.out).resolve()
out.mkdir(parents=True, exist_ok=True)
ref = pathlib.Path(a.anh)
if not ref.exists():
    ref = pathlib.Path("/workspace/n9-san-aura-1/bia-tam.jpg")
w, h = 108, 192
target = np.asarray(Image.open(ref).convert("RGB").resize((w, h)), dtype=np.float32)
raw = subprocess.check_output([
    "ffmpeg", "-v", "error", "-i", a.video, "-t", "1.85", "-vsync", "0",
    "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
])
frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w, 3)
if not len(frames):
    raise SystemExit("Không đọc được khung hình từ phim.")
scores = [float(np.abs(f.astype(np.float32) - target)[20:160, 5:104].mean()) for f in frames]
best = int(np.argmin(scores))
pts = subprocess.check_output([
    "ffprobe", "-v", "error", "-select_streams", "v:0", "-read_intervals", "%+1.85",
    "-show_entries", "frame=best_effort_timestamp_time", "-of", "csv=p=0", a.video
], text=True).split()
t = float(pts[best].strip(","))
png = subprocess.check_output([
    "ffmpeg", "-v", "error", "-ss", f"{max(0, t - 0.001):.6f}", "-i", a.video,
    "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"
])
im = Image.open(io.BytesIO(png)).convert("RGB").resize((1080, 1920), Image.Resampling.LANCZOS)
dest = out / "bia.jpg"
im.save(dest, quality=95, subsampling=0)
print(json.dumps({"khung": best, "giay": round(t, 4),
                  "lech_trung_binh_0_255": round(scores[best], 2),
                  "anh": str(dest)}, ensure_ascii=False))
