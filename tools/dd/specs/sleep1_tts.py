import json, sys, os, wave, subprocess
segs = json.load(open(sys.argv[1]))  # list of {id,text}
M = '/home/claude/odd/voice/en_US-libritts-high.onnx'
for s in segs:
    out = f"tts/{s['id']}.wav"
    if os.path.exists(out) and open(out + '.txt').read() == s['text']:
        continue
    p = subprocess.run(["python3", "-m", "piper", "-m", M, "--length-scale", "1.15", "--sentence-silence", "0.8", "-f", out],
                       input=s['text'], text=True, capture_output=True)
    if p.returncode: print("ERR", s['id'], p.stderr[-300:]); continue
    open(out + '.txt', 'w').write(s['text'])
    w = wave.open(out); print(s['id'], round(w.getnframes() / w.getframerate(), 1), flush=True)
