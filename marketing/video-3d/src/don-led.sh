#!/bin/bash
# Một đơn nền LED từ đầu tới cuối: bản xem thử có dấu, bản chính, kiểm máy, ảnh xem nhanh.
# bash don-led.sh "CÔNG TY ..." <logo.png hoặc -> <thư mục ra NGOÀI kho> ["dòng dưới"]
# TILE=2:1 (màn 6x3 mét) hoặc TILE=4:3 (màn 4x3 mét), chỉ với KIEU=sang. Không ghi thì 16:9.
# KIEU=sang: bản bình mai không có Bé Dê.  VINH="SAO MAI · NĂM 2026": làm thêm màn "Vinh danh" cùng bộ.
set -e; cd "$(dirname "$0")"; T=$(date +%s); TEN=$1 L=$2 R=$(realpath -m "$3") D=$4
case "$R" in "$(git rev-parse --show-toplevel)"*) echo "Thư mục ra nằm trong kho công khai, chọn chỗ khác"; exit 1;; esac
mkdir -p "$R"; A=(--kieu "${KIEU:-de}" --ti-le "${TILE:-16:9}" --ten "$TEN"); [ "$L" != - ] && A+=(--logo "$L"); [ -n "$D" ] && A+=(--dong "$D")
python3 ghep-led.py "${A[@]}" --mau --ra "$R/xem-thu-goc.mp4" | tail -1
ffmpeg -v error -y -i "$R/xem-thu-goc.mp4" -vf scale=1280:-2 -c:v libx264 -crf 23 -pix_fmt yuv420p -movflags +faststart "$R/xem-thu.mp4"; rm "$R/xem-thu-goc.mp4"
python3 ghep-led.py "${A[@]}" --ra "$R/ban-chinh.mp4" | tail -1
python3 kiem-led.py "$R/ban-chinh.mp4"; ffmpeg -v error -y -ss 5 -i "$R/ban-chinh.mp4" -frames:v 1 "$R/anh.jpg"
if [ -n "$VINH" ]; then python3 ghep-led.py --kieu "${KIEU:-de}" --ti-le "${TILE:-16:9}" --ten "${VINH_TEN:-VINH DANH|NHÂN VIÊN XUẤT SẮC}" --dong "$VINH" --ra "$R/vinh-danh.mp4" | tail -1; python3 kiem-led.py "$R/vinh-danh.mp4"; fi
echo "Xong đơn sau $(( $(date +%s)-T )) giây. Gửi xem-thu.mp4 trước; ban-chinh.mp4 chỉ gửi khi chủ kênh báo đã nhận tiền."
