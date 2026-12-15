#!/usr/bin/env python3
"""Script lint for narration (see tools/SCRIPT_QA.md).
Usage: script_lint.py FILE_OR_DIR [...] [--lang en|ru|de] [--wps 2.5]
Prints: what the listener hears by 2/3/5 s, AI-slop phrases, short-sentence runs,
lists of three, proper-name density per ~15 s. Exit code 0 always (it is advice)."""
import sys, re, os, glob, argparse
ap = argparse.ArgumentParser(); ap.add_argument('paths', nargs='+'); ap.add_argument('--lang', default='en'); ap.add_argument('--wps', type=float, default=2.5)
a = ap.parse_args()
SLOP = {
 'en': [r"here'?s the thing", r"here'?s where it gets", r"let that sink in", r"buckle up", r"little did (he|she|they) know", r"in a world where",
        r"it'?s not (just )?\w+[,;] it'?s", r"but here'?s", r"the truth is", r"and that changes everything", r"one thing is (clear|certain)", r"ever wondered"],
 'ru': [r"но есть один нюанс", r"вот тут начинается самое интересное", r"давайте разберёмся", r"и это меняет всё", r"задумывались ли вы", r"самое интересное впереди"],
 'de': [r"aber hier kommt", r"und genau hier wird es spannend", r"lass das mal sacken", r"das ändert alles"],
}[a.lang]
files = []
for p in a.paths:
    files += sorted(glob.glob(os.path.join(p, '*.txt'))) if os.path.isdir(p) else [p]
for f in files:
    t = open(f, encoding='utf-8').read().strip()
    words = t.split()
    print(f'\n=== {f}  ({len(words)} words ≈ {len(words)/a.wps:.0f} s at {a.wps} w/s)')
    if re.match(r'.*(00_|hook|_0\b)', os.path.basename(f)) or len(files) == 1:
        for s in (2, 3, 5):
            print(f'  by {s}s: "{" ".join(words[:int(s*a.wps)])}"')
    low = t.lower()
    for pat in SLOP:
        for m in re.finditer(pat, low):
            print(f'  SLOP: "{t[max(0,m.start()-20):m.end()+20]}"')
    sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', t) if s.strip()]
    run = 0
    for s in sents:
        run = run + 1 if len(s.split()) <= 4 else 0
        if run == 3: print(f'  CHOPPY: 3+ very short sentences in a row near "{s}"')
    for m in re.finditer(r'\b(\w+), (\w+),? (and|und|и) (\w+)\b', t):
        print(f'  LIST-OF-3: "{m.group(0)}"')
    step = int(15 * a.wps)
    for i in range(0, len(words), step):
        chunk = words[i:i+step]
        names = {w.strip('.,;:!?"«»()') for j, w in enumerate(chunk) if j > 0 and w[:1].isupper() and not chunk[j-1].endswith(('.', '!', '?', ':'))}
        names = {n for n in names if len(n) > 2}
        if len(names) > 3:
            print(f'  NAMES@{i/a.wps:.0f}s: {len(names)} capitalised names in ~15 s: {", ".join(sorted(names))}')
