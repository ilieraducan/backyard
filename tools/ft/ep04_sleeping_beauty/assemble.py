import cv2, numpy as np, subprocess, os, glob, sys
W,H,FPS=1920,1080,24
TEMPO=0.92; GAP=1.2
BG=np.array([20,14,18],np.uint8)  # BGR dark plum
FONT='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf'
CINZEL='/root/.fonts/Cinzel.ttf'
ENC=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS)]
os.makedirs('seg',exist_ok=True)
RK='Arthur Rackham, The Sleeping Beauty (1920) · public domain'; CL='Harry Clarke, The Fairy Tales of Charles Perrault (1922) · public domain'
CAP={k:RK for k in ['rk_000','rk_007','rk_024','rk_035','rk_036','rk_041','rk_044','rk_053','rk_065','rk_066','rk_070','rk_076','rk_077','rk_085','rk_086','rk_090','rk_096','rk_103','rk_104']}
CAP.update({k:CL for k in ['cl_58','cl_59','cl_66','cl_70','cl_74']})
CAP.update({'khm1812':'Kinder- und Hausmärchen, first edition, 1812 · public domain','grimms':'Jacob and Wilhelm Grimm, by Elisabeth Jerichau-Baumann (1855) · public domain'})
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
'00_hook':[('s','rk_000',(0.05,0.2,0.9,0.4),(0.2,0.28,0.6,0.25),9),('c','ONCE UPON A','DARKER TIME',4),('s','cl_58',(0.0,0.4,1,0.6),(0.2,0.55,0.6,0.35),8)],
'01_known':[('s','rk_007',(0.0,0.0,1,0.5),(0.2,0.05,0.6,0.3),12),('s','grimms',None,(0.25,0.15,0.6,0.6),9),('s','cl_59',(0.0,0.1,1,0.6),(0.1,0.2,0.6,0.35),10),('c','NAPLES, 1634','Sun, Moon and Talia',5),('s','rk_053',None,(0.15,0.2,0.6,0.5),10)],
'02_talia':[('s','rk_007',(0.0,0.05,1,0.55),(0.35,0.1,0.55,0.35),14),('c','A SPLINTER OF FLAX','',4),('s','rk_041',None,(0.2,0.1,0.6,0.5),10),('s','rk_070',(0.0,0.2,1,0.6),(0.2,0.25,0.6,0.35),12),('s','rk_000',(0.05,0.15,0.9,0.5),(0.15,0.25,0.6,0.3),14)],
'03_king':[('s','rk_024',(0.0,0.0,1,0.6),(0.3,0.05,0.6,0.35),12),('s','rk_044',(0.0,0.3,1,0.7),(0.2,0.45,0.6,0.35),12),('s','rk_096',(0.0,0.1,1,0.7),(0.25,0.2,0.55,0.4),12),('c','NO KISS','',4),('s','cl_58',(0.0,0.45,1,0.5),(0.25,0.6,0.55,0.3),12)],
'04_twins':[('c','NINE MONTHS LATER','',4),('s','rk_104',(0.0,0.0,1,0.5),(0.15,0.05,0.6,0.3),14),('s','rk_103',(0.0,0.1,1,0.6),(0.3,0.15,0.6,0.3),14),('s','rk_065',(0.0,0.0,1,0.6),(0.1,0.1,0.6,0.35),12)],
'05_queen':[('s','rk_090',(0.0,0.1,1,0.6),(0.3,0.25,0.6,0.35),12),('s','rk_066',(0.0,0.0,1,0.6),(0.0,0.05,0.6,0.35),12),('c','AND THE KING','is married',5),('s','rk_036',(0.0,0.15,1,0.6),(0.0,0.25,0.6,0.35),12),('s','rk_065',(0.0,0.5,1,0.5),(0.3,0.6,0.6,0.35),12)],
'06_fire':[('s','rk_066',(0.0,0.5,1,0.5),(0.25,0.6,0.6,0.3),14),('c','EAT','for you are eating what is yours',5),('s','rk_035',(0.0,0.15,1,0.6),(0.2,0.25,0.6,0.35),14),('s','rk_053',None,(0.3,0.3,0.5,0.45),14),('s','rk_036',(0.0,0.2,1,0.6),(0.3,0.3,0.6,0.35),14),('s','rk_104',(0.0,0.4,1,0.6),(0.2,0.5,0.6,0.35),14)],
'07_perrault':[('c','PARIS, 1697','The Sleeping Beauty in the Wood',5),('s','cl_59',(0.0,0.0,1,0.6),(0.2,0.05,0.5,0.3),14),('s','cl_66',(0.0,0.15,1,0.6),(0.1,0.3,0.6,0.35),14),('s','cl_74',(0.0,0.1,1,0.6),(0.2,0.2,0.6,0.35),14),('c','SAUCE ROBERT','',4),('s','cl_70',(0.0,0.2,1,0.6),(0.3,0.3,0.6,0.35),16),('s','rk_041',None,(0.25,0.2,0.5,0.45),10)],
'08_grimm':[('s','grimms',None,(0.2,0.1,0.6,0.6),9),('s','rk_035',(0.0,0.1,1,0.6),(0.4,0.2,0.55,0.35),12),('s','rk_065',(0.0,0.1,1,0.6),None,10),('s','rk_076',(0.0,0.1,1,0.3),(0.1,0.3,0.8,0.25),10),('s','rk_077',None,(0.1,0.2,0.6,0.5),10),('s','rk_085',(0.0,0.2,1,0.6),(0.3,0.25,0.6,0.35),12),('s','rk_086',(0.0,0.1,1,0.6),(0.2,0.2,0.6,0.35),12)],
'09_edit':[('s','rk_000',None,(0.1,0.2,0.8,0.4),10),('c','1634 · 1697 · 1812','',5),('s','cl_66',None,(0.3,0.1,0.6,0.4),12),('s','rk_077',None,(0.25,0.3,0.5,0.45),10)],
'10_outro':[('s','rk_086',None,(0.2,0.3,0.6,0.4),10),('c','ONCE UPON A','DARKER TIME',6),('c','NEXT TIME','Little Red Riding Hood',6)],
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
