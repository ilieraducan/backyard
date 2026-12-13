"""Builds greccio-christmas-1223.json (+ _short.json) from script.md + shot plan below."""
import json, re, os
EP = os.path.dirname(os.path.abspath(__file__)); I = '/home/claude/twm_work/greccio/img/'; C = '/home/claude/backyard/tools/twm/clips/'
def img(f, box=None): return {'img': I + f, **({'box': box} if box else {})}
def clip(n, ss=0): return {'clip': C + 'gre_' + n + '.mp4', 'ss': ss}
GR_FRANCIS = [280, 520, 820, 1001]; GR_TOP = [0, 0, 939, 520]; GR_CROWD = [0, 300, 470, 1001]
NAT_STABLE = [0, 0, 1186, 760]; NAT_ANIMALS = [0, 380, 700, 1200]
plan = [
 [img('g13.jpg'), img('g13.jpg', GR_FRANCIS), img('chris01.jpg', NAT_ANIMALS)],           # hook
 [img('g02.jpg'), img('g05.jpg'), img('cma_142474.jpg', [0, 1700, 1065, 3400])],           # rich boy
 [clip('route_egypt'), img('g11.jpg')],                                                     # east
 [img('g17.jpg'), clip('route_rule'), clip('cards_1223')],                                  # 1223
 [img('g131.jpg'), img('cma_142474.jpg', [0, 1700, 1065, 3400]), img('chris01.jpg', NAT_STABLE)],  # message to John
 [img('g13.jpg', GR_CROWD), clip('cards_scene'), img('chris01.jpg'), img('g13.jpg', GR_TOP)],      # holy night
 [img('g131.jpg'), clip('cards_voice'), img('nativity_detail.jpg')],                        # sermon
 [img('g13.jpg', GR_FRANCIS), img('nativity_detail.jpg'), img('g13.jpg')],                  # vision
 [clip('globe_intro')],                                                                     # meanwhile
 [clip('globe_kalka'), clip('route_mongols'), img('mongol_siege.jpg'), img('cma_170803.jpg', [0, 300, 2172, 2300]), clip('cards_kalka')],  # steppe
 [clip('globe_china'), clip('route_dogen'), img('cma_145412.jpg'), img('cma_139824.jpg'), img('cma_149956.jpg'), clip('cards_dogen')],  # china
 [img('chris01.jpg', NAT_ANIMALS), clip('cards_hay'), img('g13.jpg', GR_TOP)],              # hay
 [img('g19.jpg'), img('g20.jpg'), clip('cards_end'), img('g24.jpg')],                       # last years
 [img('g13.jpg'), img('g13.jpg', GR_FRANCIS), clip('cards_spread'), img('chris01.jpg')],   # from Greccio
 [img('g15.jpg'), clip('cards_walls'), img('chris01.jpg', NAT_ANIMALS)],                    # walls
 [img('g13.jpg'), img('nativity_detail.jpg')],                                              # outro
]
quotes = {5: '"Out of Greccio is made a new Bethlehem." — Thomas of Celano, Life of St Francis, c. 1229',
          10: '"You do not yet understand practice." — the old cook to Dogen, as Dogen tells it in Tenzo Kyokun (1237)'}
txt = open(EP + '/script.md').read()
blocks = re.findall(r'\[(.*?)\]\n(.*?)(?=\n\[|\Z)', txt, re.S)
assert len(blocks) == len(plan), (len(blocks), len(plan))
segs = []
for k, (tag, body) in enumerate(blocks):
    s = {'text': ' '.join(body.split()), 'shots': plan[k]}
    if tag.startswith('CH: '): s['chapter'] = tag[4:]
    elif tag == 'MEANWHILE': s['chapter'] = 'Meanwhile…'
    elif tag.startswith('MEANWHILE '): s['chapter'] = 'Meanwhile on ' + tag.split(': ')[1] if 'steppe' in tag else 'Meanwhile in ' + tag.split(': ')[1]
    elif tag == 'OUTRO': s['chapter'] = 'Why it matters'
    if k in quotes: s['quote'] = quotes[k]
    segs.append(s)
M = '/home/claude/long/music/'
spec = {
 'out': '/home/claude/backyard/tools/twm/out/gre_long.mp4', 'workdir': '/home/claude/backyard/tools/twm/work_gre',
 'title': 'CHRISTMAS 1223', 'subtitle': 'The first nativity scene', 'title_bg': I + 'g13.jpg', 'title_after': 1,
 'intro_chapter': 'Christmas Eve in the mountains', 'voice': {'gtts': 'en-US-Chirp3-HD-Charon', 'rate': 1.0},
 'music': [M + 'loc-jukebox-132509-new-world-symphony-largo.mp3', M + 'loc-jukebox-132080-yule-tide-a-christmas-fantasia.mp3',
           M + 'loc-jukebox-223036-handel-s-largo.mp3', M + 'loc-jukebox-733638-medley-of-christmas-carols.mp3'],
 'endcard': 'SUBSCRIBE · THE WORLD MEANWHILE', 'segments': segs,
 'shorts': [{'out': '/home/claude/backyard/tools/twm/out/gre_short.mp4', 'hook': 'THE FIRST NATIVITY', 'segments': [
   {'text': "Christmas Eve, twelve twenty-three. Hundreds of people climb a dark mountain path in Italy, carrying torches.",
    'shots': [img('g13.jpg', GR_CROWD), img('g13.jpg', GR_TOP)]},
   {'text': "At the top, there is no church. Just a manger full of hay, a real ox, and a real donkey. A thin, sick man named Francis of Assisi is waiting for them, crying with joy.",
    'shots': [img('chris01.jpg', NAT_ANIMALS), img('g13.jpg', GR_FRANCIS)]},
   {'text': "He sings the Gospel. He preaches about the baby of Bethlehem. And then one man in the crowd sees something in that manger that people would talk about for eight hundred years.",
    'shots': [img('g131.jpg'), img('nativity_detail.jpg')]},
   {'text': "The full story is on our channel.", 'shots': [img('g13.jpg')]},
 ]}],
}
json.dump(spec, open(EP + '/greccio-christmas-1223.json', 'w'), indent=1, ensure_ascii=False)
sp = dict(spec); sp['endcard'] = 'FULL STORY ▶ ON OUR CHANNEL'
json.dump(sp, open(EP + '/greccio-christmas-1223_short.json', 'w'), indent=1, ensure_ascii=False)
print('segments', len(segs), 'words', sum(len(s['text'].split()) for s in segs))
