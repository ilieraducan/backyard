#!/bin/bash
# usage: mkreel.sh out.mp4 music.mp3 slide1.jpg slide2.jpg ...  (9:16 slides, 1080x1920)
out=$1; mus=$2; shift 2; n=$#; D=3.6; X=0.4
in=""; f=""; i=0
for s in "$@"; do in="$in -framerate 30 -loop 1 -t $D -i $s"; f="$f[$i:v]scale=1188:2112,zoompan=z='min(1+0.0009*on,1.1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p[v$i];"; i=$((i+1)); done
prev=v0; off=0
for ((k=1;k<n;k++)); do off=$(python3 -c "print(round($k*($D-$X),2))"); f="$f[$prev][v$k]xfade=transition=fade:duration=$X:offset=$off[x$k];"; prev=x$k; done
tot=$(python3 -c "print(round($n*$D-($n-1)*$X,2))")
ffmpeg -v error -y $in -ss 2 -i "$mus" -filter_complex "${f}[${n}:a]atrim=0:$tot,afade=t=in:d=0.6,afade=t=out:st=$(python3 -c "print($tot-1.2)"):d=1.2,volume=0.8[a]" -map "[$prev]" -map "[a]" -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -t $tot "$out"
