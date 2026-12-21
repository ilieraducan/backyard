#!/bin/bash
# Short from Good Cheer (1926, Our Gang): vertical 1080x1920, blurred bg, hook title, Chirp narration (n.wav), end card
set -e
cd /home/claude/long/good-cheer/short
printf "%s" "Good Cheer (Our Gang, 1926)" > title.txt
S=/home/claude/long/good-cheer/src.mp4
VF="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.3[bg];[b]scale=1080:-2,eq=contrast=1.08[fg];[bg][fg]overlay=0:(H-h)/2+40,fps=30,format=yuv420p"
i=0; : > list.txt
for c in "104 4" "392 2" "405 4" "410 4" "816 4" "823 4" "1032 3" "1061 2" "1068 4" "1073 4" "1083 4" "1089 5" "1122 4" "1140 5"; do set -- $c
 nice ffmpeg -v error -y -ss $1 -t $2 -i $S -vf "$VF" -an -c:v libx264 -preset veryfast -crf 19 c$i.mp4; echo "file 'c$i.mp4'" >> list.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy v.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
FA=$(find /usr/share/fonts -name Anton-Regular.ttf | head -1)
FP=$(find /usr/share/fonts -name Poppins-Bold.ttf | head -1)
E=$(python3 -c "print($D-4.5)")
nice ffmpeg -v error -y -i v.mp4 -i n.wav -i /home/claude/long/music/loc-jukebox-127521-jolly-robbers-overture-ladrones-alegres-obertura.mp3 -filter_complex \
"[0:v]drawtext=fontfile=$FA:text='KIDS CAUGHT A GANG':fontsize=108:fontcolor=white:borderw=7:x=(w-tw)/2:y=190:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='OF FAKE SANTAS':fontsize=124:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=330:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='ON CHRISTMAS EVE 1926':fontsize=88:fontcolor=white:borderw=7:x=(w-tw)/2:y=490:enable='lt(t,6)',\
drawtext=fontfile=$FP:textfile=title.txt:fontsize=48:fontcolor=white:borderw=4:x=(w-tw)/2:y=1560:enable='gte(t,6)*lt(t,$E)',\
drawtext=fontfile=$FA:text='FULL FILM':fontsize=130:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=260:enable='gte(t,$E)',\
drawtext=fontfile=$FA:text='ON OUR CHANNEL':fontsize=110:fontcolor=white:borderw=7:x=(w-tw)/2:y=410:enable='gte(t,$E)'[v];\
[1:a]adelay=400|400,apad,loudnorm=I=-15:TP=-1.5[n];[2:a]volume=0.22,afade=t=out:st=$(python3 -c "print($D-2)"):d=2[m];[n][m]amix=inputs=2:normalize=0:duration=first,atrim=0:$D[a]" \
-map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -movflags +faststart -t $D goodcheer1926_short.mp4
