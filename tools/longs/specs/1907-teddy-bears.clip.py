# 60-90 s vertical clip of The Teddy Bears (1907) for IG Reels / TikTok, Chirp narration + burned captions
import os, subprocess, sys, wave
sys.path.insert(0,'/home/claude/backyard/tools/twm'); from gtts import synth
S='/home/claude/long/teddy/src.mp4'
FA='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
FP='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
VF="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.3[bg];[b]scale=1080:-2,eq=contrast=1.08[fg];[bg][fg]overlay=0:(H-h)/2-80,fps=30,format=yuv420p"
def run(c): subprocess.run(c, check=True)
lines=["In 1907, Edison's studio filmed Goldilocks.",
"A family of bears lives in a snowy forest.",
"A little girl walks in and eats their porridge.",
"Then she finds this: six toy bears that come to life.",
"The animation alone took a full week of eight-hour days.",
"The bears come home, and the chase begins, in real snow.",
"She runs straight to a hunter who looks just like President Theodore Roosevelt.",
"He shoots the papa and mama bears, and walks off with the teddy bears.",
"Edison called it a laughable satire on a popular craze.",
"Full film on YouTube: Yesterday's Oddities."]
clips=[[(30,4)],[(60,4)],[(125,4)],[(212,4),(233,3)],[(244,4),(262,3)],[(545,3),(604,4)],[(648,3),(713,4)],[(732,5),(766,3)],[(786,5)],[(800,8)]]
os.makedirs('w',exist_ok=True); lst=open('w/list.txt','w'); ass=[]; t0=0.0; n=0
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
for i,(txt,cl) in enumerate(zip(lines,clips)):
    f=f'w/n{i}.wav'
    d=synth(txt,'en-US-Chirp3-HD-Charon',f,1.0) if not os.path.exists(f) else wave.open(f).getnframes()/wave.open(f).getframerate()
    vis=sum(l for _,l in cl); seg=max(vis,d+0.6)
    # stretch last clip to cover narration
    extra=seg-vis
    for j,(ss,ln) in enumerate(cl):
        L=ln+(extra if j==len(cl)-1 else 0)
        o=f'w/c{n}.mp4'; run(['nice','ffmpeg','-v','error','-y','-ss',str(ss),'-t',f'{L:.2f}','-i',S,'-vf',VF,'-an','-c:v','libx264','-preset','veryfast','-crf','20',o]); lst.write(f"file 'c{n}.mp4'\n"); n+=1
    ass.append((t0,t0+seg,txt,f,d)); t0+=seg
lst.close()
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','w/list.txt','-c','copy','w/body.mp4'])
# narration track
inputs=[];flt=[]
for k,(a,b,txt,f,d) in enumerate(ass):
    inputs+=['-i',f]; flt.append(f"[{k}:a]adelay={int(a*1000+300)}|{int(a*1000+300)}[a{k}]")
flt.append(''.join(f'[a{k}]' for k in range(len(ass)))+f"amix=inputs={len(ass)}:normalize=0,apad,atrim=0:{t0:.2f}[o]")
run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',';'.join(flt),'-map','[o]','w/narr.wav'])
# captions (ASS)
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Poppins,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,5,0,2,70,70,330,1
Style: H,Anton,110,&H0000D5FF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,7,0,8,60,60,170,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[f"Dialogue: 0,{ts(a+0.3)},{ts(b)},C,,0,0,0,,{txt}" for a,b,txt,f,d in ass]
ev.append(f"Dialogue: 0,{ts(0)},{ts(3.2)},H,,0,0,0,,EDISON'S GOLDILOCKS\\NENDS WITH A RIFLE")
ev.append(f"Dialogue: 0,{ts(t0-4)},{ts(t0)},H,,0,0,0,,FULL FILM ON YOUTUBE\\N{{\\c&HFFFFFF&\\fs80}}Yesterday's Oddities")
open('w/caps.ass','w').write(hdr+'\n'.join(ev)+'\n')
run(['nice','ffmpeg','-v','error','-y','-i','w/body.mp4','-i','w/narr.wav','-i','/home/claude/long/music/loc-jukebox-126673-teddy-bears-picnic.mp3','-filter_complex',
 f"[0:v]ass=w/caps.ass:fontsdir=/usr/share/fonts/truetype/google-fonts[v];[1:a]loudnorm=I=-15:TP=-1.5[n];[2:a]volume=0.16,afade=t=out:st={t0-2:.2f}:d=2[m];[n][m]amix=inputs=2:normalize=0:duration=first[a]",
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',f'{t0:.2f}','clip.mp4'])
print('clip', round(t0,1), 'chars', sum(len(l) for l in lines))
