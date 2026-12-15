"""Builds silent-night-1818.json (+ _short.json) from script.md + shot plan below."""
import json, re, os
EP = os.path.dirname(os.path.abspath(__file__)); I = '/home/claude/twm_work/silent/img/'; C = '/home/claude/backyard/tools/twm/clips/'
def ok(f):
    try:
        from PIL import Image; Image.open(I + f).load(); return True
    except Exception: return False
def img(f, box=None): return [{'img': I + f, **({'box': box} if box else {})}] if ok(f) else []
def clip(n, ss=0): return [{'clip': C + 'sn_' + n + '.mp4', 'ss': ss}]
NY = [380, 250, 2420, 1060]          # harbor watercolour without mount
WINTER = 'f_friedric_2_202fried.jpg'; NATIV = 'h_honthors_1_08adorsh.jpg'
plan = [
 img(WINTER) + img('salzach_left.jpg') + img('g_geertgen_nativity.jpg') + img('cma_98675.jpg', [300, 200, 1824, 3200]) + img(NATIV),       # hook
 clip('cards_1816') + clip('route_border') + img('o_olivier_viewsalz.jpg') + img('r_richtera_crossing.jpg') + img('w_waldmull_soupkitc.jpg'),  # town torn
 img('o_olivier_sunday.jpg') + clip('route_mohr') + img('k_kersting_sewing.jpg') + clip('cards_two') + img('cma_155297.jpg') + img('r_richtera_watzman.jpg'),  # priest & teacher
 clip('route_walk') + img('f_friedric_2_204fried.jpg') + img('b_bruegel_pieter_e_04_07census.jpg') + clip('cards_xmas') + img(NATIV) + img('cma_98641.jpg', [200, 250, 2271, 3200]),  # christmas eve
 clip('cards_organ') + img('f_friedric_4_402fried.jpg') + img('v_vermeer_04_34guita.jpg') + img('cma_98675.jpg', [300, 200, 1824, 3200]),   # organ
 clip('globe_intro'),                                                                                                                       # meanwhile
 clip('globe_chile') + clip('route_chile') + clip('cards_chile'),
 clip('globe_india') + clip('route_india') + img('cma_165315.jpg') + img('cma_112281.jpg') + clip('cards_india') + img('cma_151226.jpg'),
 clip('route_spread') + img('r_richtera_processi.jpg') + img('a_amerling_franz_1.jpg') + img('k_kruger_parade.jpg') + clip('cards_spread') + clip('globe_ny') + img('loc_nyharbor1840.jpg', NY) + img('loc_trinity.jpg'),
 clip('cards_authors') + img('k_kruger_parade.jpg') + img('w_waldmull_grandmot.jpg') + img('f_friedric_2_203fried.jpg') + img('o_olivier_meadow.jpg'),   # who wrote it
 img('cma_121356.jpg') + img('cma_156135.jpg') + img('cma_106238.jpg') + clip('cards_world') + img('loc_chapel_mi2.jpg') + img('loc_chapel_mi1.jpg'),
 img(WINTER) + img('g_geertgen_nativity.jpg'),                                                                                              # outro
]
quotes = {3: '"…to write a suitable melody for two solo voices with choir and a guitar accompaniment." — Franz Xaver Gruber, Authentic Account, 1854 (translated)',
          9: '"Text by Joseph Mohr, 1816 … Melody by Franz Xaver Gruber" — Mohr\'s own manuscript, c. 1820–25 (translated)'}
txt = open(EP + '/script.md').read()
blocks = re.findall(r'\[(.*?)\]\n(.*?)(?=\n\[|\Z)', txt, re.S)
assert len(blocks) == len(plan), (len(blocks), len(plan))
segs = []
for k, (tag, body) in enumerate(blocks):
    s = {'text': ' '.join(body.split()), 'shots': plan[k]}
    if tag.startswith('CH: '): s['chapter'] = tag[4:]
    elif tag == 'MEANWHILE': s['chapter'] = 'Meanwhile…'
    elif tag.startswith('MEANWHILE '): s['chapter'] = 'Meanwhile in ' + tag.split(': ')[1]
    elif tag == 'OUTRO': s['chapter'] = 'A song for the world'
    if k in quotes: s['quote'] = quotes[k]
    segs.append(s)
M = '/home/claude/long/music/'
spec = {
 'out': '/home/claude/backyard/tools/twm/out/sn_long.mp4', 'workdir': '/home/claude/backyard/tools/twm/work_sn',
 'title': 'CHRISTMAS EVE 1818', 'subtitle': 'The true story behind "Silent Night"', 'title_bg': I + WINTER, 'title_after': 1,
 'intro_chapter': 'A poem and a guitar', 'voice': {'gtts': 'en-US-Chirp3-HD-Charon', 'rate': 1.0},
 'music': [M + 'loc-jukebox-11978-silent-night-holy-night.mp3', M + 'loc-jukebox-133386-largo.mp3',
           M + 'loc-jukebox-132080-yule-tide-a-christmas-fantasia.mp3', M + 'loc-jukebox-132509-new-world-symphony-largo.mp3',
           M + 'loc-jukebox-35784-adeste-fideles.mp3'],
 'endcard': 'SUBSCRIBE · THE WORLD MEANWHILE', 'segments': segs,
 'shorts': [{'out': '/home/claude/backyard/tools/twm/out/sn_short.mp4', 'hook': 'THE ORGAN WAS BROKEN?', 'segments': [
   {'text': "Christmas Eve, eighteen eighteen. A village church near Salzburg. The story goes that mice had chewed through the organ, and the Christmas Mass would have no music.",
    'shots': img(WINTER) + img('b_bruegel_pieter_e_04_07census.jpg')},
   {'text': "So a young priest brought a poem to the schoolteacher, and that same day they had a new song for two voices and a guitar. Silent Night.",
    'shots': img('cma_98675.jpg', [300, 200, 1824, 3200]) + img(NATIV)},
   {'text': "But the composer's own account never mentions a broken organ. So why the guitar?",
    'shots': img('f_friedric_4_402fried.jpg') + img('g_geertgen_nativity.jpg')},
   {'text': "The full story is on our channel.", 'shots': img(WINTER)},
 ]}],
}
json.dump(spec, open(EP + '/silent-night-1818.json', 'w'), indent=1, ensure_ascii=False)
sp = dict(spec); sp['endcard'] = 'FULL STORY ▶ ON OUR CHANNEL'
json.dump(sp, open(EP + '/silent-night-1818_short.json', 'w'), indent=1, ensure_ascii=False)
print('segments', len(segs), 'words', sum(len(s['text'].split()) for s in segs), 'chars', sum(len(s['text']) for s in segs))
