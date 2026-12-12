#!/bin/bash
# $1 out, $2 start, $3 dur, $4 title line1, $5 title line2
F=/root/.fonts/Cinzel.ttf; G=/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf
D=$(python3 -c "print($3+3)")
ffmpeg -v error -y -ss $2 -t $3 -i ft_ep1.mp4 -filter_complex "
[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.25[bg];
[b]scale=-2:1150,crop=1080:1150[fg];[bg][fg]overlay=0:(H-h)/2,format=yuv420p,tpad=stop_mode=clone:stop_duration=3,
drawtext=fontfile=$F:text='$4':x=(w-tw)/2:y=170:fontsize=68:fontcolor=0xf2e6d0:borderw=3:bordercolor=black,
drawtext=fontfile=$F:text='$5':x=(w-tw)/2:y=262:fontsize=52:fontcolor=0xd9a066:borderw=3:bordercolor=black,
drawbox=x=0:y=0:w=iw:h=ih:color=black@0.75:t=fill:enable='gte(t,$3)',
drawtext=fontfile=$F:text='FULL STORY':x=(w-tw)/2:y=820:fontsize=96:fontcolor=0xf2e6d0:enable='gte(t,$3)',
drawtext=fontfile=$F:text='ON OUR CHANNEL':x=(w-tw)/2:y=940:fontsize=72:fontcolor=0xd9a066:enable='gte(t,$3)',
drawtext=fontfile=$G:text='Once Upon a Darker Time':x=(w-tw)/2:y=1080:fontsize=54:fontcolor=0xb8a888:enable='gte(t,$3)'[v];
[0:a]apad=pad_dur=3,afade=t=out:st=$3:d=1.5,loudnorm=I=-14:TP=-1.5[aa]" -map "[v]" -map "[aa]" -t $D -c:v libx264 -preset veryfast -crf 20 -r 24 -c:a aac -b:a 160k -ar 48000 $1
