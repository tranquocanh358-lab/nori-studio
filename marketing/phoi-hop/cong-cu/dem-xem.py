#!/usr/bin/env python3
"""Đọc số công khai của kênh Mùi Aura trên YouTube và TikTok. Chỉ đọc, không đăng nhập.
Dùng: python3 dem-xem.py            (Facebook không lộ số cho người ngoài: lấy từ Metricool)"""
import re, subprocess, html
YT = {"Tập 1": "i5Hg8JZAgAk", "Tập 2": "VEMP53gDbPE"}
TK = {"Tập 1": "7724089208851205377", "Tập 2": "7724215726789102855"}
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
def lay(u):
    r = subprocess.run(["curl", "-sL", "-m", "20", "--compressed", "-A", UA, "-H", "Accept-Language: vi", u], capture_output=True)
    return r.stdout.decode("utf8", "ignore")
def tim(s, *mau):
    for m in mau:
        k = re.search(m, s)
        if k: return html.unescape(k.group(1))
    return "không đọc được"
for t, i in YT.items():
    s = lay(f"https://www.youtube.com/shorts/{i}")
    print("YouTube", t, "| xem:", tim(s, r'"([\d.,]+) lượt xem"'),
          "| thích:", tim(s, r'"([\d.,]+) lượt thích"'), "| trang", len(s))
for t, i in TK.items():
    s = lay(f"https://www.tiktok.com/@muiaura/video/{i}")
    print("TikTok", t, "|", " ".join(f"{ten}: {tim(s, chr(34)+k+chr(34)+r':(?:\"?)(\d+)')}" for ten, k in
          (("xem", "playCount"), ("thích", "diggCount"), ("bình luận", "commentCount"), ("chia sẻ", "shareCount"), ("lưu", "collectCount"))), "| trang", len(s))
s = lay("https://www.tiktok.com/@muiaura")
print("TikTok kênh | theo dõi:", tim(s, r'"followerCount":(\d+)'), "| tim:", tim(s, r'"heartCount":(\d+)'), "| video:", tim(s, r'"videoCount":(\d+)'), "| trang", len(s))
