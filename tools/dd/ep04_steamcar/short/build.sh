set -e
cd /home/claude/gm4
F=/root/.fonts/Cinzel.ttf
L="B:100:4.0 B:80:3.4 A:engine:0:5.5 B:420:3.0 A:boiler:0:4.5 B:20:3.2 A:engine:6:3.0"
i=0; > sh/list.txt
for x in $L; do IFS=: read s a b c <<< "$x"
if [ $s = B ]; then src=src/besler.mp4; t=$a; d=$b; crop=""; else src=anim/$a.mp4; t=$b; d=$c; crop="crop=1440:1080:240:0,"; fi
ffmpeg -v error -y -ss $t -t $d -i $src -filter_complex "[0:v]${crop}split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.3[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,fps=24,format=yuv420p,tpad=stop_mode=clone:stop_duration=1" -t $d -an -c:v libx264 -preset veryfast -crf 19 sh/p$i.mp4
echo "file 'p$i.mp4'" >> sh/list.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -safe 0 -i sh/list.txt -c copy sh/vis.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 sh/vis.mp4)
ffmpeg -v error -y -i sh/vis.mp4 -i sh/aud/00_teaser_00.wav -filter_complex "
[0:v]tpad=stop_mode=clone:stop_duration=3.5,
drawtext=fontfile=$F:text='NO CLUTCH.':x=(w-tw)/2:y=250:fontsize=78:fontcolor=0xf2e6d0:borderw=3:bordercolor=black:enable='lt(t,$D)',
drawtext=fontfile=$F:text='NO GEARBOX.':x=(w-tw)/2:y=345:fontsize=82:fontcolor=0xd9a066:borderw=4:bordercolor=black:enable='lt(t,$D)',
drawtext=fontfile=$F:textfile=sh/brand.txt:x=(w-tw)/2:y=1560:fontsize=46:fontcolor=0xb8a888:borderw=2:bordercolor=black:enable='lt(t,$D)',
drawbox=x=0:y=0:w=iw:h=ih:color=black@0.78:t=fill:enable='gte(t,$D)',
drawtext=fontfile=$F:text='FULL EXPLAINER':x=(w-tw)/2:y=820:fontsize=92:fontcolor=0xf2e6d0:enable='gte(t,$D)',
drawtext=fontfile=$F:text='ON OUR CHANNEL':x=(w-tw)/2:y=940:fontsize=72:fontcolor=0xd9a066:enable='gte(t,$D)',
drawtext=fontfile=$F:textfile=sh/brand.txt:x=(w-tw)/2:y=1070:fontsize=54:fontcolor=0xb8a888:enable='gte(t,$D)'[v];
[1:a]aresample=48000,apad=pad_dur=5,afade=t=out:st=$(python3 -c "print($D+1.5)"):d=1.5,loudnorm=I=-14:TP=-1.5[aa]" -map "[v]" -map "[aa]" -t $(python3 -c "print($D+3.5)") -c:v libx264 -preset veryfast -crf 20 -r 24 -c:a aac -b:a 160k -ar 48000 sh/gm_ep04_short.mp4
