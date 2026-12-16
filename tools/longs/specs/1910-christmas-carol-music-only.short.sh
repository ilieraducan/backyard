#!/bin/bash
# Short from A Christmas Carol (1910): vertical 1080x1920, blurred bg, hook title, Piper narration (Chirp blocked in this run), end card
set -e
cd /home/claude/long/carol/short
S=/home/claude/long/carol/src.mp4
VF="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.3[bg];[b]scale=1080:-2,eq=contrast=1.08[fg];[bg][fg]overlay=0:(H-h)/2+40,fps=30,format=yuv420p"
i=0; : > list.txt
for c in "431 4" "154 12" "408 37"; do set -- $c
 nice ffmpeg -v error -y -ss $1 -t $2 -i $S -vf "$VF" -an -c:v libx264 -preset veryfast -crf 19 c$i.mp4; echo "file 'c$i.mp4'" >> list.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy v.mp4
cat > n.txt <<'T'
Christmas, 1910. Thomas Edison's studio filmed A Christmas Carol on a single reel of film, with see-through ghosts. And at the end, the last spirit shows Scrooge a gravestone with his own name on it.
T
python3 -m piper -m /home/claude/odd/voice/en_US-libritts-high.onnx -s 6 --length-scale 1.0 --sentence-silence 0.35 -f n.wav < n.txt
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
FA=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf
FP=/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf
E=$(python3 -c "print($D-4.5)")
nice ffmpeg -v error -y -i v.mp4 -i n.wav -i /home/claude/long/music/loc-jukebox-132080-yule-tide-a-christmas-fantasia.mp3 -filter_complex \
"[0:v]drawtext=fontfile=$FA:text='SCROOGE SEES':fontsize=110:fontcolor=white:borderw=7:x=(w-tw)/2:y=190:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='HIS OWN GRAVE':fontsize=120:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=330:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='FILMED IN 1910':fontsize=90:fontcolor=white:borderw=7:x=(w-tw)/2:y=480:enable='lt(t,6)',\
drawtext=fontfile=$FP:text='A Christmas Carol (1910)':fontsize=56:fontcolor=white:borderw=4:x=(w-tw)/2:y=1560:enable='gte(t,6)*lt(t,$E)',\
drawtext=fontfile=$FA:text='FULL FILM':fontsize=130:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=260:enable='gte(t,$E)',\
drawtext=fontfile=$FA:text='ON OUR CHANNEL':fontsize=110:fontcolor=white:borderw=7:x=(w-tw)/2:y=410:enable='gte(t,$E)'[v];\
[1:a]adelay=500|500,apad,loudnorm=I=-15:TP=-1.5[n];[2:a]volume=0.18,afade=t=out:st=$(python3 -c "print($D-2)"):d=2[m];[n][m]amix=inputs=2:normalize=0:duration=first,atrim=0:$D[a]" \
-map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -movflags +faststart -t $D carol_short.mp4
