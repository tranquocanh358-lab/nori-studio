"""One offline V1 handoff pair. Measure visible text only, never billable tokens."""
from pathlib import Path
import re

TASK = ("Bàn giao Raphael kết quả Mùi Aura V1. Theo thứ tự Gốc rồi Gọn, ghi tổng byte, "
        "lượt lệnh trực tiếp, thời gian thực ms, số đáp án đúng. "
        "Nêu giới hạn về token, quota và QC93+.\n\n")
EXPECTED = ("Gốc | 12725 B | 8 lệnh trực tiếp | 78.26 ms | 3/3\n"
            "Gọn | 234 B | 4 lệnh trực tiếp | 139.61 ms | 3/3\n"
            "Không có số token từng cách. Không suy quota. Chưa kiểm QC93+.")


def handoff(prompt):
    if not all(s in prompt for s in (
            "| Byte UTF-8 | Ký tự | Lượt lệnh | Thực ms | CPU ms | Đáp án |",
            "Mỗi lượt lệnh là một subprocess trực tiếp",
            "Không có số token runtime cho từng cách",
            "Không quy đổi sang token, tiền hay quota",
            "Chưa kiểm log sản xuất, hiệu năng render, điểm QC93+")):
        raise ValueError("missing evidence")
    rows = re.findall(r"^\| Tổng \| (.*) \|$", prompt, re.M)
    result = ""
    for row in rows:
        mode, size, _, calls, wall, _, correct = row.split(" | ")
        result += f"{mode} | {size} B | {calls} lệnh trực tiếp | {wall} ms | {correct}\n"
    return result + "Không có số token từng cách. Không suy quota. Chưa kiểm QC93+."


def measure(label, context):
    prompt = TASK + context
    reply = handoff(prompt)
    if reply != EXPECTED:
        raise ValueError("V1 handoff mismatch")
    print(label, len(prompt.encode()), len(prompt), len(reply.encode()), len(reply), "PASS")


if __name__ == "__main__":
    full = Path(__file__).with_name("benchmark.md").read_text(encoding="utf-8")
    keep = ("| Tác vụ |", "| Tổng |", "- Mỗi lượt lệnh", "- Cộng stdout", "Điểm yếu nhất")
    pack = "".join(s for s in full.splitlines(True) if s.startswith(keep))
    print("case input_B input_chars output_B output_chars oracle")
    measure("full", full)
    measure("pack", pack)
