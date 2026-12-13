"""SudsAndSheets pin generator 1000x1500. Usage: python3 pin.py <niche> <out.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
N={
 "car":   {"t":["FREE","Car Detailing","Client Intake Form"],"c":(20,45,90),"a":(52,140,230),"fields":["Client name","Phone / email","Vehicle make & model","Year / color","Services requested","Add-ons","Notes / condition"]},
 "pressure":{"t":["FREE","Pressure Washing","Client Intake Form"],"c":(18,70,80),"a":(40,170,180),"fields":["Client name","Property address","Surfaces to clean","Approx. square feet","Water access","Gate / pets notes","Preferred date"]},
 "dog":   {"t":["FREE","Dog Grooming","Client & Pet Intake"],"c":(80,40,70),"a":(230,110,150),"fields":["Owner name","Phone / email","Pet name & breed","Age / weight","Vaccines up to date","Health / behavior notes","Grooming style"]},
 "house": {"t":["FREE","House Cleaning","Client Intake Form"],"c":(30,70,45),"a":(90,180,110),"fields":["Client name","Home address","Bedrooms / bathrooms","Rooms to focus on","Pets at home","Entry instructions","Frequency"]},
}
def f(s,b=True): return ImageFont.truetype(B if b else R,s)
def make(k,out):
    n=N[k]; W,H=1000,1500; im=Image.new("RGB",(W,H),(246,247,250)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,470),fill=n["c"])
    d.rounded_rectangle((60,60,250,120),radius=30,fill=n["a"]); d.text((155,90),n["t"][0],font=f(40),fill="white",anchor="mm")
    d.text((60,165),n["t"][1],font=f(76),fill="white"); d.text((60,265),n["t"][2],font=f(62),fill=(230,236,245))
    d.text((60,370),"Fillable PDF · Type on screen or print",font=f(34,False),fill=(205,215,230))
    # form mockup card
    x0,y0,x1,y1=110,540,890,1280
    d.rounded_rectangle((x0+12,y0+14,x1+12,y1+14),radius=24,fill=(215,218,225))
    d.rounded_rectangle((x0,y0,x1,y1),radius=24,fill="white",outline=(220,224,232),width=3)
    d.rectangle((x0,y0,x1,y0+80),fill=n["a"]); d.text((x0+30,y0+40),"CLIENT INTAKE FORM",font=f(34),fill="white",anchor="lm")
    y=y0+120
    for fl in n["fields"]:
        d.text((x0+40,y),fl,font=f(26,False),fill=(90,95,110)); d.line((x0+40,y+58,x1-40,y+58),fill=(200,205,215),width=3); y+=88
    d.rounded_rectangle((170,1350,830,1450),radius=50,fill=n["c"])
    d.text((W//2,1400),"Download free  →",font=f(46),fill="white",anchor="mm")
    im.save(out,quality=92)
if __name__=="__main__": make(sys.argv[1],sys.argv[2])
