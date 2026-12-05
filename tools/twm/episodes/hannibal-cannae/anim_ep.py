"""Animations for 'Hannibal at Cannae, 216 BC'.  python3 anim_ep.py [name ...]  -> tools/twm/clips/<name>.mp4"""
import sys, math
sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *

CANNAE = (16.13, 41.30)

# ------------------------------------------------------------ maps
def clip_route():
    m = Map(-4, 19, 34.5, 47)
    stops = [((-0.98, 37.60), 'New Carthage', 'dot', 'r'), ((-0.27, 39.68), 'Saguntum · 219 BC', 'battle', 'r'),
             ((0.80, 40.80), 'Ebro', 'dot', 'r'), ((2.60, 42.45), 'Pyrenees', 'dot', 'r'), ((4.65, 43.95), 'Rhône', 'dot', 'l'),
             ((6.70, 45.20), 'Alps · autumn 218 BC', 'dot', 'l'), ((7.68, 45.07), None, None, 'r'),
             ((9.60, 45.00), 'Trebia · 218 BC', 'battle', 'r'), ((11.0, 44.0), None, None, 'r'),
             ((12.10, 43.17), 'Trasimene · 217 BC', 'battle', 'r'), ((14.3, 42.2), None, None, 'r'),
             (CANNAE, 'Cannae · 216 BC', 'battle', 'r')]
    def extra(d, t):
        p = m.xy(12.48, 41.89); dot(d, p, 10, (230, 230, 240)); label(d, p, 'ROME', 34, col=(255, 255, 255), anchor='rm', dx=-20)
        p = m.xy(10.2, 36.85); dot(d, p, 9, (200, 200, 210)); label(d, p, 'Carthage', 32, anchor='lm')
    route_clip('hc_route', m, stops, 26, "HANNIBAL'S MARCH", '218 – 216 BC', extra=extra)

def clip_aftermath():
    m = Map(6.5, 21, 33.5, 46)
    stops = [(CANNAE, 'Cannae · 216 BC', 'battle', 'r'), ((14.25, 41.08), 'Capua joins Hannibal', 'dot', 'l'),
             ((16.0, 40.0), None, None, 'r'), ((17.12, 39.08), 'Croton · leaves Italy 203 BC', 'dot', 'r'),
             ((13.5, 37.8), None, None, 'r'), ((9.40, 36.30), 'Zama · 202 BC', 'battle', 'l')]
    def extra(d, t):
        p = m.xy(12.48, 41.89); dot(d, p, 10, (230, 230, 240)); label(d, p, 'ROME — never taken', 32, anchor='rm', dx=-20)
        p = m.xy(10.2, 36.85); dot(d, p, 9, (200, 200, 210)); label(d, p, 'Carthage', 30, anchor='lm')
    route_clip('hc_aftermath', m, stops, 22, 'AFTER CANNAE', '216 – 202 BC', extra=extra, dashed=False)

# ------------------------------------------------------------ the battle
# Carthaginians (blue) at the top, Romans (red) at the bottom facing north. River Aufidus on the right.
C_INF = M_INF; C_CAV = M_CAV; C_AFR = (40, 70, 130); R_INF = P_INF; R_CAV = P_CAV
def river(d):
    pts = [(1730 + 30 * math.sin(y / 90), y) for y in range(0, 960, 10)]
    d.line(pts, fill=(60, 100, 140), width=60); d.line(pts, fill=(80, 125, 170), width=40)
    d.text((1790, 140), 'RIVER AUFIDUS', font=font(24), fill=(170, 200, 230), anchor='mm')

def cannae_state(adv=0, cav=0, ride=0, bend=0, turn=0, rear=0):
    def draw(d):
        river(d)
        # ---- Roman infantry: deep block, advances north as the crescent bends
        ry = 640 - 70 * ease(adv) - 155 * ease(bend)
        sq = 1 - 0.18 * ease(turn)  # compressed when surrounded
        cx = 960
        for r in range(5):
            for c in range(10):
                x = cx + (c - 5) * 62 * sq; y = ry + r * 46 * sq
                unit(d, x, y, 54, 38, R_INF)
        d.text((cx, ry + 46 * 5 * sq + 22), 'ROMAN INFANTRY · ~80,000', font=font(26), fill=IVORY, anchor='mm')
        # ---- Roman cavalry on the right (by the river) — destroyed by Hasdrubal
        k = ease(cav)
        for j in range(4):
            if k > 0.55 + j * 0.1: continue
            unit(d, 1390 + j * 66, 700 + 60 * k, 58, 40, R_CAV)
        if k < 0.8: d.text((1490, 790 + 60 * k), 'ROMAN CAVALRY · PAULLUS', font=font(22), fill=IVORY, anchor='mm')
        # ---- allied cavalry on the left — scattered at the end of the ride
        kr = ease(max(0, (ride - 0.55) / 0.45))
        for j in range(4):
            if kr > 0.3 + j * 0.15: continue
            unit(d, 360 + j * 66 - 60 * kr, 700 + 30 * kr, 58, 40, R_CAV)
        if kr < 0.8: d.text((460, 790), 'ALLIED CAVALRY · VARRO', font=font(22), fill=IVORY, anchor='mm')
        # ---- Gauls & Spaniards: crescent bulging toward the Romans, then bending back
        b = 95 - 230 * ease(bend)
        base = 330 + 40 * ease(adv)
        n = 9
        for j in range(n):
            u = (j - (n - 1) / 2) / ((n - 1) / 2)
            x = 960 + u * 360; y = base + b * (1 - u * u)
            unit(d, x - 27, y, 54, 40, C_INF)
        d.text((960, base - 50 + min(0, b)), 'GAULS & SPANIARDS', font=font(24), fill=IVORY, anchor='mm')
        d.text((960, base - 20 + min(0, b) - 60), 'HANNIBAL', font=font(28), fill=GOLD2, anchor='mm')
        # ---- African veterans on both ends: turn inward onto the Roman flanks
        kt = ease(turn)
        for side in (-1, 1):
            x0 = 960 + side * 390; y0 = 300
            x1 = 960 + side * (5 * 62 * sq + 90); y1 = ry + 40
            for r in range(3):
                for c in range(2):
                    x = lerp(x0 + (c - 1) * 56, x1 + side * r * 48, kt); y = lerp(y0 + r * 44, y1 + (c - 0.5) * 70 + 50, kt)
                    unit(d, x - 24, y, 48, 36, C_AFR, angle=90 * kt)
            d.text((lerp(x0, x1 + side * 80, kt), lerp(y0 - 30, y1 - 40, kt)), 'AFRICANS', font=font(24), fill=IVORY, anchor='mm')
        # ---- Hasdrubal's heavy cavalry (left of the Carthaginian line = screen right, by the river)
        hx, hy = 1580, 330
        hx, hy = lerp(hx, 1470, ease(cav)), lerp(hy, 640, ease(cav))
        # ride behind the Roman army to the far wing
        if ride > 0:
            kk = ease(ride)
            path = [(1470, 640), (1300, 930), (700, 930), (420, 760)]
            pp = partial_path(path, kk); hx, hy = pp[-1]
        if rear > 0:
            hx, hy = lerp(hx, 1130, ease(rear)), lerp(hy, ry + 46 * 5 * sq + 60, ease(rear))
        for j in range(4):
            unit(d, hx + (j - 2) * 62, hy, 56, 40, C_CAV)
        d.text((hx - 30, hy + 64), 'HASDRUBAL', font=font(26), fill=GOLD2, anchor='mm')
        # ---- Numidians (screen left)
        nx = 190; ny = lerp(340, 600, ease(min(1, cav * 1.2)))
        if rear > 0: nx, ny = lerp(nx, 640, ease(rear)), lerp(ny, ry + 46 * 5 * sq + 60, ease(rear))
        for j in range(4):
            unit(d, nx + j * 60, ny, 50, 34, C_CAV)
        d.text((nx + 110, ny + 62), 'NUMIDIANS', font=font(24), fill=IVORY, anchor='mm')
        # ---- encirclement ring
        if rear > 0.6:
            a = ease((rear - 0.6) / 0.4)
            w = 5 * 62 * sq + 240; hgt = 46 * 5 * sq / 2 + 190; cy = ry + 46 * 5 * sq / 2
            for e in range(3):
                d.ellipse((960 - w - e, cy - hgt - e, 960 + w + e, cy + hgt + e), outline=(240, 212, 150) if a > 0.5 else (160, 140, 100))
    return draw

def cannae_clip(name, dur, phases, caption, sub=None):
    base = field(); w = Writer(name); n = int(dur * FPS)
    for i in range(n):
        t = i / n; im = base.copy(); d = ImageDraw.Draw(im)
        cannae_state(**phases(t))(d)
        d.text((W - 60, 60), 'N', font=font(30), fill=IVORY, anchor='mm')
        unit(d, 60, 40, 30, 20, C_CAV); d.text((100, 50), 'Hannibal', font=serif(30), fill=IVORY, anchor='lm')
        unit(d, 60, 80, 30, 20, R_INF); d.text((100, 90), 'Rome', font=serif(30), fill=IVORY, anchor='lm')
        title_bar(d, caption, sub)
        fade = min(1, i / 10)
        if fade < 1: im = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), im, fade)
        w.add(im)
    w.close()

def clip_battle():
    cannae_clip('hc_b1_deploy', 16, lambda t: {}, 'THE BATTLE LINES', 'Hannibal above · Rome below · river on the right')
    cannae_clip('hc_b2_cavalry', 26, lambda t: dict(adv=ease(t), cav=ease(min(1, t / 0.45)), ride=ease(max(0, (t - 0.45) / 0.55))),
                'THE CAVALRY CLASH', 'Hasdrubal breaks the Roman horse — and rides behind the army')
    cannae_clip('hc_b3_bend', 15, lambda t: dict(adv=1, cav=1, ride=1, bend=ease(t)), 'THE CRESCENT BENDS', 'The Gauls give ground — the Romans push into the pocket')
    cannae_clip('hc_b4_trap', 16, lambda t: dict(adv=1, cav=1, ride=1, bend=1, turn=ease(min(1, t / 0.6)), rear=ease(max(0, (t - 0.3) / 0.7))),
                'THE TRAP CLOSES', 'Africans on the flanks · cavalry in the rear')

# ------------------------------------------------------------ meanwhile
def clip_globes():
    globe_clip('hc_globe_intro', (-20, 20), CANNAE, 9, 'Cannae', 'THE WORLD MEANWHILE', 'Summer, 216 BC', home=(*CANNAE, 'Cannae'))
    globe_clip('hc_globe_china', CANNAE, (108.7, 34.35), 12, 'Xianyang', '216 BC · CHINA', 'The First Emperor in danger', home=(*CANNAE, 'Cannae'))
    globe_clip('hc_globe_adriatic', (108.7, 34.35), (19.47, 40.72), 11, 'Apollonia', '216 BC · THE ADRIATIC', 'A king runs from ten ships', home=(*CANNAE, None))

def clip_cards():
    cards_clip('hc_oath', [('AGE NINE', 'an oath at his father’s altar'), ('NEVER A FRIEND OF ROME', 'as told by Polybius')], 10, 'HANNIBAL BARCA')
    cards_clip('hc_fabius', [('FABIUS MAXIMUS', 'dictator · 217 BC'), ('NO BIG BATTLE', 'shadow him · starve him · wait'),
                             ('CUNCTATOR', '“the Delayer”'), ('EIGHT LEGIONS', 'and as many allies · 216 BC')], 22.4, 'ROME CHANGES PLAN')
    cards_clip('hc_china', [('THE FIRST EMPEROR', 'Qin Shi Huang · united China in 221 BC'), ('ONE SCRIPT · ONE COIN', 'one set of weights and measures'),
                            ('NIGHT IN XIANYANG', 'in disguise, with four guards'), ('THE ORCHID POOL', 'bandits attack · the guards kill them'),
                            ('TWENTY DAYS', 'a manhunt around the capital'), ('1,600 COINS', 'for one measure of rice · Sima Qian, Shiji 6')], 24.4, 'MEANWHILE IN CHINA')
    cards_clip('hc_philip', [('PHILIP V OF MACEDON', 'watching Rome'), ('100 LIGHT WARSHIPS', 'sailing for Illyria'),
                             ('“ROMAN SHIPS!”', 'the king flees in disorder'), ('ONLY TEN SHIPS', 'Polybius, Histories 5.110'),
                             ('215 BC', 'an alliance with Hannibal')], 22.2, 'MEANWHILE ON THE ADRIATIC')
    cards_clip('hc_cost', [('ABOUT 70,000', 'Roman and allied dead · Polybius'), ('ABOUT 50,000', 'the figure in Livy'),
                           ('80 SENATORS', 'and former magistrates among the dead'), ('ABOUT 6,000', 'Hannibal’s losses')], 26.4, 'ONE DAY AT CANNAE')
    cards_clip('hc_rings', [('RINGS OF GOLD', 'poured out before Carthage’s council'), ('THREE PECKS?', 'some said more · Livy thought one'),
                            ('“YOU KNOW HOW TO WIN…”', '“…you do not know how to use it” · Maharbal, in Livy')], 19.4, 'AFTER THE BATTLE')
    cards_clip('hc_rome', [('NO RANSOM', 'for the captured soldiers'), ('8,000 SLAVES', 'bought by the state and armed'),
                           ('13 MORE YEARS', 'Hannibal in Italy · Rome never taken'), ('ZAMA · 202 BC', 'Scipio defeats Hannibal')], 23.7, 'ROME REFUSES TO LOSE')
    cards_clip('hc_legacy', [('THE PERFECT VICTORY', 'studied for two thousand years'), ('“CANNAE”', 'a study by Alfred von Schlieffen'),
                             ('HISTORY HAPPENS', 'all at once')], 12, 'THE WORLD MEANWHILE')

CL = dict(route=clip_route, aftermath=clip_aftermath, battle=clip_battle, globes=clip_globes, cards=clip_cards)
if __name__ == '__main__':
    for nm in (sys.argv[1:] or CL):
        CL[nm](); print('done', nm, flush=True)
