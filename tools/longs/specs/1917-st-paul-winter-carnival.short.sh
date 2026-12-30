#!/bin/bash
# Short from St. Paul Winter Carnival (1917): Fred Hartman's 500-mile dog race
set -e
cd /home/claude/long/jack-frost/short
S=/home/claude/long/jack-frost/src.mp4
VF="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.3[bg];[b]scale=1080:-2,eq=contrast=1.12:gamma=1.1[fg];[bg][fg]overlay=0:(H-h)/2+40,fps=30,format=yuv420p"
i=0; : > list.txt
for c in "263 4" "96 3" "129 3" "258 3" "268 3" "160 3" "195 4" "242 4" "213 3" "274 3" "280 4" "171 3"; do set -- $c
 nice ffmpeg -nostdin -v error -y -ss $1 -t $2 -i $S -vf "$VF" -an -c:v libx264 -preset veryfast -crf 19 c$i.mp4; echo "file 'c$i.mp4'" >> list.txt; i=$((i+1)); done
ffmpeg -nostdin -v error -y -f concat -safe 0 -i list.txt -c copy v.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
FA=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf
FP=/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf
E=$(python3 -c "print($D-4.5)")
nice ffmpeg -nostdin -v error -y -i v.mp4 -i n.wav -i /home/claude/long/music/loc-jukebox-422532-silver-sleigh-bells-march.mp3 -filter_complex \
"[0:v]drawtext=fontfile=$FA:text='HIS LEAD DOG DIED':fontsize=110:fontcolor=white:borderw=8:x=(w-tw)/2:y=190:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='SO HE RAN':fontsize=120:fontcolor=white:borderw=8:x=(w-tw)/2:y=330:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='500 MILES':fontsize=190:fontcolor=0xFFD500:borderw=9:x=(w-tw)/2:y=470:enable='lt(t,6)',\
drawtext=fontfile=$FP:text='St. Paul Winter Carnival, 1917':fontsize=46:fontcolor=white:borderw=4:x=(w-tw)/2:y=1560:enable='gte(t,6)*lt(t,$E)',\
drawtext=fontfile=$FP:text='Ford Motor Company film':fontsize=40:fontcolor=white:borderw=4:x=(w-tw)/2:y=1625:enable='gte(t,6)*lt(t,$E)',\
drawtext=fontfile=$FA:text='FULL FILM':fontsize=130:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=260:enable='gte(t,$E)',\
drawtext=fontfile=$FA:text='ON OUR CHANNEL':fontsize=110:fontcolor=white:borderw=7:x=(w-tw)/2:y=410:enable='gte(t,$E)'[v];\
[1:a]adelay=2500|2500,apad,loudnorm=I=-15:TP=-1.5[n];[2:a]volume=0.2,afade=t=out:st=$(python3 -c "print($D-2)"):d=2[m];[n][m]amix=inputs=2:normalize=0:duration=first,atrim=0:$D[a]" \
-map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -movflags +faststart -t $D dog_race_short.mp4
