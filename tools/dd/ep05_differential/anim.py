import cairocffi as cairo, subprocess, math, random
W,H,FPS=1920,1080,24
PAPER=(0.937,0.902,0.824); INK=(0.17,0.13,0.09); BRASS=(0.72,0.55,0.25); RED=(0.78,0.2,0.12); DARK=(0.35,0.3,0.25)
WATER=(0.36,0.55,0.70); STEAM=(0.93,0.93,0.95); FIRE=(0.95,0.5,0.12); COPPER=(0.72,0.42,0.22); STEEL=(0.42,0.43,0.46)
FONT='Crimson Text'; TFONT='Cinzel'
def enc(out,n,draw):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
    for i in range(n):
        c=cairo.Context(s); c.set_source_rgb(*PAPER); c.paint(); draw(c,i/FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
def text(c,s,x,y,size=40,col=INK,font=FONT,center=True,italic=True):
    c.select_font_face(font,cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    e=c.text_extents(s); c.set_source_rgb(*col); c.move_to(x-(e[2]/2 if center else 0),y); c.show_text(s); c.new_path()
def title(c,s): text(c,s,W/2,110,60,INK,TFONT,True,False)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def rect(c,x,y,w,h,col,lw=3,stroke=True):
    c.set_source_rgb(*col); c.rectangle(x,y,w,h); c.fill()
    if stroke: c.set_source_rgb(*INK); c.set_line_width(lw); c.rectangle(x,y,w,h); c.stroke()
def circ(c,x,y,r,col,lw=3,stroke=True):
    c.new_path(); c.set_source_rgb(*col); c.arc(x,y,r,0,6.3); c.fill()
    if stroke: c.set_source_rgb(*INK); c.set_line_width(lw); c.arc(x,y,r,0,6.3); c.stroke()
def line(c,pts,w=5,col=INK,a=1):
    c.set_source_rgba(*col,a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
def flame(c,x,y,h,t,k):
    f=h*(0.8+0.25*math.sin(t*9+k*1.7))
    c.new_path(); c.move_to(x-12,y); c.curve_to(x-12,y-f*0.5,x,y-f*0.7,x,y-f); c.curve_to(x,y-f*0.7,x+12,y-f*0.5,x+12,y); c.close_path()
    c.set_source_rgba(*FIRE,0.9); c.fill()

GREEN=(0.42,0.55,0.32); ICE=(0.78,0.88,0.95); ROAD=(0.55,0.52,0.47)

def wheel(c,x,y,w,h,ang,col=DARK):
    c.save(); c.translate(x,y); c.rotate(ang); rect(c,-w/2,-h/2,w,h,col,3); c.restore()

# 1. car turning: inner/outer rear wheel arcs and distance counters
def corner(out,dur=16):
    cx,cy=420,900; R1,R2=380,620
    def d(c,t):
        title(c,'TURNING A CORNER')
        f=ease(t/(dur-3))*math.pi/2
        for R,col in ((R1,BRASS),(R2,RED)):
            c.set_source_rgba(*INK,0.25); c.set_line_width(3); c.set_dash([14,12]); c.arc(cx,cy,R,-math.pi/2,0); c.stroke(); c.set_dash([])
            c.set_source_rgb(*col); c.set_line_width(9); c.new_path(); c.arc(cx,cy,R,-math.pi/2,-math.pi/2+f); c.stroke()
        a=-math.pi/2+f; Rm=(R1+R2)/2
        mx,my=cx+Rm*math.cos(a),cy+Rm*math.sin(a)
        c.save(); c.translate(mx,my); c.rotate(a+math.pi/2)
        rect(c,-130,-90,260,200,(0.8,0.75,0.65),4)
        for sx in (-1,1):
            rect(c,sx*120-18,40,36,70,DARK,3); rect(c,sx*120-18,-90,36,70,DARK,3)
        c.restore()
        d1=R1*f/60; d2=R2*f/60
        text(c,f'inner wheel: {d1:4.1f} m',1380,480,46,BRASS,FONT,True,False)
        text(c,f'outer wheel: {d2:4.1f} m',1380,560,46,RED,FONT,True,False)
        text(c,'same time, different distance',1380,680,42)
        text(c,'the outside wheel must turn faster',W/2,1030,40)
    enc(out,int(dur*FPS),d)

# 2. see-saw principle: support turns, pivot bar pushes two spokes; at t>8 left wheel held
def seesaw(out,dur=18):
    def d(c,t):
        title(c,'THE PIVOTING BAR')
        hold=t>8
        base=t*1.6
        tilt=0 if not hold else min(1,(t-8)/1.5)*0.55
        wl=min(base,8*1.6); wr=base if not hold else base+(base-8*1.6)
        # wheels as discs with marker spokes
        for x,ang,lab in ((380,wl,'left wheel'),(1540,wr,'right wheel')):
            circ(c,x,560,190,(0.3,0.28,0.26),5); circ(c,x,560,120,(0.75,0.72,0.66),4)
            line(c,[(x,560),(x+115*math.cos(ang),560+115*math.sin(ang))],10,RED)
            text(c,lab,x,820,40)
        line(c,[(570,560),(860,560)],18,STEEL); line(c,[(1060,560),(1350,560)],18,STEEL)
        # support + pivot bar
        rect(c,900,440,120,240,BRASS,4)
        c.save(); c.translate(960,560); c.rotate(tilt); rect(c,-14,-170,28,340,COPPER,4); c.restore()
        circ(c,960,560,16,INK)
        if hold:
            text(c,'HELD',380,330,54,RED,TFONT,True,False)
            text(c,'one side stops, the other turns twice as fast',W/2,1000,40)
        else:
            text(c,'both wheels free: the bar stays level, equal speeds',W/2,1000,40)
    enc(out,int(dur*FPS),d)

# 3. real differential schematic (top view): ring gear + case, spider gears, side gears; speeds
def diffgear(out,dur=20):
    def d(c,t):
        title(c,'INSIDE THE DIFFERENTIAL')
        turn=0.0 if t<8 else min(1,(t-8)/2)*0.35   # speed difference
        case=t*1.2; left=case*(1-turn); right=case*(1+turn); spider=(right-left)*1.8
        # axles
        rect(c,180,525,560,30,STEEL,3); rect(c,1180,525,560,30,STEEL,3)
        for x,ang in ((180,left),(1740,right)):
            c.save(); c.translate(x,540); 
            rect(c,-30,-170,60,340,DARK,4)
            yy=-150+((ang*60)%300); line(c,[(-30,yy),(30,yy)],6,(0.9,0.9,0.9)); c.restore()
        # case
        rect(c,760,330,400,420,(0.83,0.78,0.68),5)
        # ring gear (side band) with moving teeth
        for k in range(16):
            y=330+((k*26+case*40)%420); line(c,[(1160,y),(1195,y)],6,BRASS)
        rect(c,1160,330,10,420,BRASS,2)
        # pinion from drive shaft
        rect(c,1240,760,40,230,STEEL,3); circ(c,1225,760,34,BRASS)
        text(c,'drive shaft',1350,960,34,INK,FONT,True,True)
        # side gears
        for x in (800,1120):
            rect(c,x-40,420,80,240,COPPER,4)
        # spider gears on cross pin
        line(c,[(960,360),(960,720)],14,STEEL)
        for y,sg in ((430,1),(650,-1)):
            c.save(); c.translate(960,y); c.rotate(spider*sg); circ(c,0,0,62,BRASS,4)
            for k in range(8):
                a=k*math.pi/4; line(c,[(48*math.cos(a),48*math.sin(a)),(66*math.cos(a),66*math.sin(a))],8,INK)
            c.restore()
        ls=1-turn; rs=1+turn
        text(c,f'left {ls*100:3.0f}%',420,860,44,INK,FONT,True,False)
        text(c,f'right {rs*100:3.0f}%',1500,860,44,INK,FONT,True,False)
        text(c,'straight road: spider gears do not spin' if t<8 else 'turning: spider gears spin, one side runs ahead',W/2,1035,40)
    enc(out,int(dur*FPS),d)

# 4. one wheel on ice
def ice(out,dur=14):
    def d(c,t):
        title(c,'THE WEAKNESS: ONE WHEEL ON ICE')
        rect(c,0,760,W/2,320,ROAD,0,False); rect(c,W/2,760,W/2,320,ICE,0,False)
        text(c,'dry road',W/4,1000,44,(1,1,1),FONT,True,False); text(c,'ice',W*3/4,1000,44,INK,FONT,True,False)
        for x,spd in ((560,0.0),(1360,t*6)):
            circ(c,x,580,180,(0.25,0.24,0.22),5); circ(c,x,580,90,(0.7,0.68,0.64),4)
            for k in range(4):
                a=spd+k*math.pi/2; line(c,[(x,580),(x+88*math.cos(a),580+88*math.sin(a))],8,RED)
        text(c,'grip, but no force',560,330,42); text(c,'no grip: spins freely',1360,330,42)
        if int(t*4)%2==0:
            for k in range(5): line(c,[(1180+k*20,770),(1150+k*20,720)],3,(1,1,1),0.8)
    enc(out,int(dur*FPS),d)

if __name__=='__main__':
    import sys
    jobs={'corner':corner,'seesaw':seesaw,'diffgear':diffgear,'ice':ice}
    for k in (sys.argv[1:] or jobs): jobs[k](f'anim/{k}.mp4'); print(k,flush=True)
