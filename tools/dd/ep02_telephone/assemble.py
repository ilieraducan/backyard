import cv2, numpy as np, subprocess, os, glob, json, sys
W,H,FPS=1920,1080,24
IMG='src/img/'; FILM={'T':'film/Townandt1950.mp4','O':'film/Operator1949.mp4','Q':'film/Operator1949_4.mp4','S':'film/Speeding1950.mp4'}
FCAP={'T':'The Town and the Telephone, 1950 · Prelinger Archives','O':'Operator Toll Dialing - Cord Signals, 1949 · Prelinger Archives','Q':'Operator Toll Dialing - Teamwork, 1949 · Prelinger Archives','S':'Speeding Speech, 1950 · Prelinger Archives'}
BG=np.array([210,230,239],np.float32)  # BGR cream
FONT='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf'
CINZEL='/root/.fonts/Cinzel.ttf'
CAP_F='A Great Railroad at Work, 1942 · Prelinger Archives'
CAP_S='Cyclopedia of Telephony and Telegraphy, 1919'
os.makedirs('seg',exist_ok=True)
ENC=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS)]

def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))

def film(out,src,start,d):
    tone='' if src=='T' else 'colorchannelmixer=.95:.05:0:0:.9:.1:0:0:.85:.1:.05:0,'
    vf=(f"scale=1440:1080,eq=contrast=1.06:brightness=0.01,{tone}"
        f"pad=1920:1080:240:0:color=0x15110d,drawtext=fontfile={FONT}:text='{FCAP[src]}':x=1680-tw-24:y=1080-48:fontsize=24:fontcolor=0xe8dcc4@0.85:box=1:boxcolor=0x15110d@0.55:boxborderw=6,fps={FPS}")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-i',FILM[src],'-t',f'{d:.3f}','-an','-vf',vf]+ENC+[out],check=True)

def anim(out,src,start,d):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-stream_loop','2','-i',src,'-t',f'{d:.3f}','-an']+ENC+[out],check=True)

_cache={}
def paper(name):
    if name not in _cache:
        im=cv2.imread(IMG+name+'.png')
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
        f"drawtext=fontfile={CINZEL}:textfile=brand.txt:x=(w-tw)/2:y=430:fontsize=86:fontcolor=0x2b2118,"
        f"drawtext=fontfile={FONT}:text='How the old machines really worked':x=(w-tw)/2:y=560:fontsize=44:fontcolor=0x5a4a38,"
        f"drawtext=fontfile={FONT}:text='Saturday\\: inside a manual typewriter':x=(w-tw)/2:y=650:fontsize=36:fontcolor=0x5a4a38"]+ENC+[out])
    p.wait()


SHOTS={
'00_hook':[('f','Q',14,5),('f','T',175,5),('f','T',150,6),('f','T',230,6),('f','Q',42,5),('f','T',155,7),('s','fig339',None,None,8),('f','O',100,6),('f','S',300,7),('f','T',140,6)],
'01_problem':[('f','T',110,6),('s','fig240',None,None,9,'HOW THE TELEPHONE OPERATOR CONNECTED YOUR CALL'),('f','T',125,6),('f','T',405,7),('f','T',420,7),('f','T',155,7)],
'02_first':[('s','fig272',None,None,9),('s','fig270',None,None,8),('f','T',1025,6),('s','fig329',None,None,9),('s','fig335',None,None,8)],
'03_boys':[('s','fig341',None,None,10),('s','fig339',None,(300,400,600,500),10),('f','Q',12,7),('f','T',160,8),('f','Q',60,7),('s','fig335',(200,300,1200,900),None,8)],
'04_drop':[('s','fig273',None,None,9),('s','fig246',None,None,8),('a','anim/drop.mp4',0,14),('s','fig254',(0,0,613,280),(0,0,613,280),7),('s','fig254',(0,270,613,260),(0,270,613,260),7),('s','fig022',None,None,6)],
'05_jack':[('s','fig264',None,None,8),('s','fig236',None,None,8),('a','anim/jack.mp4',0,14),('s','fig254',(0,520,613,280),(0,520,613,280),9),('f','T',150,7)],
'06_cord':[('f','T',140,7),('s','fig273',(200,350,600,350),None,8),('f','S',84,7),('a','anim/cord.mp4',0,14),('f','T',230,7),('f','Q',90,7),('s','fig314',None,None,9),('f','T',195,6)],
'07_lamps':[('f','O',30,7),('a','anim/cord.mp4',14,26),('s','fig314',(250,200,1000,700),None,9),('f','O',60,6),('f','Q',130,6)],
'08_multiple':[('f','T',165,7),('s','fig336',None,None,12),('s','fig339',None,None,9),('f','Q',12,7),('s','fig341',None,None,9),('f','T',1070,7)],
'09_busy':[('f','Q',110,6),('s','fig336',(400,250,900,600),None,9),('a','anim/busy.mp4',0,18),('f','T',150,6),('f','Q',150,6)],
'10_women':[('f','T',175,6),('f','T',185,6),('f','Q',42,6),('f','T',1085,6),('f','Q',24,6),('f','T',270,6),('f','T',280,6),('f','T',295,6),('f','Q',12,6)],
'11_long':[('f','S',36,7),('f','S',84,6),('f','S',150,7),('f','S',190,9),('f','S',270,9),('f','S',225,6),('f','S',140,6),('f','S',312,7),('f','S',335,7),('f','S',372,7),('f','O',140,7),('f','O',150,7),('f','O',170,7)],
'12_outro':[('f','S',528,7),('f','T',445,6),('f','T',1030,6),('f','T',230,6),('f','Q',12,7),('s','fig339',None,None,8),('c',8)],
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
            elif s[0]=='s': still(out,s[1],d,s[2],s[3],title=(s[5] if len(s)>5 else None))
            else: card(out,d)
            segs.append(out)
        with open(f'seg/{ch}.txt','w') as fh: fh.write(''.join(f"file '{os.path.basename(x)}'\n" for x in segs))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'seg/{ch}.txt','-c','copy',f'seg/V_{ch}.mp4'],check=True)
        print(ch,round(ad,2),round(dur(f'seg/V_{ch}.mp4'),2),flush=True)
