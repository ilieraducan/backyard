from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
W,H=1280,720
pg=Image.open('hr/kress-08.png').convert('L')
w,h=pg.size
cr=pg.crop((int(w*.57),int(h*.46),int(w*.92),int(h*.70)))
cr=ImageOps.autocontrast(cr,cutoff=2)
# sepia paper look
cr=ImageOps.colorize(cr,(25,18,10),(236,224,196))
bg=Image.new('RGB',(W,H),(12,10,8))
s=H*0.98/cr.height; cr=cr.resize((int(cr.width*s),int(cr.height*s)))
if cr.width>W*0.62: 
    s=W*0.62/cr.width; cr=cr.resize((int(cr.width*s),int(cr.height*s)))
bg.paste(cr,(W-cr.width-10,(H-cr.height)//2))
# dark gradient on left
g=Image.new('L',(W,H)); gd=ImageDraw.Draw(g)
for x in range(W):
    gd.line([(x,0),(x,H)],fill=int(max(0,min(255,255*(1-(x-470)/260)))) )
bg=Image.composite(Image.new('RGB',(W,H),(8,6,5)),bg,g)
d=ImageDraw.Draw(bg)
def t(xy,txt,size,fill,sw=6):
    d.text(xy,txt,font=ImageFont.truetype(A,size),fill=fill,stroke_width=sw,stroke_fill='black')
t((40,40),'THE CIA',130,'white'); t((40,185),'PAID',130,'white'); t((40,330),'PSYCHICS',130,(235,40,40))
t((44,500),'PROJECT STARGATE',62,'white',4); t((44,585),'THE ENTIRE DECLASSIFIED STORY',40,(230,210,170),3)
# arrows/labels on image
t((W-560,H-80),'DRAWN BY A CIA PSYCHIC, 1974',42,(255,220,60),4)
# stamp
st=Image.new('RGBA',(520,130),(0,0,0,0)); sd=ImageDraw.Draw(st)
sd.rectangle([5,5,515,125],outline=(220,30,30,235),width=8)
sd.text((260,66),'DECLASSIFIED',font=ImageFont.truetype(A,80),fill=(220,30,30,235),anchor='mm')
st=st.rotate(12,expand=True,resample=Image.BICUBIC)
bg.paste(st,(W-st.width-10,-5),st)
bg.save('out/stargate_thumb.jpg',quality=88); print('ok')
