#!/bin/bash
# Short from Santa Claus vs. Cupid (1915): vertical 1080x1920, blurred bg, hook title, Chirp narration, end card
set -e
S=/home/claude/long/cupid/src.mp4
VF="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.3[bg];[b]scale=1080:-2,eq=contrast=1.08[fg];[bg][fg]overlay=0:(H-h)/2+40,fps=30,format=yuv420p"
i=0; : > list.txt
for c in "920 5" "866 4" "872 6" "890 10" "900 5" "914 6" "926 3" "932 4" "936 3" "942 3" "948 5"; do set -- $c
 nice ffmpeg -v error -y -ss $1 -t $2 -i $S -vf "$VF" -an -c:v libx264 -preset veryfast -crf 19 c$i.mp4; echo "file 'c$i.mp4'" >> list.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy v.mp4
cat > n.txt <<'T'
Christmas, 1915. Thomas Edison's studio filmed two rivals in love with the same girl. Through a mix-up, both of them turned up at her Christmas party dressed as Santa Claus. So which Santa gets the kiss?
T
python3 -c "
import sys;sys.path.insert(0,'/home/claude/backyard/tools/twm');from gtts import synth
print(synth(open('n.txt').read(),'en-US-Chirp3-HD-Charon','n.wav',1.0))"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
FA=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf
FP=/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf
E=$(python3 -c "print($D-4.5)")
nice ffmpeg -v error -y -i v.mp4 -i n.wav -i /home/claude/long/music/loc-jukebox-647668-a-jolly-sleigh-ride-party.mp3 -filter_complex \
"[0:v]drawtext=fontfile=$FA:text='TWO SANTAS,':fontsize=100:fontcolor=white:borderw=7:x=(w-tw)/2:y=190:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='ONE GIRL':fontsize=110:fontcolor=white:borderw=7:x=(w-tw)/2:y=320:enable='lt(t,6)',\
drawtext=fontfile=$FA:text='WHO GETS THE KISS?':fontsize=105:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=450:enable='lt(t,6)',\
drawtext=fontfile=$FP:text='Santa Claus vs. Cupid (1915)':fontsize=52:fontcolor=white:borderw=4:x=(w-tw)/2:y=1560:enable='gte(t,6)*lt(t,$E)',\
drawtext=fontfile=$FA:text='FULL FILM':fontsize=130:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=260:enable='gte(t,$E)',\
drawtext=fontfile=$FA:text='ON OUR CHANNEL':fontsize=110:fontcolor=white:borderw=7:x=(w-tw)/2:y=410:enable='gte(t,$E)'[v];\
[1:a]adelay=500|500,apad,loudnorm=I=-15:TP=-1.5[n];[2:a]volume=0.18,afade=t=out:st=$(python3 -c "print($D-2)"):d=2[m];[n][m]amix=inputs=2:normalize=0:duration=first,atrim=0:$D[a]" \
-map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -movflags +faststart -t $D cupid_short.mp4
