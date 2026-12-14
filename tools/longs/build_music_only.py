#!/usr/bin/env python3
"""Music-only ("Restored, No Narration") version of a public-domain silent film.
User decision 2026-12-07: special long videos without any voice (16.12 Night Before Christmas 1905,
18.12 A Christmas Carol 1910). Title card at the start, gentle clean-up (denoise, deflicker, HD upscale),
LOC jukebox music bed, short end card with text only.

Usage: python3 build_music_only.py spec.json
Spec: src, trim [a,b], speed, out, workdir, title, subtitle, endline, music [mp3...],
      chapters [[src_time, "Chapter"]...], title_sec (7), end_sec (8), end_frame (src sec), denoise (true)
Writes <out> and <out>.chapters.txt.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

FA = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
FP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
W, H = 1920, 1080

def run(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True, check=True).stdout)

def card(frame_png, lines, out):
    fr = Image.open(frame_png).convert("RGB")
    bg = fr.resize((W, int(fr.height * W / fr.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(22))
    bg = ImageEnhance.Brightness(bg).enhance(0.28)
    d = ImageDraw.Draw(bg)
    y = H // 2 - sum(s for _, s, _ in lines) // 2 - 20
    for text, size, font in lines:
        f = ImageFont.truetype(font, size)
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=(242, 232, 210))
        y += int(size * 1.35)
    bg.save(out)

def main():
    s = json.load(open(sys.argv[1]))
    wd = s["workdir"]; os.makedirs(wd, exist_ok=True)
    a, b = s["trim"]; sp = s.get("speed", 1.0)
    tsec, esec = s.get("title_sec", 7), s.get("end_sec", 8)
    # cards
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(s.get("title_frame", a + 30)), "-i", s["src"], "-frames:v", "1", f"{wd}/tf.png"])
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["end_frame"]), "-i", s["src"], "-frames:v", "1", f"{wd}/ef.png"])
    card(f"{wd}/tf.png", [(s["title"], 120, FA), (s["subtitle"], 44, FP), ("Full film  ·  music only  ·  no narration", 36, FP)], f"{wd}/title.png")
    card(f"{wd}/ef.png", [("Merry Christmas", 110, FA), (s.get("endline", "More lost films on Yesterday's Oddities"), 40, FP)], f"{wd}/end.png")
    # film
    vf = f"trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},"
    if s.get("denoise", True): vf += "hqdn3d=2.5:2.5:5:5,deflicker=size=5:mode=pm,"
    vf += f"scale=-2:{H}:flags=lanczos,eq=contrast=1.06,unsharp=5:5:0.4,pad={W}:{H}:(ow-iw)/2:0:black,fps=24,format=yuv420p,setsar=1"
    run(["ffmpeg", "-v", "error", "-y", "-i", s["src"], "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", f"{wd}/film.mp4"])
    fd = dur(f"{wd}/film.mp4")
    for nm, sec in (("title", tsec), ("end", esec)):
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(sec), "-i", f"{wd}/{nm}.png", "-vf",
             f"fps=24,format=yuv420p,fade=in:0:18,fade=out:st={sec-0.8}:d=0.8", "-c:v", "libx264", "-crf", "18", f"{wd}/{nm}.mp4"])
    open(f"{wd}/list.txt", "w").write("".join(f"file '{wd}/{n}.mp4'\n" for n in ("title", "film", "end")))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{wd}/list.txt", "-c", "copy", f"{wd}/video.mp4"])
    total = tsec + fd + esec
    # music: chain with 3 s crossfades, loop list if short
    ms = list(s["music"])
    while sum(dur(m) for m in ms) - 3 * (len(ms) - 1) < total + 2: ms += s["music"]
    ins = sum((["-i", m] for m in ms), [])
    fc, last = "", "0:a"
    for i in range(1, len(ms)):
        fc += f"[{last}][{i}:a]acrossfade=d=3[x{i}];"; last = f"x{i}"
    fc += f"[{last}]atrim=0:{total},afade=in:d=2,afade=out:st={total-4}:d=4,highpass=f=60,loudnorm=I=-16:TP=-1.5[m]"
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[m]", "-ar", "48000", f"{wd}/music.wav"])
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{wd}/video.mp4", "-i", f"{wd}/music.wav", "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", s["out"]])
    ch = ["0:00 " + s.get("title_chapter", "Title")]
    for t, name in s["chapters"]:
        v = int(round(tsec + (t - a) / sp)); ch.append(f"{v//60}:{v%60:02d} {name}")
    v = int(tsec + fd); ch.append(f"{v//60}:{v%60:02d} The end")
    open(s["out"] + ".chapters.txt", "w").write("\n".join(ch) + "\n")
    print("done", s["out"], round(dur(s["out"]), 1), "s"); print("\n".join(ch))

main()
