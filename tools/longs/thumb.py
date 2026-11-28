#!/usr/bin/env python3
"""Thumbnail 1280x720 from a film frame: python3 thumb.py src.mp4 seconds out.jpg "BIG LINE" "SMALL LINE" [year]"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

src, t, out, big, small = sys.argv[1:6]
year = sys.argv[6] if len(sys.argv) > 6 else ""
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", src, "-frames:v", "1", "/tmp/_thumb_frame.png"], check=True)
fr = Image.open("/tmp/_thumb_frame.png").convert("RGB")
W, H = 1280, 720
bg = fr.resize((W, int(fr.height * W / fr.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(18))
bg = ImageEnhance.Brightness(bg).enhance(0.45)
fg = fr.resize((int(fr.width * H / fr.height), H))
fg = ImageEnhance.Contrast(fg).enhance(1.25)
x = W - fg.width
bg.paste(fg, (x, 0))
d = ImageDraw.Draw(bg)
# dark gradient on the left for text
for i in range(W // 2 + 120):
    a = int(235 * max(0, 1 - i / (W / 2 + 120)))
    d.line([(i, 0), (i, H)], fill=(10, 8, 6), width=1) if a > 200 else None
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
for i in range(W // 2 + 160):
    od.line([(i, 0), (i, H)], fill=(8, 6, 4, int(230 * max(0, 1 - i / (W / 2 + 160)) ** 0.6)))
bg = Image.alpha_composite(bg.convert("RGBA"), ov)
d = ImageDraw.Draw(bg)
FA = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
import glob
fa = glob.glob("/usr/share/fonts/truetype/google-fonts/**/Anton-Regular.ttf", recursive=True)[0]
fp = glob.glob("/usr/share/fonts/truetype/google-fonts/**/Poppins-Bold.ttf", recursive=True)[0]
words = big.split("|")
y = 90
for i, line in enumerate(words):
    size = 118 if len(line) < 12 else 96
    f = ImageFont.truetype(fa, size)
    col = (255, 213, 0) if i == len(words) - 1 else (255, 255, 255)
    d.text((48, y), line, font=f, fill=col, stroke_width=6, stroke_fill=(0, 0, 0))
    y += size + 12
f2 = ImageFont.truetype(fp, 40)
d.text((52, y + 18), small, font=f2, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
if year:
    f3 = ImageFont.truetype(fa, 84)
    tw = d.textlength(year, font=f3)
    d.rounded_rectangle((W - tw - 70, 30, W - 30, 140), radius=14, fill=(200, 30, 30))
    d.text((W - tw - 50, 34), year, font=f3, fill=(255, 255, 255))
bg.convert("RGB").save(out, quality=92)
print(out)
