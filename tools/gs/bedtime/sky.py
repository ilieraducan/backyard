import numpy as np, subprocess, math, os
SNOW=os.environ.get('SNOW')=='1'
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H,FPS,SEC=1920,1080,15,120; N=FPS*SEC
rng=np.random.default_rng(7)
# background gradient
y=np.linspace(0,1,H)[:,None]
top=np.array([8,12,38]);bot=np.array([38,40,92])
bg=(top*(1-y[...,None])+bot*y[...,None]).repeat(W,1).astype(np.float32)
# stars
ns=520; sx=rng.integers(0,W,ns); sy=(rng.random(ns)**1.6*H*0.78).astype(int)
sb=rng.uniform(0.35,1,ns); sz=rng.choice([1,1,1,2,2,3],ns); per=rng.choice([1,2,3,4,5,6],ns); ph=rng.random(ns)*2*np.pi
# moon + glow layer
moon=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(moon)
mx,my,mr=1480,250,95
for r,a in [(330,18),(240,28),(170,40)]:
    d.ellipse([mx-r,my-r,mx+r,my+r],fill=(200,210,255,a))
moon=moon.filter(ImageFilter.GaussianBlur(60)); d=ImageDraw.Draw(moon)
d.ellipse([mx-mr,my-mr,mx+mr,my+mr],fill=(250,246,225,255))
for cx,cy,cr in [(mx-30,my-20,18),(mx+25,my+30,12),(mx+35,my-35,9),(mx-10,my+45,8)]:
    d.ellipse([cx-cr,cy-cr,cx+cr,cy+cr],fill=(232,228,205,255))
# cloud tile (960 wide, repeats)
TW=960; tile=Image.new('RGBA',(TW,H),(0,0,0,0)); d=ImageDraw.Draw(tile)
for _ in range(9):
    cx=rng.integers(0,TW); cy=rng.integers(120,520); 
    for k in range(6):
        ox,oy=rng.integers(-110,110),rng.integers(-25,25); r=rng.integers(40,85)
        for dx in (-TW,0,TW):
            d.ellipse([cx+ox+dx-r*1.6,cy+oy-r*0.7,cx+ox+dx+r*1.6,cy+oy+r*0.7],fill=(150,160,215,34))
tile=tile.filter(ImageFilter.GaussianBlur(22))
clouds=Image.new('RGBA',(W+TW,H)); 
for i in range(0,W+TW,TW): clouds.paste(tile,(i,0))
# foreground hills + house
fg=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(fg)
pts=[(0,H)]+[(x, 900+40*math.sin(x/260)+25*math.sin(x/97)) for x in range(0,W+1,8)]+[(W,H)]
d.polygon(pts,fill=(10,14,32,255))
pts2=[(0,H)]+[(x, 960+30*math.sin(x/180+1)+15*math.sin(x/61)) for x in range(0,W+1,8)]+[(W,H)]
d.polygon(pts2,fill=(5,8,20,255))
hx,hy=420,850
d.rectangle([hx,hy,hx+120,hy+90],fill=(5,8,20,255)); d.polygon([(hx-15,hy),(hx+60,hy-60),(hx+135,hy)],fill=(5,8,20,255))
d.rectangle([hx+88,hy-48,hx+104,hy-12],fill=(5,8,20,255))
win=Image.new('RGBA',(W,H),(0,0,0,0)); dw=ImageDraw.Draw(win)
dw.ellipse([hx+20,hy+5,hx+80,hy+65],fill=(255,200,110,70)); win=win.filter(ImageFilter.GaussianBlur(14)); dw=ImageDraw.Draw(win)
dw.rectangle([hx+38,hy+22,hx+62,hy+50],fill=(255,206,120,255))
for t in range(1,3): pass
# trees
for tx in [250,300,1650,1710,1760,1240]:
    ty=905+40*math.sin(tx/260)+25*math.sin(tx/97)-5
    d.polygon([(tx-30,ty+10),(tx,ty-110),(tx+30,ty+10)],fill=(4,7,18,255))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf',30)
d.text((W-470,H-62),"Grandpa's Bedtime Stories",font=font,fill=(200,205,240,150))

def arr(im): a=np.asarray(im).astype(np.float32); return a[...,:3], a[...,3:4]/255.0
mC,mA=arr(moon); fC,fA=arr(fg); wC,wA=arr(win)
cC,cA=arr(clouds)
nf=260; fx=rng.uniform(0,W,nf); fy=rng.uniform(0,H,nf); fk=rng.choice([1,1,2],nf); fsz=rng.choice([1,2,2,3],nf); fph=rng.random(nf)*2*np.pi; fa=rng.uniform(0.35,0.8,nf)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-g','150','loop.mp4'],stdin=subprocess.PIPE)
for f in range(N):
    t=f/N
    img=bg.copy()
    br=sb*(0.55+0.45*np.sin(2*np.pi*per*t+ph))
    for s_ in (1,2,3):
        m=sz==s_
        for dx in range(s_):
            for dy in range(s_):
                yy=np.clip(sy[m]+dy,0,H-1); xx=np.clip(sx[m]+dx,0,W-1)
                img[yy,xx]=np.maximum(img[yy,xx],(br[m,None]*np.array([255,250,235])))
    img=img*(1-mA)+mC*mA
    off=int(t*TW); img=img*(1-cA[:,off:off+W])+cC[:,off:off+W]*cA[:,off:off+W]
    if 0.42<t<0.47:
        k=(t-0.42)/0.05; ss=Image.new('RGBA',(W,H),(0,0,0,0)); d2=ImageDraw.Draw(ss)
        x0,y0=300+900*k,120+260*k
        for j in range(14):
            a=int(220*(1-j/14)*max(0,1-abs(k-0.5)*1.8))
            d2.line([x0-j*14,y0-j*4,x0-(j+1)*14,y0-(j+1)*4],fill=(255,255,240,a),width=2)
        sC,sA=arr(ss); img=img*(1-sA)+sC*sA
    if SNOW:
        yy0=(fy+fk*t*H*2)%H; xx0=(fx+18*np.sin(2*np.pi*(2*t)+fph)+W)%W
        for s_ in (1,2,3):
            m=fsz==s_
            for dx in range(s_):
                for dy in range(s_):
                    yy=np.clip(yy0[m].astype(int)+dy,0,H-1); xx=np.clip(xx0[m].astype(int)+dx,0,W-1)
                    img[yy,xx]=img[yy,xx]*(1-fa[m,None])+np.array([235,240,255])*fa[m,None]
    img=img*(1-fA)+fC*fA
    fl=0.9+0.1*math.sin(2*math.pi*6*t); a=wA*fl
    img=img*(1-a)+wC*a
    p.stdin.write(img.clip(0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait();print('done')
