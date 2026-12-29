"""Tách đúng một khung từ hai phim, giữ phép đổi màu của ghep-ten.doc."""
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

TEN = Path(__file__).resolve().parents[1]
KHO = TEN.parent / "marketing/video-3d/goi-ten"
K = 390
# Vùng chứa cả chữ và bóng, có lề cho phép nội suy.
BOX = (128, 360, 960, 1056)


def frame(name, index, height):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(KHO / name), "-vf",
        f"select=eq(n\\,{index}),scale=in_color_matrix=bt709:in_range=tv:out_range=pc",
        "-frames:v", "1", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"
    ])
    return np.frombuffer(raw, np.uint8).reshape(height, 1080, 3)


def backgrounds():
    info = json.loads((KHO / "nen.json").read_text())
    return (frame("nen-do.mp4", K, 1920),
            frame("nen-vang.mp4", K - info["tu_vang"], info["cao_vang"]))


if __name__ == "__main__":
    red, gold = backgrounds()
    Image.fromarray(red[:, :, ::-1]).save(TEN / "do.webp", quality=95, method=6)
    Image.fromarray(gold[:, :, ::-1]).crop(BOX).save(TEN / "vang.webp", quality=97, method=6)

    # Chuyển động trong thời gian mở màn trập rất nhỏ. Lấy lưới ở giữa.
    z = np.load(KHO / "du-lieu.npz")
    i = K - int(z["tu"])
    grid = z["L"][:i+1].sum(axis=0) + z["L"][i+1] * float(z["cua"]) / 2
    step = int(z["buoc"])
    start = BOX[1] // step - 1
    rows = grid[start:BOX[3] // step + 3]
    data = dict(box=BOX, step=step, start=start, grid=rows.round().astype(int).tolist())
    (TEN / "luoi.json").write_text(json.dumps(data, separators=(",", ":")))
