import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
PARIS = (2.335, 48.862, 'Paris')
STONE = (46, 40, 34); STREET = (92, 80, 62); BLD = (70, 60, 48)

# schematic (not to scale) plan of the route: Tuileries -> Place du Carrousel -> rue Saint-Nicaise -> rue Saint-Honore -> Opera
ROUTE = [(1040, 830), (1040, 640), (900, 560), (760, 430), (700, 300), (700, 150)]
CART = (790, 470)

def street_base():
    im = Image.new('RGB', (W, H), (20, 17, 14)); d = ImageDraw.Draw(im)
    # blocks of houses
    for x0, y0, x1, y1 in [(300, 120, 640, 330), (300, 360, 640, 520), (760, 120, 1180, 380), (440, 560, 860, 640), (1110, 420, 1500, 560)]:
        d.rectangle((x0, y0, x1, y1), fill=BLD, outline=(110, 92, 64), width=2)
    # Tuileries palace + Louvre
    d.rectangle((860, 860, 1620, 960), fill=(88, 74, 52), outline=GOLD, width=3)
    label(d, (1240, 910), 'TUILERIES PALACE', 34, col=GOLD2, anchor='mm', dx=0)
    d.rectangle((1180, 600, 1560, 800), outline=(110, 92, 64), width=2)
    label(d, (1370, 700), 'Place du Carrousel', 30, col=IVORY, anchor='mm', dx=0, f=serif(40))
    # streets
    d.line(ROUTE, fill=STREET, width=46, joint='curve')
    label(d, (1075, 640), 'rue Saint-Nicaise', 30, anchor='lm', dx=20, f=serif(40))
    d.line([(200, 300), (1700, 300)], fill=STREET, width=40)
    label(d, (1000, 300), 'rue Saint-Honoré', 30, anchor='mm', dx=0, f=serif(38))
    label(d, (700, 110), 'TO THE OPERA', 30, col=GOLD2, anchor='mm', dx=0)
    return im

def carriage(d, p, col, txt=None):
    x, y = p; d.rounded_rectangle((x - 26, y - 18, x + 26, y + 18), 6, fill=col, outline=(0, 0, 0), width=3)
    if txt: label(d, p, txt, 26, anchor='lm', dx=36)

def burst(d, p, r, a):
    for k, col in enumerate([(255, 240, 180), (255, 170, 60), (200, 70, 30)]):
        rr = r * (1 - k * 0.25)
        d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), outline=col, width=int(10 * a) + 2)
    for i in range(16):
        ang = i * math.pi / 8; d.line((p[0] + math.cos(ang) * r * 0.3, p[1] + math.sin(ang) * r * 0.3, p[0] + math.cos(ang) * r, p[1] + math.sin(ang) * r), fill=(255, 200, 90), width=4)

def plan_clip(name, dur, t0, t1, boom, title, sub):
    """t0..t1: share of the route the lead carriage travels; boom: fraction of clip at which the barrel explodes (or None)"""
    base = street_base(); w = Writer(name); n = int(dur * FPS)
    for i in range(n):
        t = i / n; im = base.copy(); d = ImageDraw.Draw(im)
        if not (boom is not None and t > boom):
            d.rectangle((CART[0] - 22, CART[1] - 14, CART[0] + 22, CART[1] + 14), fill=(120, 80, 40), outline=(0, 0, 0), width=2)
            d.ellipse((CART[0] - 14, CART[1] - 30, CART[0] + 14, CART[1] - 4), fill=(90, 60, 30), outline=(0, 0, 0), width=2)
            label(d, CART, 'THE CART', 26, col=RED, anchor='rm', dx=-34)
        f = lerp(t0, t1, ease(t))
        pp = partial_path(ROUTE, f); carriage(d, pp[-1], GOLD2, 'NAPOLEON')
        f2 = max(0, f - 0.33)
        if boom is not None and t > boom: f2 = min(f2, 0.18)
        if f2 > 0: carriage(d, partial_path(ROUTE, f2)[-1], (170, 170, 190), 'JOSEPHINE')
        if boom is not None and t > boom:
            a = 1 - min(1, (t - boom) / (1 - boom)); burst(d, CART, 50 + 170 * (1 - a), max(0.2, a))
        title_bar(d, title, sub)
        fade = min(1, i / 12)
        if fade < 1: im = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), im, fade)
        w.add(im)
    w.close()

def clips():
    plan_clip('nap_plan_trap', 9, 0.0, 0.0, None, 'THE TRAP', 'Christmas Eve 1800 · plan not to scale')
    plan_clip('nap_plan_pass', 9, 0.0, 0.45, None, 'EIGHT O\'CLOCK', 'the carriage races toward the cart')
    plan_clip('nap_plan_boom', 9, 0.62, 1.0, 0.4, 'THE EXPLOSION', 'seconds too late')
    m = Map(-8, 8, 43.5, 52.5)
    route_clip('nap_route_chouans', m, [((-2.76, 47.66), 'Brittany', 'dot', 'l'), ((2.35, 48.86), 'Paris', 'dot', 'r')], 8,
               'THE MEN FROM BRITTANY', "Cadoudal's Chouans head for Paris")
    globe_clip('nap_globe_intro', PARIS[:2], PARIS[:2], 5, 'Paris', 'DECEMBER 1800', 'Paris, France', home=PARIS)
    globe_clip('nap_globe_dc', PARIS[:2], (-77.04, 38.90), 7, 'Washington', 'MEANWHILE IN AMERICA', 'November 1800 · a new capital, a new house', home=PARIS)
    globe_clip('nap_globe_japan', (-77.04, 38.90), (141.0, 42.5), 7, 'Ezo', 'MEANWHILE IN JAPAN', '1800 · Ino Tadataka starts measuring Japan', home=PARIS)
    cards_clip('nap_cards_plot', [('DEC 17', 'a cart and an old mare are bought'), ('1 BARREL', 'gunpowder, bullets, iron hoops'), ('12 SOUS', 'paid to a girl to hold the horse')], 9, 'THE INFERNAL MACHINE')
    cards_clip('nap_cards_toll', [('~15 HOUSES', 'badly damaged (Le Moniteur)'), ('5 DEAD', 'in the first official report'), ('UNCERTAIN', 'later counts are much higher')], 9, 'RUE SAINT-NICAISE')
    cards_clip('nap_cards_dc', [('NOV 1, 1800', 'Adams moves into the President\'s House'), ('LAUNDRY', 'hung in the unfinished great hall'), ('A TIE', 'Jefferson and Burr deadlocked')], 9, 'MEANWHILE · WASHINGTON')
    cards_clip('nap_cards_ino', [('AGE 55', 'a retired merchant sets out for Ezo'), ('3,000+ KM', 'measured on the first journey'), ('17 YEARS', 'to map all of Japan')], 9, 'MEANWHILE · JAPAN')
    cards_clip('nap_cards_after', [('JAN 1801', '130 Jacobins proscribed without trial'), ('APR 20, 1801', 'Carbon and Saint-Régeant guillotined'), ('DEC 2, 1804', 'Napoleon crowns himself Emperor')], 10, 'AFTER THE BOMB')
    cards_clip('nap_cards_horse', [('THE MARE', 'what was left of her was examined'), ('THE SHOES', 'a blacksmith knew his work'), ('THE BUYER', 'the grain dealer names Carbon')], 9, 'FOUCHÉ\'S DETECTIVES')
if __name__ == '__main__':
    import sys as _s
    if len(_s.argv) > 1: [globals()[x]() for x in _s.argv[1:]]
    else: clips()
