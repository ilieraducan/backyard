import cv2, numpy as np, subprocess, os, glob, json, sys
W,H,FPS=1920,1080,24
IMG='src/76379/images/'; FILM={'A':'film/GreatRai1942.mp4','B':'film/GreatRai1942_2.mp4','C':'film/GreatRai1942_3.mp4'}
BG=np.array([210,230,239],np.float32)  # BGR cream
FONT='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf'
CINZEL='/root/.fonts/Cinzel.ttf'
CAP_F='A Great Railroad at Work, 1942 · Prelinger Archives'
CAP_S='M. N. Forney, Catechism of the Locomotive, 1874'
os.makedirs('seg',exist_ok=True)
ENC=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS)]

def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))

def film(out,src,start,d):
    vf=(f"scale=1440:1080,eq=contrast=1.06:brightness=0.01,colorchannelmixer=.95:.05:0:0:.9:.1:0:0:.85:.1:.05:0,"
        f"pad=1920:1080:240:0:color=0x15110d,drawtext=fontfile={FONT}:text='{CAP_F}':x=1680-tw-24:y=1080-48:fontsize=24:fontcolor=0xe8dcc4@0.85:box=1:boxcolor=0x15110d@0.55:boxborderw=6,fps={FPS}")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-i',FILM[src],'-t',f'{d:.3f}','-an','-vf',vf]+ENC+[out],check=True)

def anim(out,src,start,d):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-stream_loop','2','-i',src,'-t',f'{d:.3f}','-an']+ENC+[out],check=True)

_cache={}
def paper(name):
    if name not in _cache:
        im=cv2.imread(IMG+name+'.jpg')
        if im.mean()<100: im=255-im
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
        f"drawtext=fontfile={CINZEL}:text='GRANDFATHER\\'S MACHINES':x=(w-tw)/2:y=430:fontsize=86:fontcolor=0x2b2118,"
        f"drawtext=fontfile={FONT}:text='How the old machines really worked':x=(w-tw)/2:y=560:fontsize=44:fontcolor=0x5a4a38,"
        f"drawtext=fontfile={FONT}:text='Next Saturday\\: inside an old telephone exchange':x=(w-tw)/2:y=650:fontsize=36:fontcolor=0x5a4a38"]+ENC+[out])
    p.wait()

# plate02 regions (x,y,w,h)
FB=(900,280,300,300); TUBES=(440,280,520,170); SMOKE=(300,0,220,470); DOME=(930,60,220,260); WHEELS=(560,380,460,230)
LINK=(560,420,200,140); CAB=(1100,150,300,350); SAND=(640,120,200,160); P2=None
SHOTS={
'00_hook':[('f','A',1299,6),('f','A',430,7),('f','B',36,9),('f','A',165,6),('s','plate02',None,None,8),('f','A',1317,7)],
'01_two':[('s','plate01',None,None,10,'HOW A STEAM LOCOMOTIVE ACTUALLY WORKED'),('s','plate02',None,(400,100,800,450),12),('f','A',45,6),('f','A',1311,7),('s','plate03',None,None,8)],
'02_fire':[('s','plate02',(700,150,600,450),FB,12),('f','A',1335,6),('s','plate02',FB,(900,440,300,160),10),('a','anim_draft.mp4',0,14),('s','plate02',(900,250,350,250),TUBES,12),('s','illo082',None,None,8),('f','A',1170,10),('s','plate02',FB,SMOKE,12),('f','A',1140,8)],
'03_hunger':[('f','A',838,7),('f','A',1335,6),('f','A',1341,6),('f','A',1329,7),('f','A',730,7),('f','B',36,6)],
'04_pressure':[('s','plate02',(700,40,600,400),DOME,10),('s','illo135',None,None,10),('s','illo139',None,None,8),('f','A',165,6),('s','illo141b',None,None,10),('s','plate02',CAB,(1130,170,120,90),8),('f','A',1317,8)],
'05_throttle':[('f','A',45,7),('s','plate02',DOME,(960,100,170,200),10),('s','illo156',None,None,14),('s','illo157',None,None,10),('s','plate02',(1050,150,300,250),(1150,180,120,120),9),('f','A',177,10)],
'06_cylinder':[('f','A',1200,8),('s','illo001',None,None,10),('a','anim_cyl.mp4',0,26),('s','illo004a',None,None,12),('s','illo003c',None,None,8),('s','illo004b',None,None,10),('a','anim_cyl.mp4',8,14),('f','A',1230,8),('f','A',1305,8)],
'07_crank':[('f','A',1299,8),('s','plate02',P2,WHEELS,10),('a','anim_crank.mp4',0,22),('s','illo004a',None,None,10),('f','A',732,8),('s','plate03',None,None,10)],
'08_reverse':[('s','plate02',WHEELS,LINK,10),('s','illo186',None,None,10),('s','illo187b',None,None,8),('s','illo188b',None,None,8),('s','plate02',CAB,(1150,300,250,200),8),('f','A',1317,6)],
'09_chuff':[('f','A',430,8),('s','plate02',(250,0,700,470),SMOKE,12),('s','illo064',None,None,12),('s','illo162',None,None,8),('a','anim_draft.mp4',0,26),('f','A',1311,8),('f','B',36,8),('f','A',177,8)],
'10_grip':[('f','A',1305,8),('s','plate01',None,None,10),('s','plate02',(500,80,500,300),SAND,8),('f','A',732,8),('s','illo271',None,None,10),('f','A',1257,8),('f','A',1329,8)],
'11_tender':[('f','A',1329,6),('s','illo351',None,None,10),('f','A',838,7),('s','illo121',None,None,12),('f','A',1335,6),('f','A',553,7)],
'12_outro':[('f','A',165,6),('f','A',1317,8),('s','plate01',None,None,8),('f','A',553,7),('f','B',120,8),('f','A',430,7),('f','C',585,10),('c',8)],
}
GAP=0.8
if __name__=='__main__':
    chs=sorted({os.path.basename(f).rsplit('_',1)[0] for f in glob.glob('aud/*.wav')})
    only=sys.argv[1:] or chs
    for ch in only:
        ad=sum(dur(f) for f in sorted(glob.glob(f'aud/{ch}_*.wav')))+GAP
        shots=SHOTS[ch]; ws=[s[-1] if s[0]!='s' else (s[4]) for s in shots]
        ws=[s[3] if s[0] in 'fa' else (s[4] if s[0]=='s' else s[1]) for s in shots]
        k=ad/sum(ws); segs=[]; acc=0.0
        for j,s in enumerate(shots):
            d=round((acc+ws[j]*k)*FPS)/FPS-round(acc*FPS)/FPS; acc+=ws[j]*k
            out=f'seg/{ch}_{j:02d}.mp4'
            if s[0]=='f': film(out,s[1],s[2],d)
            elif s[0]=='a': anim(out,s[1],s[2],d)
            elif s[0]=='s': still(out,s[1],d,s[2],s[3],title=(s[5] if len(s)>5 else None))
            else: card(out,d)
            segs.append(out)
        with open(f'seg/{ch}.txt','w') as fh: fh.write(''.join(f"file '{os.path.basename(x)}'\n" for x in segs))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'seg/{ch}.txt','-c','copy',f'seg/V_{ch}.mp4'],check=True)
        print(ch,round(ad,2),round(dur(f'seg/V_{ch}.mp4'),2),flush=True)
