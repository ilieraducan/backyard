import cv2, numpy as np, subprocess, os, glob, sys
W,H,FPS=1920,1080,24
TEMPO=0.92; GAP=1.2
BG=np.array([20,14,18],np.uint8)  # BGR dark plum
FONT='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf'
CINZEL='/root/.fonts/Cinzel.ttf'
ENC=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS)]
os.makedirs('seg',exist_ok=True)
CAP={'dulac_168':'Edmund Dulac, Stories from Hans Andersen (1911) · public domain','dulac_182':'Edmund Dulac, Stories from Hans Andersen (1911) · public domain',
'dulac_196':'Edmund Dulac, Stories from Hans Andersen (1911) · public domain','dulac_202':'Edmund Dulac, Stories from Hans Andersen (1911) · public domain',
'dulac_212':'Edmund Dulac, Stories from Hans Andersen (1911) · public domain','hr_171':'W. Heath Robinson, Hans Andersen’s Fairy Tales (1913) · public domain',
'hr_176':'W. Heath Robinson, Hans Andersen’s Fairy Tales (1913) · public domain','hr_183':'W. Heath Robinson (1913) · public domain',
'hr_191':'W. Heath Robinson (1913) · public domain','hr_202':'W. Heath Robinson (1913) · public domain'}
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))

_c={}
def load(name):
    if name in _c: return _c[name]
    im=cv2.imread(f'img/{name}.jpg')
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    if im.std(axis=2).mean()<8:   # line art / mono: tint to aged paper, darker
        f=g.astype(np.float32)/255
        im=np.dstack([f*150+12,f*178+12,f*205+14]).clip(0,255).astype(np.uint8)
    else:
        hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); hsv[...,1]*=0.8; hsv[...,2]*=0.82
        im=cv2.cvtColor(hsv.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    _c[name]=im; return im

yy,xx=np.mgrid[0:H,0:W]; VIG=(1-0.55*(((xx-W/2)/(W*0.62))**2+((yy-H/2)/(H*0.62))**2)).clip(0.25,1).astype(np.float32)[...,None]

def still(out,name,d,r0=None,r1=None):
    im=load(name); h,w=im.shape[:2]
    def full(m=1.06):
        ar=W/H
        if w/h>ar: cw=w*m; ch=cw/ar
        else: ch=h*m; cw=ch*ar
        return np.array([w/2-cw/2,h/2-ch/2,cw,ch])
    def fix(r):
        if r is None: return full()
        x,y,cw,ch=[v*(w if i%2==0 else h) for i,v in enumerate(r)]  # fractions of image
        if cw/ch<W/H: cw2=ch*W/H; x-=(cw2-cw)/2; cw=cw2
        else: ch2=cw*H/W; y-=(ch2-ch)/2; ch=ch2
        return np.array([x,y,cw,ch])
    a=fix(r0); b=fix(r1) if r1 is not None else a*np.array([1,1,0.9,0.9])+np.array([a[2]*0.05,a[3]*0.05,0,0])
    n=int(round(d*FPS)); bgc=tuple(int(v) for v in BG)
    cap=CAP.get(name,'public domain').replace("'","’").replace(':','\\:')
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf',
        f"drawtext=fontfile={FONT}:text='{cap}':x=w-tw-36:y=h-46:fontsize=24:fontcolor=0xb8a888@0.7"]+ENC+[out],stdin=subprocess.PIPE)
    for i in range(n):
        f=i/max(1,n-1); f=f*f*(3-2*f)
        x,y,cw,ch=a+(b-a)*f
        M=np.array([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]],np.float32)
        fr=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=bgc)
        fr=(fr.astype(np.float32)*VIG).astype(np.uint8)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()

def card(out,d,l1,l2=''):
    open('/tmp/l1.txt','w').write(l1); open('/tmp/l2.txt','w').write(l2 or ' ')
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=c=0x120e14:s={W}x{H}:d={d}:r={FPS}','-vf',
        f"drawtext=fontfile={CINZEL}:textfile=/tmp/l1.txt:x=(w-tw)/2:y=440:fontsize=84:fontcolor=0xd6be8c,"
        f"drawtext=fontfile={FONT}:textfile=/tmp/l2.txt:x=(w-tw)/2:y=570:fontsize=44:fontcolor=0xb8a888,fade=t=in:st=0:d=0.8,fade=t=out:st={d-0.8}:d=0.8"]+ENC+[out],check=True)

F=None
SHOTS={
'00_hook':[('s','dulac_202',(0.0,0.45,0.6,0.5),(0.05,0.55,0.4,0.35),12),('s','dulac_212',None,(0.1,0.5,0.7,0.4),10),('s','dulac_196',None,(0.3,0.0,0.6,0.4),9),('c','ONCE UPON A','DARKER TIME',5),('s','hr_171',(0.2,0.1,0.6,0.7),None,8)],
'01_known':[('c','COPENHAGEN, 1837','Hans Christian Andersen',5),('s','dulac_168',None,(0.3,0.3,0.6,0.5),12),('s','hr_183',(0.1,0.1,0.6,0.6),(0.2,0.2,0.4,0.45),10),('s','hr_191',(0.05,0.15,0.55,0.6),None,10),('s','hr_176',None,(0.2,0.4,0.6,0.5),12)],
'02_fifteen':[('s','dulac_168',(0.3,0.0,0.7,0.6),None,12),('s','hr_183',None,None,10),('s','dulac_212',(0.0,0.0,1,0.5),None,12),('s','hr_176',(0.1,0.0,0.8,0.6),(0.3,0.5,0.6,0.45),14),('s','hr_171',None,(0.3,0.05,0.4,0.3),10)],
'03_storm':[('c','HER FIFTEENTH BIRTHDAY','',4),('s','dulac_182',None,(0.2,0.3,0.6,0.5),14),('s','dulac_182',(0.0,0.4,0.8,0.5),(0.2,0.55,0.4,0.3),14),('s','hr_202',None,(0.4,0.5,0.6,0.5),14),('s','dulac_212',None,None,10)],
'04_soul':[('s','dulac_168',None,(0.0,0.2,0.6,0.5),14),('s','hr_191',None,(0.2,0.1,0.5,0.5),10),('s','hr_176',(0.0,0.0,1,0.5),(0.2,0.0,0.6,0.35),14),('c','THREE HUNDRED YEARS','and then foam',5),('s','dulac_212',(0.0,0.3,1,0.6),None,12)],
'05_witch':[('s','dulac_196',None,(0.0,0.4,0.7,0.6),16),('s','dulac_196',(0.4,0.0,0.6,0.5),(0.5,0.1,0.4,0.3),14),('c','THE PRICE','her tongue',5),('s','dulac_196',(0.0,0.0,1,0.6),None,12)],
'06_knives':[('s','hr_202',None,(0.3,0.4,0.7,0.6),14),('s','dulac_202',None,(0.1,0.5,0.5,0.45),14),('s','hr_183',None,None,10),('s','dulac_202',(0.4,0.0,0.6,0.7),(0.5,0.1,0.45,0.5),14),('s','hr_176',None,None,10)],
'07_knife':[('c','THE WEDDING NIGHT','',4),('s','dulac_212',(0.0,0.0,1,0.5),(0.2,0.1,0.6,0.35),14),('s','dulac_182',None,(0.3,0.4,0.5,0.4),12),('s','dulac_202',(0.0,0.4,0.7,0.6),(0.05,0.55,0.45,0.4),14),('s','dulac_212',None,(0.15,0.5,0.6,0.35),14)],
'08_air':[('s','dulac_212',(0.2,0.4,0.8,0.5),None,14),('c','THE DAUGHTERS OF THE AIR','',5),('s','hr_171',None,None,10),('s','dulac_168',None,None,12),('s','hr_191',None,(0.1,0.1,0.6,0.5),12)],
'09_outro':[('s','dulac_202',None,None,10),('s','dulac_212',None,(0.2,0.45,0.5,0.35),10),('c','ONCE UPON A','DARKER TIME',6),('c','NEXT TIME','Snow White',6)],
}
if __name__=='__main__':
    chs=sorted({os.path.basename(f).rsplit('_',1)[0] for f in glob.glob('aud/*.wav')})
    for ch in (sys.argv[1:] or chs):
        ad=sum(dur(f) for f in sorted(glob.glob(f'aud/{ch}_*.wav')))/TEMPO+GAP
        shots=SHOTS[ch]; ws=[s[-1] for s in shots]; k=ad/sum(ws); acc=0.0; segs=[]
        for j,s in enumerate(shots):
            d=round((acc+ws[j]*k)*FPS)/FPS-round(acc*FPS)/FPS; acc+=ws[j]*k
            out=f'seg/{ch}_{j:02d}.mp4'
            if s[0]=='s': still(out,s[1],d,s[2],s[3])
            else: card(out,d,s[1],s[2])
            segs.append(out)
        open(f'seg/{ch}.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in segs))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'seg/{ch}.txt','-c','copy',f'seg/V_{ch}.mp4'],check=True)
        print(ch,round(ad,2),round(dur(f'seg/V_{ch}.mp4'),2),flush=True)
