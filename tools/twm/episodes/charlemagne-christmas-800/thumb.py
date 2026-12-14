from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
I='/home/claude/twm_work/charlemagne/img/'
W,H=1280,720
def cover(im,w,h):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    return im.crop(((im.width-w)//2,(im.height-h)//2,(im.width-w)//2+w,(im.height-h)//2+h))
bg=cover(Image.open(I+'raph_coron_det.jpg').convert('RGB'),W,H).filter(ImageFilter.GaussianBlur(14)); bg=ImageEnhance.Brightness(bg).enhance(0.4)
L=cover(Image.open(I+'fouquet_coron.jpg').convert('RGB').crop((200,300,640,700)),660,600)
R=cover(Image.open(I+'durer.jpg').convert('RGB').crop((0,0,580,640)),660,600)
def fade(im,side):
    m=Image.new('L',im.size,255);d=ImageDraw.Draw(m)
    for x in range(200):
        a=int(255*x/200); xx=im.width-1-x if side=='r' else x
        d.line((xx,0,xx,im.height),fill=a)
    return m
bg.paste(L,(0,120),fade(L,'r')); bg.paste(R,(W-660,120),fade(R,'l'))
d=ImageDraw.Draw(bg)
def f(sz):
    ft=ImageFont.truetype('/home/claude/backyard/tools/twm/fonts/Cinzel.ttf',sz)
    try: ft.set_variation_by_axes([800])
    except: pass
    return ft
def txt(xy,t,sz,col,sw=7):
    d.text(xy,t,font=f(sz),fill=col,anchor='mm',stroke_width=sw,stroke_fill=(0,0,0))
txt((W/2,80),'THE CHRISTMAS CROWN',70,(255,255,255))
txt((W/2,185),'CHARLEMAGNE',132,(232,196,120),9)
txt((W/2,655),'CHRISTMAS DAY 800 · ROME',54,(255,255,255))
bg.save('/home/claude/backyard/tools/twm/out/charlemagne_thumb.jpg',quality=92)
