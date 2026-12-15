import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
OB = (12.94, 47.945, 'Oberndorf')
P = 'sn_'

class InlandMap(Map):
    """Small inland map: the whole frame is land (the continent polygon lies outside the view)."""
    def base(self):
        im = Image.new('RGB', (W, H), LAND); d = ImageDraw.Draw(im)
        for f in geo('ne_50m_lakes'):
            for r in rings(f['geometry']):
                d.polygon([self.xy(x, y) for x, y in r], fill=SEA)
        for f in geo('ne_50m_rivers_lake_centerlines'):
            for r in rings(f['geometry']):
                pts = [self.xy(x, y) for x, y in r]
                if len(pts) > 1: d.line(pts, fill=RIVER, width=4)
        v = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(v)
        dv.ellipse((-W * 0.15, -H * 0.3, W * 1.15, H * 1.3), fill=255)
        v = v.filter(ImageFilter.GaussianBlur(160))
        return Image.composite(im, Image.new('RGB', (W, H), (5, 8, 14)), v)

def inland():
    mb = InlandMap(12.6, 13.3, 47.70, 48.05)
    route_clip(P + 'route_border', mb, [((12.93, 47.94), 'Laufen · to Bavaria', 'dot', 'l'), ((12.945, 47.946), 'Oberndorf · to Austria', 'dot', 'r'),
               ((13.05, 47.80), 'Salzburg · Austrian from May 1, 1816', 'dot', 'r')], 9,
               'A TOWN TORN IN TWO', 'The Salzach becomes a border, 1816', color=RED)
    m = InlandMap(11.5, 15.2, 46.75, 48.25)
    route_clip(P + 'route_mohr', m, [((13.05, 47.80), 'Salzburg · born 1792', 'dot', 'r'), ((13.75, 47.15), 'Mariapfarr · poem, 1816', 'dot', 'l'),
               ((12.94, 47.945), 'Oberndorf · 1817–1819', 'dot', 'l'),
               ((13.30, 47.33), 'Wagrain · died 1848', 'dot', 'r')], 10,
               'THE PRIEST', 'The life of Joseph Mohr', dashed=True)
    m2 = InlandMap(12.80, 13.10, 47.89, 48.01)
    route_clip(P + 'route_walk', m2, [((12.94, 47.945), 'Oberndorf · St Nicholas', 'dot', 'l'), ((12.98, 47.975), 'Arnsdorf · the schoolhouse', 'dot', 'r'),
               ((12.94, 47.946), '', None, 'r')], 8,
               'DECEMBER 24, 1818', 'Mohr brings his poem to Gruber', dashed=True)

def clips():
    inland()
    m3 = Map(2, 24, 45.3, 54.5)
    route_clip(P + 'route_spread', m3, [((12.94, 47.945), 'Oberndorf · 1818', 'dot', 'l'), ((11.85, 47.35), 'Zillertal · Fügen', 'dot', 'l'),
               ((12.37, 51.34), 'Leipzig · Christmas market', 'dot', 'r'), ((13.40, 52.52), 'Berlin · Prussian court', 'dot', 'r')], 10,
               'A SONG ON THE ROAD', 'How "Silent Night" left the Alps')
    m4 = Map(-77, -63, -37.5, -31.5)
    route_clip(P + 'route_chile', m4, [((-70.66, -32.99), 'Chacabuco · Feb 12, 1817', 'battle', 'r'), ((-70.65, -33.45), 'Santiago · independence, Feb 12, 1818', 'dot', 'r'),
               ((-71.66, -35.43), 'Cancha Rayada · Mar 19, 1818', 'battle', 'r'), ((-70.76, -33.51), 'Maipú · Apr 5, 1818', 'battle', 'l')], 10,
               'CHILE, 1818', 'Independence won on the battlefield', color=RED)
    m5 = Map(70, 84, 15.5, 28.5)
    route_clip(P + 'route_india', m5, [((73.86, 18.52), 'Pune · Nov 1817', 'battle', 'l'), ((74.06, 18.65), 'Koregaon · Jan 1, 1818', 'battle', 'r'),
               ((75.35, 17.90), 'Ashti · Feb 1818', 'battle', 'r'), ((75.80, 22.40), 'surrender to Malcolm · Jun 3, 1818', 'dot', 'r'),
               ((80.27, 26.61), 'Bithur · exile', 'dot', 'l')], 11,
               'THE LAST PESHWA', 'Baji Rao II, 1817–1818', color=RED, dashed=True)
    globe_clip(P + 'globe_intro', (-20, 30), OB[:2], 6, 'Oberndorf', 'CHRISTMAS EVE 1818', 'Oberndorf near Salzburg', home=OB)
    globe_clip(P + 'globe_chile', OB[:2], (-70.76, -33.51), 7, 'Maipú', 'MEANWHILE IN CHILE', '1818 · a war for independence', home=(12.94, 47.945, ''))
    globe_clip(P + 'globe_india', (-70.76, -33.51), (73.86, 18.52), 7, 'Pune', 'MEANWHILE IN INDIA', '1818 · the fall of the Peshwa', home=(12.94, 47.945, ''))
    globe_clip(P + 'globe_ny', OB[:2], (-74.01, 40.71), 7, 'New York', 'ACROSS THE ATLANTIC', '1839 · the Rainer family in New York', home=(12.94, 47.945, ''))
    cards_clip(P + 'cards_1816', [('MAY 1, 1816', 'Salzburg becomes Austrian'), ('THE SALZACH', 'now a border river'), ('1816', 'the year without a summer')], 9, 'SALZBURG, 1816')
    cards_clip(P + 'cards_two', [('JOSEPH MOHR', 'priest and poet · born 1792'), ('FRANZ XAVER GRUBER', 'teacher and organist · born 1787'), ('1817', 'they meet in Oberndorf')], 9, 'THE PRIEST AND THE TEACHER')
    cards_clip(P + 'cards_xmas', [('DEC 24, 1818', 'two solo voices, choir and guitar'), ('MOHR', 'tenor and guitar'), ('GRUBER', 'bass')], 9, 'CHRISTMAS EVE · St Nicholas, Oberndorf')
    cards_clip(P + 'cards_organ', [('THE LEGEND', 'mice chewed the organ bellows'), ('THE EVIDENCE', 'none'), ('THE FACT', 'the organ needed repairs')], 9, 'THE BROKEN ORGAN')
    cards_clip(P + 'cards_chile', [('FEB 12, 1818', 'Chile proclaims independence'), ('MAR 19, 1818', 'defeat at Cancha Rayada'), ('APR 5, 1818', 'victory at Maipú')], 9, 'MEANWHILE · CHILE')
    cards_clip(P + 'cards_india', [('JAN 1, 1818', 'the stand at Koregaon'), ('JUN 3, 1818', 'Baji Rao II surrenders'), ('1818', 'the Company rules most of India')], 9, 'MEANWHILE · INDIA')
    cards_clip(P + 'cards_spread', [('1822', 'sung for an emperor and a tsar'), ('1830s', 'printed as a "Tyrolean folk song"'), ('1839', 'the Rainer family in New York')], 9, 'A SONG ON THE ROAD')
    cards_clip(P + 'cards_authors', [('1854', 'Prussia asks: was it Haydn?'), ('DEC 30, 1854', "Gruber's Authentic Account"), ('1995', "Mohr's own manuscript found")], 9, 'WHO WROTE IT?')
    cards_clip(P + 'cards_world', [('1859', 'the English words, New York'), ('DEC 24, 1914', 'sung across no man\'s land'), ('2011', 'intangible cultural heritage')], 9, 'SILENT NIGHT AROUND THE WORLD')

if __name__ == '__main__':
    if len(sys.argv) > 1: [globals()[x]() for x in sys.argv[1:]]
    else: clips()
