#!/usr/bin/env python3
"""Type B sleep compilation renderer (static, calm): document stills with soft fades, chapter labels, title cards.
python3 render_b.py plan   -> plan.json (timeline)   |  python3 render_b.py video  |  python3 render_b.py audio
"""
import json, os, sys, wave, subprocess
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont, ImageOps

B = '/home/claude/dd/b1'
S = B + '/src'
W, H, FPS = 1920, 1080, 15
GAP = 1.6          # silence after each segment
PART_PAUSE = 8.0   # music-only pause before each new file
FT = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
import glob
SERIF = (glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/*Regular*.ttf') or
         glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/cardo/*Regular*.ttf') or
         ['/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'])[0]

def band(p, part):
    w, h = Image.open(p).size
    a, b = {'top': (0.06, 0.40), 'mid': (0.33, 0.67), 'low': (0.60, 0.94), 'up': (0.06, 0.52), 'down': (0.48, 0.94)}[part]
    return {'img': p, 'box': [int(w * 0.05), int(h * a), int(w * 0.95), int(h * b)]}

def A(n, part=None):
    p = f'{S}/argo/a-{n:02d}.png'
    return band(p, part) if part else {'img': p}

def C(n, part=None):
    p = f'{S}/cold/c-{n:02d}.png'
    return band(p, part) if part else {'img': p}

CF1 = {'img': f'{S}/cold/cf-1.png', 'box': [30, 60, 1080, 380]}
MK1 = {'img': f'{S}/mk/p-001.png'}
AZ1 = {'img': f'{S}/az/hi/p-01.png'}

COLD_SHOTS = {
 'cf00': [C(1), C(1, 'top'), C(1, 'mid')], 'cf01': [C(1, 'mid'), C(1, 'low')], 'cf02': [C(1, 'low'), CF1],
 'cf03': [C(4, 'top'), C(4)], 'cf04': [C(4, 'mid'), C(4, 'low')], 'cf05': [C(4, 'low'), C(5, 'top')],
 'cf06': [C(5, 'top'), C(5, 'mid')], 'cf07': [C(5, 'mid'), C(5)], 'cf08': [C(5, 'low'), CF1],
 'cf09': [C(5, 'low'), C(6, 'top')], 'cf10': [C(6, 'top'), C(6, 'mid')], 'cf11': [C(6, 'mid'), C(6, 'low')],
 'cf12': [C(6), CF1], 'cf13': [C(9, 'top'), C(9)], 'cf14': [C(9, 'mid'), CF1], 'cf15': [C(9, 'low'), C(9, 'mid')],
 'cf16': [C(11, 'top'), C(11), CF1],
}
ARGO_SHOTS = {
 'ar00': [A(1), A(2)], 'ar01': [A(3), A(3, 'mid')], 'ar02': [A(3, 'low'), A(4)], 'ar03': [A(4, 'top'), A(4, 'mid')],
 'ar04': [A(5), A(5, 'mid')], 'ar05': [A(6, 'top'), A(6)], 'ar06': [A(6, 'mid'), A(7)], 'ar07': [A(7, 'top'), A(7, 'low')],
 'ar08': [A(7, 'mid'), A(8, 'top')], 'ar09': [A(8), A(9, 'top')], 'ar10': [A(9, 'low'), A(10)], 'ar11': [A(10, 'mid'), A(11)],
 'ar12': [A(11, 'mid'), A(12)], 'ar13': [A(12, 'mid'), A(13)], 'ar14': [A(13, 'mid'), A(14)], 'ar15': [A(14, 'mid'), A(15)],
 'ar16': [A(15, 'mid'), A(15, 'low')], 'ar17': [A(16), A(16, 'mid')], 'ar18': [A(16, 'low'), A(2)],
}

def card(title, sub, bg):
    return {'card': title, 'sub': sub, 'bg': bg}

def plan():
    mk = json.load(open('/home/claude/dd/mk/mkultra.json'))['segments']
    az = json.load(open('/home/claude/dd/az/azorian.json'))['segments']
    p34 = {x['id']: x for x in json.load(open(B + '/p34.json'))}
    order = []
    def add(id, text, shots, chapter=None, pause=0.0, part=None):
        order.append({'id': id, 'text': text, 'shots': shots, 'chapter': chapter, 'pause': pause, 'part': part})
    def fix(shots, prev):
        ok = [s for s in shots if 'img' in s and os.path.exists(s['img'])]
        return ok or prev
    add('in00', p34['in00']['text'], [card('COLD WAR SECRETS', 'declassified files to fall asleep to', MK1), A(2), AZ1, C(1)],
        'Settle In')
    add('in01', p34['in01']['text'], [card('FILE ONE', 'PROJECT MKULTRA', MK1)], 'File One: Project MKUltra', pause=3.0, part='mk')
    prev = [MK1]
    for i, s in enumerate(mk[:-1]):
        sh = fix(s['shots'], prev); prev = sh[-1:]
        add(f'mk{i:02d}', s['text'], sh, s.get('chapter'))
    add('br12', p34['br12']['text'], [prev[0], card('FILE TWO', 'PROJECT AZORIAN', AZ1)], 'File Two: Project Azorian', pause=PART_PAUSE, part='az')
    prev = [AZ1]
    for i, s in enumerate(az[:-1]):
        sh = fix(s['shots'], prev); prev = sh[-1:]
        add(f'az{i:02d}', s['text'], sh, s.get('chapter'))
    add('br23', p34['br23']['text'], [prev[0], card('FILE THREE', 'PROJECT COLDFEET', C(1))], 'File Three: Project Coldfeet', pause=PART_PAUSE, part='cf')
    for k in sorted(COLD_SHOTS):
        add(k, p34[k]['text'], COLD_SHOTS[k], p34[k]['chapter'])
    add('br34', p34['br34']['text'], [C(9), card('FILE FOUR', 'THE CANADIAN CAPER', A(2))], 'File Four: The Canadian Caper', pause=PART_PAUSE, part='ar')
    for k in sorted(ARGO_SHOTS):
        add(k, p34[k]['text'], ARGO_SHOTS[k], p34[k]['chapter'])
    add('out0', p34['out0']['text'], [MK1, AZ1, C(1), A(2), card('FILES CLOSED', 'sleep well', A(2))], 'Files Closed', pause=PART_PAUSE)
    json.dump(order, open(B + '/plan.json', 'w'), indent=0)
    # sanity: text must match TTS input
    print(len(order), 'segments')

def dur(id):
    w = wave.open(f'{B}/tts/{id}.wav'); return w.getnframes() / w.getframerate()

def timeline():
    order = json.load(open(B + '/plan.json'))
    t = 0.0; out = []
    for s in order:
        t += s['pause']
        d = dur(s['id'])
        out.append({**s, 'start': t, 'dur': d, 'len': d + GAP})
        t += d + GAP
    return out, t + 4.0

def grade(im):
    im = ImageOps.grayscale(im).convert('RGB')
    im = ImageOps.colorize(ImageOps.grayscale(im), (14, 12, 10), (222, 206, 178))
    return ImageEnhance.Brightness(im).enhance(0.78)

def frame(sh, chapter=None):
    if 'card' in sh:
        base = frame(sh['bg'])
        base = ImageEnhance.Brightness(base.filter(ImageFilter.GaussianBlur(10))).enhance(0.35)
        d = ImageDraw.Draw(base)
        f1 = ImageFont.truetype(FT, 120); f2 = ImageFont.truetype(SERIF, 64)
        d.text((W // 2, H // 2 - 40), sh['card'], font=f1, fill=(235, 228, 214), anchor='mm')
        d.text((W // 2, H // 2 + 80), sh['sub'], font=f2, fill=(196, 64, 52), anchor='mm')
        return base
    im = Image.open(sh['img']).convert('RGB')
    if sh.get('box'): im = im.crop(tuple(sh['box']))
    im = grade(im)
    s = max(W / im.width, H / im.height)
    bg = im.resize((int(im.width * s) + 2, int(im.height * s) + 2)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
    bg = ImageEnhance.Brightness(bg).enhance(0.28)
    s = min(W * 0.90 / im.width, H * 0.90 / im.height)
    fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
    # soft vignette
    v = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(v)
    dv.ellipse((-W * 0.25, -H * 0.35, W * 1.25, H * 1.35), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160))
    bg = Image.composite(bg, Image.new('RGB', (W, H), (0, 0, 0)), v)
    if chapter:
        d = ImageDraw.Draw(bg); f = ImageFont.truetype(SERIF, 46)
        tw = d.textlength(chapter, font=f)
        d.rectangle((60, H - 130, 60 + tw + 50, H - 60), fill=(12, 10, 9))
        d.text((85, H - 95), chapter, font=f, fill=(232, 222, 200), anchor='lm')
    return bg

def video():
    tl, total = timeline()
    os.makedirs(B + '/v', exist_ok=True)
    jobs = []; cum = 0  # frames
    t_end_frames = 0
    for si, s in enumerate(tl):
        seg_start = s['start'] - s['pause']
        seg_end = s['start'] + s['len'] if si < len(tl) - 1 else total
        shots = s['shots']; n = len(shots)
        # the pause before a part belongs to the first shot of that segment
        span = seg_end - seg_start
        for j, sh in enumerate(shots):
            t1 = seg_start + span * (j + 1) / n
            f1 = round(t1 * FPS); nf = f1 - cum; cum = f1
            jobs.append((f'{B}/v/{si:03d}_{j}.mp4', sh, s['chapter'] if j == 0 else None, nf))
    json.dump([(o, nf) for o, _, _, nf in jobs], open(B + '/v/jobs.json', 'w'))
    print('shots', len(jobs), 'frames', cum, 'sec', cum / FPS, 'total', total)
    from concurrent.futures import ThreadPoolExecutor
    def one(j):
        o, sh, ch, nf = j
        if os.path.exists(o) and os.path.exists(o + '.ok') and open(o + '.ok').read() == str(nf): return
        png = o + '.png'; frame(sh, ch).save(png)
        fi = min(12, nf // 4); fo = fi; mid = nf - fi - fo; k, r = divmod(mid, 15)
        def enc(out, n, vf):
            subprocess.run(['nice', '-n', '5', 'ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', png, '-frames:v', str(n),
                            '-vf', vf + 'format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage', '-crf', '23',
                            '-bf', '0', '-g', '300', '-r', str(FPS), out], check=True)
        parts = []
        if fi: enc(o + '.a.mp4', fi, f'fade=in:s=0:n={fi},'); parts.append(o + '.a.mp4')
        if k: enc(o + '.s.mp4', 15, ''); parts += [o + '.s.mp4'] * k
        if r: enc(o + '.r.mp4', r, ''); parts.append(o + '.r.mp4')
        if fo: enc(o + '.f.mp4', fo, f'fade=out:s=0:n={fo},'); parts.append(o + '.f.mp4')
        open(o, 'w').write(''.join(f"file '{p}'\n" for p in parts))
        open(o + '.ok', 'w').write(str(nf)); os.remove(png)
    with ThreadPoolExecutor(int(os.environ.get('JOBS', '2'))) as ex:
        list(ex.map(one, jobs))
    open(B + '/v/list.txt', 'w').write(''.join(open(o).read() for o, _, _, _ in jobs))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', B + '/v/list.txt', '-c', 'copy', B + '/video.mp4'], check=True)
    chapters(tl)

def chapters(tl):
    def mmss(x):
        x = int(x); return f'{x // 3600}:{x % 3600 // 60:02d}:{x % 60:02d}'
    lines = []
    for s in tl:
        if s['chapter']:
            t = 0 if not lines else s['start'] - s['pause']
            lines.append(f"{mmss(t)} {s['chapter']}")
    open(B + '/chapters.txt', 'w').write('\n'.join(lines) + '\n')

def audio():
    tl, total = timeline()
    sr = 22050
    buf = bytearray(int(total * sr) * 2)
    for s in tl:
        w = wave.open(f"{B}/tts/{s['id']}.wav"); assert w.getframerate() == sr and w.getsampwidth() == 2
        data = w.readframes(w.getnframes()); off = int((s['start'] + 0.2) * sr) * 2
        buf[off:off + len(data)] = data
    with wave.open(B + '/voice_raw.wav', 'w') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(bytes(buf))
    M = ['/home/claude/long/music/loc-jukebox-762933-largo.mp3', '/home/claude/long/music/loc-jukebox-762792-elegie.mp3',
         '/home/claude/long/music/loc-jukebox-301205-lohengrin-prelude.mp3']
    ins = ['-i', B + '/voice_raw.wav']
    for m in M: ins += ['-i', m]
    f = ['[0:a]aresample=44100,loudnorm=I=-17:TP=-2:LRA=7,aformat=channel_layouts=stereo,asplit=2[v][key]',
         ''.join(f'[{i + 1}:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=80,lowpass=f=5000[m{i}];' for i in range(3)) +
         ''.join(f'[m{i}]' for i in range(3)) + f'concat=n=3:v=0:a=1,aloop=loop=-1:size=2e9,atrim=0:{total:.2f},volume=0.16,afade=t=in:d=4,afade=t=out:st={total - 5:.2f}:d=5[mus]',
         '[mus][key]sidechaincompress=threshold=0.04:ratio=4:attack=80:release=1500[duck]',
         '[v][duck]amix=inputs=2:normalize=0,alimiter=limit=0.89[out]']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(f), '-map', '[out]', '-ar', '44100', B + '/audio.wav'], check=True)
    print('audio ok', total)

if __name__ == '__main__':
    {'plan': plan, 'video': video, 'audio': audio, 'chapters': lambda: chapters(timeline()[0])}[sys.argv[1]]()
