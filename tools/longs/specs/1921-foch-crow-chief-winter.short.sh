#!/bin/bash
# Short from Winter Farm Life on a Crow Reservation (1921): vertical 1080x1920, blurred bg, hook title, Chirp narration (n.wav), end card
set -e
cd /home/claude/long/crow/short
S=/home/claude/long/crow/src.mp4
VF="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.3[bg];[b]scale=1080:-2,eq=contrast=1.15[fg];[bg][fg]overlay=0:(H-h)/2+40,fps=30,format=yuv420p"
i=0; : > list.txt
for c in "95 4" "285 4" "300 4" "125 4" "145 4" "190 3" "248 4" "47 4" "255 5" "262 3" "343 5" "5 3"; do set -- $c
 nice ffmpeg -v error -y -ss $1 -t $2 -i $S -vf "$VF" -an -c:v libx264 -preset veryfast -crf 19 c$i.mp4; echo "file 'c$i.mp4'" >> list.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy v.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
FA=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf
FP=/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf
E=$(python3 -c "print($D-4.5)")
nice ffmpeg -v error -y -i v.mp4 -i n.wav -i /home/claude/long/music/loc-jukebox-12424-peer-gynt-suite-no-1.mp3 -filter_complex \
"[0:v]drawtext=fontfile=$FA:text='HE DREAMED':fontsize=130:fontcolor=white:borderw=8:x=(w-tw)/2:y=190:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='THE BUFFALO':fontsize=120:fontcolor=white:borderw=8:x=(w-tw)/2:y=345:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='WOULD VANISH':fontsize=150:fontcolor=0xFFD500:borderw=9:x=(w-tw)/2:y=490:enable='lt(t,6)',\
drawtext=fontfile=$FP:text='Crow Reservation, Montana, 1921':fontsize=46:fontcolor=white:borderw=4:x=(w-tw)/2:y=1560:enable='gte(t,6)*lt(t,$E)',\
drawtext=fontfile=$FA:text='FULL FILM':fontsize=130:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=260:enable='gte(t,$E)',\
drawtext=fontfile=$FA:text='ON OUR CHANNEL':fontsize=110:fontcolor=white:borderw=7:x=(w-tw)/2:y=410:enable='gte(t,$E)'[v];\
[1:a]adelay=400|400,apad,loudnorm=I=-15:TP=-1.5[n];[2:a]volume='if(lt(t,16),0.25,0.75)':eval=frame,afade=t=out:st=$(python3 -c "print($D-2)"):d=2[m];[n][m]amix=inputs=2:normalize=0:duration=first,atrim=0:$D[a]" \
-map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -movflags +faststart -t $D foch_crow_short.mp4
