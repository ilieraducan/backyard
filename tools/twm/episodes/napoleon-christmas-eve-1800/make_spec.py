"""Builds napoleon-christmas-eve-1800.json from script.md (text) + shot plan below."""
import json, re, os
EP = os.path.dirname(os.path.abspath(__file__)); I = '/home/claude/twm_work/napoleon/img/'; C = '/home/claude/backyard/tools/twm/clips/'
def img(f, box=None): return {'img': I + f, **({'box': box} if box else {})}
def clip(n, ss=0): return {'clip': C + n + '.mp4', 'ss': ss}
def has(f): return os.path.exists(I + f) and os.path.getsize(I + f) > 20000
POR = [250, 200, 1670, 1820]; PARADE = [250, 1900, 1700, 2730]
CARR = [320, 500, 840, 980]; BLAST = [830, 80, 1900, 1180]; BODIES = [900, 760, 1900, 1200]
CART = [0, 150, 720, 940]; MAN = [520, 120, 1400, 1020]
JOS = [180, 130, 1890, 2790]; HAY = [440, 220, 1940, 2290]; ADA = [780, 660, 2280, 2580]
ino = [img('ino.jpg', [0, 1650, 960, 2587])] if has('ino.jpg') else []
expl2 = [img('explosion_g33421.jpg')] if has('explosion_g33421.jpg') else []
plan = [
 [img('consul_revue.jpg', POR), img('machine1800.jpg', CART), img('plot_hennin.jpg', BLAST)],
 [img('consul1.jpg'), img('consul_revue.jpg', PARADE)],
 [clip('nap_route_chouans'), img('machine1800.jpg', MAN)],
 [clip('nap_cards_plot'), img('machine1800.jpg')],
 [clip('nap_plan_trap'), img('consul_revue.jpg', PARADE)],
 [img('machine1800.jpg', CART), clip('nap_cards_plot', 6.1)],
 [img('josephine_malmaison.jpg', JOS), clip('nap_plan_pass')],
 [clip('nap_plan_pass', 3), clip('nap_plan_boom')],
 [img('plot_hennin.jpg'), img('plot_hennin.jpg', BLAST), clip('nap_cards_toll')] + expl2 + ([img('attentat_g33420.jpg', [290, 200, 1000, 670])] if has('attentat_g33420.jpg') else []) + [img('plot_hennin.jpg', CARR)],
 [img('haydn1915.jpg', HAY), img('attentat_nd1132.jpg'), img('consul_revue.jpg', POR)],
 [clip('nap_globe_intro')],
 [clip('nap_globe_dc'), img('adams1796.jpg', ADA), clip('nap_cards_dc')],
 [clip('nap_globe_japan')] + ino + [clip('nap_cards_ino')],
 [img('fouche.jpg'), clip('nap_cards_after')],
 [clip('nap_cards_horse'), img('plot_hennin.jpg', BODIES)],
 [img('machine1800.jpg', MAN), clip('nap_route_chouans', 4), clip('nap_cards_after', 3.4)],
 [clip('nap_cards_after', 6.8), img('consul1.jpg')],
 [img('consul_revue.jpg', POR)],
]
quotes = {9: '"Friends, it is not to me you should come: go and help the unfortunate whom the infernal machine has struck." — commemorative medal (Musée Carnavalet)',
          11: '"I pray Heaven to bestow the best of Blessings on this House…" — John Adams to Abigail Adams, 2 November 1800'}
txt = open(EP + '/script.md').read()
blocks = re.findall(r'\[(.*?)\]\n(.*?)(?=\n\[|\Z)', txt, re.S)
segs = []
for k, (tag, body) in enumerate(blocks):
    s = {'text': ' '.join(body.split()), 'shots': plan[k]}
    if tag.startswith('CH: '): s['chapter'] = tag[4:]
    elif tag == 'MEANWHILE': s['chapter'] = 'Meanwhile…'
    elif tag.startswith('MEANWHILE '): s['chapter'] = 'Meanwhile in ' + tag.split(': ')[1]
    elif tag == 'OUTRO': s['chapter'] = 'Our take'
    if k in quotes: s['quote'] = quotes[k]
    segs.append(s)
assert len(segs) == len(plan), (len(segs), len(plan))
short = {'out': '/home/claude/backyard/tools/twm/out/nap_short.mp4', 'hook': 'A BOMB FOR NAPOLEON', 'segments': [
 {'text': "Christmas Eve, eighteen hundred. Napoleon's carriage races through Paris toward the opera. In a narrow street ahead, a wine barrel full of gunpowder is waiting for him.",
  'shots': [img('consul_revue.jpg', POR), img('machine1800.jpg', CART)]},
 {'text': "The lookout panics and misses his signal. The fuse is lit a few seconds too late. Napoleon's carriage turns the corner, and the street explodes behind him.",
  'shots': [img('plot_hennin.jpg', CARR), img('plot_hennin.jpg', BLAST)]},
 {'text': "His wife Josephine, delayed by a new shawl, is just far enough behind to survive. Napoleon goes on to the opera and gets a standing ovation. Four years later, he is Emperor. Follow for more.",
  'shots': [img('josephine_malmaison.jpg', JOS), img('haydn1915.jpg', HAY), img('consul1.jpg')]},
]}
spec = {'out': '/home/claude/backyard/tools/twm/out/nap_long.mp4', 'workdir': '/home/claude/backyard/tools/twm/work_nap',
 'title': 'CHRISTMAS EVE 1800', 'subtitle': 'The bomb that almost killed Napoleon', 'title_bg': I + 'plot_hennin.jpg', 'title_after': 1,
 'intro_chapter': 'A barrel in the street', 'voice': {'gtts': 'en-US-Chirp3-HD-Charon', 'rate': 1.0},
 'music': ['/home/claude/long/music/loc-jukebox-13482-symphony-in-g-minor.mp3', '/home/claude/long/music/loc-jukebox-22219-fifth-symphony-third-movement-allegro-scherzo.mp3',
           '/home/claude/long/music/loc-jukebox-132888-jupiter-symphony.mp3'],
 'endcard': 'SUBSCRIBE · THE WORLD MEANWHILE', 'segments': segs, 'shorts': [short]}
json.dump(spec, open(EP + '/napoleon-christmas-eve-1800.json', 'w'), indent=1, ensure_ascii=False)
print('segments', len(segs), 'chars', sum(len(s['text']) for s in segs) + sum(len(s['text']) for s in short['segments']))
