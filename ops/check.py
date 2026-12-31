"""Chạy python3 ops/check.py với FB_PAGE_ACCESS_TOKEN hoặc PAGE_ACCESS_TOKEN.
Dùng token Trang có quyền đọc bình luận và tin nhắn. FB_PAGE_ID mặc định
là me, FB_GRAPH_VERSION mặc định là v23.0. Chỉ xem 10 bài và 10 cuộc trò
chuyện gần đây, tối đa 5 mục mỗi nơi. Nội dung có thể riêng tư, chỉ chạy
trên thiết bị tin cậy. Không ghi tệp hay đánh dấu đã đọc.
"""

import json
import os
import re
import sys
from http.client import HTTPException
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None  # Không chuyển tiếp token.


def fetch(url, token):
    request = Request(url, headers={"Authorization": "Bearer " + token})
    try:
        with build_opener(NoRedirect).open(request, timeout=10) as response:
            return json.load(response)["data"]
    except HTTPError as error:
        with error:
            try:
                code = json.load(error)["error"]["code"]
            except (ValueError, KeyError, TypeError):
                code = None
        if code == 190 or error.code == 401:
            raise RuntimeError("CẦN DOT — token hết hạn hoặc không hợp lệ.") from None
        raise RuntimeError(f"HTTP {error.code} — kiểm tra quyền và cấu hình Trang.") from None
    except (URLError, OSError):
        raise RuntimeError("Lỗi kết nối hoặc hết thời gian chờ.") from None


def clean(value):
    return " ".join("".join(c if c.isprintable() else " " for c in value).split())[:180]


def show(groups, key):
    partial = False
    count = 0
    for group in groups:
        if key not in group or "data" not in group[key]:
            partial = True
            continue
        for item in group[key]["data"]:
            sender = item.get("from") or {}
            print(clean(item.get("created_time", "")), clean(sender.get("name", "Ẩn")),
                  clean(item.get("message") or "[Không có văn bản]"), sep=" | ")
            count += 1
        if group[key].get("paging", {}).get("next"):
            print("… còn mục khác")
    if partial:
        raise RuntimeError("Thiếu dữ liệu ở một số mục.")
    if not count:
        print("Không có mục nào trong phạm vi kiểm tra.")


def main():
    token = os.getenv("FB_PAGE_ACCESS_TOKEN", "").strip() or os.getenv("PAGE_ACCESS_TOKEN", "").strip()
    if not token:
        print("CẦN DOT")
        return 1
    page = os.getenv("FB_PAGE_ID", "me")
    version = os.getenv("FB_GRAPH_VERSION", "v23.0")
    if not re.fullmatch(r"me|[0-9]+", page) or not re.fullmatch(r"v[0-9]+\.[0-9]+", version):
        print("Kiểm tra FB_PAGE_ID và FB_GRAPH_VERSION.")
        return 1

    result = 0
    for title, edge, key, order in (
        ("Bình luận", "posts", "comments", ".order(reverse_chronological)"),
        ("Tin nhắn", "conversations", "messages", ""),
    ):
        print(title)
        query = urlencode({"limit": 10, "fields": key + order + ".limit(5){created_time,from,message}"})
        try:
            groups = fetch(f"https://graph.facebook.com/{version}/{page}/{edge}?{query}", token)
            show(groups, key)
        except RuntimeError as error:
            print(error)
            result = 1
        except (ValueError, KeyError, TypeError, AttributeError, OSError, OverflowError, HTTPException):
            print("Không đọc được phản hồi từ Facebook.")
            result = 1
    return result


if __name__ == "__main__":
    sys.exit(main())
