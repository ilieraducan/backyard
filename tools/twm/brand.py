from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
NAVY=(14,22,38); GOLD=(212,175,95); GOLD2=(240,212,150); DIM=(120,100,60)
def font(size, w=700):
    f=ImageFont.truetype('fonts/Cinzel.ttf', size)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def globe(d, cx, cy, r, w, col=GOLD):
    d.ellipse((cx-r,cy-r,cx+r,cy+r), outline=col, width=w)
    for k in (-2,-1,1,2):  # latitudes
        y=cy+k*r/3; hw=math.sqrt(max(r*r-(y-cy)**2,0))
        d.ellipse((cx-hw, y-hw*0.12, cx+hw, y+hw*0.12), outline=col, width=max(1,w//2))
    d.line((cx-r,cy,cx+r,cy), fill=col, width=max(1,w//2))
    for k in (0.35,0.7):  # meridians
        d.ellipse((cx-r*k, cy-r, cx+r*k, cy+r), outline=col, width=max(1,w//2))
    d.line((cx,cy-r,cx,cy+r), fill=col, width=max(1,w//2))
def clock_hands(d, cx, cy, r, w):
    # hour hand to ~10, minute hand to 12 -> "a moment in time"
    for ang,l,ww in ((-60,0.5,int(w*1.6)),(0,0.78,w)):
        a=math.radians(ang-90+90)  # 0 = up
        x=cx+l*r*math.sin(math.radians(ang)); y=cy-l*r*math.cos(math.radians(ang))
        d.line((cx,cy,x,y), fill=GOLD2, width=ww)
    d.ellipse((cx-w*2,cy-w*2,cx+w*2,cy+w*2), fill=GOLD2)

# ---- logo 800x800 (drawn at 4x)
S=3200; im=Image.new('RGB',(S,S),NAVY); d=ImageDraw.Draw(im)
c=S//2
d.ellipse((c-1450,c-1450,c+1450,c+1450), outline=DIM, width=18)
globe(d,c,c-120,980,34)
# dark disk behind hands for contrast
d.ellipse((c-560,c-120-560,c+560,c-120+560), fill=NAVY)
d.ellipse((c-560,c-120-560,c+560,c-120+560), outline=GOLD, width=26)
for i in range(12):
    a=math.radians(i*30); r1=500; r2=440 if i%3 else 400
    d.line((c+r1*math.sin(a), c-120-r1*math.cos(a), c+r2*math.sin(a), c-120-r2*math.cos(a)), fill=GOLD, width=22)
clock_hands(d,c,c-120,500,30)
f=font(300); t='MEANWHILE'
d.text((c,c+1130), t, font=f, fill=GOLD2, anchor='mm')
im.resize((800,800),Image.LANCZOS).save('logo.png')

# ---- banner 2560x1440, safe area 1546x423 centered
W,H=2560,1440; S=2
im=Image.new('RGB',(W*S,H*S),NAVY); d=ImageDraw.Draw(im)
# subtle world grid
for x in range(0,W*S,160): d.line((x,0,x,H*S), fill=(20,30,50), width=2)
for y in range(0,H*S,160): d.line((0,y,W*S,y), fill=(20,30,50), width=2)
cx,cy=W*S//2,H*S//2
gx=cx-1180
globe(d, gx, cy, 280, 11)
d.ellipse((gx-160,cy-160,gx+160,cy+160), fill=NAVY, outline=GOLD, width=9)
clock_hands(d, gx, cy, 145, 11)
d.text((cx+300, cy-80), 'THE WORLD MEANWHILE', font=font(132), fill=GOLD2, anchor='mm')
d.line((cx-500, cy+20, cx+1100, cy+20), fill=DIM, width=4)
sub=ImageFont.truetype('fonts/CormorantGaramond.ttf', 84)
d.text((cx+300, cy+105), 'Great lives. Great battles. And what the world was doing meanwhile.', font=sub, fill=GOLD, anchor='mm')
im.resize((W,H),Image.LANCZOS).save('banner.png')
print('ok')
