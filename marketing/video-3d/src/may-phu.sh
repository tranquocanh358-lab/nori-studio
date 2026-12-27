#!/bin/bash
# may-phu.sh   chuẩn bị một máy mới để viết và xem thử phim
set -e; S=/tmp/claude-0/s/851725501600/scratchpad/v3; mkdir -p $S; cd $S; [ -d node_modules/three ] || { [ -f package.json ] || npm init -y >/dev/null; npm i --silent three@0.170.0 @dimforge/rapier3d-compat@0.21.0 esbuild@0.28.2; }
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg); python3 -c "import numpy,scipy,PIL,cv2" 2>/dev/null || pip install -q --break-system-packages numpy scipy pillow opencv-python-headless; echo "máy phụ sẵn sàng"
