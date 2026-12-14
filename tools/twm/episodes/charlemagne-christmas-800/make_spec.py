"""Builds charlemagne-christmas-800.json (+ _short.json) from script.md + shot plan below."""
import json, re, os
EP = os.path.dirname(os.path.abspath(__file__)); I = '/home/claude/twm_work/charlemagne/img/'; C = '/home/claude/backyard/tools/twm/clips/'
def ok(f):
    try:
        from PIL import Image; Image.open(I + f).load(); return True
    except Exception: return False
def img(f, box=None): return [{'img': I + f, **({'box': box} if box else {})}] if ok(f) else []
def clip(n, ss=0): return [{'clip': C + 'cha_' + n + '.mp4', 'ss': ss}]
FC_KNEEL = [230, 320, 620, 660]; FC_CHURCH = [0, 0, 781, 430]
RD_POPE = [450, 355, 900, 850]; RD_KNIGHTS = [0, 330, 420, 820]
AK = [300, 415, 1475, 1985]; AK_EL = [300, 1050, 1475, 1700]
TH = [0, 0, 1100, 360]
def first(*alts):
    for a in alts:
        if a: return a
    return []
plan = [
 img('fouquet_coron.jpg') + img('fouquet_coron.jpg', FC_KNEEL) + img('raph_coron_det.jpg', RD_POPE) + img('oldstpeter_nave.jpg'),   # hook
 img('durer.jpg') + img('nine_heroes.jpg') + img('chartres_dream.jpg'),                                                               # king
 clip('route_wars') + img('chartres_battle.jpg') + img('raph_coron_det.jpg', RD_KNIGHTS),                                            # wars
 clip('cards_799') + clip('route_leo') + first(img('raph_oath.jpg'), img('oldstpeter_apse.jpg')),                                     # attack
 clip('route_rome') + img('durer.jpg', [0, 0, 580, 700]) + img('oldstpeter_apse.jpg'),                                               # paderborn
 first(img('raph_oath.jpg'), img('oldstpeter_nave.jpg')) + clip('cards_dec') + img('oldstpeter_apse.jpg'),                           # oath
 img('fouquet_coron.jpg', FC_KNEEL) + first(img('raph_coron.jpg'), img('fouquet_coron.jpg', FC_CHURCH)) + img('raph_coron_det.jpg', RD_POPE) + clip('cards_xmas'),  # christmas
 clip('cards_einhard') + img('durer.jpg') + img('aachen_chapel.jpg'),                                                                 # did he know
 clip('globe_intro'),                                                                                                                 # meanwhile
 clip('globe_baghdad') + img('baghdad_physicians.jpg') + img('baghdad_bowl.jpg') + clip('cards_baghdad') + clip('route_elephant') + img('akbar_elephants.jpg', AK_EL) + img('schongauer_eleph.jpg'),
 clip('globe_japan') + img('fuji_red.jpg') + clip('route_fuji') + img('fuji_ushibori.jpg') + clip('cards_fuji'),
 clip('cards_two') + img('theodora.jpg', TH) + img('nine_heroes.jpg'),                                                                # two emperors
 img('aachen_chapel.jpg') + img('aachen_gospels.jpg') + clip('cards_end'),                                                            # last years
 clip('cards_legacy') + img('david_napoleon.jpg') + img('durer.jpg'),                                                                 # legacy
 img('fouquet_coron.jpg') + img('raph_coron_det.jpg', RD_POPE),                                                                       # outro
]
quotes = {6: '"To Charles Augustus, crowned by God, the great and peaceful emperor of the Romans, life and victory!" — Royal Frankish Annals, year 801 [i.e. Christmas 800]',
          7: '"He would not have set foot in the church that day, although it was a great feast-day, if he could have foreseen the Pope\'s design." — Einhard, Life of Charles the Great, ch. 28'}
txt = open(EP + '/script.md').read()
blocks = re.findall(r'\[(.*?)\]\n(.*?)(?=\n\[|\Z)', txt, re.S)
assert len(blocks) == len(plan), (len(blocks), len(plan))
segs = []
for k, (tag, body) in enumerate(blocks):
    s = {'text': ' '.join(body.split()), 'shots': plan[k]}
    if tag.startswith('CH: '): s['chapter'] = tag[4:]
    elif tag == 'MEANWHILE': s['chapter'] = 'Meanwhile…'
    elif tag.startswith('MEANWHILE '): s['chapter'] = 'Meanwhile in ' + tag.split(': ')[1]
    elif tag == 'OUTRO': s['chapter'] = 'Why it matters'
    if k in quotes: s['quote'] = quotes[k]
    segs.append(s)
M = '/home/claude/long/music/'
spec = {
 'out': '/home/claude/backyard/tools/twm/out/cha_long.mp4', 'workdir': '/home/claude/backyard/tools/twm/work_cha',
 'title': 'CHRISTMAS DAY 800', 'subtitle': 'The crown that made Charlemagne emperor', 'title_bg': I + 'fouquet_coron.jpg', 'title_after': 1,
 'intro_chapter': 'A crown in Saint Peter\'s', 'voice': {'gtts': 'en-US-Chirp3-HD-Charon', 'rate': 1.0},
 'music': [M + 'loc-jukebox-194845-coronation-march.mp3', M + 'loc-jukebox-68425-festival-overture.mp3',
           M + 'loc-jukebox-35784-adeste-fideles.mp3', M + 'loc-jukebox-715531-grand-march-from-tannh-user.mp3'],
 'endcard': 'SUBSCRIBE · THE WORLD MEANWHILE', 'segments': segs,
 'shorts': [{'out': '/home/claude/backyard/tools/twm/out/cha_short.mp4', 'hook': 'A SURPRISE CROWN?', 'segments': [
   {'text': "Christmas morning, eight hundred. In Saint Peter's in Rome, the king of the Franks is kneeling in prayer before the apostle's tomb.",
    'shots': img('fouquet_coron.jpg', FC_CHURCH) + img('fouquet_coron.jpg', FC_KNEEL)},
   {'text': "As he rises, the Pope places a crown on his head, and the whole church shouts: life and victory to the emperor of the Romans! For the first time in three hundred years, the West has an emperor again.",
    'shots': img('raph_coron_det.jpg', RD_POPE) + img('durer.jpg')},
   {'text': "But his own biographer claims Charlemagne hated it, and said he would never have set foot in the church if he had known. So was it really a surprise?",
    'shots': img('durer.jpg', [0, 0, 580, 700]) + img('raph_coron_det.jpg', RD_KNIGHTS)},
   {'text': "The full story is on our channel.", 'shots': img('fouquet_coron.jpg')},
 ]}],
}
json.dump(spec, open(EP + '/charlemagne-christmas-800.json', 'w'), indent=1, ensure_ascii=False)
sp = dict(spec); sp['endcard'] = 'FULL STORY ▶ ON OUR CHANNEL'
json.dump(sp, open(EP + '/charlemagne-christmas-800_short.json', 'w'), indent=1, ensure_ascii=False)
print('segments', len(segs), 'words', sum(len(s['text'].split()) for s in segs), 'chars', sum(len(s['text']) for s in segs))
