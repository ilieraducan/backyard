import cv2, numpy as np, subprocess, os, glob, json, sys
W,H,FPS=1920,1080,24
IMG='src/img/png/'; FILM={'A':'src/film.mp4'}
FCAP={'A':'Spinning Levers, 1936 · Prelinger Archives'}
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
    tone='' if src=='Z' else 'colorchannelmixer=.95:.05:0:0:.9:.1:0:0:.85:.1:.05:0,'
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
        f"drawtext=fontfile={FONT}:text='New old machines every Tuesday and Saturday':x=(w-tw)/2:y=650:fontsize=36:fontcolor=0x5a4a38"]+ENC+[out])
    p.wait()


SHOTS={
'00_hook':[('f','A',172,5),('f','A',561,5),('a','anim/gearbox.mp4',7,4),('f','A',441,5),('f','A',33,5)],
'01_lever':[('f','A',28,7),('f','A',47,6),('f','A',57,5),('f','A',63,8),('f','A',71,6),('f','A',79,5)],
'02_balance':[('f','A',82,8),('f','A',92,8),('a','anim/balance.mp4',0,16),('f','A',101,7)],
'03_gears':[('f','A',112,8),('f','A',122,8),('f','A',135,8),('f','A',150,7),('f','A',158,7)],
'04_ratio':[('f','A',190,7),('f','A',210,7),('a','anim/ratio.mp4',0,18),('f','A',303,6),('a','anim/ratio_rev.mp4',0,12)],
'05_bench':[('f','A',230,7),('f','A',250,7),('f','A',270,7),('f','A',320,7),('f','A',378,6),('f','A',395,7)],
'06_problem':[('f','A',173,6),('f','A',515,7),('f','A',492,5),('f','A',545,7)],
'07_bicycle':[('a','anim/ratio.mp4',4,10),('a','anim/ratio_rev.mp4',0,10),('f','A',516,6),('f','A',300,6)],
'08_gearbox':[('f','A',200,6),('f','A',240,7),('a','anim/gearbox.mp4',0,30),('f','A',426,7),('f','A',440,7)],
'09_reverse':[('f','A',350,6),('a','anim/idler.mp4',0,14),('a','anim/gearbox.mp4',24,6),('f','A',410,6)],
'10_clutch':[('f','A',455,7),('f','A',470,7),('f','A',497,6),('f','A',395,6),('f','A',441,7)],
'11_road':[('f','A',491,6),('f','A',500,6),('f','A',530,7),('f','A',546,7),('f','A',560,7),('f','A',575,7)],
'12_outro':[('f','A',30,6),('f','A',152,6),('a','anim/gearbox.mp4',18,6),('f','A',517,6),('c',8)],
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
