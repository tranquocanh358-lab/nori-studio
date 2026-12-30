#!/usr/bin/env python3
"""Mùi Aura studio QC. Mechanical facts != filmmaking quality. Never publishes."""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path
from fractions import Fraction
KEYS={"story","art","motion","sound","edit"}
def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(1048576),b""):h.update(b)
    return h.hexdigest()
def run(args):
    return subprocess.run(args, capture_output=True, text=True, check=False)
def inspect(path):
    path=str(Path(path).resolve())
    p=run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",path])
    if p.returncode: raise ValueError(p.stderr.strip())
    j=json.loads(p.stdout); v=next((x for x in j["streams"] if x["codec_type"]=="video"),{})
    a=next((x for x in j["streams"] if x["codec_type"]=="audio"),{})
    def val(x,k,default=0):
        try:return float(x.get(k,default))
        except (TypeError,ValueError):return default
    d=run(["ffmpeg","-hide_banner","-nostats","-xerror","-threads","2","-i",path,
           "-vf","blackdetect=d=0.05:pix_th=0.06","-af","ebur128=peak=true","-f","null","-"])
    # Use last summary values; warning lines remain evidence, not a release decision.
    lufs=re.findall(r"^\s*I:\s+(-?\d+(?:\.\d+)?)\s+LUFS",d.stderr,re.M)
    peak=re.findall(r"^\s*Peak:\s+(-?\d+(?:\.\d+)?)\s+dBFS",d.stderr,re.M)
    black=[{"start":float(s),"end":float(e)} for s,e in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)",d.stderr)]
    # Look for low-motion intervals at 12fps, reported for critique, never an automatic cinema score.
    m=run(["ffmpeg","-hide_banner","-nostats","-threads","2","-i",path,"-vf","fps=12,scale=90:160,freezedetect=n=-55dB:d=0.6","-an","-f","null","-"])
    warnings=[float(x) for x in re.findall(r"freeze_start:\s*([\d.]+)",m.stderr)]
    try: fps=float(Fraction(v.get("r_frame_rate","0/1")))
    except (ValueError,ZeroDivisionError):fps=0
    file_d=val(j["format"],"duration")
    return {"path":Path(path).name,"sha256":sha(path),"size":Path(path).stat().st_size,
      "video":{"width":v.get("width"),"height":v.get("height"),"fps":fps,"frames":int(val(v,"nb_frames")),"duration":val(v,"duration",file_d),"codec":v.get("codec_name")},
      "audio":{"present":bool(a),"duration":val(a,"duration",file_d) if a else 0,"lufs":float(lufs[-1]) if lufs else None,"true_peak":float(peak[-1]) if peak else None},
      "decode":d.returncode==0,"black_intervals":black,"motion_warnings":warnings,"note":"Không tự chấm thẩm mỹ. Xem và nghe bản đầy đủ, đối chiếu từng cảnh."}
def decide(report,review):
    v=report.get("video",{}); a=report.get("audio",{}); S=review.get("scores",{})
    blocks=[]
    def require(ok,reason):
        if not ok:blocks.append(reason)
    require(report.get("decode") is True,"Decode chưa đạt")
    require((v.get("width"),v.get("height"),v.get("fps"))==(1080,1920,60),"Master phải 1080×1920 /60fps; không dùng bản nén iPhone")
    require(v.get("frames",0)>0 and abs(v.get("frames",0)/60-v.get("duration",0))<=.06,"Số frame/duration không khớp")
    require(a.get("present") is True and abs(a.get("duration",0)-v.get("duration",0))<=.06,"Thiếu hoặc lệch audio")
    require(isinstance(a.get("lufs"),(int,float)) and -16<=a["lufs"]<=-13,"LUFS ngoài -16..-13")
    require(isinstance(a.get("true_peak"),(int,float)) and a["true_peak"]<=-1.5,"True peak quá cao hoặc chưa đo")
    require(not report.get("black_intervals"),"Có đen hình cần xử lý")
    require(not report.get("motion_warnings") or review.get("motion_warnings_resolved") is True,"Đoạn đứng hình chưa có lý do")
    require(bool(report.get("sha256")) and report["sha256"]==review.get("asset_sha256"),"Bản reviewer xem không khớp SHA")
    require(bool(review.get("maker")) and bool(review.get("reviewer")) and review["maker"]!=review["reviewer"],"Chưa có người chấm độc lập")
    valid= set(S)==KEYS and all(type(x) in (int,float) and 0<=x<=20 for x in S.values())
    require(valid and sum(S.values())>=90,"QC độc lập chưa đủ 90/100")
    require(bool(review.get("compared_to")) and len(set(review.get("improvements",[])))>=3,"Chưa có 3 điểm hơn benchmark cụ thể")
    require(bool(review.get("remaining_issue")),"Chưa ghi lỗi nặng nhất còn lại")
    for k,why in [("no_blockers","Còn blocker"),("watch_full","Chưa xem toàn bộ"),("listen_full","Chưa nghe toàn bộ"),("storyboard_approved","Chưa qua storyboard")]:require(review.get(k) is True,why)
    status="BLOCK" if blocks else ("READY_FOR_OWNER_APPROVED_RELEASE" if review.get("owner_approved_sha256")==report["sha256"] else "CHỜ CHỦ DUYỆT")
    return {"status":status,"blocks":blocks,"qc":sum(S.values()) if valid else None,"warning":"Không sinh lệnh đăng. READY chỉ ứng với file SHA đúng và duyệt owner."}
def main():
    p=argparse.ArgumentParser(); sp=p.add_subparsers(dest="action",required=True)
    s=sp.add_parser("inspect"); s.add_argument("video"); s.add_argument("--out")
    g=sp.add_parser("gate");g.add_argument("inspection");g.add_argument("review")
    a=p.parse_args()
    if a.action=="inspect": r=inspect(a.video); t=json.dumps(r,ensure_ascii=False,indent=2);print(t); Path(a.out).write_text(t) if a.out else None
    else:
        r=decide(json.loads(Path(a.inspection).read_text()),json.loads(Path(a.review).read_text()));print(json.dumps(r,ensure_ascii=False,indent=2));return 0 if r["status"]=="READY_FOR_OWNER_APPROVED_RELEASE" else 2
    return 0
if __name__=="__main__":sys.exit(main())
