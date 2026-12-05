from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
I='/home/claude/twm_work/hannibal-cannae/img/'
W,H=1280,720
def cover(im,w,h):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    return im.crop(((im.width-w)//2,(im.height-h)//2,(im.width-w)//2+w,(im.height-h)//2+h))
bg=cover(Image.open(I+'trumbull.jpg').convert('RGB'),W,H).filter(ImageFilter.GaussianBlur(14)); bg=ImageEnhance.Brightness(bg).enhance(0.45)
L=cover(Image.open(I+'fresco.jpg').convert('RGB').crop((560,0,1500,1000)),700,580)
R=cover(Image.open(I+'trumbull.jpg').convert('RGB').crop((780,440,1560,1200)),700,580)
def fade(im,side):
    m=Image.new('L',im.size,255);d=ImageDraw.Draw(m)
    for x in range(200):
        a=int(255*x/200); xx=im.width-1-x if side=='r' else x
        d.line((xx,0,xx,im.height),fill=a)
    return m
bg.paste(L,(0,140),fade(L,'r')); bg.paste(R,(W-700,140),fade(R,'l'))
d=ImageDraw.Draw(bg)
def f(sz):
    ft=ImageFont.truetype('/home/claude/backyard/tools/twm/fonts/Cinzel.ttf',sz)
    try: ft.set_variation_by_axes([800])
    except: pass
    return ft
def txt(xy,t,sz,col,sw=7):
    d.text(xy,t,font=f(sz),fill=col,anchor='mm',stroke_width=sw,stroke_fill=(0,0,0))
txt((W/2,78),'THE PERFECT',70,(255,255,255))
txt((W/2,175),'TRAP',140,(232,196,120),9)
txt((W/2,380),'VS',96,(210,50,45))
txt((W/2,655),'CANNAE · 216 BC',58,(255,255,255))
bg.save('/home/claude/backyard/tools/twm/out/hannibal-cannae_thumb.jpg',quality=92)
bg.save('/tmp/claude-0/-home-claude/da2ee932-3ae8-5b52-9f88-60b2183cdab0/scratchpad/thumb.jpg',quality=80)
