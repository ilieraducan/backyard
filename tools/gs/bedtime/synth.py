import sys,os,wave,re
sys.path.insert(0,'/home/claude/backyard/tools/twm')
from gtts import synth_chunk
V=sys.argv[1]; R=float(sys.argv[2])
SR=24000
def sil(s): return b'\x00\x00'*int(SR*s)
pcm=sil(2.0); marks=[]
for f in sorted(x for x in os.listdir('.') if re.match(r'\d\d_.*\.txt',x)):
    paras=[p.strip() for p in open(f).read().split('\n\n') if p.strip()]
    marks.append((f,len(pcm)/2/SR))
    for i,p in enumerate(paras):
        pcm+=synth_chunk(p,V,R)
        pcm+=sil(1.6 if i<len(paras)-1 else 4.5)
pcm+=sil(6)
w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm);w.close()
print(round(len(pcm)/2/SR/60,2),'min');print(marks)
