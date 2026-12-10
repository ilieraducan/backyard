#!/usr/bin/env python3
"""Documentary builder for «Архивные досье» (declassified-files channel, Russian narration).

python3 build_doc.py spec.json            -> 1920x1080 long video
python3 build_doc.py spec.json --short N  -> 1080x1920 Short built from spec["shorts"][N]

Spec:
 out, workdir, title, subtitle, voice{model,length_scale}, music[mp3...]
 segments: [{chapter?, text, shots:[shot...], quote?}]
 shot: {"img": path, "box":[x0,y0,x1,y1]?} (still with slow zoom; box = crop region in source px)
     | {"clip": path, "ss": seconds}           (video clip, muted)
 quote: Russian translation of the document line shown on screen (lower box)
 shorts: [{out, hook, segments:[...same format...]}]
Free tools only: Piper TTS + ffmpeg + PIL. Facts must come from the documents/sources in the spec.
"""
import json, os, subprocess, sys, wave
from PIL import Image, ImageFilter, ImageEnhance

FPS = 30

def run(c):
    subprocess.run(c, check=True)

def tts(text, out, v):
    key = out + ".txt"  # reuse narration on rebuilds (saves TTS quota)
    if os.path.exists(out) and os.path.exists(key) and open(key).read() == text:
        w = wave.open(out); return w.getnframes() / w.getframerate()
    d = _tts(text, out, v); open(key, "w").write(text); return d

def _tts(text, out, v):
    if v.get("gtts"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import gtts
        return gtts.synth(text, v["gtts"], out, float(v.get("rate", 1.0)))
    p = subprocess.run(["python3", "-m", "piper", "-m", v["model"], "--length-scale", str(v.get("length_scale", 1.05)),
                        "--sentence-silence", "0.4", "-f", out], input=text, text=True, capture_output=True)
    if p.returncode: raise RuntimeError(p.stderr[-400:])
    w = wave.open(out); return w.getnframes() / w.getframerate()

def ts(x):
    return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"

def mmss(x):
    x = int(x); return f"{x//60}:{x%60:02d}"

def still(src, box, W, H, dur, out, k):
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(tuple(box))
    # background: blurred, darkened cover
    bg = im.copy(); s = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * s) + 2, int(bg.height * s) + 2)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.35)
    # foreground: fit inside 92% of frame
    s = min(W * 0.92 / im.width, H * 0.92 / im.height)
    n = int(dur * FPS) + 1
    if H > W and im.width / im.height > 1.6:
        # vertical frame + wide document strip: make it readable and pan across it
        fh = int(H * 0.30); fw = int(im.width * fh / im.height)
        if fw > W * 1.05:
            fg = im.resize((fw, fh), Image.LANCZOS)
            png = out + ".bg.png"; bg.save(png); fgp = out + ".fg.png"; fg.save(fgp)
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-loop", "1", "-i", fgp, "-filter_complex",
                 f"[0:v][1:v]overlay=x='-(w-{W})*min(t/{dur:.2f},1)':y={int(H*0.40)},fps={FPS},format=yuv420p",
                 "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out])
            return
    fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
    png = out + ".png"; bg.save(png)
    z = "1+0.10*on/%d" % n if k % 2 == 0 else "1.10-0.10*on/%d" % n
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf",
         f"scale={W*2}:{H*2},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},format=yuv420p",
         "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out])

def clip(src, ss, W, H, dur, out):
    # keep the cut inside the source (a short source would end early and desync the timeline)
    D = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                             capture_output=True, text=True).stdout.strip() or 0)
    if D and ss + dur > D - 0.3:
        ss = max(0.0, D - dur - 0.3)
    if D and dur > D - 0.3:
        loop = ["-stream_loop", "-1"]
    else:
        loop = []
    vf = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.3[bg];"
          f"[b]scale={W}:{H}:force_original_aspect_ratio=decrease,eq=contrast=1.05[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={FPS},format=yuv420p[v]")
    run(["ffmpeg", "-v", "error", "-y", *loop, "-ss", str(ss), "-t", f"{dur:.3f}", "-i", src, "-filter_complex", vf,
         "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out])

def title_card(text, sub, bgimg, W, H, dur, out):
    still(bgimg, None, W, H, dur, out + ".raw.mp4", 0)
    run(["ffmpeg", "-v", "error", "-y", "-i", out + ".raw.mp4", "-vf", "eq=brightness=-0.35,boxblur=6:1", "-c:v", "libx264",
         "-preset", "veryfast", "-crf", "20", out])

def build(segments, W, H, S, W_dir, tag, title=None, hook=None, endcard=None):
    v = S["voice"]; parts = []; t = 0.0; events = []; ass_ev = []; chapters = []
    GAP = 0.5
    for i, sg in enumerate(segments):
        if title and i == title[3]:
            TITLE = 4.5
            o = f"{W_dir}/{tag}_title.mp4"; title_card(title[0], title[1], title[2], W, H, TITLE, o); parts.append(o)
            ass_ev.append(("Title", t + 0.2, t + TITLE - 0.2, title[0])); ass_ev.append(("Sub", t + 0.2, t + TITLE - 0.2, title[1]))
            t += TITLE
        f = f"{W_dir}/{tag}_n{i}.wav"; d = tts(sg["text"], f, v)
        seg_len = d + GAP + (1.0 if i == len(segments) - 1 else 0)
        events.append((t + 0.25, f))
        if sg.get("chapter"):
            chapters.append((t, sg["chapter"])); ass_ev.append(("Chap", t + 0.3, t + 5.0, sg["chapter"].upper()))
        if sg.get("quote") and W > H:
            ass_ev.append(("Quote", t + 0.6, t + seg_len - 0.3, sg["quote"]))
        if H > W:
            words = sg.get("cap", sg["text"]).replace("Цэ Эр У", "ЦРУ").replace("Ка Гэ Бэ", "КГБ").split(); chunks, cur = [], []
            for w_ in words:
                cur.append(w_)
                if len(" ".join(cur)) > 20 or w_[-1] in ".,?!:»":
                    chunks.append(" ".join(cur)); cur = []
            if cur: chunks.append(" ".join(cur))
            nc = sum(len(c) for c in chunks); t0 = t + 0.25
            for c in chunks:
                dd = d * len(c) / nc; ass_ev.append(("Cap", t0, t0 + dd, c.upper())); t0 += dd
        shots = sg["shots"]; each = seg_len / len(shots)
        for j, sh in enumerate(shots):
            o = f"{W_dir}/{tag}_s{i}_{j}.mp4"
            if "img" in sh: still(sh["img"], sh.get("box"), W, H, each, o, i + j)
            else: clip(sh["clip"], sh.get("ss", 0), W, H, each, o)
            parts.append(o)
        t += seg_len
    total = t
    open(f"{W_dir}/{tag}_list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W_dir}/{tag}_list.txt", "-c", "copy", f"{W_dir}/{tag}_video.mp4"])
    # audio: narration + ducked music
    ins, flt = [], []
    for i, (st, f) in enumerate(events):
        ins += ["-i", f]; ms = int(st * 1000)
        flt.append(f"[{i}:a]aresample=44100,adelay={ms}|{ms},apad=whole_dur={total:.2f}[n{i}]")
    flt.append("".join(f"[n{i}]" for i in range(len(events))) + f"amix=inputs={len(events)}:normalize=0,atrim=0:{total:.2f},loudnorm=I=-16:TP=-1.5,aresample=44100[vo]")
    # render narration separately: loudnorm's look-ahead inside the music/sidechain graph cut the last ~3 s
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "[vo]", "-ar", "44100", f"{W_dir}/{tag}_voice.wav"])
    ins, flt = ["-i", f"{W_dir}/{tag}_voice.wav"], ["[0:a]asplit=2[voice][key]"]
    m0 = 1
    for m in S["music"]: ins += ["-i", m]
    nm = len(S["music"])
    flt.append(";".join(f"[{m0+j}:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=70,lowpass=f=7000[m{j}]" for j in range(nm)))
    flt.append("".join(f"[m{j}]" for j in range(nm)) + f"concat=n={nm}:v=0:a=1,aloop=loop=-1:size=2e9,atrim=0:{total:.2f},volume=0.5,afade=t=in:d=2,afade=t=out:st={total-3:.2f}:d=3[mus]")
    flt.append("[mus][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=700[duck]")
    flt.append("[voice]aformat=channel_layouts=stereo[vs];[vs][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "[out]", "-ar", "44100", f"{W_dir}/{tag}_audio.wav"])
    # captions
    vert = H > W
    big = 92 if vert else 110
    FT = S.get("font_title", "Russo One"); FB = S.get("font_text", "Oswald")  # spec override when fonts are missing
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           f"Style: Title,{FT},{big},&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,0,0,0,0,100,100,1,0,1,6,3,5,70,70,0,204",
           f"Style: Sub,{FB},{48 if not vert else 52},&H003030E0,&H003030E0,&H00000000,&H99000000,-1,0,0,0,100,100,1,0,1,4,2,5,70,70,0,204",
           f"Style: Chap,{FB},{40 if not vert else 46},&H00FFFFFF,&H00FFFFFF,&H00000000,&HAA101010,-1,0,0,0,100,100,1,0,3,14,0,{7 if not vert else 8},70,70,{60 if not vert else 260},204",
           f"Style: Quote,{FB},{44 if not vert else 54},&H00D8F0FF,&H00D8F0FF,&H00000000,&HC0101010,0,0,0,0,100,100,0,0,3,18,0,2,{120 if not vert else 70},{120 if not vert else 70},{70 if not vert else 330},204",
           f"Style: Cap,{FB},78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,-1,0,0,0,100,100,0,0,1,6,2,2,70,70,380,204",
           f"Style: Hook,{FT},{86},&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,0,0,0,0,100,100,0,0,1,7,3,8,60,60,230,204",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    pos_t = f"\\pos({W//2},{int(H*0.45)})"; pos_s = f"\\pos({W//2},{int(H*0.45)+ (110 if not vert else 150)})"
    for st, a, b, txt in ass_ev:
        tag2 = {"Title": "{\\fad(400,400)" + pos_t + "}", "Sub": "{\\fad(400,400)" + pos_s + "}", "Chap": "{\\fad(300,300)}",
                "Quote": "{\\fad(300,300)}", "Cap": "", "Hook": "{\\fad(150,300)}"}[st]
        ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},{st},,0,0,0,,{tag2}{txt}")
    endcard = endcard or S.get("endcard")
    if endcard:
        ass.append(f"Dialogue: 1,{ts(max(0,total-6))},{ts(total)},Hook,,0,0,0,,{{\\fad(300,0)}}{endcard}")
    if hook:
        ass.append(f"Dialogue: 1,{ts(0)},{ts(3.2)},Hook,,0,0,0,,{{\\fad(100,300)}}{hook}")
    open(f"{W_dir}/{tag}.ass", "w").write("\n".join(ass) + "\n")
    return total, chapters

def main():
    S = json.load(open(sys.argv[1])); W_dir = S["workdir"]; os.makedirs(W_dir, exist_ok=True)
    if "--short" in sys.argv:
        n = int(sys.argv[sys.argv.index("--short") + 1]); sh = S["shorts"][n]; tag = f"short{n}"
        total, _ = build(sh["segments"], 1080, 1920, S, W_dir, tag, hook=sh["hook"], endcard=sh.get("endcard"))
        out = sh["out"]
    else:
        tag = "long"
        total, chapters = build(S["segments"], 1920, 1080, S, W_dir, tag, title=(S["title"], S["subtitle"], S["title_bg"], S.get("title_after", 1)))
        out = S["out"]
        ch = ["0:00 " + S.get("intro_chapter", "Вступление")] + [f"{mmss(a)} {c}" for a, c in chapters if a > 10]
        open(out + ".chapters.txt", "w").write("\n".join(ch) + "\n")
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W_dir}/{tag}_video.mp4", "-i", f"{W_dir}/{tag}_audio.wav",
         "-vf", f"ass={W_dir}/{tag}.ass", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
         "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out])
    print("OK", out, round(total, 1))

if __name__ == "__main__":
    main()
