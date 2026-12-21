import cv2, numpy as np, subprocess, os, glob, json, sys
W,H,FPS=1920,1080,24
IMG='src/img/png/'; FILM={'B':'src/besler.mp4'}
FCAP={'B':'Besler Systems promotional film, early 1930s · Prelinger Archives'}
BG=np.array([210,230,239],np.float32)  # BGR cream
FONT='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf'
CINZEL='/root/.fonts/Cinzel.ttf'
CAP_F='A Great Railroad at Work, 1942 · Prelinger Archives'
CAP_S='Stanley Steam Cars catalogue, 1911'
CAP_M='Self-Propelled Vehicles, J. E. Homans, 1906'
os.makedirs('seg',exist_ok=True)
ENC=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS)]

def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))

def film(out,src,start,d):
    tone='' if src=='B' else 'colorchannelmixer=.95:.05:0:0:.9:.1:0:0:.85:.1:.05:0,'
    vf=(f"scale=1440:1080,eq=contrast=1.06:brightness=0.01,{tone}"
        f"pad=1920:1080:240:0:color=0x15110d,drawtext=fontfile={FONT}:text='{FCAP[src]}':x=1680-tw-24:y=1080-48:fontsize=24:fontcolor=0xe8dcc4@0.85:box=1:boxcolor=0x15110d@0.55:boxborderw=6,fps={FPS}")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-i',FILM[src],'-t',f'{d:.3f}','-an','-vf',vf]+ENC+[out],check=True)

def anim(out,src,start,d):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-stream_loop','2','-i',src,'-t',f'{d:.3f}','-an']+ENC+[out],check=True)

_cache={}
def paper(name):
    if name not in _cache:
        im=cv2.imread(IMG+name+'.png')
        im=im.astype(np.float32)/255.0
        _cache[name]=np.clip(im*BG,0,255).astype(np.uint8)
    return _cache[name]

def still(out,name,d,r0=None,r1=None,cap=CAP_S,title=None):
    im=paper(name); h,w=im.shape[:2]
    def full():
        # fit whole image into 16:9 with margin
        ar=W/H;
        if w/h>ar: cw=w*1.08; ch=cw/ar
        else: ch=h*1.08; cw=ch*ar
        return (w/2-cw/2,h/2-ch/2,cw,ch)
    def fix(r):
        if r is None: return full()
        x,y,cw,ch=r; ch2=cw*H/W
        if ch2<ch: cw=ch*W/H
        else: ch=ch2
        cx,cy=r[0]+r[2]/2,r[1]+r[3]/2
        return (cx-cw/2,cy-ch/2,cw,ch)
    a=np.array(fix(r0)); b=np.array(fix(r1 if r1 is not None else r0))
    if r1 is None and r0 is None: b=a*np.array([1,1,0.92,0.92])+np.array([a[2]*0.04,a[3]*0.04,0,0])
    n=int(round(d*FPS))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-vf',f"drawtext=fontfile={FONT}:text='{cap}':x=1920-tw-40:y=1080-50:fontsize=26:fontcolor=0x5a4a38@0.8"
        + (f",drawtext=fontfile={CINZEL}:text='{title}':x=(w-tw)/2:y=70:fontsize=60:fontcolor=0x2b2118:alpha='if(lt(t,0.6),t/0.6,if(lt(t,4.6),1,max(0,1-(t-4.6)/0.6)))'" if title else '')]
        +ENC+[out],stdin=subprocess.PIPE)
    bgc=tuple(int(v) for v in BG)
    for i in range(n):
        f=i/max(1,n-1); f=f*f*(3-2*f)
        x,y,cw,ch=a+(b-a)*f
        M=np.array([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]],np.float32)
        fr=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=bgc)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()

def card(out,d):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=c=0xefe6d2:s={W}x{H}:d={d}:r={FPS}','-vf',
        f"drawtext=fontfile={CINZEL}:textfile=brand.txt:x=(w-tw)/2:y=430:fontsize=86:fontcolor=0x2b2118,"
        f"drawtext=fontfile={FONT}:text='How the old machines really worked':x=(w-tw)/2:y=560:fontsize=44:fontcolor=0x5a4a38,"
        f"drawtext=fontfile={FONT}:text='Next\\: why car wheels turn at different speeds':x=(w-tw)/2:y=650:fontsize=36:fontcolor=0x5a4a38"]+ENC+[out])
    p.wait()


SHOTS={
'00_hook':[('f','B',224,7),('f','B',204,5),('f','B',245,4),('a','anim/boiler.mp4',0,6),('f','B',80,5),('s','S4',(181,181,726,363),None,6)],
'01_three':[('s','L624',None,None,9,'HOW A STEAM CAR WORKED'),('f','B',20,6),('s','L627',(70,465,1285,1260),None,8),('f','B',100,6),('s','S12',(121,181,756,393),None,7),('f','B',380,5)],
'02_boiler':[('a','anim/boiler.mp4',0,16),('s','L566',(420,700,580,630),None,10),('s','S20',(393,272,423,544),None,9),('a','anim/boiler.mp4',4,10)],
'03_burner':[('s','L614',(140,1165,1215,610),None,10),('s','S19',(151,574,363,272),None,9),('a','anim/regulator.mp4',0,18),('s','L627',(70,465,1285,1260),(300,600,600,500),6)],
'04_engine':[('a','anim/engine.mp4',0,14),('s','L626',(330,230,890,1820),None,10),('s','L558',(140,600,1145,800),None,10),('s','S21',(121,333,423,696),None,9),('a','anim/engine.mp4',6,8),('f','B',420,5)],
'05_water':[('s','L594',(140,280,1215,1075),None,10),('s','L597',(90,190,1260,1030),None,10),('s','L598',(140,420,1215,890),None,9),('s','L627',(70,465,1285,1260),None,7),('s','L625',(100,300,1200,1200),None,7)],
'06_flash':[('s','L584',(350,330,930,1120),None,10),('a','anim/flash.mp4',0,16),('s','L586',(280,420,1030,1120),None,12),('a','anim/flash.mp4',6,8)],
'07_stanley':[('s','S2',(272,91,575,817),None,8),('s','S4',(181,181,726,363),None,9),('s','S12',(121,181,756,393),None,7),('s','S18',(121,121,786,484),None,8),('s','S21',(121,333,423,696),None,6)],
'08_besler':[('f','B',20,6),('f','B',80,6),('f','B',100,5),('f','B',140,6),('f','B',204,6),('f','B',224,7),('f','B',260,5),('f','B',520,6),('a','anim/condenser.mp4',0,12),('f','B',790,5),('f','B',880,6),('f','B',900,5)],
'09_why':[('s','L625',(100,300,1200,1200),None,8),('f','B',380,5),('s','L594',(140,280,1215,1075),None,7),('f','B',600,6),('s','S18',(121,121,786,484),None,7)],
'10_outro':[('a','anim/boiler.mp4',0,6),('a','anim/engine.mp4',0,6),('a','anim/regulator.mp4',0,6),('f','B',224,6),('s','S4',(181,181,726,363),None,6),('c',8)],
}
GAP=0.8
if __name__=='__main__':
    chs=sorted({os.path.basename(f).rsplit('_',1)[0] for f in glob.glob('aud/*.wav') if '.try' not in f})
    only=sys.argv[1:] or chs
    for ch in only:
        ad=sum(dur(f) for f in sorted(glob.glob(f'aud/{ch}_*.wav')) if '.try' not in f)+GAP
        shots=SHOTS[ch]
        ws=[s[3] if s[0] in 'fa' else (s[4] if s[0]=='s' else s[1]) for s in shots]
        k=ad/sum(ws); segs=[]; acc=0.0
        for j,s in enumerate(shots):
            d=round((acc+ws[j]*k)*FPS)/FPS-round(acc*FPS)/FPS; acc+=ws[j]*k
            out=f'seg/{ch}_{j:02d}.mp4'
            if s[0]=='f': film(out,s[1],s[2],d)
            elif s[0]=='a': anim(out,s[1],s[2],d)
            elif s[0]=='s': still(out,s[1],d,s[2],s[3],cap=(CAP_M if s[1].startswith('L') else CAP_S),title=(s[5] if len(s)>5 else None))
            else: card(out,d)
            segs.append(out)
        with open(f'seg/{ch}.txt','w') as fh: fh.write(''.join(f"file '{os.path.basename(x)}'\n" for x in segs))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'seg/{ch}.txt','-c','copy',f'seg/V_{ch}.mp4'],check=True)
        print(ch,round(ad,2),round(dur(f'seg/V_{ch}.mp4'),2),flush=True)
