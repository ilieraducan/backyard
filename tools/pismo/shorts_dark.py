#!/usr/bin/env python3
"""Pismo+ dark "money facts" reel (format chosen by the user 15.12.2026, modelled on the
top-performing faceless reels: black background, fixed title on top, one big word at a time
under the voice, a simple picture per beat, ~45–70 s).

Usage: python3 shorts_dark.py specs_dark/<id>.json [outdir]
Spec: {
  "id": "geld-zurueck",
  "title": "ДЕНЬГИ, КОТОРЫЕ ВАМ\nДОЛЖНА ГЕРМАНИЯ",
  "beats": [{"say": "...", "icon": "1f4b6", "tag": "до 31.12.2026"}],   # icon = Twemoji code
  "caption": "...",           # Facebook/Instagram caption
}
Facts only from checked sources (put them in "sources" in the spec).
Pictures: Twemoji (CC-BY 4.0, credit in the caption). Voice: Chirp 3 HD ru-RU (tools/twm/gtts.py).
"""
import json, os, re, subprocess, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "twm"))
import gtts  # noqa: E402

W, H, FPS = 1080, 1920, 30
VOICE = os.environ.get("PISMO_VOICE", "ru-RU-Chirp3-HD-Zephyr")
RATE = 1.08
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
RED = (232, 38, 38)
WHITE = (255, 255, 255)
GREY = (150, 150, 160)
ICON_CACHE = os.path.join(HERE, "out", "_twemoji")


def font(s):
    return ImageFont.truetype(FB, s)


def icon(code, size=560):
    os.makedirs(ICON_CACHE, exist_ok=True)
    svg = os.path.join(ICON_CACHE, code + ".svg")
    png = os.path.join(ICON_CACHE, f"{code}_{size}.png")
    if not os.path.exists(svg):
        url = f"https://cdn.jsdelivr.net/gh/jdecked/twemoji@15.1.0/assets/svg/{code}.svg"
        open(svg, "wb").write(urllib.request.urlopen(url, timeout=30).read())
    if not os.path.exists(png):
        subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), svg, "-o", png], check=True)
    return Image.open(png).convert("RGBA")


def base(title, beat):
    im = Image.new("RGB", (W, H), (8, 8, 12))
    # soft glow behind the picture
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([140, 520, 940, 1320], fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    im.paste((40, 60, 120), (0, 0), glow)
    d = ImageDraw.Draw(im)
    y = 210
    lines = title.split("\n")
    size = 74
    while max(d.textlength(l, font=font(size)) for l in lines) > 980:
        size -= 2
    for line in lines:
        d.text((W // 2, y), line, font=font(size), fill=WHITE, anchor="mm")
        y += int(size * 1.25)
    ic = icon(beat["icon"])
    im.paste(ic, ((W - ic.width) // 2, 640), ic)
    if beat.get("tag"):
        f = font(58)
        tw = d.textlength(beat["tag"], font=f)
        d.rounded_rectangle([W / 2 - tw / 2 - 34, 1230, W / 2 + tw / 2 + 34, 1330], 26, fill=(255, 214, 64))
        d.text((W // 2, 1280), beat["tag"], font=f, fill=(14, 27, 61), anchor="mm")
    d.text((W // 2, 1790), "✉ Pismo+  ·  письма из Германии простыми словами", font=font(34), fill=GREY, anchor="mm")
    return im


def word_frame(bg, word):
    im = bg.copy()
    d = ImageDraw.Draw(im)
    size = 120
    while d.textlength(word, font=font(size)) > 960 and size > 60:
        size -= 6
    d.text((W // 2, 1480), word, font=font(size), fill=RED, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    return im


def words_of(text):
    return [w for w in re.findall(r"[\w\-+€%.,:«»\"]+", text) if re.search(r"\w", w)]


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", path]).strip())


def build(spec_path, outdir=None):
    spec = json.load(open(spec_path))
    out = outdir or os.path.join(HERE, "out", spec["id"])
    os.makedirs(out, exist_ok=True)
    frames = []   # (png, seconds)
    wavs = []
    for i, b in enumerate(spec["beats"]):
        wav = os.path.join(out, f"b{i:02d}.wav")
        txt = wav + ".txt"
        if not (os.path.exists(wav) and os.path.exists(txt) and open(txt).read() == b["say"]):
            gtts.synth(b["say"], VOICE, wav, rate=RATE)
            open(txt, "w").write(b["say"])
        d = dur(wav) + 0.25
        wavs.append(wav)
        bg = base(spec["title"], b)
        ws = words_of(b["say"])
        weights = [len(w.strip('.,:«»"')) + 2 for w in ws]
        lead, tail = 0.08, 0.25
        speak = d - lead - tail
        tot = sum(weights)
        for k, w in enumerate(ws):
            png = os.path.join(out, f"b{i:02d}_{k:03d}.png")
            word_frame(bg, w.strip('.,:«»"').upper()).save(png)
            t = speak * weights[k] / tot + (lead if k == 0 else 0) + (tail if k == len(ws) - 1 else 0)
            frames.append((png, t))
    lst = os.path.join(out, "frames.txt")
    with open(lst, "w") as f:
        for p, t in frames:
            f.write(f"file '{p}'\nduration {t:.3f}\n")
        f.write(f"file '{frames[-1][0]}'\n")
    alst = os.path.join(out, "audio.txt")
    open(alst, "w").write("".join(f"file '{w}'\n" for w in wavs))
    # pad each beat's wav by 0.25 s so audio and pictures stay aligned
    padded = []
    for w in wavs:
        p = w.replace(".wav", "_p.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", "apad=pad_dur=0.25", p], check=True)
        padded.append(p)
    open(alst, "w").write("".join(f"file '{p}'\n" for p in padded))
    final = os.path.join(out, spec["id"] + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-f", "concat", "-safe", "0", "-i", alst,
                    "-vf", f"fps={FPS},format=yuv420p", "-af", "loudnorm=I=-15:TP=-1.5,aformat=sample_rates=48000:channel_layouts=stereo",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", final], check=True)
    print(final, round(dur(final), 1), "s")
    return final


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
