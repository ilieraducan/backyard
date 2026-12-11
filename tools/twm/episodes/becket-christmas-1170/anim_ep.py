import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
CANT = (1.08, 51.28, 'Canterbury')
def route():
    m = Map(-3.3, 5.5, 48.6, 51.8)
    stops = [((-0.75, 49.24), 'Bur · Christmas court', 'dot', 'r'), ((1.2, 50.3), None, None, 'r'), ((1.08, 51.08), 'Saltwood', 'dot', 'l'),
             ((1.08, 51.28), 'Canterbury', 'battle', 'r')]
    route_clip('bec_route', m, stops, 8, '29 DECEMBER 1170', "Four knights ride from the king's Christmas court")
def globe():
    globe_clip('bec_globe_korea', (1.08, 51.28), (126.55, 37.97), 9, 'Kaegyong', '1170 · KOREA', 'A slap that toppled a king', home=CANT)
def korea():
    m = Map(121.6, 133.4, 33.6, 39.0)
    stops = [((126.55, 37.97), 'Kaegyong (capital)', 'dot', 'r'), ((127.4, 36.6), None, None, 'r'), ((128.62, 34.88), 'Geoje island · exile', 'battle', 'r')]
    route_clip('bec_korea_exile', m, stops, 8, '1170 · GORYEO', 'King Uijong deposed and sent into exile')
def cards():
    cards_clip('bec_cards_grim', [('"A LOW-BORN CLERK"', 'Henry II, as reported by Edward Grim'), ('29 DECEMBER 1170', 'the fifth day of Christmas'),
                                  ('SAINT THOMAS', 'canonized in 1173')], 9, 'CHRISTMAS 1170')
    cards_clip('bec_cards_korea', [('KING UIJONG', 'poetry, wine and his civil officials'), ('THE SLAP', 'a young official strikes an old general'),
                                   ('100 YEARS', 'of rule by the generals, 1170–1270')], 9, 'MEANWHILE · KOREA')
if __name__ == '__main__':
    for f in (route, globe, korea, cards, vcards): f(); print('done', f.__name__, flush=True)

def vcard(name, big, small, header, dur=6):
    """vertical (1080x1920) single typographic card for Shorts"""
    import anim
    anim.W, anim.H = 1080, 1920
    try:
        w = Writer(name); n = int(dur * FPS)
        for i in range(n):
            tl = i / n; a = min(1, tl / 0.12)
            im = Image.new('RGB', (1080, 1920), (16, 12, 10)); d = ImageDraw.Draw(im)
            d.rectangle((70, 520, 1010, 1300), outline=(120, 95, 55), width=3); d.rectangle((86, 536, 994, 1284), outline=(70, 55, 35), width=1)
            g = tuple(int(c * a + 16 * (1 - a)) for c in (232, 196, 120)); s = tuple(int(c * a + 16 * (1 - a)) for c in (220, 210, 190))
            dy = int(20 * (1 - ease(tl / 0.2)))
            y = 860 + dy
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
    vcard('bec_v_uijong', 'KING UIJONG', 'poetry, wine|and his civil officials', 'GORYEO · 1170')
    vcard('bec_v_slap', 'THE SLAP', 'a young official|strikes an old general', 'GORYEO · 1170')
    vcard('bec_v_100', '100 YEARS', 'of rule by the generals|1170–1270', 'GORYEO · 1170')
    vcard('bec_v_grim', '"A LOW-BORN|CLERK"', 'Henry II, as reported|by Edward Grim', 'CHRISTMAS 1170')
    vcard('bec_v_saint', 'SAINT THOMAS', 'canonized in 1173', 'CANTERBURY')
