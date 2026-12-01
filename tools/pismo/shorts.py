#!/usr/bin/env python3
"""Pismo+ vertical shorts: "разбор письма за 30 секунд".

Usage: python3 shorts.py specs/<id>.json [outdir]
Spec: {
  "id": "jobcenter-einladung",
  "hook": "Пришло «Einladung»\nиз Jobcenter?",
  "letter": {"sender": "Jobcenter Musterstadt", "subject": "Einladung", "date": "01.12.2026",
             "body": ["Sehr geehrte Frau Muster,", "..."], "highlight": ["Termin", "..."]},
  "scenes": [{"title": "Что это", "text": "Приглашение на встречу ...", "say": "..."}],  # 3–4
  "cta_say": "Не уверены, что за письмо? ..."
}
Voice: Google Chirp 3 HD ru-RU (key in ~/.secrets/gtts_key, see tools/twm/gtts.py).
The letter is an illustrative sample ("MUSTER") built from scratch, never a real person's letter.
"""
import json, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "twm"))
import gtts  # noqa: E402

W, H = 1080, 1920
BLUE = (30, 91, 216)
NAVY = (14, 27, 61)
YEL = (255, 214, 64)
WHITE = (255, 255, 255)
VOICE = os.environ.get("PISMO_VOICE", "ru-RU-Chirp3-HD-Zephyr")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
FSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(p, s):
    return ImageFont.truetype(p, s)


def bg():
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    for y in range(H):  # vertical gradient navy -> blue
        t = y / H
        c = tuple(int(NAVY[i] * (1 - t) + BLUE[i] * t * 0.85) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return im


def brand(im):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 70, 380, 150], 40, fill=WHITE)
    d.text((220, 110), "✉ Pismo+", font=font(FB, 46), fill=BLUE, anchor="mm")
    return im


def wrap(d, text, f, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split():
            t = (line + " " + w).strip()
            if d.textlength(t, font=f) <= maxw:
                line = t
            else:
                out.append(line)
                line = w
        out.append(line)
    return out


def text_block(d, text, f, y, maxw=920, fill=WHITE, gap=1.25, center=True):
    lines = wrap(d, text, f, maxw)
    lh = int(f.size * gap)
    for ln in lines:
        if center:
            d.text((W // 2, y), ln, font=f, fill=fill, anchor="ma")
        else:
            d.text((80, y), ln, font=f, fill=fill)
        y += lh
    return y


def scene_hook(spec):
    im = brand(bg())
    d = ImageDraw.Draw(im)
    # envelope icon
    x0, y0 = W // 2 - 170, 470
    d.rounded_rectangle([x0, y0, x0 + 340, y0 + 230], 24, fill=WHITE)
    d.line([(x0, y0), (x0 + 170, y0 + 130), (x0 + 340, y0)], fill=BLUE, width=10)
    text_block(d, spec["hook"], font(FB, 92), 820, fill=WHITE, gap=1.2)
    d.text((W // 2, 1560), "коротко и по делу", font=font(FB, 54), fill=YEL, anchor="mm")
    return im


def letter_img(L):
    pw, ph = 900, 1180
    p = Image.new("RGB", (pw, ph), (252, 252, 248))
    d = ImageDraw.Draw(p)
    d.text((60, 60), L["sender"], font=font(FSB, 34), fill=(20, 20, 20))
    d.text((60, 105), "Musterstraße 1 · 12345 Musterstadt", font=font(FS, 22), fill=(90, 90, 90))
    d.text((pw - 60, 180), L.get("date", ""), font=font(FS, 24), fill=(40, 40, 40), anchor="ra")
    d.text((60, 240), L["subject"], font=font(FSB, 40), fill=(10, 10, 10))
    y = 320
    f = font(FS, 27)
    hl = [h.lower() for h in L.get("highlight", [])]
    for para in L["body"]:
        for ln in wrap(d, para, f, pw - 120):
            x = 60
            for w in ln.split():
                tw = d.textlength(w + " ", font=f)
                if any(h in w.lower() for h in hl):
                    d.rectangle([x - 3, y - 2, x + d.textlength(w, font=f) + 3, y + 34], fill=YEL)
                d.text((x, y), w, font=f, fill=(25, 25, 25))
                x += tw
            y += 40
        y += 18
        if y > ph - 120:
            break
    # MUSTER watermark
    wm = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wm)
    wd.text((pw // 2, ph // 2), "MUSTER", font=font(FB, 190), fill=(200, 30, 30, 60), anchor="mm")
    wm = wm.rotate(28, center=(pw // 2, ph // 2))
    p = Image.alpha_composite(p.convert("RGBA"), wm).convert("RGB")
    return p


def scene_letter(spec):
    im = brand(bg())
    p = letter_img(spec["letter"])
    sh = Image.new("RGBA", (p.width + 60, p.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([30, 30, p.width + 30, p.height + 30], fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    im.paste(sh, ((W - sh.width) // 2 + 10, 300), sh)
    im.paste(p, ((W - p.width) // 2, 320))
    d = ImageDraw.Draw(im)
    d.text((W // 2, 1600), "пример письма (не настоящее)", font=font(FR, 38), fill=(220, 228, 255), anchor="mm")
    return im


def scene_card(sc, n, total):
    im = brand(bg())
    d = ImageDraw.Draw(im)
    d.text((W - 80, 110), f"{n}/{total}", font=font(FB, 44), fill=(200, 215, 255), anchor="rm")
    f = font(FB, 64)
    n_lines = len(wrap(d, sc["text"], f, 860))
    top = 560
    bottom = top + 180 + 70 + int(n_lines * 64 * 1.3) + 60
    d.rounded_rectangle([60, top, W - 60, bottom], 48, fill=WHITE)
    d.rounded_rectangle([60, top, W - 60, top + 180], 48, fill=YEL)
    d.rectangle([60, top + 120, W - 60, top + 180], fill=YEL)
    d.text((W // 2, top + 90), sc["title"], font=font(FB, 70), fill=NAVY, anchor="mm")
    text_block(d, sc["text"], f, top + 250, maxw=860, fill=NAVY, gap=1.3)
    return im


def scene_cta():
    im = brand(bg())
    d = ImageDraw.Draw(im)
    text_block(d, "Пришло непонятное\nписьмо?", font(FB, 90), 430)
    d.rounded_rectangle([80, 820, W - 80, 1260], 48, fill=WHITE)
    text_block(d, "Сфотографируйте его\nи отправьте боту", font(FB, 56), 870, fill=NAVY)
    d.text((W // 2, 1150), "@pismo_plus_bot", font=font(FB, 76), fill=BLUE, anchor="mm")
    text_block(d, "объяснит на русском,\nукраинском и румынском\n2 письма в месяц — бесплатно", font(FB, 50), 1360, fill=YEL)
    return im


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", path]).strip())


def build(spec_path, outdir=None):
    spec = json.load(open(spec_path))
    out = outdir or os.path.join(HERE, "out", spec["id"])
    os.makedirs(out, exist_ok=True)
    scenes = [("hook", scene_hook(spec), spec.get("hook_say", spec["hook"].replace("\n", " ")))]
    scenes.append(("letter", scene_letter(spec), spec.get("letter_say", "Вот как оно выглядит. Главное — вот эти слова.")))
    for i, sc in enumerate(spec["scenes"], 1):
        scenes.append((f"s{i}", scene_card(sc, i, len(spec["scenes"])), sc["say"]))
    scenes.append(("cta", scene_cta(), spec.get("cta_say", "Не уверены, что у вас за письмо? Сфотографируйте его и отправьте боту Писмо плюс — он объяснит за минуту. Ссылка в профиле.")))
    parts = []
    for name, im, say in scenes:
        png = os.path.join(out, name + ".png")
        im.save(png)
        wav = os.path.join(out, name + ".wav")
        gtts.synth(say, VOICE, wav, rate=1.08)
        d = dur(wav) + 0.35
        mp4 = os.path.join(out, name + ".mp4")
        frames = int(d * 30)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-i", wav, "-filter_complex",
                        f"[0:v]scale=1188:-1,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps=30,format=yuv420p[v];[1:a]apad=pad_dur=0.35,aformat=channel_layouts=stereo:sample_rates=48000[a]",
                        "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-c:a", "aac", "-b:a", "160k", mp4], check=True)
        parts.append(mp4)
    lst = os.path.join(out, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    final = os.path.join(out, spec["id"] + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-af", "loudnorm=I=-15:TP=-1.5", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", final], check=True)
    print(final, round(dur(final), 1), "s")
    return final


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
