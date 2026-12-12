import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
WRECK = (-72.15, 19.78, 'Cap-Haïtien')
def route():
    m = Map(-80.5, -67.5, 17.0, 26.0)
    stops = [((-74.5, 24.05), 'San Salvador · 12 Oct', 'dot', 'r'), ((-75.9, 21.4), 'Cuba', 'dot', 'l'), ((-73.4, 19.85), 'Hispaniola · 6 Dec', 'dot', 'l'),
             ((-72.15, 19.78), 'Santa María wrecked · 25 Dec', 'battle', 'r')]
    route_clip('col_route', m, stops, 8, 'CHRISTMAS EVE 1492', "Columbus's flagship on the coast of Hispaniola")
def globe():
    globe_clip('col_globe_nbg', (-72.15, 19.78), (11.08, 49.45), 9, 'Nuremberg', '1492 · NUREMBERG', 'A globe with no America', home=WRECK)

def vcard(name, big, small, header, dur=6):
    import anim
    anim.W, anim.H = 1080, 1920
    try:
        w = Writer(name); n = int(dur * FPS)
        for i in range(n):
            tl = i / n; a = min(1, tl / 0.12)
            im = Image.new('RGB', (1080, 1920), (16, 12, 10)); d = ImageDraw.Draw(im)
            d.rectangle((70, 520, 1010, 1300), outline=(120, 95, 55), width=3); d.rectangle((86, 536, 994, 1284), outline=(70, 55, 35), width=1)
            g = tuple(int(c * a + 16 * (1 - a)) for c in (232, 196, 120)); s = tuple(int(c * a + 16 * (1 - a)) for c in (220, 210, 190))
            y = 860 + int(20 * (1 - ease(tl / 0.2)))
            for line in big.split('|'):
                d.text((540, y), line, font=font(104 if len(line) < 14 else 80), fill=g, anchor='mm'); y += 120
            y += 10
            for line in small.split('|'):
                d.text((540, y), line, font=serif(58), fill=s, anchor='mm'); y += 70
            d.text((540, 600), header, font=font(38), fill=(140, 110, 65), anchor='mm')
            w.add(im)
        w.close()
    finally:
        anim.W, anim.H = 1920, 1080
def vcards():
    vcard('col_v_midnight', 'MIDNIGHT', "a ship's boy|at the tiller", 'CHRISTMAS EVE 1492')
    vcard('col_v_navidad', 'LA NAVIDAD', 'a fort built|from a shipwreck', 'HISPANIOLA · 1492')
    vcard('col_v_39', '39 MEN', 'left behind.|None survived.', 'LA NAVIDAD · 1493')
    vcard('col_v_apple', 'THE EARTH|APPLE', 'Martin Behaim’s globe|Nuremberg · 1492', 'MEANWHILE')
    vcard('col_v_noamerica', 'NO AMERICA', 'only ocean between|Europe and Asia', 'NUREMBERG · 1492')
    vcard('col_v_oldest', 'OLDEST GLOBE', 'that survives|anywhere on Earth', 'NUREMBERG')
if __name__ == '__main__':
    for f in (route, globe, vcards): f(); print('done', f.__name__, flush=True)
