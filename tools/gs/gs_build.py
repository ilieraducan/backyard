#!/usr/bin/env python3
"""Grandpa's Sketchbook builder: a grandpa voice reads a public-domain story while each
old illustration is first SKETCHED in pencil (a pencil moves across the page), then COLOURED
in like watercolour, then gently comes alive (slow zoom, optional falling snow).

python3 gs_build.py spec.json            -> 1920x1080 long video
python3 gs_build.py spec.json --short N  -> 1080x1920 Short from spec["shorts"][N]

Spec: out, workdir, voice{gtts, rate}, music[mp3], title, subtitle, endcard,
 pages: [{img, box?, text, snow?, cap?}]   (text = what Grandpa says on this page; cap = on-screen text, default text)
 shorts: [{out, hook, pages:[...]}]
Free tools only: Google TTS (Chirp 3 HD), ffmpeg, PIL, numpy.
"""
import json, os, subprocess, sys, wave, math, random, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

FPS = 25
BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
import gtts

PAPER = np.array([246, 239, 224], np.float32)

def run(c): subprocess.run(c, check=True)

def font(name, size): return ImageFont.truetype(f"{BASE}/fonts/{name}.ttf", size)

def tts(text, out, v):
    key = out + ".txt"
    if os.path.exists(out) and os.path.exists(key) and open(key).read() == text + str(v):
        w = wave.open(out); return w.getnframes() / w.getframerate()
    d = gtts.synth(text, v["gtts"], out, v.get("rate", 1.0)); open(key, "w").write(text + str(v)); return d

def autocrop(im, pad=24):
    bw, bh = int(im.width * 0.04), int(im.height * 0.04)
    im = im.crop((bw, bh, im.width - bw, im.height - bh))
    sm = im.copy(); sm.thumbnail((600, 600)); k = im.width / sm.width
    c = np.asarray(sm, np.float32)
    edge = np.concatenate([c[:4].reshape(-1, 3), c[-4:].reshape(-1, 3), c[:, :4].reshape(-1, 3), c[:, -4:].reshape(-1, 3)])
    m = np.linalg.norm(c - np.median(edge, 0), axis=-1) > 55
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(15))) > 0
    ys, xs = np.nonzero(m)
    if len(xs) < 50: return im
    x0, x1 = np.percentile(xs, [0.5, 99.5]); y0, y1 = np.percentile(ys, [0.5, 99.5])
    return im.crop((max(0, int(x0 * k) - pad), max(0, int(y0 * k) - pad), min(im.width, int(x1 * k) + pad), min(im.height, int(y1 * k) + pad)))

def paper_bg(W, H, seed=1):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (H // 4 + 1, W // 4 + 1)).astype(np.float32)
    n = np.asarray(Image.fromarray(((n * 20) + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) - 128
    bg = PAPER[None, None, :] + n[..., None] * 0.35
    yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx - W / 2) / W, (yy - H / 2) / H)
    bg *= (1 - 0.18 * np.clip(r - 0.25, 0, 1))[..., None]
    return bg.clip(0, 255)

def pencil_sketch(col):
    g = np.asarray(col.convert("L"), np.float32)
    inv = 255 - g
    blur = np.asarray(Image.fromarray(inv.astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)), np.float32)
    dodge = np.clip(g * 255 / np.maximum(1, 255 - blur), 0, 255)
    dodge = 255 - (255 - dodge) * 1.35
    s = np.clip(dodge, 0, 255)
    return np.stack([s * 0.98, s * 0.97, s * 0.95], -1)

def pencil_sprite(scale=1.0):
    L = int(260 * scale); Wd = int(34 * scale)
    im = Image.new("RGBA", (L + 20, Wd + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0, y1 = 10, 10 + Wd
    tip = int(48 * scale)
    d.polygon([(10, (y0 + y1) / 2), (10 + tip, y0), (10 + tip, y1)], fill=(232, 196, 150))
    d.polygon([(10, (y0 + y1) / 2), (10 + tip * 0.35, y0 + Wd * 0.33), (10 + tip * 0.35, y1 - Wd * 0.33)], fill=(60, 60, 60))
    d.rectangle((10 + tip, y0, 10 + L - 40 * scale, y1), fill=(244, 190, 40), outline=(120, 90, 20))
    d.line((10 + tip, (y0 + y1) / 2, 10 + L - 40 * scale, (y0 + y1) / 2), fill=(210, 160, 30), width=max(1, int(3 * scale)))
    d.rectangle((10 + L - 40 * scale, y0, 10 + L - 26 * scale, y1), fill=(170, 170, 175))
    d.rectangle((10 + L - 26 * scale, y0, 10 + L, y1), fill=(232, 120, 130))
    return im.rotate(-35, expand=True, resample=Image.BICUBIC)  # tip points down-left

def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

class Writer:
    def __init__(self, out, W, H):
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                   "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    def add(self, a): self.p.stdin.write(np.ascontiguousarray(a.astype(np.uint8)).tobytes())
    def close(self): self.p.stdin.close(); self.p.wait()

def page_clip(img_path, box, W, H, dur, out, seed, snow=False, area=(0.06, 0.05, 0.94, 0.80), fast=False, title=None):
    rng = random.Random(seed)
    im = Image.open(img_path).convert("RGB")
    im = im.crop(tuple(box)) if box else autocrop(im)
    ax0, ay0, ax1, ay1 = int(area[0] * W), int(area[1] * H), int(area[2] * W), int(area[3] * H)
    s = min((ax1 - ax0) / im.width, (ay1 - ay0) / im.height)
    iw, ih = int(im.width * s), int(im.height * s)
    im = im.resize((iw, ih), Image.LANCZOS)
    x0 = ax0 + (ax1 - ax0 - iw) // 2; y0 = ay0 + (ay1 - ay0 - ih) // 2
    col = np.asarray(im, np.float32)
    bg = paper_bg(W, H, seed)
    # the scan's own page colour becomes our paper: alpha from distance to the page colour
    edge = np.concatenate([col[:6].reshape(-1, 3), col[-6:].reshape(-1, 3), col[:, :6].reshape(-1, 3), col[:, -6:].reshape(-1, 3)])
    pagec = np.median(edge, 0)
    alpha = smooth((np.linalg.norm(col - pagec, axis=-1) - 14) / 45)[..., None]
    alpha = np.asarray(Image.fromarray((alpha[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32)[..., None] / 255
    under = bg[y0:y0 + ih, x0:x0 + iw]
    col = col * alpha + under * (1 - alpha)
    skr = pencil_sketch(im)
    ska = smooth((235 - skr.mean(-1)) / 60)[..., None]
    sk = (skr * (PAPER / 255)) * ska + under * (1 - ska)
    nr = np.random.default_rng(seed)
    noise = np.asarray(Image.fromarray((nr.random((ih // 16 + 1, iw // 16 + 1)) * 255).astype(np.uint8)).resize((iw, ih), Image.BICUBIC), np.float32) / 255
    fx = (np.arange(iw)[None, :] / iw) * 0.92 + noise * 0.08
    yy, xx = np.mgrid[0:ih, 0:iw]
    fr = np.hypot((xx - iw / 2) / iw, (yy - ih / 2) / ih) / 0.72 * 0.85 + noise * 0.15
    pen = pencil_sprite(1.0 if W > H else 0.9); pw, ph = pen.size
    pen_a = np.asarray(pen, np.float32)
    n = max(1, int(round(dur * FPS)))
    t_s = min(3.2, 0.45 * dur) if not fast else min(1.6, 0.3 * dur)
    t_c = 1.4 if not fast else 0.8
    flakes = [[rng.random() * W, rng.random() * H, 1.5 + rng.random() * 3.5, 0.4 + rng.random()] for _ in range(140)] if snow else []
    tfont = font("PatrickHand", int(H * (0.085 if W > H else 0.05))) if title else None
    w = Writer(out, W, H)
    for i in range(n):
        t = i / FPS
        p = smooth(t / t_s) * 1.04
        q = smooth((t - t_s) / t_c) * 1.1
        m_sk = smooth((p - fx) / 0.03)[..., None]
        m_col = smooth((q - fr) / 0.06)[..., None]
        region = bg[y0:y0 + ih, x0:x0 + iw]
        layer = sk * m_sk + region * (1 - m_sk)
        layer = col * m_col + layer * (1 - m_col)
        frame = bg.copy(); frame[y0:y0 + ih, x0:x0 + iw] = layer
        # slow "alive" zoom after colouring
        z = 1 + 0.035 * smooth((t - t_s - t_c) / max(1, dur - t_s - t_c)) if dur > t_s + t_c else 1
        if z > 1.001:
            img = Image.fromarray(frame.astype(np.uint8)); zw, zh = int(W / z), int(H / z)
            cx, cy = W / 2, (y0 + ih / 2)
            l = int(min(max(0, cx - zw / 2), W - zw)); tp = int(min(max(0, cy - zh / 2), H - zh))
            frame = np.asarray(img.crop((l, tp, l + zw, tp + zh)).resize((W, H), Image.BILINEAR), np.float32)
        img = Image.fromarray(frame.clip(0, 255).astype(np.uint8))
        if flakes and t > t_s:
            d = ImageDraw.Draw(img, "RGBA"); a = int(200 * smooth((t - t_s) / 1.5))
            for f in flakes:
                f[1] += f[3] * 2.2; f[0] += math.sin(t * 1.3 + f[2]) * 0.6
                if f[1] > H: f[1] = -5
                d.ellipse((f[0] - f[2], f[1] - f[2], f[0] + f[2], f[1] + f[2]), fill=(255, 255, 255, a))
        if p < 1.02:  # pencil at the drawing front, hatching up and down
            fxp = x0 + min(iw - 1, p / 1.04 * iw)
            fy = y0 + ih * (0.5 + 0.45 * math.sin(t * 9.0 + seed))
            a = 1.0 if p < 0.98 else max(0, (1.02 - p) / 0.04)
            pen2 = pen if a >= 1 else Image.fromarray((pen_a * [1, 1, 1, a]).astype(np.uint8), "RGBA")
            img.paste(pen2, (int(fxp - 12), int(fy - ph + 14)), pen2)
        if title:
            d = ImageDraw.Draw(img); a = smooth((t - 0.6) / 1.0)
            if a > 0:
                ty = int(H * (0.865 if W > H else 0.83))
                for k, (txt, fnt, colr) in enumerate([(title[0], tfont, (120, 40, 30)), (title[1], font("PatrickHand", int(tfont.size * 0.5)), (90, 70, 50))]):
                    c = tuple(int(colr[j] * a + PAPER[j] * (1 - a)) for j in range(3))
                    d.text((W / 2, ty + k * int(tfont.size * 0.95)), txt, font=fnt, fill=c, anchor="mm")
        w.add(np.asarray(img))
    w.close()

def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def build(pages, W, H, S, wd, tag, title=None, hook=None):
    v = S["voice"]; parts = []; events = []; caps = []; t = 0.0
    LEAD = 0.9; GAP = 0.7
    if title:
        TT = 5.0; o = f"{wd}/{tag}_title.mp4"
        page_clip(title["img"], title.get("box"), W, H, TT, o, 7, snow=True, title=(S["title"], S["subtitle"]), area=(0.1, 0.05, 0.9, 0.74))
        parts.append(o); t += TT
    for i, pg in enumerate(pages):
        f = f"{wd}/{tag}_n{i}.wav"; d = tts(pg["text"], f, v)
        dur = LEAD + d + GAP + (1.5 if i == len(pages) - 1 else 0)
        events.append((t + LEAD, f))
        cap = pg.get("cap", pg["text"])
        lines = [l.strip() for l in re.split(r"(?<=[.!?;,—])\s+(?=[A-Z“\"'])|\n", cap) if l.strip()]
        chunks, cur = [], ""
        lim = 58 if W > H else 30
        for l in lines:
            if cur and len(cur) + len(l) + 1 > lim: chunks.append(cur); cur = l
            else: cur = (cur + " " + l).strip()
        if cur: chunks.append(cur)
        tot = sum(len(c) for c in chunks); t0 = t + LEAD
        for c in chunks:
            dd = d * len(c) / tot; caps.append((t0, t0 + dd, c)); t0 += dd
        o = f"{wd}/{tag}_p{i}.mp4"
        area = (0.06, 0.04, 0.94, 0.80) if W > H else (0.04, 0.17, 0.96, 0.66)
        page_clip(pg["img"], pg.get("box"), W, H, dur, o, 11 + i, snow=pg.get("snow", False), area=area, fast=H > W)
        parts.append(o); t += dur
    total = t
    open(f"{wd}/{tag}_list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{wd}/{tag}_list.txt", "-c", "copy", f"{wd}/{tag}_video.mp4"])
    ins, flt = [], []
    for i, (st, f) in enumerate(events):
        ins += ["-i", f]; ms = int(st * 1000)
        flt.append(f"[{i}:a]aresample=44100,adelay={ms}|{ms},apad=whole_dur={total:.2f}[n{i}]")
    flt.append("".join(f"[n{i}]" for i in range(len(events))) + f"amix=inputs={len(events)}:normalize=0,atrim=0:{total:.2f},loudnorm=I=-16:TP=-1.5,aresample=44100[vo]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "[vo]", "-ar", "44100", f"{wd}/{tag}_voice.wav"])
    ins, flt = ["-i", f"{wd}/{tag}_voice.wav"], ["[0:a]asplit=2[voice][key]"]
    for m in S["music"]: ins += ["-i", m]
    nm = len(S["music"])
    flt.append(";".join(f"[{1+j}:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=90,lowpass=f=6500[m{j}]" for j in range(nm)))
    flt.append("".join(f"[m{j}]" for j in range(nm)) + f"concat=n={nm}:v=0:a=1,aloop=loop=-1:size=2e9,atrim=0:{total:.2f},volume=0.32,afade=t=in:d=2,afade=t=out:st={max(0,total-3):.2f}:d=3[mus]")
    flt.append("[mus][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=800[duck]")
    flt.append("[voice]aformat=channel_layouts=stereo[vs];[vs][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "[out]", "-ar", "44100", f"{wd}/{tag}_audio.wav"])
    vert = H > W
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           f"Style: Cap,Patrick Hand,{66 if not vert else 78},&H00283850,&H00283850,&H00F0F8FC,&H00000000,0,0,0,0,100,100,0,0,1,3,0,2,80,80,{60 if not vert else 520},0",
           f"Style: Hook,Fredoka,{84},&H001E2896,&H001E2896,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,0,0,1,6,0,8,60,60,150,0",
           f"Style: End,Fredoka,{64 if not vert else 70},&H001E2896,&H001E2896,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,0,0,1,5,0,8,60,60,{60 if not vert else 160},0",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a, b, c in caps:
        ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\fad(150,150)}}{c}")
    if hook: ass.append(f"Dialogue: 1,{ts(0)},{ts(3.5)},Hook,,0,0,0,,{{\\fad(100,300)}}{hook}")
    if S.get("endcard"): ass.append(f"Dialogue: 1,{ts(max(0,total-5))},{ts(total)},End,,0,0,0,,{{\\fad(300,0)}}{S['endcard']}")
    open(f"{wd}/{tag}.ass", "w").write("\n".join(ass) + "\n")
    return total

def main():
    S = json.load(open(sys.argv[1])); wd = S["workdir"]; os.makedirs(wd, exist_ok=True)
    if "--short" in sys.argv:
        n = int(sys.argv[sys.argv.index("--short") + 1]); sh = S["shorts"][n]; tag = f"short{n}"
        total = build(sh["pages"], 1080, 1920, S, wd, tag, hook=sh["hook"]); out = sh["out"]
    else:
        tag = "long"; total = build(S["pages"], 1920, 1080, S, wd, tag, title=S.get("title_page")); out = S["out"]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{wd}/{tag}_video.mp4", "-i", f"{wd}/{tag}_audio.wav", "-vf", f"ass={wd}/{tag}.ass",
         "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out])
    print("OK", out, round(total, 1))

if __name__ == "__main__":
    main()
