import json, wave, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
D='/home/claude/android/dlg1/'
L=json.load(open(D+'lines.json'))
src=cv2.imread('d7e3.png')[:,:,:3]; S=W/src.shape[1]
base=cv2.resize(src,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
OY=(base.shape[0]-H)//2; base=np.ascontiguousarray(base[OY:OY+H])
def P(x,y): return x*S, y*S-OY
# per android, measured on the 768x1376 source
MOUTH={'A':P(236,629.5)+(10*S,),'B':P(565,626.5)+(11*S,)}
NECK={'A':P(175,681),'B':P(607,665)}
FACE={'A':P(225,600),'B':P(585,595)}
COL={'A':(70,165,255),'B':(255,190,110)}      # BGR amber / blue
NAME={'A':'NOVA','B':'ORION'}
# ---- audio
pcm=b''; segs=[]; t=0.6
pcm+=b'\0\0'*int(24000*0.6)
for i,(sp,txt) in enumerate(L):
    w=wave.open(f'{D}l{i:02d}.wav'); a=w.readframes(w.getnframes()); w.close()
    d=len(a)/2/24000; gap=0.3
    pcm+=a+b'\0\0'*int(24000*gap); segs.append((t,t+d,sp,txt,d)); t+=d+gap
total=t+0.5; pcm+=b'\0\0'*int(24000*0.5)
w=wave.open('voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
sig=np.frombuffer(pcm,dtype=np.int16).astype(np.float32)/32768; spf=24000//FPS; nf=int(total*FPS)
env=np.array([np.sqrt(np.mean(sig[i*spf:(i+1)*spf]**2)) if i*spf<len(sig) else 0 for i in range(nf)])
env=np.clip(env/np.percentile(env[env>0.01],90),0,1)
mo=np.convolve(env,[0.25,0.5,0.25],'same')                 # mouth openness 0..1
mo=np.where(mo<0.12,0,mo)
def speaker(tt):
    for s in segs:
        if s[0]-0.05<=tt<s[1]+0.05: return s
    return None
# ---- mouth: jaw drop by local remap + dark cavity
R=60
def mouth(fr,k,o):
    if o<=0: return
    cx,cy,hw=MOUTH[k]; dmax=11.0
    x0,y0=int(cx-R),int(cy-R); roi=fr[y0:y0+2*R,x0:x0+2*R]
    yy,xx=np.mgrid[0:2*R,0:2*R].astype(np.float32); lx=xx+x0-cx; ly=yy+y0-cy
    wx=np.exp(-(lx/(hw*1.5))**2); d=dmax*o
    wy=np.where(ly<0,0,np.where(ly<30,1,np.exp(-((ly-30)/18)**2)))
    dy=d*wx*wy
    out=cv2.remap(roi,xx,(yy-dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    cav=np.zeros((2*R,2*R),np.float32)
    cv2.ellipse(cav,(R,int(R+d*0.45)),(int(hw*0.85),max(1,int(d*0.55))),0,0,360,1.0,-1,cv2.LINE_AA)
    cav=cv2.GaussianBlur(cav,(0,0),1.2)[...,None]
    dark=np.array([28,24,26],np.float32)
    out=(out.astype(np.float32)*(1-cav*0.92)+dark*cav*0.92)
    # thin teeth highlight at top of cavity
    if d>3:
        th=np.zeros((2*R,2*R),np.float32); cv2.ellipse(th,(R,R+1),(int(hw*0.6),1),0,0,360,1.0,-1,cv2.LINE_AA)
        th=cv2.GaussianBlur(th,(0,0),0.8)[...,None]; out=out*(1-th*0.5)+np.array([200,200,205],np.float32)*th*0.5
    fr[y0:y0+2*R,x0:x0+2*R]=np.clip(out,0,255).astype(np.uint8)
GL={}
for k in 'AB':
    g=np.zeros((H//4,W//4,3),np.uint8); x,y=NECK[k]
    cv2.ellipse(g,(int(x/4),int(y/4)),(9,4),0,0,360,COL[k],-1); GL[k]=cv2.resize(cv2.GaussianBlur(g,(0,0),5),(W,H))
# ---- text
def layer(txt,size,col,wid=990,stroke=8):
    im=Image.new('RGBA',(W,size*2+20),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,size)
    while d.textlength(txt,font=f)>wid: size-=3; f=ImageFont.truetype(FB,size)
    d.text((W//2,im.height//2),txt,font=f,fill=col,anchor='mm',stroke_width=stroke,stroke_fill=(0,0,0)); return np.array(im)
def blend(fr,ly,y,x=0,alpha=1.0):
    h,w=ly.shape[:2]; rgb=ly[:,:,:3][:,:,::-1].astype(np.float32); a=ly[:,:,3:4].astype(np.float32)/255*alpha
    roi=fr[y:y+h,x:x+w].astype(np.float32); fr[y:y+h,x:x+w]=(roi*(1-a)+rgb*a).astype(np.uint8)
title=layer('IF I WERE HUMAN',96,(255,255,255)); sub=layer('THE ANDROID PODCAST  ·  EP. 1',38,(150,220,255),stroke=6)
q=layer('"WHAT WOULD YOU DO WITH YOUR FIRST PAYCHECK?"',40,(255,215,90),stroke=6)
tags={k:layer(NAME[k],46,tuple(int(c) for c in COL[k][::-1]),wid=400,stroke=6) for k in 'AB'}
caps=[]
for st,en,sp,txt,d in segs:
    ws=txt.split(); ch=[ws[i:i+3] for i in range(0,len(ws),3)]; wt=[sum(len(x)+2 for x in c) for c in ch]; tt=sum(wt); c0=st
    for c,ww in zip(ch,wt): dd=d*ww/tt; caps.append((c0,c0+dd,sp,' '.join(c).upper())); c0+=dd
cc={}
# ---- camera: wide two-shot, eases toward the speaker
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
cam=[1.0,W/2,H/2]; tgt=list(cam)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','voice.wav',
 '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','loudnorm=I=-14:TP=-1.5','podcast_free.mp4'],stdin=subprocess.PIPE)
for i in range(nf):
    tt=i/FPS; s=speaker(tt); sp=s[2] if s else None
    fr=base.copy()
    if sp:
        mouth(fr,sp,mo[i])
        fr=cv2.addWeighted(fr,1.0,GL[sp],0.4+1.1*env[i],0)
    # camera target: every 3rd line stays wide, otherwise lean to speaker
    idx=segs.index(s) if s else -1
    if sp and idx%3!=2: fx,fy=FACE[sp]; tgt=[1.22,W/2+(fx-W/2)*0.55,fy+120]
    elif sp: tgt=[1.05,W/2,H/2]
    k=0.06; cam=[c+(g-c)*k for c,g in zip(cam,tgt)]
    z=cam[0]*(1+0.004*np.sin(tt*0.8)); cx,cy=cam[1],cam[2]
    tx=W/2-cx*z; ty=H/2-cy*z
    tx=min(0,max(W-W*z,tx)); ty=min(0,max(H-H*z,ty))
    fr=cv2.warpAffine(fr,np.float32([[z,0,tx],[0,z,ty]]),(W,H),flags=cv2.INTER_LINEAR)
    blend(fr,title,40); blend(fr,sub,170); blend(fr,q,250)
    if sp:
        fx,fy=FACE[sp]; px=int(fx*z+tx); py=int((fy-150)*z+ty)
        tg=tags[sp]; h,w=tg.shape[:2]; px=min(max(px-w//2,0),0)  # full-width layer, shift via crop
        off=int(fx*z+tx-W//2); tg2=np.roll(tg,off,axis=1)
        if off>0: tg2[:,:off]=0
        else: tg2[:,W+off:]=0
        blend(fr,tg2,max(330,py-h//2))
    c=[x for x in caps if x[0]<=tt<x[1]]
    if c:
        key=(c[0][2],c[0][3])
        if key not in cc: cc[key]=layer(key[1],82,(255,255,255) if key[0]=='A' else (255,230,80))
        blend(fr,cc[key],1540)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('done',round(total,1))
