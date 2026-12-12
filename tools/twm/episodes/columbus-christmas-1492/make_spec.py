"""Builds columbus-christmas-1492-short{0,1}.json (Shorts only) from script.md + shot plan."""
import json, re, os
EP = os.path.dirname(os.path.abspath(__file__)); I = '/home/claude/twm_work/columbus/img/'; C = '/home/claude/backyard/tools/twm/clips/'
O = '/home/claude/backyard/tools/twm/out/'; M = '/home/claude/long/music/'
def img(f, box=None): return {'img': I + f, **({'box': box} if box else {})}
def clip(n, ss=0): return {'clip': C + n + '.mp4', 'ss': ss}
plan = [
 [[img('santamaria.jpg'), clip('col_route', 0)], [clip('col_v_midnight'), img('santamaria.jpg', [300, 200, 1500, 1600])],
  [img('landing.jpg', [1000, 0, 1920, 1261]), img('landing.jpg', [0, 300, 1100, 1261])], [clip('col_v_navidad'), img('columbus.jpg', [200, 0, 1700, 1500]), clip('col_v_39')]],
 [[clip('col_globe_nbg')], [clip('col_v_apple'), img('behaim_ocean.png')], [img('behaim_ocean.png', [450, 250, 1550, 1500]), clip('col_v_noamerica')],
  [img('columbus.jpg', [200, 0, 1700, 1500]), clip('col_v_oldest'), img('behaim_ocean.png')]],
]
txt = open(EP + '/script.md').read()
parts = txt.split('## Short ')[1:]
hooks = ['CHRISTMAS SHIPWRECK', 'MEANWHILE IN GERMANY']; music = [[M + 'loc-jukebox-135258-rienzi-overture.mp3'], [M + 'loc-jukebox-132509-new-world-symphony-largo.mp3']]
for n, p in enumerate(parts):
    blocks = re.findall(r'\[S\d\]\n(.*?)(?=\n\[S|\n## |\Z)', p, re.S)
    segs = [{'text': ' '.join(b.split()), 'shots': plan[n][k]} for k, b in enumerate(blocks)]
    assert len(segs) == len(plan[n])
    spec = {'out': O + f'columbus_short{n}.mp4', 'workdir': f'/home/claude/backyard/tools/twm/work_columbus{n}', 'voice': {'gtts': 'en-US-Chirp3-HD-Charon', 'rate': 1.0},
            'music': music[n], 'endcard': None, 'segments': [], 'shorts': [{'out': O + f'columbus_short{n}.mp4', 'hook': hooks[n], 'segments': segs}]}
    json.dump(spec, open(EP + f'/columbus-christmas-1492-short{n}.json', 'w'), indent=1, ensure_ascii=False)
    print(n, 'chars', sum(len(s['text']) for s in segs), 'words', sum(len(s['text'].split()) for s in segs))
