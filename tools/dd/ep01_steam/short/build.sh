set -e
cd /home/claude/gm1
F=/root/.fonts/Cinzel.ttf
L="00_hook_02:7.0 00_hook_00:6.3 00_hook_03:6.2 03_hunger_01:6.0 09_chuff_00:5.5 09_chuff_01:5.7"
i=0; > sh1/list.txt
for x in $L; do n=${x%%:*}; d=${x##*:}
ffmpeg -v error -y -t $d -i seg/$n.mp4 -filter_complex "[0:v]crop=1440:1080:240:0,split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.3[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,fps=24,format=yuv420p,tpad=stop_mode=clone:stop_duration=1" -t $d -an -c:v libx264 -preset veryfast -crf 19 sh1/p$i.mp4
echo "file 'p$i.mp4'" >> sh1/list.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -safe 0 -i sh1/list.txt -c copy sh1/vis.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 sh1/vis.mp4)
ffmpeg -v error -y -i sh1/vis.mp4 -i sh1/aud/00_teaser_00.wav -filter_complex "
[0:v]tpad=stop_mode=clone:stop_duration=3.5,
drawtext=fontfile=$F:text='WHY DOES A STEAM ENGINE':x=(w-tw)/2:y=250:fontsize=62:fontcolor=0xf2e6d0:borderw=3:bordercolor=black:enable='lt(t,$D)',
drawtext=fontfile=$F:text='GO CHUFF?':x=(w-tw)/2:y=335:fontsize=96:fontcolor=0xd9a066:borderw=4:bordercolor=black:enable='lt(t,$D)',
drawtext=fontfile=$F:textfile=sh1/brand.txt:x=(w-tw)/2:y=1560:fontsize=46:fontcolor=0xb8a888:borderw=2:bordercolor=black:enable='lt(t,$D)',
drawbox=x=0:y=0:w=iw:h=ih:color=black@0.78:t=fill:enable='gte(t,$D)',
drawtext=fontfile=$F:text='FULL EXPLAINER':x=(w-tw)/2:y=820:fontsize=92:fontcolor=0xf2e6d0:enable='gte(t,$D)',
drawtext=fontfile=$F:text='ON OUR CHANNEL':x=(w-tw)/2:y=940:fontsize=72:fontcolor=0xd9a066:enable='gte(t,$D)',
drawtext=fontfile=$F:textfile=sh1/brand.txt:x=(w-tw)/2:y=1070:fontsize=54:fontcolor=0xb8a888:enable='gte(t,$D)'[v];
[1:a]aresample=48000,apad=pad_dur=4,afade=t=out:st=$(python3 -c "print($D+1.5)"):d=1.5,loudnorm=I=-14:TP=-1.5[aa]" -map "[v]" -map "[aa]" -t $(python3 -c "print($D+3.5)") -c:v libx264 -preset veryfast -crf 20 -r 24 -c:a aac -b:a 160k -ar 48000 sh1/gm_ep01_short.mp4
