"""Animated maps, battle diagrams and the 'Meanwhile' globe for The World Meanwhile.
python3 anim.py <clipname|all>   -> clips/<name>.mp4 (1920x1080, 25 fps)"""
import json, math, subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 25
SEA = (14, 24, 40); LAND = (58, 52, 42); COAST = (150, 125, 80); RIVER = (70, 110, 150)
GOLD = (212, 175, 95); GOLD2 = (240, 212, 150); IVORY = (236, 228, 210); RED = (190, 60, 50); BLUE = (70, 120, 200)
BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(f'{BASE}/clips', exist_ok=True)

def font(size, w=700, f='Cinzel'):
    ft = ImageFont.truetype(f'{BASE}/fonts/{f}.ttf', size)
    try: ft.set_variation_by_axes([w])
    except Exception: pass
    return ft
def serif(size): return ImageFont.truetype(f'{BASE}/fonts/CormorantGaramond.ttf', size)

def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)

class Writer:
    def __init__(self, name):
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                                   '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', f'{BASE}/clips/{name}.mp4'],
                                  stdin=subprocess.PIPE)
    def add(self, im): self.p.stdin.write(im.convert('RGB').tobytes())
    def close(self): self.p.stdin.close(); self.p.wait()

def geo(name):
    return json.load(open(f'{BASE}/geo/{name}.geojson'))['features']

def rings(geom):
    t = geom['type']; c = geom['coordinates']
    if t == 'Polygon': return [c[0]]
    if t == 'MultiPolygon': return [p[0] for p in c]
    if t == 'LineString': return [c]
    if t == 'MultiLineString': return c
    return []

# ---------------------------------------------------------------- flat region maps
class Map:
    def __init__(self, lon0, lon1, lat0, lat1):
        self.lon0, self.lon1, self.lat0, self.lat1 = lon0, lon1, lat0, lat1
        latc = math.radians((lat0 + lat1) / 2); self.k = math.cos(latc)
        sx = W / ((lon1 - lon0) * self.k); sy = H / (lat1 - lat0); self.s = max(sx, sy)
        self.cx = (lon0 + lon1) / 2; self.cy = (lat0 + lat1) / 2
    def xy(self, lon, lat):
        return (W / 2 + (lon - self.cx) * self.k * self.s, H / 2 - (lat - self.cy) * self.s)
    def base(self):
        im = Image.new('RGB', (W, H), SEA); d = ImageDraw.Draw(im)
        for f in geo('ne_50m_land'):
            for r in rings(f['geometry']):
                pts = [self.xy(x, y) for x, y in r]
                if all(p[0] < -200 or p[0] > W + 200 or p[1] < -200 or p[1] > H + 200 for p in pts[::10]): continue
                d.polygon(pts, fill=LAND, outline=COAST)
        for f in geo('ne_50m_lakes'):
            for r in rings(f['geometry']):
                d.polygon([self.xy(x, y) for x, y in r], fill=SEA)
        for f in geo('ne_50m_rivers_lake_centerlines'):
            for r in rings(f['geometry']):
                pts = [self.xy(x, y) for x, y in r]
                if len(pts) > 1: d.line(pts, fill=RIVER, width=2)
        # vignette
        v = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(v)
        dv.ellipse((-W * 0.15, -H * 0.3, W * 1.15, H * 1.3), fill=255)
        v = v.filter(ImageFilter.GaussianBlur(160))
        dark = Image.new('RGB', (W, H), (5, 8, 14))
        return Image.composite(im, dark, v)

def label(d, xy, text, size=34, col=IVORY, anchor='lm', dx=18, dy=0, f=None):
    f = f or font(size)
    x, y = xy[0] + dx, xy[1] + dy
    d.text((x + 2, y + 2), text, font=f, fill=(0, 0, 0), anchor=anchor)
    d.text((x, y), text, font=f, fill=col, anchor=anchor)

def dot(d, xy, r=8, col=GOLD2):
    d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), fill=col, outline=(0, 0, 0), width=2)

def swords(d, xy, s=16, col=RED):
    x, y = xy
    d.line((x - s, y - s, x + s, y + s), fill=col, width=6); d.line((x - s, y + s, x + s, y - s), fill=col, width=6)

def title_bar(d, text, sub=None):
    d.rectangle((0, H - 130, W, H), fill=(5, 8, 14))
    d.text((W / 2, H - 88), text, font=font(46), fill=GOLD2, anchor='mm')
    if sub: d.text((W / 2, H - 40), sub, font=serif(36), fill=GOLD, anchor='mm')

def partial_path(pts, frac):
    """points of a polyline up to fraction frac of its length"""
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(seg); goal = L * frac; out = [pts[0]]
    for i, s in enumerate(seg):
        if goal >= s: out.append(pts[i + 1]); goal -= s
        else:
            t = goal / s if s else 0; out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t)); break
    return out

def route_clip(name, m, stops, dur, title, sub=None, color=GOLD2, extra=None, dashed=False):
    base = m.base(); w = Writer(name); n = int(dur * FPS)
    pts = [m.xy(*s[0]) for s in stops]
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(seg)
    cum = [0]
    for s in seg: cum.append(cum[-1] + s)
    for i in range(n):
        t = i / n; frac = ease(min(1, t / 0.85))
        im = base.copy(); d = ImageDraw.Draw(im)
        if extra: extra(d, t)
        pp = partial_path(pts, frac)
        if len(pp) > 1:
            if dashed:
                for a, b in zip(pp[::2], pp[1::2]): d.line((a, b), fill=color, width=6)
            else:
                d.line(pp, fill=(0, 0, 0), width=11, joint='curve'); d.line(pp, fill=color, width=6, joint='curve')
        for k, (ll, lab, kind, side) in enumerate(stops):
            if cum[k] <= frac * L + 1:
                p = pts[k]
                if kind == 'battle': swords(d, p)
                elif kind: dot(d, p)
                if lab:
                    dx, anc = (22, 'lm') if side == 'r' else (-22, 'rm')
                    label(d, p, lab, 32, anchor=anc, dx=dx)
        if len(pp) > 1:
            hx, hy = pp[-1]; d.ellipse((hx - 12, hy - 12, hx + 12, hy + 12), fill=color, outline=(0, 0, 0), width=3)
        title_bar(d, title, sub)
        fade = min(1, i / 12)
        if fade < 1: im = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), im, fade)
        w.add(im)
    w.close()

def clip_route():
    m = Map(18, 50, 25.5, 44.5)
    stops = [((22.52, 40.76), 'Pella', 'dot', 'l'), ((27.2, 40.25), 'Granicus · 334 BC', 'battle', 'r'),
             ((36.2, 36.85), 'Issus · 333 BC', 'battle', 'r'), ((35.2, 33.27), 'Tyre · 332 BC', 'battle', 'l'), ((34.45, 31.5), 'Gaza', 'dot', 'l'),
             ((31.25, 29.85), 'Memphis', 'dot', 'l'), ((29.92, 31.2), 'Alexandria · 331 BC', 'dot', 'l'), ((34.6, 31.9), None, None, 'r'), ((36.6, 34.7), None, None, 'r'),
             ((38.2, 36.05), 'Euphrates', 'dot', 'l'), ((42.6, 37.0), 'Tigris', 'dot', 'l'), ((43.55, 36.45), 'Gaugamela · 331 BC', 'battle', 'r')]
    route_clip('route', m, stops, 26, "ALEXANDER'S MARCH", '334 – 331 BC')

def clip_aftermath():
    m = Map(38, 70, 24.5, 41.5)
    stops = [((43.55, 36.45), 'Gaugamela', 'battle', 'r'), ((44.42, 32.54), 'Babylon', 'dot', 'l'), ((48.25, 32.19), 'Susa', 'dot', 'r'), ((52.89, 29.93), 'Persepolis', 'dot', 'r')]
    dar = [m.xy(*p) for p in [(43.55, 36.45), (44.0, 36.19), (48.5, 34.8), (54.3, 36.1), (56.5, 36.4)]]
    def extra(d, t):
        if t > 0.15:
            pp = partial_path(dar, ease((t - 0.15) / 0.7))
            for a, b in zip(pp[::2], pp[1::2]): d.line((a, b), fill=(200, 200, 210), width=4)
            label(d, m.xy(48.5, 34.8), 'Ecbatana', 28, col=(200, 200, 210), dy=-26, dx=0, anchor='mm')
            if t > 0.8: swords(d, dar[-1], col=(200, 200, 210)); label(d, dar[-1], 'Darius murdered · 330 BC', 28, col=(220, 220, 230), dy=-34, dx=0, anchor='mm')
    route_clip('aftermath', m, stops, 22, 'THE END OF AN EMPIRE', 'Gold: Alexander  ·  Silver: Darius in flight', extra=extra)

def clip_capitals():
    m = Map(15, 75, 18, 46); base = m.base(); w = Writer('capitals'); n = 18 * FPS
    caps = [((44.42, 32.54), 'Babylon'), ((48.25, 32.19), 'Susa'), ((52.89, 29.93), 'Persepolis'), ((48.5, 34.8), 'Ecbatana'), ((66.9, 36.75), 'Bactra'), ((31.25, 29.85), 'Memphis'), ((27.3, 38.5), 'Sardis')]
    mac = (22.52, 40.76)
    for i in range(n):
        t = i / n; im = base.copy(); d = ImageDraw.Draw(im)
        for k, (p, lab) in enumerate(caps):
            if t > 0.08 + k * 0.08:
                xy = m.xy(*p); pulse = 10 + 4 * math.sin(i / 4 + k)
                dot(d, xy, int(pulse), GOLD2); label(d, xy, lab, 30)
        if t > 0.7:
            xy = m.xy(*mac); dot(d, xy, 9, BLUE); label(d, xy, 'Macedon', 32, col=(170, 200, 255))
        title_bar(d, 'THE PERSIAN EMPIRE', 'From Egypt to Central Asia — the largest empire the world had yet seen')
        fade = min(1, i / 12)
        if fade < 1: im = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), im, fade)
        w.add(im)
    w.close()

# ---------------------------------------------------------------- eclipse
def clip_eclipse():
    w = Writer('eclipse'); n = 12 * FPS; rng = np.random.default_rng(3)
    stars = [(rng.integers(0, W), rng.integers(0, H - 140), rng.integers(1, 3)) for _ in range(260)]
    for i in range(n):
        t = i / n; im = Image.new('RGB', (W, H), (4, 6, 12)); d = ImageDraw.Draw(im)
        for x, y, r in stars: d.ellipse((x, y, x + r, y + r), fill=(200, 200, 210))
        cx, cy, R = W / 2, H / 2 - 60, 230; k = ease(min(1, t / 0.7))
        moon = (int(232 - 95 * k), int(226 - 165 * k), int(210 - 175 * k))
        glow = Image.new('RGB', (W, H), (0, 0, 0)); dg = ImageDraw.Draw(glow)
        dg.ellipse((cx - R - 60, cy - R - 60, cx + R + 60, cy + R + 60), fill=tuple(int(c * 0.35) for c in moon))
        glow = glow.filter(ImageFilter.GaussianBlur(50)); im = Image.fromarray(np.clip(np.array(im, int) + np.array(glow, int), 0, 255).astype('uint8')); d = ImageDraw.Draw(im)
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=moon)
        # earth shadow sweeping across
        sx = cx + R * 2.4 - k * R * 2.4
        sh = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sh); ds.ellipse((sx - R * 1.3, cy - R * 1.3, sx + R * 1.3, cy + R * 1.3), fill=int(120 * (1 - k * 0.4)))
        sh = sh.filter(ImageFilter.GaussianBlur(40)); mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).ellipse((cx - R, cy - R, cx + R, cy + R), fill=255)
        from PIL import ImageChops
        sh = ImageChops.multiply(sh, mask); im = Image.composite(Image.new('RGB', (W, H), (20, 6, 4)), im, sh)
        d = ImageDraw.Draw(im); title_bar(d, '20 – 21 SEPTEMBER 331 BC', 'A near-total lunar eclipse, eleven days before the battle')
        fade = min(1, i / 12)
        if fade < 1: im = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), im, fade)
        w.add(im)
    w.close()

# ---------------------------------------------------------------- battle diagrams
FIELD = (52, 46, 34); GRID = (64, 57, 43)
def field():
    im = Image.new('RGB', (W, H), FIELD); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(1)
    for _ in range(900):
        x, y = rng.integers(0, W), rng.integers(0, H); d.point((x, y), fill=(70, 62, 47))
    for x in range(0, W, 120): d.line((x, 0, x, H), fill=GRID, width=1)
    for y in range(0, H, 120): d.line((0, y, W, y), fill=GRID, width=1)
    return im

def unit(d, x, y, w, h, col, txt=None, size=22, angle=0):
    if angle:
        cx, cy = x + w / 2, y + h / 2; a = math.radians(angle)
        pts = [(cx + px * math.cos(a) - py * math.sin(a), cy + px * math.sin(a) + py * math.cos(a)) for px, py in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]]
        d.polygon(pts, fill=col, outline=(0, 0, 0))
    else:
        d.rectangle((x, y, x + w, y + h), fill=col, outline=(0, 0, 0), width=2)
    if txt: d.text((x + w / 2, y + h / 2), txt, font=font(size), fill=(255, 255, 255), anchor='mm')

P_INF = (150, 50, 45); P_CAV = (205, 90, 60); M_INF = (50, 90, 170); M_CAV = (90, 150, 230)

def lerp(a, b, t): return a + (b - a) * t

def battle_state(t_move=0, t_gap=0, t_wedge=0, t_flee=0, t_left=0):
    """returns drawing function for the battlefield at given phase values (0..1)"""
    def draw(d):
        # ---- Persian line (top). screen-left = Persian right (Mazaeus), screen-right = Persian left (Bessus)
        shift = 150 * t_move  # Bessus cavalry follows Alexander to the right
        for k in range(5):  # Mazaeus cavalry
            ox = 40 * t_left * (1 if k < 3 else 0)
            unit(d, 120 + k * 72 + ox, 260 + 120 * t_left * (k % 2), 62, 46, P_CAV)
        label_xy = (300, 220); d.text(label_xy, 'MAZAEUS', font=font(26), fill=IVORY, anchor='mm')
        for k in range(6):  # infantry left-center
            unit(d, 500 + k * 58, 260, 50, 46, P_INF)
        # Darius centre
        dy = -420 * ease(t_flee)
        for k in range(4):
            unit(d, 860 + k * 50, 255 + (dy if k in (1, 2) else 0) * (0.5 if k in (0, 3) else 1), 44, 52, (120, 30, 30) if k in (1, 2) else P_INF)
        if t_flee < 0.95:
            d.text((960, 225 + dy), 'DARIUS', font=font(28), fill=GOLD2, anchor='mm')
        # right-centre infantry thins as cavalry leaves
        for k in range(4):
            gx = 1070 + k * 58 + 60 * t_gap * (k >= 2)
            unit(d, gx, 260 - 30 * t_wedge * (k < 2), 50, 46, P_INF)
        for k in range(5):  # Bessus cavalry
            unit(d, 1330 + k * 72 + shift, 260 + 30 * math.sin(k + t_move * 3) * t_move, 62, 46, P_CAV)
        d.text((1480 + shift, 220), 'BESSUS', font=font(26), fill=IVORY, anchor='mm')
        # ---- Macedonian line (bottom); Alexander at screen right
        ax = 250 * t_move
        # Parmenion left wing, angled back, pushed in t_left
        for k in range(3):
            unit(d, 470 + k * 66 - 30 * t_left, 790 + k * -18 + 60 * t_left, 58, 42, M_CAV, angle=-12)
        d.text((520, 880 + 60 * t_left), 'PARMENION', font=font(26), fill=IVORY, anchor='mm')
        for k in range(7):  # phalanx
            unit(d, 690 + k * 62 + 40 * t_move * (k > 3), 740 - 140 * ease(t_wedge) * (k > 3), 56, 42, M_INF)
        d.text((900, 820), 'PHALANX', font=font(24), fill=IVORY, anchor='mm')
        for k in range(7):  # second line
            unit(d, 700 + k * 62, 900, 52, 30, (40, 70, 130))
        # Companions / Alexander: move right, then wedge up into gap, then swing left
        bx = 1150 + ax; by = 770
        tx = lerp(bx, 1180, ease(t_wedge)); ty = lerp(by, 330, ease(t_wedge))
        tx = lerp(tx, 700, ease(t_left)); ty = lerp(ty, 520, ease(t_left))
        if t_wedge > 0.05:
            sz = 1
            for r in range(4):
                for c in range(r + 1):
                    unit(d, tx + (c - r / 2) * 52, ty + r * 40, 46, 34, M_CAV)
        else:
            for k in range(4): unit(d, bx + k * 56, by + k * 16, 50, 40, M_CAV, angle=12)
        d.text((tx + 60 if t_wedge > 0.05 else bx + 110, (ty + 190) if t_wedge > 0.05 else by + 110), 'ALEXANDER', font=font(28), fill=GOLD2, anchor='mm')
        # camp
        d.rectangle((200, 960, 360, 1040), outline=IVORY, width=3); d.text((280, 1000), 'CAMP', font=font(22), fill=IVORY, anchor='mm')
    return draw

def battle_clip(name, dur, phases, caption, sub=None, extra=None):
    base = field(); w = Writer(name); n = int(dur * FPS)
    for i in range(n):
        t = i / n; im = base.copy(); d = ImageDraw.Draw(im)
        battle_state(**phases(t))(d)
        if extra: extra(d, t)
        # compass / legend
        d.text((W - 60, 60), 'N', font=font(30), fill=IVORY, anchor='mm')
        unit(d, 60, 40, 30, 20, P_CAV); d.text((100, 50), 'Persian', font=serif(30), fill=IVORY, anchor='lm')
        unit(d, 60, 80, 30, 20, M_CAV); d.text((100, 90), 'Macedonian', font=serif(30), fill=IVORY, anchor='lm')
        title_bar(d, caption, sub)
        fade = min(1, i / 10)
        if fade < 1: im = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), im, fade)
        w.add(im)
    w.close()

def chariots(d, t):
    if 0.15 < t < 0.85:
        k = ease((t - 0.15) / 0.55)
        for j in range(9):
            x = 640 + j * 70; y = lerp(340, 690, k)
            if k > 0.9 and j % 3: continue
            d.polygon([(x, y), (x - 14, y - 26), (x + 14, y - 26)], fill=(230, 200, 120), outline=(0, 0, 0))
        if t > 0.2: d.text((960, 470), 'SCYTHED CHARIOTS', font=font(30), fill=GOLD2, anchor='mm')

def raid(d, t):
    if t > 0.2:
        k = ease(min(1, (t - 0.2) / 0.4)); back = ease(max(0, (t - 0.7) / 0.3))
        for j in range(4):
            x = lerp(360 + j * 40, 230 + j * 30, k); y = lerp(330, 930, k) + 300 * back * 0 - 500 * back
            unit(d, x, y, 40, 30, P_CAV)
        if 0.35 < t < 0.75: d.text((560, 1010), 'LOOTING THE CAMP', font=font(26), fill=(255, 140, 120), anchor='lm')

def clip_battles():
    battle_clip('b1_deploy', 14, lambda t: {}, 'THE BATTLE LINES', 'Persians above, Macedonians below · Darius in the centre')
    battle_clip('b2_right', 16, lambda t: dict(t_move=ease(t), t_gap=ease(max(0, t - 0.4) / 0.6)), 'ALEXANDER MOVES RIGHT', 'Persian cavalry follows — and the centre grows thin')
    battle_clip('b3_chariots', 12, lambda t: dict(t_move=1, t_gap=1), 'THE CHARIOT CHARGE', 'Javelins, archers — and an open lane', extra=chariots)
    battle_clip('b4_wedge', 15, lambda t: dict(t_move=1, t_gap=1, t_wedge=ease(t / 0.7), t_flee=ease(max(0, t - 0.55) / 0.45)), 'THE WEDGE', 'Alexander charges the gap — Darius flees')
    battle_clip('b5_left', 16, lambda t: dict(t_move=1, t_gap=1, t_wedge=1, t_flee=1, t_left=ease(t)), 'TROUBLE ON THE LEFT', 'Parmenion under pressure · Alexander turns back', extra=raid)

# ---------------------------------------------------------------- the 'Meanwhile' globe
_mask = None
def landmask():
    global _mask
    if _mask is None:
        mw, mh = 4096, 2048; im = Image.new('L', (mw, mh), 0); d = ImageDraw.Draw(im)
        for f in geo('ne_50m_land'):
            for r in rings(f['geometry']):
                d.polygon([((x + 180) / 360 * mw, (90 - y) / 180 * mh) for x, y in r], fill=255)
        _mask = np.array(im) > 0
    return _mask

def globe_frame(lon0, lat0, R=420, cx=W / 2, cy=H / 2 - 40, marks=()):
    mask = landmask(); mh, mw = mask.shape
    ys, xs = np.mgrid[0:H, 0:W]; X = (xs - cx) / R; Y = -(ys - cy) / R; rho2 = X * X + Y * Y; inside = rho2 <= 1
    Z = np.sqrt(np.clip(1 - rho2, 0, 1)); la0, lo0 = math.radians(lat0), math.radians(lon0)
    lat = np.arcsin(np.clip(Z * math.sin(la0) + Y * math.cos(la0), -1, 1))
    lon = lo0 + np.arctan2(X, Z * math.cos(la0) - Y * math.sin(la0))
    u = ((np.degrees(lon) + 180) % 360 / 360 * mw).astype(int) % mw; v = ((90 - np.degrees(lat)) / 180 * mh).astype(int).clip(0, mh - 1)
    land = mask[v, u]
    img = np.zeros((H, W, 3), np.uint8); img[:] = (5, 8, 14)
    shade = (0.55 + 0.45 * Z)[..., None]
    sea = np.array((22, 44, 78)); lnd = np.array((176, 146, 92))
    col = np.where(land[..., None], lnd, sea) * shade
    img[inside] = col[inside].astype(np.uint8)
    # graticule
    glat = np.degrees(lat); glon = np.degrees(lon) % 360
    grid = inside & ((np.abs(glat % 15) < 0.25) | (np.abs(glon % 15) < 0.25 * 1 / np.maximum(np.cos(lat), 0.2)))
    img[grid] = (img[grid] * 0.6 + np.array(GOLD) * 0.4).astype(np.uint8)
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=GOLD, width=4)
    for (mlon, mlat, txt, col, r) in marks:
        a, b = math.radians(mlat), math.radians(mlon - lon0)
        x = math.cos(a) * math.sin(b); y = math.cos(la0) * math.sin(a) - math.sin(la0) * math.cos(a) * math.cos(b)
        z = math.sin(la0) * math.sin(a) + math.cos(la0) * math.cos(a) * math.cos(b)
        if z > 0:
            px, py = cx + x * R, cy - y * R
            d.ellipse((px - r, py - r, px + r, py + r), fill=col, outline=(0, 0, 0), width=3)
            if txt: label(d, (px, py), txt, 34, col=IVORY) if col != RED else label(d, (px, py), txt, 34, col=IVORY, anchor='rm', dx=-18)
    return im

def globe_clip(name, frm, to, dur, place, big, small, home=(43.55, 36.45, 'Gaugamela')):
    w = Writer(name); n = int(dur * FPS)
    for i in range(n):
        t = i / n; k = ease(min(1, t / 0.55))
        lon = lerp(frm[0], to[0], k); lat = lerp(frm[1], to[1], k)
        pulse = 10 + 5 * math.sin(i / 3)
        marks = [] if place == home[2] else [(home[0], home[1], home[2], (200, 200, 210), 8)]
        if t > 0.5: marks.append((to[0], to[1], place, RED, pulse))
        im = globe_frame(lon, lat, marks=marks); d = ImageDraw.Draw(im)
        d.text((W / 2, 70), 'MEANWHILE…', font=font(64), fill=GOLD2, anchor='mm')
        if t > 0.55:
            a = int(255 * min(1, (t - 0.55) / 0.15))
            title_bar(d, big, small)
        fade = min(1, i / 10)
        if fade < 1: im = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), im, fade)
        w.add(im)
    w.close()

def clip_globes():
    globe_clip('globe_rome', (44, 33), (12.5, 41.9), 12, 'Rome', '331 BC · ROME', 'A city of 170 accused poisoners')
    globe_clip('globe_sparta', (12.5, 41.9), (22.4, 37.0), 10, 'Megalopolis', '331–330 BC · GREECE', "Sparta's revolt behind Alexander's back")
    globe_clip('globe_intro', (-20, 20), (44, 34), 10, 'Gaugamela', 'THE WORLD MEANWHILE', 'Let’s spin the globe')

CLIPS = dict(route=clip_route, aftermath=clip_aftermath, capitals=clip_capitals, eclipse=clip_eclipse, battles=clip_battles, globes=clip_globes)
if __name__ == '__main__':
    for nm in (CLIPS if sys.argv[1] == 'all' else sys.argv[1:]):
        CLIPS[nm](); print('done', nm, flush=True)

# ---- generic helpers for new episodes (import anim; call these) ----
def cards_clip(name, beats, dur, header):
    """Typographic beats on dark background. beats=[(BIG, small), ...]; last beat holds (no fade-out)."""
    w = Writer(name); n = int(dur * FPS); per = n / len(beats)
    for i in range(n):
        k = int(i // per); tl = (i - k * per) / per
        im = Image.new('RGB', (W, H), (16, 12, 10)); d = ImageDraw.Draw(im)
        d.rectangle((160, 180, W - 160, H - 180), outline=(120, 95, 55), width=3)
        d.rectangle((176, 196, W - 176, H - 196), outline=(70, 55, 35), width=1)
        a = min(1, tl / 0.15) if k == len(beats) - 1 else min(1, tl / 0.15, (1 - tl) / 0.12)
        big, small = beats[k]
        g = tuple(int(c * a + 16 * (1 - a)) for c in (232, 196, 120)); s = tuple(int(c * a + 16 * (1 - a)) for c in (220, 210, 190))
        dy = int(20 * (1 - ease(tl / 0.2)))
        d.text((W / 2, H / 2 - 50 + dy), big, font=font(96 if len(big) < 26 else 72), fill=g, anchor='mm')
        d.text((W / 2, H / 2 + 70 + dy), small, font=serif(52), fill=s, anchor='mm')
        d.text((W / 2, 230), header, font=font(34), fill=(120, 95, 55), anchor='mm')
        w.add(im)
    w.close()
