#!/bin/sh
# From marketing/aff-02. V points to the exact V1 master. O is an empty output folder.
set -eu
: "${V:?AFF-02.mp4}" "${O:?output directory}"
sha=$(sha256sum "$V" | cut -d' ' -f1)
test "$sha" = e84534b9dd40931a34450c7d413957e1260e1f86dc990c882f8b547fbe9310fe
mkdir -p "$O" /tmp/a2
export PYTHONDONTWRITEBYTECODE=1
python v2/source.py
python v2/opening.py
blender -b -t 2 -P v2/model.py
python v2/macro.py
ffmpeg -v error -y -ss 10.8 -i "$V" -map 0:v -c copy -frames:v 144 /tmp/a2/reveal.mp4
python v2/end.py
sh v2/join.sh
python v2/check.py > "$O/measurements-V2.txt"
