#!/usr/bin/env python3
"""New thumbnail style (user decision 2026-12-26): ONE big image + 2–3 huge words.
python3 thumb_ru2.py bg.jpg out.jpg "СЛОВО|*СЛОВО" [--right] [--stamp ТЕКСТ]
- 1–2 lines, 2–3 words total; lines starting with * are yellow.
- The face/object of bg must stay visible: text goes on the left third (or right with --right).
- No «СЕКРЕТНО» stamp unless --stamp is given (use it at most on 1 of 5 videos).
1280x720, Russo One (Cyrillic)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

R = '/root/.fonts/RussoOne-Regular.ttf'
args = sys.argv[1:]
right = '--right' in args
stamp = None
if '--stamp' in args:
    i = args.index('--stamp'); stamp = args[i + 1]; del args[i:i + 2]
args = [a for a in args if a != '--right']
src, out, lines = args[:3]
W, H = 1280, 720
im = Image.open(src).convert('RGB')
s = max(W / im.width, H / im.height)
bg = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
x0 = (bg.width - W) // 2; y0 = (bg.height - H) // 2
bg = bg.crop((x0, y0, x0 + W, y0 + H))
bg = ImageEnhance.Contrast(bg).enhance(1.25)
bg = ImageEnhance.Color(bg).enhance(1.1)
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for i in range(560):
    a = int(210 * max(0, 1 - i / 560) ** 1.2)
    x = W - 1 - i if right else i
    d.line([(x, 0), (x, H)], fill=(0, 0, 0, a))
bg = Image.alpha_composite(bg.convert('RGBA'), ov)
d = ImageDraw.Draw(bg)
L = [l for l in lines.split('|') if l][:2]
size = 170
y = (H - len(L) * size * 1.1) / 2
for ln in L:
    yel = ln.startswith('*'); ln = ln.lstrip('*')
    sz = size; f = ImageFont.truetype(R, sz)
    while f.getlength(ln) > 600 and sz > 70:
        sz -= 6; f = ImageFont.truetype(R, sz)
    x = W - 40 - f.getlength(ln) if right else 40
    d.text((x, y), ln, font=f, fill=(255, 214, 0) if yel else 'white', stroke_width=8, stroke_fill='black')
    y += sz * 1.1
if stamp:
    st = Image.new('RGBA', (420, 110), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rectangle((5, 5, 414, 104), outline=(220, 30, 30, 240), width=9)
    sd.text((210, 55), stamp, font=ImageFont.truetype(R, 64), fill=(220, 30, 30, 240), anchor='mm')
    st = st.rotate(-10, expand=True, resample=Image.BICUBIC)
    bg.paste(st, (40 if right else W - st.width - 40, H - st.height - 30), st)
bg.convert('RGB').save(out, quality=92)
print(out)
