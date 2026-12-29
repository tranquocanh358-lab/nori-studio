"""python3 qc-phim.py phim.mp4 thu-muc-kiem — cần FFmpeg có drawtext và ffprobe."""

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

FPS, SECONDS, RATE = 60, 26, 48000
FRAMES = FPS * SECONDS
SHEET, CARD = "moi-giay.jpg", "the-320.png"


def probe(src):
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-threads", "1", "-show_entries",
        "stream=codec_type,codec_name,width,height,pix_fmt,avg_frame_rate,time_base,"
        "duration,start_time,nb_frames,sample_rate,channels:format=duration,size",
        "-of", "json", src])
    info = json.loads(raw)
    streams = info["streams"]
    video = next(s for s in streams if s["codec_type"] == "video")
    audio = next(s for s in streams if s["codec_type"] == "audio")
    for track in (video, audio, info["format"]):
        if abs(float(track["duration"]) - SECONDS) > 0.001:
            raise ValueError(f"Sai thời lượng {track}")
    if (video["codec_name"], video["width"], video["height"],
            Fraction(video["avg_frame_rate"])) != ("h264", 1080, 1920, FPS):
        raise ValueError(f"Sai thông số hình {video}")
    if audio["codec_name"] != "aac" or int(audio["sample_rate"]) != RATE:
        raise ValueError(f"Sai thông số tiếng {audio}")
    if any(abs(float(s["start_time"])) > 0.001 for s in (video, audio)):
        raise ValueError("Hình hoặc tiếng không bắt đầu từ 0")
    return video, audio, info["format"]


def decode(src, tmp):
    # Đo độ thay đổi kênh sáng trên bản gốc. Chỉ thu nhỏ 26 ảnh và thẻ chốt.
    graph = (
        "[0:v:0]split=3[full][sec][card];"
        "[full]scdet=t=100,metadata=print:key=lavfi.scd.mafd:file=-[v];"
        f"[sec]select='not(mod(n,{FPS}))',scale=360:640:flags=lanczos,"
        "pad=360:676:0:36:color=0x211812,"
        "drawtext=text='%{n} s':x=12:y=7:fontsize=22:fontcolor=0xffebbf,"
        f"tile=7x4:nb_frames={SECONDS}:padding=6:margin=6:color=0x211812[s];"
        "[card]select='eq(n,1440)',scale=320:-1:flags=lanczos,setsar=1[c];"
        "[0:a:0]ebur128=peak=sample+true:framelog=verbose,"
        "astats=measure_perchannel=none:measure_overall=Number_of_samples[a]"
    )
    result = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-xerror", "-err_detect",
        "explode", "-threads", "1", "-filter_complex_threads", "1", "-i", src,
        "-filter_complex", graph,
        "-map", "[v]", "-map", "[a]", "-threads", "1", "-fps_mode", "passthrough",
        "-f", "null", "-",
        "-map", "[s]", "-threads", "1", "-frames:v", "1", "-q:v", "2",
        "-update", "1", tmp / SHEET,
        "-map", "[c]", "-threads", "1", "-frames:v", "1", "-update", "1", tmp / CARD
    ], capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(result.stderr)
    return result.stdout, result.stderr


def motion(log, video):
    rows = re.findall(r"frame:(\d+)\s+pts:(-?\d+).*\nlavfi.scd.mafd=([\d.]+)", log)
    if len(rows) != FRAMES or int(video.get("nb_frames", FRAMES)) != FRAMES:
        raise ValueError(f"Số khung giải mã {len(rows)}/{FRAMES}")
    tick = Fraction(video["time_base"])
    for n, (index, pts, _) in enumerate(rows):
        if int(index) != n or int(pts) * tick != Fraction(n, FPS):
            raise ValueError(f"Sai thời điểm khung {n}, PTS {pts}")
    delta = [float(r[2]) for r in rows]
    # Mỗi cặp [đầu, cuối] tính cả hai khung. Cần xem lại bằng mắt, kể cả CTA.
    holds = []
    start = 0
    for n in range(1, FRAMES + 1):
        if n == FRAMES or delta[n] > 0.01:
            if n - start >= 30:
                holds.append([start, n - 1])
            start = n
    highest = sorted(range(1, FRAMES), key=delta.__getitem__, reverse=True)[:12]
    return dict(decoded_frames=len(rows), pts_60fps=True,
                changed_pairs_mafd_gt_0=sum(d > 0 for d in delta),
                largest_mafd_pct=[[n, delta[n]] for n in highest],
                jumps_mafd_ge_10_pct=[n for n, d in enumerate(delta) if d >= 10],
                holds_mafd_le_0_01_pct_min_30_frames=holds)


def sound(log):
    def read(pattern):
        return float(re.findall(pattern, log)[-1])

    count = int(read(r"Number of samples:\s+(\d+)"))
    # Gói AAC cuối có thể được đệm đến đủ 1024 mẫu.
    if not 0 <= count - RATE * SECONDS < 1024:
        raise ValueError(f"Số mẫu giải mã mỗi kênh {count}")
    return dict(decoded_samples_per_channel=count,
                integrated_lufs=read(r"I:\s+([-\d.]+) LUFS"),
                sample_peak_dbfs=read(r"Peak:\s+([-\d.]+) dBFS"),
                true_peak_dbtp=read(r"True peak:\s+Peak:\s+([-\d.]+) dBFS"))


def check(src, out):
    video, audio, container = probe(src)
    out.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=out) as folder:
        tmp = Path(folder)
        frames, log = decode(src, tmp)
        video.update(motion(frames, video))
        audio.update(sound(log))
        with src.open("rb") as stream:
            digest = hashlib.sha256()
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        report = dict(sha256=digest.hexdigest(), **container, video=video, audio=audio,
                      sheet=SHEET, sheet_seconds=list(range(SECONDS)), card=CARD, card_frame=1440)
        data = json.dumps(report, ensure_ascii=False, indent=2)
        (tmp / "kiem-phim.json").write_text(data + "\n", encoding="utf-8")
        for name in (SHEET, CARD, "kiem-phim.json"):
            (tmp / name).replace(out / name)
        print(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("outdir", type=Path)
    args = parser.parse_args()
    check(args.input.resolve(), args.outdir)
