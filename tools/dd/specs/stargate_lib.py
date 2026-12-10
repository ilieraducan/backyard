"""Find a phrase on an OCR'd 200-dpi page and return a crop box around it (tesseract TSV)."""
import csv, re, os
from PIL import Image
HR = '/home/claude/dd/sg/hr'
_cache = {}

def _words(png):
    if png not in _cache:
        rows = list(csv.DictReader(open(png + '.tsv.tsv', encoding='utf-8', errors='ignore'), delimiter='\t', quoting=csv.QUOTE_NONE))
        ws = [r for r in rows if r.get('text') and r['text'].strip() and r['level'] == '5']
        _cache[png] = ws
    return _cache[png]

def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

def P(doc, n):
    for w in (3, 2, 1):
        p = f'{HR}/{doc}-{n:0{w}d}.png'
        if os.path.exists(p): return p
    raise FileNotFoundError(doc + str(n))

def find(doc, n, phrase, lines=(2, 3), aspect=2.3):
    png = P(doc, n); ws = _words(png); W, H = Image.open(png).size
    toks = [norm(t) for t in phrase.split() if norm(t)]
    k = min(4, len(toks)); key = toks[:k]
    seq = [norm(w['text']) for w in ws]
    best = None
    for i in range(len(seq)):
        sc = sum(1 for j in range(k) if i + j < len(seq) and seq[i + j] == key[j])
        if sc and (best is None or sc > best[0]): best = (sc, i)
    if not best or best[0] < max(2, k - 1):
        raise ValueError(f'not found: {doc}-{n}: {phrase}')
    i = best[1]; end = min(len(ws) - 1, i + len(toks) - 1)
    ys = [int(ws[j]['top']) for j in range(i, end + 1)] + [int(ws[j]['top']) + int(ws[j]['height']) for j in range(i, end + 1)]
    lh = max(28, int(ws[i]['height']) * 2)
    y0 = max(0, min(ys) - lines[0] * lh); y1 = min(H, max(ys) + lines[1] * lh)
    x0, x1 = int(W * 0.07), int(W * 0.93)
    # keep a wide-ish aspect so the text stays readable
    need = (x1 - x0) / aspect
    if y1 - y0 < need:
        c = (y0 + y1) / 2; y0 = max(0, int(c - need / 2)); y1 = min(H, int(c + need / 2))
    return {'img': png, 'box': [x0, y0, x1, y1]}

def page(doc, n):
    return {'img': P(doc, n)}

BANDS = {'top': (0.06, 0.38), 'mid': (0.33, 0.63), 'low': (0.58, 0.92), 'up': (0.06, 0.50), 'down': (0.46, 0.93)}
def band(doc, n, part):
    png = P(doc, n); W, H = Image.open(png).size; a, b = BANDS[part]
    return {'img': png, 'box': [int(W * 0.06), int(H * a), int(W * 0.94), int(H * b)]}

def box(doc, n, fx0, fy0, fx1, fy1):
    png = P(doc, n); W, H = Image.open(png).size
    return {'img': png, 'box': [int(W * fx0), int(H * fy0), int(W * fx1), int(H * fy1)]}

import glob
def F(doc, phrase, **kw):
    """search every page of doc"""
    pages = sorted(glob.glob(f'{HR}/{doc}-*.png'))
    for p in pages:
        n = int(re.search(r'-(\d+)\.png$', p).group(1))
        try:
            return find(doc, n, phrase, **kw)
        except ValueError:
            pass
    MISS.append(f'{doc}: {phrase}')
    return band(doc, 1, 'top')
MISS = []
