import subprocess,glob,os
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
TEMPO=0.92; GAP=1.2
EN='/home/claude/ft/ep4/aud'; DE='/home/claude/ft/ep4_de/aud'; OUT='/home/claude/ft/ep4_de'
chs=sorted({os.path.basename(f).rsplit('_',1)[0] for f in glob.glob(EN+'/*.wav')})
parts=[]
for ch in chs:
    target=sum(dur(f) for f in sorted(glob.glob(f'{EN}/{ch}_*.wav')))/TEMPO+GAP
    de=sorted(glob.glob(f'{DE}/{ch}_*.wav'))
    open('/tmp/dl.txt','w').write(''.join(f"file '{f}'\n" for f in de))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/dl.txt','-ar','24000','-ac','1',f'{OUT}/raw_{ch}.wav'],check=True)
    dd=dur(f'{OUT}/raw_{ch}.wav'); body=target-GAP
    t=max(0.85,min(1.25,dd/body))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{OUT}/raw_{ch}.wav','-af',f'atempo={t:.4f},apad=whole_dur={target:.3f}','-t',f'{target:.3f}','-ar','48000','-ac','1',f'{OUT}/ch_{ch}.wav'],check=True)
    print(ch,round(target,2),round(dd,2),round(t,3),round(dur(f'{OUT}/ch_{ch}.wav'),2))
    parts.append(f'{OUT}/ch_{ch}.wav')
open('/tmp/dc.txt','w').write(''.join(f"file '{f}'\n" for f in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/dc.txt','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:a','libmp3lame','-b:a','192k',f'{OUT}/sleepingbeauty_de.mp3'],check=True)
print('total',dur(f'{OUT}/sleepingbeauty_de.mp3'))
