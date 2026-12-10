import cv2, numpy as np, subprocess, os, glob, sys
W,H,FPS=1920,1080,24
TEMPO=0.92; GAP=1.2
BG=np.array([20,14,18],np.uint8)  # BGR dark plum
FONT='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf'
CINZEL='/root/.fonts/Cinzel.ttf'
ENC=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS)]
os.makedirs('seg',exist_ok=True)
CAP={'doves_zick':'Alexander Zick, Aschenputtel (c. 1880s) · public domain','dore_slipper':'Gustave Doré, Cendrillon (1867) · public domain',
 'dore_ball':'Gustave Doré, Cendrillon (1867) · public domain','dore_ball2':'Gustave Doré, Cendrillon · public domain','eagle':'Rhodopis’ sandal and the eagle, Dutch print c. 1635 · Rijksmuseum, CC0',
 'grimms':'Jacob and Wilhelm Grimm, by Elisabeth Jerichau-Baumann (1855) · public domain','khm1812':'Kinder- und Hausmärchen, first edition, 1812 · public domain',
 'crane_birds':'Walter Crane, Household Stories (1882) · public domain','crane_shoe':'Walter Crane, Household Stories (1882) · public domain',
 'dulac_hearth':'Edmund Dulac (1910) · public domain','dulac_ball':'Edmund Dulac (1910) · public domain','dulac_slipper':'Edmund Dulac (1910) · public domain',
 'dulac_night':'Edmund Dulac (1910) · public domain','hr_tower':'W. Heath Robinson (1921) · public domain','hr_godmother':'W. Heath Robinson, Old-Time Stories (1921) · public domain',
 'hr_coach':'W. Heath Robinson, Old-Time Stories (1921) · public domain','hr_dance':'W. Heath Robinson, Old-Time Stories (1921) · public domain',
 'hr_slipper':'W. Heath Robinson, Old-Time Stories (1921) · public domain','hr_sister':'W. Heath Robinson, Old-Time Stories (1921) · public domain',
 'welsh_slipper':'The Tales of Mother Goose (1901) · public domain'}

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
'00_hook':[('s','dore_slipper',(0.25,0.45,0.5,0.45),(0.35,0.62,0.3,0.3),10),('s','dulac_night',None,(0.2,0.4,0.6,0.5),9),('s','crane_shoe',None,None,7),('s','khm1812',(0.3,0.08,0.65,0.6),(0.38,0.2,0.5,0.25),9),('c','ONCE UPON A','DARKER TIME',5),('s','hr_tower',None,None,7)],
'01_known':[('c','PARIS, 1697','Charles Perrault',5),('s','hr_godmother',None,None,9),('s','hr_coach',None,None,8),('s','hr_dance',None,None,8),('s','dulac_ball',None,(0.2,0.25,0.6,0.5),10),('s','welsh_slipper',None,(0.2,0.3,0.6,0.5),10),('s','dore_ball2',None,None,8)],
'02_grimm':[('c','GERMANY, 1812','Jacob and Wilhelm Grimm',5),('s','grimms',None,(0.15,0.1,0.7,0.5),12),('s','khm1812',None,(0.35,0.15,0.6,0.35),12),('s','dulac_night',(0.0,0.3,1,0.6),None,10),('s','dulac_hearth',None,(0.25,0.4,0.5,0.45),14),('s','hr_sister',None,None,10),('s','dulac_night',None,(0.4,0.5,0.5,0.4),12)],
'03_ball':[('s','doves_zick',None,(0.2,0.05,0.6,0.45),14),('s','crane_birds',None,None,9),('s','doves_zick',(0.1,0.5,0.8,0.4),(0.3,0.6,0.5,0.3),12),('s','dore_ball',None,(0.3,0.3,0.4,0.4),14),('s','hr_dance',None,None,9),('s','hr_tower',None,(0.2,0.2,0.6,0.5),12),('s','dulac_slipper',None,None,12)],
'04_slipper':[('s','dulac_slipper',(0.1,0.3,0.8,0.5),None,10),('s','welsh_slipper',None,(0.35,0.55,0.4,0.35),12),('s','dore_slipper',None,(0.3,0.55,0.4,0.35),14),('s','crane_shoe',None,None,10),('s','dulac_night',None,(0.3,0.4,0.5,0.4),12),('s','hr_slipper',None,None,10),('s','dore_slipper',(0.2,0.1,0.6,0.4),(0.3,0.2,0.4,0.3),12),('s','dulac_hearth',None,None,11)],
'05_wedding':[('s','doves_zick',(0.0,0.0,1,0.4),(0.3,0.0,0.45,0.3),14),('s','dore_ball',None,(0.1,0.2,0.5,0.5),12),('s','dulac_night',None,None,10),('s','khm1812',(0.3,0.1,0.65,0.6),(0.33,0.45,0.6,0.3),11),('s','grimms',None,None,10)],
'06_basile':[('c','NAPLES, 1634','Giambattista Basile',5),('s','hr_tower',None,(0.2,0.3,0.6,0.5),12),('s','dulac_hearth',(0.0,0.2,1,0.6),(0.4,0.5,0.4,0.3),14),('s','dulac_night',None,(0.5,0.5,0.4,0.4),14),('s','hr_sister',None,None,10),('s','dulac_ball',None,None,12),('s','crane_shoe',None,None,10),('s','dulac_slipper',None,(0.2,0.3,0.5,0.4),10)],
'07_roots':[('c','CHINA, c. 860','Duan Chengshi',5),('s','dulac_night',(0.2,0.0,0.8,0.6),None,14),('c','EGYPT','as told by Strabo',4),('s','eagle',(0.0,0.15,1,0.6),(0.15,0.3,0.6,0.35),16),('s','dore_ball2',None,None,10)],
'08_outro':[('s','welsh_slipper',None,None,9),('s','dore_ball',(0.0,0.0,1,1),(0.25,0.3,0.5,0.4),10),('s','dulac_night',None,None,10),('c','ONCE UPON A','DARKER TIME',6),('c','NEXT TIME','The Little Mermaid',6)],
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
