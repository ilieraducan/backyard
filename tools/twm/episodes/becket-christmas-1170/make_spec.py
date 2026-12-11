"""Builds becket-christmas-1170.json (Shorts only) from script.md + shot plan."""
import json, re, os
EP = os.path.dirname(os.path.abspath(__file__)); I = '/home/claude/twm_work/becket/img/'; C = '/home/claude/backyard/tools/twm/clips/'
O = '/home/claude/backyard/tools/twm/out/'; M = '/home/claude/long/music/'
def img(f, box=None): return {'img': I + f, **({'box': box} if box else {})}
def clip(n, ss=0): return {'clip': C + n + '.mp4', 'ss': ss}
plan = [
 [[img('henry_seal.jpg'), clip('bec_route', 0)], [img('dispute.jpg', [0, 0, 560, 1165]), clip('bec_v_grim'), img('dispute.jpg')],
  [clip('bec_route'), img('murder.jpg', [0, 1100, 1653, 2391])], [img('murder.jpg'), clip('bec_v_saint'), img('seals_becket.jpg', [0, 0, 1000, 1241])]],
 [[clip('bec_globe_korea')], [clip('bec_v_uijong'), img('goryeo_coin.png')], [clip('bec_v_slap')], [clip('bec_korea_exile'), clip('bec_v_100')]],
]
txt = open(EP + '/script.md').read()
parts = txt.split('## Short ')[1:]
hooks = ["A KING'S ANGRY WORDS", 'MEANWHILE IN KOREA']; music = [[M + 'loc-jukebox-134137-siegfried-s-funeral-march.mp3'], [M + 'loc-jukebox-132509-new-world-symphony-largo.mp3']]
for n, p in enumerate(parts):
    blocks = re.findall(r'\[S\d\]\n(.*?)(?=\n\[S|\n## |\Z)', p, re.S)
    segs = [{'text': ' '.join(b.split()), 'shots': plan[n][k]} for k, b in enumerate(blocks)]
    assert len(segs) == len(plan[n])
    spec = {'out': O + f'becket_short{n}.mp4', 'workdir': f'/home/claude/backyard/tools/twm/work_becket{n}', 'voice': {'gtts': 'en-US-Chirp3-HD-Charon', 'rate': 1.0},
            'music': music[n], 'endcard': None, 'segments': [], 'shorts': [{'out': O + f'becket_short{n}.mp4', 'hook': hooks[n], 'segments': segs}]}
    json.dump(spec, open(EP + f'/becket-christmas-1170-short{n}.json', 'w'), indent=1, ensure_ascii=False)
    print(n, 'chars', sum(len(s['text']) for s in segs), 'words', sum(len(s['text'].split()) for s in segs))
