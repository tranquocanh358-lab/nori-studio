set -eu
cd "$(dirname "$0")/../.."
mkdir -p "$1/Anh"
i=0
for row in "domino 33.6 444" "giaothua 37.9 330" "5phut-30s 4.1 310" "trasua 28.7 330" "giat 31.2 524" "5phut-30s 19.45 490"; do
  i=$((i+1))
  read -r film at y <<ROW
$row
ROW
  ffmpeg -v error -threads 3 -ss "$at" -i "de-$film.mp4" -frames:v 1 -vf "crop=1080:1350:0:$y" -q:v 1 -y "$1/Anh/0$i.jpg"
done
montage "$1"/Anh/0*.jpg -geometry 320x400+3+3 -background '#211726' -tile 3x2 "$1/Duyet.jpg"
