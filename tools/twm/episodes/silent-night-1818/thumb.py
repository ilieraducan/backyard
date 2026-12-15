from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
I='/home/claude/twm_work/silent/img/'
W,H=1280,720
def cover(im,w,h):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    return im.crop(((im.width-w)//2,(im.height-h)//2,(im.width-w)//2+w,(im.height-h)//2+h))
bg=cover(Image.open(I+'f_friedric_2_204fried.jpg').convert('RGB'),W,H).filter(ImageFilter.GaussianBlur(14)); bg=ImageEnhance.Brightness(bg).enhance(0.4)
L=cover(Image.open(I+'f_friedric_2_202fried.jpg').convert('RGB').crop((150,0,1050,850)),660,600)
R=cover(Image.open(I+'h_honthors_1_08adorsh.jpg').convert('RGB').crop((250,150,950,900)),660,600)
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
txt((W/2,80),'THE TRUE STORY OF',70,(255,255,255))
txt((W/2,185),'SILENT NIGHT',140,(232,196,120),9)
txt((W/2,655),'CHRISTMAS EVE 1818 · OBERNDORF',52,(255,255,255))
bg.save('/home/claude/backyard/tools/twm/out/silent_night_thumb.jpg',quality=92)
