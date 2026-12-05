"""Builds hannibal-cannae.json from script.md + shot list."""
import json, re
T = '/home/claude/backyard/tools/twm'; I = '/home/claude/twm_work/hannibal-cannae/img'; C = f'{T}/clips'
def img(n, box=None): return {'img': f'{I}/{n}.jpg', **({'box': box} if box else {})}
def clip(n, ss=0): return {'clip': f'{C}/{n}.mp4', 'ss': ss}
blocks = re.findall(r'^\[(.+?)\]\n(.+?)(?=\n\n\[|\Z)', open('script.md').read(), re.S | re.M)
SLODTZ_UP = [350, 150, 1450, 1350]; SLODTZ_RINGS = [700, 1500, 1800, 2700]; QIN_FACE = [250, 0, 1350, 1150]
TRUM_D = [550, 250, 1500, 900]; LEUT_TOP = [100, 150, 1900, 1150]; LEUT_BOT = [100, 1100, 1900, 2150]
GOYA_H = [650, 60, 1550, 760]; FRESCO_H = [550, 0, 1650, 900]; ANNI = [0, 0, 1920, 1225]
shots = [
 [img('trumbull'), img('trumbull', TRUM_D), clip('hc_b4_trap', 9), img('qin', QIN_FACE)],
 [img('slodtz', SLODTZ_UP), clip('hc_oath'), img('slodtz')],
 [clip('hc_route'), img('leutemann', LEUT_TOP), img('turner'), img('goya', GOYA_H)],
 [clip('hc_route', 12), img('leutemann', LEUT_BOT), img('fresco')],
 [clip('hc_fabius'), clip('hc_fabius', 11.2), img('fresco', FRESCO_H)],
 [clip('hc_route', 20), img('slodtz', SLODTZ_UP), img('trumbull', TRUM_D)],
 [clip('hc_b1_deploy'), clip('hc_b1_deploy', 8)],
 [clip('hc_b2_cavalry')],
 [clip('hc_b3_bend'), clip('hc_b4_trap')],
 [clip('hc_b4_trap', 15), img('trumbull'), img('trumbull', TRUM_D)],
 [clip('hc_globe_intro')],
 [clip('hc_globe_china'), clip('hc_china'), clip('hc_china', 12.2), img('qin', QIN_FACE)],
 [clip('hc_globe_adriatic'), clip('hc_philip'), clip('hc_philip', 11.1)],
 [clip('hc_cost'), clip('hc_cost', 13.2)],
 [img('annibale_canne', ANNI), clip('hc_rings'), clip('hc_rings', 9.7)],
 [clip('hc_rome'), clip('hc_rome', 11.85), clip('hc_aftermath', 8)],
 [clip('hc_legacy'), clip('hc_b4_trap', 12), img('goya')],
]
segs = []
for (tag, text), sh in zip(blocks, shots):
    s = {'text': ' '.join(text.split()), 'shots': sh}
    if tag.startswith('CH: '): s['chapter'] = tag[4:]
    elif tag == 'MEANWHILE': s['chapter'] = 'Meanwhile…'
    elif tag.startswith('MEANWHILE '): s['chapter'] = {'China': 'Meanwhile in China', 'The Adriatic': 'Meanwhile on the Adriatic'}[tag.split(': ')[1]]
    elif tag == 'OUTRO': s['chapter'] = 'History happens all at once'
    segs.append(s)
assert len(blocks) == len(shots), (len(blocks), len(shots))
segs[9]['quote'] = '"Go, tell the senators to fortify Rome." — Paullus, as told by Livy'
spec = {
 'out': f'{T}/out/hannibal-cannae_long.mp4', 'workdir': '/home/claude/twm_work/hannibal-cannae/work',
 'title': 'HANNIBAL AT CANNAE', 'subtitle': 'The perfect trap · 216 BC', 'title_bg': f'{I}/trumbull.jpg', 'title_after': 1,
 'intro_chapter': 'The perfect trap', 'voice': {'gtts': 'en-US-Chirp3-HD-Charon', 'rate': 1.0},
 'music': ['/home/claude/long/music/loc-jukebox-246587-der-freisch-tz-overture.mp3', '/home/claude/long/music/loc-jukebox-131097-forza-del-destino-overture.mp3',
           '/home/claude/long/music/loc-jukebox-134137-siegfried-s-funeral-march.mp3', '/home/claude/long/music/loc-jukebox-245872-william-tell-overture.mp3'],
 'endcard': 'SUBSCRIBE · THE WORLD MEANWHILE', 'segments': segs,
 'shorts': [
  {'out': f'{T}/out/hannibal-cannae_short_trap.mp4', 'hook': 'THE PERFECT TRAP', 'segments': [
    {'text': 'In two hundred sixteen BC, at Cannae in southern Italy, Rome sent about eighty thousand infantry against Hannibal. He had about half as many.',
     'shots': [clip('hc_b1_deploy', 2), img('slodtz', SLODTZ_UP)]},
    {'text': 'He put his weakest troops in the centre, in a bulge facing the Romans. They gave ground, step by step, and the Romans pushed deeper and deeper into the pocket.',
     'shots': [clip('hc_b3_bend', 1), clip('hc_b3_bend', 8)]},
    {'text': 'Then his veterans turned in on both flanks, and his cavalry closed the back door. An army was surrounded by an army half its size. Generals still study it today. Follow for more.',
     'shots': [clip('hc_b4_trap', 3), clip('hc_b4_trap', 11)]}]},
  {'out': f'{T}/out/hannibal-cannae_short_china.mp4', 'hook': 'MEANWHILE IN CHINA…', 'segments': [
    {'text': 'In two hundred sixteen BC, while Hannibal was destroying a Roman army in Italy, the First Emperor of China went for a walk.',
     'shots': [clip('hc_globe_china', 4), img('qin', QIN_FACE)]},
    {'text': 'He went out at night in his own capital, in disguise, with only four guards. At a place called the Orchid Pool, bandits attacked him.',
     'shots': [clip('hc_china', 8.15), clip('hc_china', 12.2)]},
    {'text': 'His guards killed the robbers. Then soldiers hunted through the whole region for twenty days. That is the story told by the historian Sima Qian. History happens all at once. Follow for more.',
     'shots': [clip('hc_china', 16.3), img('qin')]}]},
  {'out': f'{T}/out/hannibal-cannae_short_rings.mp4', 'hook': 'RINGS OF THE DEAD', 'segments': [
    {'text': 'After his victory at Cannae, in two hundred sixteen BC, Hannibal sent his brother Mago home to Carthage with a strange kind of proof.',
     'shots': [img('slodtz', SLODTZ_UP), img('annibale_canne', ANNI)]},
    {'text': 'Mago poured out a heap of gold rings in front of the council. They had been taken from the fingers of dead Roman knights. Some said they filled more than three pecks.',
     'shots': [clip('hc_rings', 6.5), img('slodtz', SLODTZ_RINGS)]},
    {'text': 'Hannibal\'s cavalry commander begged him to march on Rome at once. When Hannibal waited, he said: you know how to win a victory, but not how to use it. Rome survived. Follow for more.',
     'shots': [clip('hc_rings', 12.95), clip('hc_aftermath', 6)]}]},
 ]}
json.dump(spec, open('hannibal-cannae.json', 'w'), indent=1, ensure_ascii=False)
print(len(segs), 'segments')
