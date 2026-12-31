from base_anim import *
import math,sys
def gear(c,x,y,r,ang,col,teeth=None):
    n=teeth or max(8,int(r/9))
    c.save(); c.translate(x,y); c.rotate(ang)
    c.new_path()
    for k in range(n*2):
        a=k*math.pi/n; rr=r+ (10 if k%2==0 else -4)
        c.line_to(rr*math.cos(a),rr*math.sin(a))
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    circ(c,0,0,r*0.22,(0.85,0.82,0.75),3); line(c,[(0,0),(r*0.8,0)],7,RED)
    c.restore()

def balance(out,dur=16):
    def d(c,t):
        title(c,'THE LEVER RULE')
        f=ease((t-3)/3)  # fulcrum slides
        fx=960 - 0*0 + (-200)*0  # placeholder
        L=1200; x0=360; x1=x0+L
        piv=960 - 200*f   # moves toward heavy (left) weight
        # before balance: tilt toward heavy side
        tilt= -0.12*(1-f)
        rect(c,piv-50,720,100,0,INK,0,False)
        c.new_path(); c.move_to(piv,640); c.line_to(piv-60,760); c.line_to(piv+60,760); c.close_path(); c.set_source_rgb(*BRASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        c.save(); c.translate(piv,640); c.rotate(tilt)
        rect(c,x0-piv,-10,L,20,STEEL,3)
        rect(c,x0-piv-50,10,100,110,DARK,3); rect(c,x1-piv-35,10,70,70,DARK,3)
        text(c,'10 lb',x0-piv,80,40,(1,1,1),FONT,True,False); text(c,'5 lb',x1-piv,55,32,(1,1,1),FONT,True,False)
        c.restore()
        if f>0.95:
            a=piv-x0; b=x1-piv
            text(c,f'10 lb x {a/100:.0f} ft  =  5 lb x {b/100:.0f} ft',W/2,960,52,INK,FONT,True,False)
            text(c,'twice as far out, half the weight',W/2,1030,40)
        else:
            text(c,'slide the fulcrum toward the heavy weight...',W/2,1000,40)
    enc(out,int(dur*FPS),d)

def ratio(out,dur=18,rev=False):
    def d(c,t):
        title(c,'SMALL GEAR DRIVES BIG GEAR' if not rev else 'BIG GEAR DRIVES SMALL GEAR')
        r1,r2=(90,300) if not rev else (300,90)
        x1=960-(r1+r2)/2-5; x2=x1+r1+r2+10
        w1=t*1.6; w2=-w1*r1/r2
        gear(c,x1,560,r1,w1,BRASS); gear(c,x2,560,r2,w2+ (math.pi/ (r2/9)),COPPER)
        rin=100; rout=100*r1/r2
        text(c,f'input {rin:.0f} rpm',x1,900,44,INK,FONT,True,False)
        text(c,f'output {rout:.0f} rpm',x2,900,44,INK,FONT,True,False)
        text(c,'slower, but more than three times the force' if not rev else 'faster, but less force',W/2,1010,42)
    enc(out,int(dur*FPS),d)

def gearbox(out,dur=30):
    stages=[(0,'NEUTRAL',None),(6,'FIRST GEAR',1),(12,'SECOND GEAR',2),(18,'THIRD GEAR: DIRECT',3),(24,'REVERSE',4)]
    y0,y1=420,710
    def d(c,t):
        st=[s for s in stages if t>=s[0]][-1]; mode=st[2]
        title(c,st[1])
        rect(c,120,y0-14,770,28,STEEL,3); rect(c,930,y0-14,860,28,STEEL,3); rect(c,420,y1-12,1260,24,STEEL,3)
        text(c,'from engine',260,y0-60,36); text(c,'to wheels',1700,y0-60,36); text(c,'countershaft',1000,y1+250,36)
        sp=t*2.0; cs=-sp*90/200
        gear(c,650,y0,90,sp,BRASS,10); gear(c,650,y1,200,cs,COPPER,22)
        for m,x,ro,rc,tn,cn in ((2,1060,130,160,14,18),(1,1400,180,110,20,12)):
            act=(mode==m)
            gear(c,x,y1,rc,cs,COPPER,cn)
            gear(c,x+(0 if act else 0),y0-(0 if act else 0),ro,(-cs*rc/ro) if act else 0,RED if act else (0.80,0.75,0.66),tn)
        if mode==4:
            gear(c,1600,y1+150,60,-cs*110/60,(0.7,0.7,0.7),8)
            text(c,'reverse: an idler gear flips the direction',W/2,1035,42)
        if mode==3:
            rect(c,860,y0-38,100,76,RED,4); text(c,'input and output locked together: 1 to 1',W/2,1035,42)
        if mode==1: text(c,'small countershaft gear drives the big output gear: slow and strong',W/2,1035,40)
        if mode==2: text(c,'a closer pair: the middle trade',W/2,1035,42)
        if mode is None: text(c,'the countershaft turns, but nothing drives the output yet',W/2,1035,42)
        rpm={None:0,1:27,2:55,3:100,4:-25}[mode]
        text(c,f'engine 100 rpm   wheels shaft {rpm} rpm' + (' (backward)' if rpm<0 else ''),W/2,190,40,RED,FONT,True,False)
    enc(out,int(dur*FPS),d)

def idler(out,dur=14):
    def d(c,t):
        title(c,'HOW REVERSE WORKS')
        sp=t*1.5
        show=t>5
        gear(c,520,520,140,sp,BRASS)
        if not show:
            gear(c,520+290,520,140,-sp+math.pi/15,COPPER)
            text(c,'two gears: opposite directions',W/2,1000,44)
        else:
            gear(c,520+240,520,90,-sp*140/90,(0.7,0.7,0.7))
            gear(c,520+480,520,140,sp+math.pi/15,COPPER)
            text(c,'add an idler: the last gear turns the same way as the first',W/2,1000,44)
    enc(out,int(dur*FPS),d)

jobs={'balance':balance,'ratio':ratio,'ratio_rev':lambda o:ratio(o,14,True),'gearbox':gearbox,'idler':idler}
import os; os.makedirs('anim',exist_ok=True)
for k in (sys.argv[1:] or jobs): jobs[k](f'anim/{k}.mp4'); print(k,flush=True)
