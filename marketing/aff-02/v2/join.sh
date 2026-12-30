set -eu
: "${V:?V1 mp4}" "${O:?output directory}"
for k in FB Shorts; do
  printf "file '%s.mp4'\n" opening macro reveal joke "$k" > "/tmp/a2/$k.txt"
  ffmpeg -v error -xerror -y -f concat -safe 0 -i "/tmp/a2/$k.txt" -i "$V" -map 0:v -map 1:a -c copy -movflags +faststart "$O/AFF-02-V2-$k.mp4"
done
