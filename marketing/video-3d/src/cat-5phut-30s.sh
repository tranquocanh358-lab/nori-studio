#!/bin/bash
# cắt "5 phút nữa" 40 giây còn 30, cắt đúng ô nhịp
S=/tmp/claude-0/s/851725501600/scratchpad; C="0 246 366 480 720 1050 1170 1500 1620 2400"; set -- $C; V=;A=;n=0;L=;
while [ $# -gt 0 ]; do a=$1;b=$2;shift 2
 V+="[0:v]trim=start_frame=$a:end_frame=$b,setpts=PTS-STARTPTS[v$n];"
 s=$(python3 -c "print($a/60)");d=$(python3 -c "print(($b-$a)/60)");o=$(python3 -c "print(($b-$a)/60-.008)")
 A+="[1:a]atrim=start=$s:duration=$d,asetpts=PTS-STARTPTS,afade=t=in:d=0.004,afade=t=out:st=$o:d=0.008[a$n];";L+="[v$n][a$n]";n=$((n+1));done
ffmpeg -nostdin -v error -y -framerate 60 -i $S/khung5p/%05d.jpg -i $S/sk5p/b.wav -filter_complex "$V$A${L}concat=n=$n:v=1:a=1[v][a];[v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[vo]" -map "[vo]" -map "[a]" -r 60 -c:v libx264 -preset fast -crf 18 -maxrate 18M -bufsize 36M -profile:v high -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -ar 48000 -c:a aac -b:a 224k -movflags +faststart $S/5p/marketing/video-3d/de-5phut-30s.mp4
