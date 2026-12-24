"""Title/fact cards and 'paper' document cards (PIL)."""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
R='/root/.fonts/RussoOne-Regular.ttf'; O='/root/.fonts/Oswald.ttf'
OUT='/home/claude/sp/cards/'; os.makedirs(OUT,exist_ok=True)
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def _bg(bg,W,H):
    if bg:
        im=Image.open(bg).convert('RGB'); s=max(W/im.width,H/im.height)
        im=im.resize((int(im.width*s)+1,int(im.height*s)+1)); x=(im.width-W)//2; y=(im.height-H)//2
        im=im.crop((x,y,x+W,y+H)); im=ImageEnhance.Brightness(im).enhance(0.38).filter(ImageFilter.GaussianBlur(2))
    else: im=Image.new('RGB',(W,H),(14,14,18))
    return im
def card(name, lines, bg=None, sub=None, W=1920, H=1080):
    p=OUT+name+'.png'
    im=_bg(bg,W,H); d=ImageDraw.Draw(im)
    size=150 if W>H else 120; L=[l for l in lines]
    fonts=[]
    for l in L:
        t=l.lstrip('*'); s=size; f=ImageFont.truetype(R,s)
        while f.getlength(t)>W*0.88: s-=6; f=ImageFont.truetype(R,s)
        fonts.append((t,f,s,l.startswith('*')))
    tot=sum(s*1.18 for _,_,s,_ in fonts)+(80 if sub else 0); y=(H-tot)/2 - (0 if W>H else 120)
    for t,f,s,red in fonts:
        d.text((W/2,y),t,font=f,fill=(235,45,45) if red else 'white',anchor='mt',stroke_width=6,stroke_fill='black'); y+=s*1.18
    if sub:
        f=ImageFont.truetype(O,46 if W>H else 50)
        try: f.set_variation_by_name('Bold')
        except Exception: pass
        for ln in textwrap.wrap(sub, 60 if W>H else 34):
            d.text((W/2,y+30),ln,font=f,fill=(230,230,230),anchor='mt',stroke_width=3,stroke_fill='black'); y+=62
    im.save(p); return p
def paper(name, text, src, head=None, hl=None, W=1920, H=1080):
    p=OUT+name+'.png'
    im=Image.new('RGB',(W,H),(20,20,24)); d=ImageDraw.Draw(im)
    pw,ph=int(W*0.72),int(H*0.86); x0=(W-pw)//2; y0=(H-ph)//2
    d.rectangle((x0+12,y0+12,x0+pw+12,y0+ph+12),fill=(5,5,5)); d.rectangle((x0,y0,x0+pw,y0+ph),fill=(236,229,210))
    fm=ImageFont.truetype(MONO,54); fh=ImageFont.truetype(MONO,34); fs=ImageFont.truetype(MONO,26)
    y=y0+50
    if head:
        for ln in textwrap.wrap(head,52): d.text((x0+60,y),ln,font=fh,fill=(40,40,40)); y+=46
        d.line((x0+60,y+10,x0+pw-60,y+10),fill=(80,80,80),width=3); y+=50
    hl=hl or []
    words=text.split(); lines=[]; cur=''
    for w in words:
        if fm.getlength(cur+' '+w)>pw-120: lines.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    lines.append(cur)
    ystart=y+max(0,(y0+ph-140-y-len(lines)*74)//2)
    y=ystart
    for ln in lines:
        d.text((x0+60,y),ln,font=fm,fill=(25,25,25)); y+=74
    # highlight phrases (underline in red) — simple: redraw lines containing phrase parts
    y=ystart
    full=' '.join(lines)
    for ln in lines:
        for h in hl:
            i=ln.find(h.split()[0]) if h.split()[0] in ln else -1
            for part in [h]:
                if part in ln:
                    a=ln.index(part); xa=x0+60+fm.getlength(ln[:a]); xb=xa+fm.getlength(part)
                    d.rectangle((xa-4,y+60,xb+4,y+67),fill=(200,30,30))
        y+=74
    sl=textwrap.wrap(src,84)
    for k,ln in enumerate(sl): d.text((x0+60,y0+ph-40-38*(len(sl)-k)),ln,font=fs,fill=(90,60,60))
    st=ImageFont.truetype(R,60); d.text((x0+pw-60,y0+40),'DECLASSIFIED',font=ImageFont.truetype(R,34),fill=(190,30,30),anchor='ra')
    im.save(p); return p
