#!/usr/bin/env python3
"""Build a long-form 'old film + hidden stories' video for Yesterday's Oddities.

Usage: python3 build_long.py spec.json
Spec (JSON):
  src            path to the public-domain film (mp4)
  trim           [start, end] seconds of the film to use
  speed          playback factor (1.0 = as is; 0.75 = slower, e.g. 18fps->natural)
  out            output mp4 path (1920x1080)
  workdir        scratch dir
  title, subtitle  title card text (shown after the intro)
  intro          {"clips": [[src_start, seconds], ...], "text": "narration"}
  cues           [{"t": src_time, "chapter": "Chapter title", "text": "narration or empty"}]
  outro          {"text": "narration"}   (over a freeze of the last frame)
  music          [mp3 paths] played in order, looped if needed, ducked under voice
  voice          {"model": onnx path, "speaker": 6, "length_scale": 1.0}
Writes <out>, <out>.chapters.txt (YouTube chapters) and <out>.cues.json (actual times).
Only uses ffmpeg + piper (free). No generative imagery.
"""
import json, os, subprocess, sys, wave

def run(cmd):
    subprocess.run(cmd, check=True)

def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True, check=True).stdout.strip())

TTS_CHARS = [0]

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def _two(n):
    if n < 20: return _ONES[n]
    return _TENS[n // 10] + ("" if n % 10 == 0 else "-" + _ONES[n % 10])
def say_years(text):
    """User decision 12.12.2026: viewers complain the voice reads years badly. 1898 -> 'eighteen ninety-eight',
    1905 -> 'nineteen oh-five', 1900 -> 'nineteen hundred', 1900s -> 'nineteen hundreds', 1920s -> 'nineteen twenties'."""
    import re
    def rep(m):
        y, suf = int(m.group(1)), m.group(2) or ""
        hi, lo = divmod(y, 100)
        if suf in ("s", "'s"):
            if lo == 0: return _two(hi) + " hundreds"
            w = _two(lo); w = w[:-1] + "ies" if w.endswith("y") else w + "s"
            return _two(hi) + " " + w
        if lo == 0: return _two(hi) + " hundred"
        return _two(hi) + " " + ("oh-" + _ONES[lo] if lo < 10 else _two(lo))
    return re.sub(r"\b(1[0-9]{3})('?s)?\b(?![,.]?\d)", rep, text)

def tts(text, out, v):
    text = say_years(text)
    if v.get("reuse") and os.path.exists(out) and os.path.getsize(out) > 1000:
        w = wave.open(out); return w.getnframes() / w.getframerate()
    if v.get("engine") == "chirp":  # Google Cloud TTS Chirp 3 HD (key in ~/.secrets/gtts_key)
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "twm"))
        from gtts import synth
        TTS_CHARS[0] += len(text)
        d = synth(text, v.get("name", "en-US-Chirp3-HD-Charon"), out, float(v.get("rate", 0.95)))
        return d
    p = subprocess.run(["python3", "-m", "piper", "-m", v["model"], "-s", str(v.get("speaker", 6)),
                        "--length-scale", str(v.get("length_scale", 1.0)), "--sentence-silence", "0.35", "-f", out],
                       input=text, text=True, capture_output=True)
    if p.returncode: raise RuntimeError(p.stderr[-500:])
    w = wave.open(out); return w.getnframes() / w.getframerate()

def ts(x):
    return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"

def mmss(x):
    x = int(x); return f"{x//60}:{x%60:02d}" if x < 3600 else f"{x//3600}:{x%3600//60:02d}:{x%60:02d}"

VF_FRAME = ("[0:v]split[a][b];"
            "[a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,boxblur=10:2,eq=brightness=-0.32,scale=1920:1080[bg];"
            "[b]scale=-2:1080,eq=contrast=1.06[fg];[bg][fg]overlay=(W-w)/2:0,{extra}fps=30,format=yuv420p[v]")

def main(spec_path):
    S = json.load(open(spec_path))
    W = S["workdir"]; os.makedirs(W, exist_ok=True)
    v = S["voice"]; speed = float(S.get("speed", 1.0)); a0, a1 = S["trim"]
    parts = []

    # 1) intro narration + montage
    intro_len = tts(S["intro"]["text"], f"{W}/n_intro.wav", v) + 1.2
    left = intro_len; k = 0
    for ss, ln in S["intro"]["clips"]:
        if left <= 0: break
        ln = min(ln, left); left -= ln
        o = f"{W}/p_intro{k}.mp4"; k += 1
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", f"{ln/speed:.3f}", "-i", S["src"],
             "-filter_complex", VF_FRAME.format(extra=f"setpts={1/speed:.4f}*PTS,"), "-map", "[v]", "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", o]); parts.append(o)
    if left > 0.05:  # pad with last clip frame
        o = f"{W}/p_introfill.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(S["intro"]["clips"][-1][0]), "-t", f"{left/speed:.3f}", "-i", S["src"],
             "-filter_complex", VF_FRAME.format(extra=f"setpts={1/speed:.4f}*PTS,"), "-map", "[v]", "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", o]); parts.append(o)
    intro_len = sum(dur(p) for p in parts)

    # 2) title card (5 s) over a dimmed, blurred film frame
    TITLE = 5.0
    o = f"{W}/p_title.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(a0 + 2), "-t", str(TITLE), "-i", S["src"],
         "-filter_complex", VF_FRAME.format(extra="boxblur=12:2,eq=brightness=-0.35,"), "-map", "[v]", "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", o]); parts.append(o)

    # 3) the film itself
    film_len = (a1 - a0) / speed
    o = f"{W}/p_film.mp4"
    if not (S.get("reuse_film") and os.path.exists(o)):
      run(["ffmpeg", "-v", "error", "-y", "-ss", str(a0), "-t", f"{a1 - a0:.3f}", "-i", S["src"],
         "-filter_complex", VF_FRAME.format(extra=f"setpts={1/speed:.4f}*PTS,"), "-map", "[v]", "-an",
         "-c:v", "libx264", "-preset", S.get("film_preset", "veryfast"), "-crf", "20", o])
    parts.append(o)
    film_len = dur(o)
    film_start = intro_len + TITLE

    # 4) outro over a freeze frame
    outro_len = tts(S["outro"]["text"], f"{W}/n_outro.wav", v) + 2.5
    o = f"{W}/p_outro.mp4"
    if "outro_frame" in S:  # freeze a chosen film frame (films often end on black)
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(S["outro_frame"]), "-i", S["src"], "-frames:v", "1",
             "-filter_complex", VF_FRAME.format(extra="eq=brightness=-0.12,"), "-map", "[v]", f"{W}/outro_still.png"])
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{W}/outro_still.png", "-t", f"{outro_len:.3f}", "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", "-pix_fmt", "yuv420p", o]); parts.append(o)
    else:
        run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.2", "-i", f"{W}/p_film.mp4", "-vf", "tpad=stop_mode=clone:stop_duration=60,eq=brightness=-0.15",
             "-t", f"{outro_len:.3f}", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", "-pix_fmt", "yuv420p", o]); parts.append(o)
    total = film_start + film_len + outro_len

    open(f"{W}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/list.txt", "-c", "copy", f"{W}/video.mp4"])

    # 5) narration timeline
    events = [(0.5, f"{W}/n_intro.wav")]
    placed, cursor = [], film_start
    for i, c in enumerate(S["cues"]):
        t = film_start + (c["t"] - a0) / speed
        item = {"chapter": c.get("chapter", ""), "time": t}
        # User decision 12.12.2026: no voice over the running film by default ("quiet_film": true);
        # set "quiet_film": false in the spec only if the user asks for the old style.
        if c.get("text") and not S.get("quiet_film", True):
            f = f"{W}/n_cue{i}.wav"; d = tts(c["text"], f, v)
            start = max(t + 0.4, cursor + 0.6)
            if start + d > film_start + film_len + 0.5:
                print("WARN cue overruns film end:", i, c.get("chapter"))
            events.append((start, f)); cursor = start + d
            item.update(voice_start=round(start, 2), voice_len=round(d, 2))
        placed.append(item)
    events.append((film_start + film_len + 0.5, f"{W}/n_outro.wav"))

    ins, flt = [], []
    for i, (st, f) in enumerate(events):
        ins += ["-i", f]; ms = int(st * 1000)
        flt.append(f"[{i}:a]aresample=44100,adelay={ms}|{ms},apad=whole_dur={total:.2f}[n{i}]")
    flt.append("".join(f"[n{i}]" for i in range(len(events))) + f"amix=inputs={len(events)}:normalize=0,atrim=0:{total:.2f},loudnorm=I=-16:TP=-1.5,asplit=2[voice][key]")
    # music bed: concatenate, loop, trim, duck under the voice
    m0 = len(events)
    for m in S["music"]:
        ins += ["-i", m]
    nm = len(S["music"])
    flt.append("".join(f"[{m0+j}:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=80,lowpass=f=7000[m{j}];" for j in range(nm)).rstrip(";"))
    flt.append("".join(f"[m{j}]" for j in range(nm)) + f"concat=n={nm}:v=0:a=1,aloop=loop=-1:size=2e9,atrim=0:{total:.2f},volume=0.55,afade=t=out:st={total-4:.2f}:d=4[mus]")
    flt.append("[mus][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=600[duck]")
    flt.append("[voice]aformat=channel_layouts=stereo[vs];[vs][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "[out]", "-ar", "44100", f"{W}/audio.wav"])

    # 6) captions: title card + chapter lower-thirds
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: Title,Anton,120,&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,0,0,0,0,100,100,2,0,1,6,3,5,80,80,0,1",
           "Style: Sub,Poppins,46,&H0000D5FF,&H0000D5FF,&H00000000,&H99000000,-1,0,0,0,100,100,1,0,1,4,2,5,80,80,0,1",
           "Style: Chap,Poppins,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&HAA000000,-1,0,0,0,100,100,1,0,3,14,0,1,70,70,60,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ass.append(f"Dialogue: 0,{ts(intro_len)},{ts(intro_len+TITLE)},Title,,0,0,0,,{{\\fad(400,400)\\pos(960,500)}}{S['title']}")
    ass.append(f"Dialogue: 0,{ts(intro_len)},{ts(intro_len+TITLE)},Sub,,0,0,0,,{{\\fad(400,400)\\pos(960,640)}}{S['subtitle']}")
    n = 0
    for it in placed:
        if it["chapter"]:
            n += 1
            ass.append(f"Dialogue: 0,{ts(it['time']+0.3)},{ts(it['time']+5.3)},Chap,,0,0,0,,{{\\fad(300,300)}}{n} · {it['chapter'].upper()}")
    open(f"{W}/caps.ass", "w").write("\n".join(ass) + "\n")

    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/video.mp4", "-i", f"{W}/audio.wav",
         "-vf", "ass=" + f"{W}/caps.ass", "-c:v", "libx264", "-preset", S.get("final_preset", "medium"),
         *(["-b:v", S["final_bitrate"], "-maxrate", S["final_bitrate"], "-bufsize", "4M"] if S.get("final_bitrate") else ["-crf", "21"]),
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", S["out"]])

    ch = [f"0:00 {S.get('intro_chapter', 'Intro')}", f"{mmss(intro_len)} {S.get('film_chapter', 'The film begins')}"]
    for it in placed:
        if it["chapter"] and it["time"] - intro_len > 12:
            ch.append(f"{mmss(it['time'])} {it['chapter']}")
    ch.append(f"{mmss(film_start + film_len)} {S.get('outro_chapter', 'What happened next')}")
    open(S["out"] + ".chapters.txt", "w").write("\n".join(ch) + "\n")
    json.dump({"total": total, "intro": intro_len, "film_start": film_start, "cues": placed}, open(S["out"] + ".cues.json", "w"), indent=1)
    print("OK", S["out"], "total", round(total, 1), "s", "tts_chars", TTS_CHARS[0])

if __name__ == "__main__":
    main(sys.argv[1])
