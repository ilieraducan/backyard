#!/usr/bin/env python3
"""python3 thumb_ru.py bg.jpg out.jpg "WHITE LINE|WHITE LINE|*RED LINE|*RED LINE" "subline" [stamp_text]
Lines starting with * are red. 1280x720, Russo One + Oswald (Cyrillic)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
R = '/root/.fonts/RussoOne-Regular.ttf'; O = '/root/.fonts/Oswald.ttf'
src, out, lines, sub = sys.argv[1:5]; stamp = sys.argv[5] if len(sys.argv) > 5 else 'СЕКРЕТНО'
W, H = 1280, 720
im = Image.open(src).convert('RGB'); s = max(W / im.width, H / im.height)
bg = im.resize((int(im.width * s) + 1, int(im.height * s) + 1)).crop((0, 0, W, H))
bg = ImageEnhance.Brightness(bg).enhance(0.75)
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for i in range(720): d.line([(i, 0), (i, H)], fill=(5, 5, 10, int(235 * max(0, 1 - i / 720) ** 0.7)))
bg = Image.alpha_composite(bg.convert('RGBA'), ov); d = ImageDraw.Draw(bg)
L = lines.split('|'); size = 92 if len(L) <= 4 else 76; y = 60
for ln in L:
    red = ln.startswith('*'); ln = ln.lstrip('*')
    f = ImageFont.truetype(R, size)
    while f.getlength(ln) > 720 and size > 50: size -= 4; f = ImageFont.truetype(R, size)
    d.text((44, y), ln, font=f, fill=(235, 45, 45) if red else 'white', stroke_width=5, stroke_fill='black'); y += size + 13
f = ImageFont.truetype(O, 40)
try: f.set_variation_by_name('Bold')
except Exception: pass
d.text((48, y + 20), sub, font=f, fill='white', stroke_width=3, stroke_fill='black')
st = Image.new('RGBA', (520, 130), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
sd.rectangle((5, 5, 514, 124), outline=(210, 30, 30, 240), width=10)
sd.text((260, 65), stamp, font=ImageFont.truetype(R, 78), fill=(210, 30, 30, 240), anchor='mm')
st = st.rotate(-12, expand=True, resample=Image.BICUBIC); bg.paste(st, (W - st.width - 40, H - st.height - 40), st)
bg.convert('RGB').save(out, quality=92); print(out)
