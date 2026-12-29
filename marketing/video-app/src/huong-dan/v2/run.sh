#!/bin/sh
# Chạy từ gốc kho. Dùng đường dẫn tuyệt đối cho cache và thư mục nộp.
set -eu
cd "$(dirname "$0")"
cache=${1:?Cần thư mục cache tuyệt đối}
action=${2:?Chọn preview, final hoặc qc}
out=${3:-"$cache/ra"}
export PYTHONDONTWRITEBYTECODE=1
case "$action" in
  preview)
    mkdir -p "$cache"
    python3 assets.py "$cache"
    node timeline.js > "$cache/line.json"
    python3 ui.py "$cache"
    g++ -O3 -march=native -ffast-math -shared -fPIC depth.cpp -o "$cache/proj.so"
    python3 film.py "$cache" preview
    python3 moc.py "$cache"
    ;;
  final)
    python3 audio.py "$cache"
    python3 film.py "$cache" final "$out/go-ten-tiem-v2.mp4"
    ;;
  qc)
    python3 qc.py "$cache" "$out"
    python3 audio.py "$cache" "$out/go-ten-tiem-v2.mp4"
    ;;
  *) echo "Chọn preview, final hoặc qc" >&2; exit 2;;
esac
