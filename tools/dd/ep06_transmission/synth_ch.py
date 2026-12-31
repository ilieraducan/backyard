import sys,os,wave,glob
sys.path.insert(0,'/home/claude/backyard/tools/twm')
from gtts import synth_chunk
V='en-US-Chirp3-HD-Charon'; R=0.95; SR=24000
tot=0; chars=0
for f in sorted(glob.glob('txt/*.txt')):
    ch=os.path.basename(f)[:-4]
    paras=[p.strip().replace('\n',' ') for p in open(f).read().split('\n\n') if p.strip()]
    for i,p in enumerate(paras):
        out=f'aud/{ch}_{i:02d}.wav'
        if os.path.exists(out): continue
        pcm=synth_chunk(p,V,R)+b'\x00\x00'*int(SR*(0.9 if i<len(paras)-1 else 0.4))
        w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm);w.close()
        chars+=len(p); tot+=len(pcm)/2/SR
print('chars',chars,'min',round(tot/60,2))
