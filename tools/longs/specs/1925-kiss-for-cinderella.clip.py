import json, os, subprocess, sys, wave
sys.path.insert(0,'/home/claude/backyard/tools/twm'); from gtts import synth
S='/home/claude/long/kiss/src.mp4'
FA='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
VF="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.3[bg];[b]scale=1080:-2,eq=contrast=1.08[fg];[bg][fg]overlay=0:(H-h)/2-80,fps=30,format=yuv420p"
def run(c): subprocess.run(c, check=True)
body=["London, 1916. German Zeppelins bomb any light they can see.",
"A policeman suspects a little maid called Jane.",
"She collects wooden boards. She knows German words.",
"Her real secret: four war orphans, asleep in boxes she built on the wall.",
"Her boss calls her Cinderella, and tonight she is sure her fairy godmother is coming.",
"And then the coach arrives.",
"Her dream palace serves sandwiches, hard-boiled eggs and ice cream cones for everybody.",
"This is A Kiss for Cinderella, from Peter Pan's author, J. M. Barrie, filmed in 1925.",
"The full film is on YouTube: Yesterday's Oddities."]
hooks={"a":("In 1916, London police thought Cinderella was a German spy.","POLICE THOUGHT|CINDERELLA WAS A SPY",984),
"b":("Why did this 1925 Cinderella flop at the box office?","WHY DID THIS|CINDERELLA FLOP?",3553),
"c":("She hid four war orphans in boxes on the wall.","SHE HID 4 WAR|ORPHANS ON A WALL",2235)}
clips=[(995,3),(1003,4),(2235,4),(1560,4),(3420,4),(3553,6),(3573,3),(4110,6),(3810,4),(4500,3),(4895,4),(5500,4),(6150,9)]
os.makedirs('w',exist_ok=True)
lines=[]
for i,t in enumerate(body):
    f=f'w/b{i}.wav'
    d=synth(t,'en-US-Chirp3-HD-Charon',f,1.0) if not os.path.exists(f) else wave.open(f).getnframes()/24000
    lines.append((t,f,d))
# body video
lst=open('w/list.txt','w')
for i,(ss,ln) in enumerate(clips):
    o=f'w/c{i}.mp4'
    if not os.path.exists(o): run(['nice','ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(ln),'-i',S,'-vf',VF,'-an','-c:v','libx264','-preset','veryfast','-crf','20',o])
    lst.write(f"file 'c{i}.mp4'\n")
lst.close()
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','w/list.txt','-c','copy','w/body.mp4'])
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
for k,(spoken,onscreen,hs) in hooks.items():
    hf=f'w/h{k}.wav'
    hd=synth(spoken,'en-US-Chirp3-HD-Charon',hf,1.0) if not os.path.exists(hf) else wave.open(hf).getnframes()/24000
    HL=max(3.0,hd+0.4)
    run(['nice','ffmpeg','-v','error','-y','-ss',str(hs),'-t',f'{HL:.2f}','-i',S,'-vf',VF,'-an','-c:v','libx264','-preset','veryfast','-crf','20',f'w/hv{k}.mp4'])
    open(f'w/l{k}.txt','w').write(f"file 'hv{k}.mp4'\nfile 'body.mp4'\n")
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'w/l{k}.txt','-c','copy',f'w/v{k}.mp4'])
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'w/v{k}.mp4'],capture_output=True,text=True).stdout)
    # audio timeline
    ev=[(0.2,hf,hd,spoken)]; cur=HL+0.3
    for t,f,d in lines:
        ev.append((cur,f,d,t)); cur+=d+0.45
    ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: Hook,Anton,180,&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,0,0,0,0,100,100,1,0,1,7,2,8,60,60,170,1",
    "Style: Cap,Poppins,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&HAA000000,-1,0,0,0,100,100,0,0,1,5,0,2,80,80,330,1",
    "Style: End,Anton,170,&H0000D5FF,&H0000D5FF,&H00000000,&H99000000,0,0,0,0,100,100,1,0,1,7,2,8,60,60,190,1",
    "","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    a,b=onscreen.split('|')
    ass.append(f"Dialogue: 0,{ts(0)},{ts(HL+0.2)},Hook,,0,0,0,,{a}\\N{{\\c&H0000D5FF&}}{b}")
    for st,f,d,t in ev[1:]:
        ass.append(f"Dialogue: 0,{ts(st)},{ts(st+d+0.3)},Cap,,0,0,0,,{t}")
    ass.append(f"Dialogue: 0,{ts(D-5)},{ts(D)},End,,0,0,0,,FULL FILM ON YOUTUBE\\N{{\\c&H00FFFFFF&\\fs110}}Yesterday's Oddities")
    open(f'w/{k}.ass','w').write("\n".join(ass)+"\n")
    ins=[];flt=[]
    for i,(st,f,d,t) in enumerate(ev):
        ins+=['-i',f]; ms=int(st*1000); flt.append(f"[{i+1}:a]aresample=44100,adelay={ms}|{ms},apad=whole_dur={D:.2f}[n{i}]")
    n=len(ev)
    flt.append("".join(f"[n{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0,atrim=0:{D:.2f},loudnorm=I=-15:TP=-1.5[vo]")
    flt.append(f"[{n+1}:a]volume=0.14,atrim=0:{D:.2f},afade=t=out:st={D-2:.2f}:d=2[mu]")
    flt.append("[vo][mu]amix=inputs=2:normalize=0[a]")
    flt.append(f"[0:v]ass=w/{k}.ass[v]")
    run(['nice','ffmpeg','-v','error','-y','-i',f'w/v{k}.mp4',*ins,'-i','/home/claude/long/music/loc-jukebox-121020-les-patineurs-waltz.mp3','-filter_complex',";".join(flt),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',f'{D:.2f}',f'clip_2026-12-12_{k}.mp4'])
    print(k,D,cur)
