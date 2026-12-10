from PIL import Image,ImageFilter,ImageEnhance,ImageDraw,ImageOps
import sys
W,H=1920,1080
# id: (crop box as fractions l,t,r,b)
C={'001':(0,0,1,1),'002':(0,0,1,.97),'003':(0,0,1,.80),'004':(0,0,1,.88),'005':(0,0,1,.88),'007':(0,0,1,.88),
'011':(0,0,1,.86),'013':(0,0,1,.85),'016':(0,0,1,.92),'017':(0,0,1,.92),'019':(0,0,1,.86),'021':(0,0,1,.92),'022':(0,0,1,.88),
'026':(0,0,1,.89),'027':(0,0,1,.88),'030':(0,0,1,.93),'032':(0,0,1,.86),'034':(0,0,1,.88),'036':(0,0,1,.88),'037':(0,0,1,.88),
'038':(0,0,1,.88),'040':(0,0,1,.88),'045':(0,0,1,.88),'046':(0,0,1,.88),'049':(0,0,1,.86),'054':(0,0,1,.88),'055':(0,0,1,.88),
'056':(0,0,1,.88),'057':(0,0,1,.88),'063':(0,0,1,.88),'067':(0,0,1,.84),'068':(0,0,1,.88),'071':(0,0,1,.88),'075':(0,0,1,.84),'076':(0,0,1,.84)}
for k,(l,t,r,b) in C.items():
    im=Image.open(f'src/g/{k}.jpg').convert('RGB'); w,h=im.size
    im=im.crop((int(l*w),int(t*h),int(r*w),int(b*h)))
    s=min(1700/im.width,940/im.height, 2.6)
    fg=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    bg=im.resize((W,int(W*im.height/im.width))) if im.width/im.height<W/H else im.resize((int(H*im.width/im.height),H))
    bg=bg.crop((0,0,W,H)).resize((W,H)).filter(ImageFilter.GaussianBlur(30)); bg=ImageEnhance.Brightness(bg).enhance(0.32)
    pad=14; fr=ImageOps.expand(fg,pad,fill=(236,228,210))
    sh=Image.new('RGBA',(fr.width+40,fr.height+40),(0,0,0,0)); d=ImageDraw.Draw(sh); d.rectangle((20,20,fr.width+20,fr.height+20),fill=(0,0,0,170)); sh=sh.filter(ImageFilter.GaussianBlur(14))
    x=(W-fr.width)//2; y=(H-fr.height)//2
    bg.paste(sh,(x-12,y-8),sh); bg.paste(fr,(x,y))
    bg.save(f'img/{k}.jpg',quality=92)
print('ok',len(C))
