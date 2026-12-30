set -eu
cd "$(dirname "$0")/.."
out=$1
mkdir -p "$out"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python rau/nhac.py /tmp/beat.wav
ffmpeg -loglevel error -xerror -framerate 60 -i "$2/%04d.jpg" -i /tmp/beat.wav -filter_complex '[0:v]scale=1080:1920:flags=lanczos:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[b]scale=540:960:flags=lanczos[p]' -map '[a]' -map 1:a -c:v libx264 -threads 2 -preset veryfast -crf 16 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags faststart -c:a aac -b:a 192k -y "$out/Master.mp4" -map '[p]' -map 1:a -c:v libx264 -threads 2 -preset veryfast -crf 20 -maxrate 1850k -bufsize 2600k -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags faststart -c:a aac -b:a 128k -y "$out/iPhone.mp4"
python rau/kiem.py "$out/Master.mp4" "$out/iPhone.mp4"
ffmpeg -v error -threads 2 -i "$out/iPhone.mp4" -vf "select='eq(mod(n,60),23)',scale=234:416,tile=4x4:padding=3" -frames:v 1 -q:v 2 -y "$out/Contact.jpg"
