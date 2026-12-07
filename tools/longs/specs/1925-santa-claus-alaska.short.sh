#!/bin/bash
set -e
S=/home/claude/long/santa-1925/src.mp4
VF="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.3[bg];[b]scale=1080:-2,eq=contrast=1.08[fg];[bg][fg]overlay=0:(H-h)/2-60,fps=30,format=yuv420p"
i=0; : > list.txt
for c in "1211 6" "236 4" "640 5" "699 5" "1219 11" "1456 5" "1475 5" "1501 8"; do set -- $c
 ffmpeg -v error -y -ss $1 -t $2 -i $S -vf "$VF" -an -c:v libx264 -preset veryfast -crf 19 c$i.mp4; echo "file 'c$i.mp4'" >> list.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy v.mp4
