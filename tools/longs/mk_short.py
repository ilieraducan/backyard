#!/usr/bin/env python3
"""Vertical Short (1080x1920) from PD images and/or film clips + Chirp narration + hook text + end card.
python3 mk_short.py spec.json
spec: {"workdir":..., "out":..., "items":[{"img":path,"t":4,"zoom":"in|out"}|{"video":path,"ss":12,"t":4}],
       "hook":["LINE 1","LINE 2","LINE 3"], "sub":"bottom caption", "narration":"text", "music":mp3, "music_vol":0.2,
       "voice":"en-US-Chirp3-HD-Charon"}"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "twm"))
S = json.load(open(sys.argv[1])); W = S["workdir"]; os.makedirs(W, exist_ok=True)
FA = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
FP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
def run(a): subprocess.run(a, check=True)
BG = "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.32[bg];"
clips = []
for i, it in enumerate(S["items"]):
    o = f"{W}/c{i}.mp4"; t = it["t"]
    if "img" in it:
        n = int(t * 30); z = "1.0+0.12*on/%d" % n if it.get("zoom", "in") == "in" else "1.12-0.12*on/%d" % n
        vf = (f"scale=2160:-2,{BG}[b]scale=1080:1350:force_original_aspect_ratio=decrease,pad=1080:1350:(ow-iw)/2:(oh-ih)/2:color=black@0,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1350:fps=30[fg];[bg][fg]overlay=0:(H-h)/2+40,format=yuv420p")
        # simpler robust path: fg = image fit in 1080x1350 box then zoompan
        vf = (f"{BG}[b]scale=1000:1200:force_original_aspect_ratio=decrease,pad=1000:1200:(ow-iw)/2:(oh-ih)/2,"
              f"scale=2000:2400,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1000x1200:fps=30[fg];"
              f"[bg]fps=30[bg2];[bg2][fg]overlay=40:570:shortest=1,format=yuv420p")
        if "crop" in it:
            cx, cy, cw, ch = it["crop"]; vf = f"crop=iw*{cw}:ih*{ch}:iw*{cx}:ih*{cy}," + vf
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", str(t), "-i", it["img"], "-filter_complex", vf,
             "-t", str(t), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", o])
    else:
        vf = f"{BG}[b]scale=1080:-2,eq=contrast=1.08[fg];[bg][fg]overlay=0:(H-h)/2+40,fps=30,format=yuv420p"
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(it["ss"]), "-t", str(t), "-i", it["video"], "-filter_complex", vf,
             "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", o])
    clips.append(o)
open(f"{W}/list.txt", "w").write("".join(f"file '{c}'\n" for c in clips))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/list.txt", "-c", "copy", f"{W}/v.mp4"])
D = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{W}/v.mp4"]))
nw = f"{W}/n.wav"
if not os.path.exists(nw):
    from gtts import synth
    synth(S["narration"], S.get("voice", "en-US-Chirp3-HD-Charon"), nw, 0.95)
open(f"{W}/chars.txt", "w").write(str(len(S["narration"])))
E = D - 4.5
for k, line in enumerate(S["hook"]):
    open(f"{W}/h{k}.txt", "w").write(line)
open(f"{W}/sub.txt", "w").write(S["sub"])
sizes = S.get("hook_sizes", [130, 130, 100])
dt = []
for k in range(len(S["hook"])):
    col = "0xFFD500" if k == 0 else "white"
    dt.append(f"drawtext=fontfile={FA}:textfile={W}/h{k}.txt:fontsize={sizes[k]}:fontcolor={col}:borderw=8:x=(w-tw)/2:y={S.get('hook_y',120)+k*150}:enable='lt(t,{S.get('hook_t',6)})'")
dt.append(f"drawtext=fontfile={FP}:textfile={W}/sub.txt:fontsize={S.get('sub_size',38)}:fontcolor=white:borderw=4:x=(w-tw)/2:y={S.get('sub_y',1800)}:enable='gte(t,{S.get('hook_t',6)})*lt(t,{E})'")
dt.append(f"drawtext=fontfile={FA}:text='FULL FILMS':fontsize=130:fontcolor=0xFFD500:borderw=8:x=(w-tw)/2:y=260:enable='gte(t,{E})'")
dt.append(f"drawtext=fontfile={FA}:text='ON OUR CHANNEL':fontsize=110:fontcolor=white:borderw=7:x=(w-tw)/2:y=410:enable='gte(t,{E})'")
fc = (f"[0:v]{','.join(dt)}[v];[1:a]adelay=400|400,apad,loudnorm=I=-15:TP=-1.5[n];"
      f"[2:a]volume={S.get('music_vol',0.2)},afade=t=out:st={D-2}:d=2[m];[n][m]amix=inputs=2:normalize=0:duration=first,atrim=0:{D}[a]")
run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/v.mp4", "-i", nw, "-stream_loop", "-1", "-i", S["music"], "-filter_complex", fc,
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
     "-movflags", "+faststart", "-t", str(D), S["out"]])
print("OK", S["out"], round(D, 1), "s; narration chars", len(S["narration"]))
