"""Pad 9:16 carousel slides to Instagram 4:5 (1536x1920) using each slide's own edge colour.
Usage: python3 tools/igpad.py tiktok/<id>-1.png tiktok/<id>-2.png ...  -> tiktok/<id>-N-ig.jpg"""
import sys
from PIL import Image
for p in sys.argv[1:]:
    im = Image.open(p).convert("RGB")
    w, h = im.size
    W = h * 4 // 5
    bg = im.getpixel((5, h // 2))
    out = Image.new("RGB", (W, h), bg)
    out.paste(im, ((W - w) // 2, 0))
    o = p.rsplit(".", 1)[0] + "-ig.jpg"
    out.save(o, quality=90)
    print(o)
