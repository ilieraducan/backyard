import cv2, numpy as np, subprocess, os, glob, sys
W,H,FPS=1920,1080,24
TEMPO=0.92; GAP=1.2
BG=np.array([20,14,18],np.uint8)  # BGR dark plum
FONT='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf'
CINZEL='/root/.fonts/Cinzel.ttf'
ENC=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS)]
os.makedirs('seg',exist_ok=True)
RK='Arthur Rackham, Snowdrop & Other Tales (1920) · public domain'; CR='Walter Crane, Household Stories (1882) · public domain'
CAP={'rk_plate':RK,'rk_title':RK,'rk_mirror':RK,'rk_dwarfs':RK,'crane_plate':CR,'crane_240':CR,'crane_248':CR,'khm1812':'Kinder- und Hausmärchen, first edition, 1812 · public domain','grimms':'Jacob and Wilhelm Grimm, by Elisabeth Jerichau-Baumann (1855) · public domain'}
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
'00_hook':[('s','crane_240',(0.25,0.1,0.5,0.85),(0.35,0.2,0.3,0.6),10),('c','ONCE UPON A','DARKER TIME',5),('s','rk_mirror',(0.3,0.0,0.7,0.6),(0.45,0.05,0.4,0.35),10),('s','khm1812',None,(0.2,0.2,0.6,0.5),8)],
'01_known':[('s','rk_title',None,(0.2,0.3,0.6,0.4),12),('s','rk_dwarfs',None,(0.1,0.15,0.6,0.5),12),('s','grimms',None,(0.25,0.15,0.6,0.6),12),('c','BERLIN, 1812','Kinder- und Haus-Märchen',5)],
'02_mother':[('s','crane_248',(0.25,0.05,0.5,0.9),(0.32,0.15,0.36,0.6),14),('c','AS WHITE AS SNOW','as red as blood',5),('s','rk_mirror',None,(0.4,0.0,0.6,0.55),14),('s','crane_plate',(0.0,0.05,1,0.5),(0.05,0.1,0.5,0.3),12)],
'03_hunter':[('s','rk_mirror',(0.35,0.1,0.65,0.6),(0.5,0.1,0.4,0.3),14),('c','HER LUNGS','and her liver',5),('s','rk_plate',(0.0,0.0,1,0.6),(0.2,0.1,0.6,0.35),16),('s','khm1812',None,(0.3,0.3,0.4,0.4),10),('s','crane_248',None,(0.5,0.1,0.4,0.6),12)],
'04_forest':[('s','rk_dwarfs',(0.0,0.2,1,0.7),(0.2,0.3,0.6,0.4),16),('s','rk_title',(0.0,0.0,1,0.4),(0.1,0.0,0.5,0.25),12),('s','rk_dwarfs',(0.3,0.1,0.7,0.6),None,14),('s','rk_title',(0.0,0.6,1,0.4),None,10)],
'05_three':[('s','crane_plate',(0.4,0.15,0.6,0.6),(0.5,0.25,0.4,0.4),16),('c','THE LACES','the comb',5),('s','crane_plate',(0.0,0.1,1,0.7),(0.0,0.15,0.5,0.35),14),('s','crane_240',(0.0,0.0,0.5,1),(0.1,0.1,0.35,0.8),14)],
'06_apple':[('c','THE APPLE','',4),('s','crane_plate',(0.5,0.2,0.5,0.5),(0.6,0.35,0.3,0.3),14),('s','crane_240',None,(0.3,0.1,0.45,0.9),16),('s','rk_plate',None,(0.1,0.2,0.7,0.5),16),('c','A COFFIN OF GLASS','',5)],
'07_prince':[('s','crane_240',(0.2,0.0,0.8,1),(0.35,0.1,0.4,0.8),16),('s','rk_plate',(0.0,0.3,1,0.5),(0.3,0.4,0.5,0.3),14),('c','NO KISS','',4),('s','crane_248',None,(0.3,0.1,0.4,0.8),14),('s','crane_240',(0.0,0.0,0.6,1),None,12)],
'08_shoes':[('s','rk_mirror',None,(0.35,0.05,0.5,0.4),14),('c','IRON SHOES','heated in the fire',5),('s','crane_248',(0.2,0.0,0.6,1),(0.33,0.15,0.34,0.7),14),('s','khm1812',None,(0.3,0.25,0.4,0.4),12)],
'09_edit':[('s','grimms',None,(0.2,0.1,0.6,0.6),14),('c','1819','the second edition',5),('s','khm1812',None,(0.25,0.3,0.5,0.45),12),('s','crane_248',None,(0.0,0.1,0.5,0.8),12)],
'10_outro':[('s','rk_plate',None,(0.2,0.3,0.6,0.5),12),('s','crane_240',None,(0.4,0.0,0.6,1),10),('c','ONCE UPON A','DARKER TIME',6),('c','NEXT TIME','Sleeping Beauty',6)],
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
