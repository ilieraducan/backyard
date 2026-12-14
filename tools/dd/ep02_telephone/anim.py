import cairocffi as cairo, subprocess, math, sys
W,H,FPS=1920,1080,24
PAPER=(0.937,0.902,0.824); INK=(0.17,0.13,0.09); BRASS=(0.72,0.55,0.25); RED=(0.78,0.2,0.12); LAMP=(1.0,0.78,0.25); DARK=(0.35,0.3,0.25)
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
def caption(c,s,a=1.0):
    if not s: return
    c.set_source_rgba(0.17,0.13,0.09,0.08*a); c.rectangle(0,960,W,90); c.fill(); text(c,s,W/2,1020,46,(0.17,0.13,0.09))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def lamp(c,x,y,on,r=26,col=LAMP):
    c.new_path()
    if on:
        g=cairo.RadialGradient(x,y,0,x,y,r*2.6); g.add_color_stop_rgba(0,*col,0.55); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r*2.6,0,6.3); c.fill()
    c.set_source_rgb(*(col if on else (0.55,0.5,0.42))); c.arc(x,y,r,0,6.3); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
def line(c,pts,w=5,col=INK):
    c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()

# A1: magneto drop — shutter falls when current arrives
def drop(out,dur=12):
    def d(c,t):
        title(c,'THE DROP')
        ph=(t%6)/6
        # coil
        c.set_source_rgb(*BRASS); c.rectangle(520,420,420,150); c.fill(); c.set_source_rgb(*INK); c.set_line_width(4); c.rectangle(520,420,420,150); c.stroke()
        for k in range(14): line(c,[(540+k*28,420),(560+k*28,570)],3,DARK)
        text(c,'electromagnet',730,620,38)
        # current pulse along wire
        line(c,[(120,495),(520,495)],6)
        text(c,'line from your telephone',320,460,34)
        cur=ease((ph-0.1)/0.2)
        if 0.1<ph<0.35:
            x=120+400*cur; c.set_source_rgb(*RED); c.arc(x,495,14,0,6.3); c.fill()
        energized=0.3<ph<0.5
        if energized: c.set_source_rgba(*RED,0.35); c.rectangle(510,410,440,170); c.fill()
        # latch
        lat=8 if energized or ph>0.3 else 0
        line(c,[(960,440),(1010,440-lat*3)],8,DARK)
        # shutter hinged at bottom (1060,700): angle 0 = up, 90deg = fallen toward viewer (drawn rotated)
        fall=ease((ph-0.33)/0.12) if ph<0.85 else 1-ease((ph-0.85)/0.1)
        ang=fall*math.radians(80)
        hx,hy=1030,640; L=260
        tip=(hx+L*math.sin(ang),hy-L*math.cos(ang))
        c.save(); c.translate(hx,hy); c.rotate(ang)
        c.set_source_rgb(0.15,0.13,0.11); c.rectangle(-20,-L,140,L); c.fill()
        c.set_source_rgb(0.95,0.92,0.85); text(c,'27',50,-L/2+20,70,(0.95,0.92,0.85),TFONT,True,False)
        c.restore()
        text(c,'shutter',1300,520,38)
        caption(c,'Current from the crank releases the latch, and the shutter falls.' if ph>0.1 else 'Normally a latch holds the shutter up.')
    enc(out,int(dur*FPS),d)

# A2: plug into jack — tip spring lifts off anvil
def jack(out,dur=14):
    def d(c,t):
        title(c,'JACK AND PLUG')
        ph=min(1,t/dur)
        ins=ease((ph-0.2)/0.35)
        # sleeve
        c.set_source_rgb(*BRASS); c.rectangle(900,470,380,26); c.fill(); c.rectangle(900,584,380,26); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(3); c.rectangle(900,470,380,26); c.stroke(); c.rectangle(900,584,380,26); c.stroke()
        text(c,'sleeve (thimble)',1090,455,34)
        # plug
        px=380+ins*960
        c.set_source_rgb(0.25,0.2,0.15); c.rectangle(px-520,500,300,80); c.fill()  # handle
        c.set_source_rgb(*BRASS); c.rectangle(px-220,505,200,70); c.fill(); c.set_source_rgb(*INK); c.rectangle(px-220,505,200,70); c.stroke()
        c.set_source_rgb(0.85,0.7,0.35); c.arc(px,540,30,0,6.3); c.fill(); c.set_source_rgb(*INK); c.arc(px,540,30,0,6.3); c.stroke()
        text(c,'plug',px-370,640,38)
        # tip spring: fixed at 1600,560 to free end at 1330 resting on anvil at y=560; lifted when tip x>1290
        lift=ease((px-1290)/50)*55
        line(c,[(1700,620),(1600,620),(1600,560),(1340,560-lift)],7,(0.45,0.38,0.3))
        # anvil
        c.set_source_rgb(*DARK); c.rectangle(1320,566,60,22); c.fill()
        text(c,'tip spring',1500,520-lift,34); text(c,'anvil',1350,640,34)
        # line signal lamp connected via anvil
        on = lift<10
        line(c,[(1350,588),(1350,760),(1550,760)],4)
        lamp(c,1590,760,False if not on else False,22)
        c.set_source_rgb(*INK)
        text(c,'to the line signal',1620,830,32)
        if lift>30: text(c,'signal cut off',1590,880,38,RED)
        cap='Push the plug in, and the tip lifts the spring off its anvil.' if ins>0.6 else 'A brass sleeve, and a spring resting on its anvil.'
        caption(c,cap)
    enc(out,int(dur*FPS),d)

# A3: cord circuit cycle with line lamp and two supervisory lamps
STEPS=[(0,'Nothing happening. All lamps dark.'),(4,'Caller lifts the receiver. The line lamp lights.'),
 (9,'Answering plug goes in. "Number, please."'),(14,'Calling plug goes in, and she rings. Lamp B stays lit.'),
 (20,'B picks up. Both lamps dark: two people talking.'),(26,'A hangs up. Lamp A lights.'),(30,'B hangs up. Both lit: the call is over.'),(35,'Both plugs come out.')]
def cord(out,dur=40,t0=0):
    def d(c,tt):
        t=tt+t0
        title(c,'ONE CALL, LAMP BY LAMP')
        st=max(i for i,(s,_) in enumerate(STEPS) if t>=s)
        # stations
        for x,lab in [(220,'Station A'),(1700,'Station B')]:
            c.set_source_rgb(*DARK); c.rectangle(x-70,260,140,170); c.fill(); text(c,lab,x,470,38)
        offA = st in (1,2,3,4); offB = st in (4,5)
        for x,off in [(220,offA),(1700,offB)]:
            text(c,'receiver off hook' if off else 'receiver on hook',x,515,28,RED if off else DARK)
        line(c,[(220,430),(220,600),(560,600)],5); line(c,[(1700,430),(1700,600),(1360,600)],5)
        # jacks
        for x,lab in [(600,'jack A'),(1320,'jack B')]:
            c.set_source_rgb(*BRASS); c.rectangle(x-40,570,80,60); c.fill(); c.set_source_rgb(*INK); c.arc(x,600,18,0,6.3); c.fill(); text(c,lab,x,680,32)
        lamp(c,600,500,st==1,22); text(c,'line lamp',600,455,30)
        plugA = st>=2 and st<7; plugB= st>=3 and st<7
        # cords from keyshelf
        shelf=(960,880)
        if plugA: line(c,[(600,630),(760,800),(900,860)],8,(0.3,0.22,0.15))
        else: line(c,[(860,880),(880,830)],8,(0.3,0.22,0.15))
        if plugB: line(c,[(1320,630),(1160,800),(1020,860)],8,(0.3,0.22,0.15))
        else: line(c,[(1060,880),(1040,830)],8,(0.3,0.22,0.15))
        supA = plugA and not offA; supB = plugB and not offB
        lamp(c,820,760,supA,20,RED); lamp(c,1100,760,supB,20,RED)
        text(c,'lamp A',820,720,28); text(c,'lamp B',1100,720,28)
        text(c,'answering plug',760,930,28); text(c,'calling plug',1160,930,28)
        if st==3 and int(t*4)%2==0: text(c,'ring!',1600,250,48,RED,TFONT,True,False)
        caption(c,STEPS[st][1])
    enc(out,int(dur*FPS),d)

# A4: multiple board busy test
def busy(out,dur=18):
    def d(c,t):
        title(c,'THE BUSY TEST')
        secs=[300,700,1100,1500]
        for k,x in enumerate(secs):
            c.set_source_rgba(*DARK,0.15); c.rectangle(x-160,220,320,560); c.fill(); text(c,f'section {k+1}',x,820,32)
        ys=[300,400,500,600,700]
        for j,y in enumerate(ys):
            line(c,[(80,y),(1800,y)],3,(0.55,0.48,0.38)); text(c,f'line {j+1}',90,y-14,26,DARK,FONT,False)
        busyon=t>3
        for k,x in enumerate(secs):
            for j,y in enumerate(ys):
                hot = busyon and j==0
                c.set_source_rgb(*(RED if hot else BRASS)); c.arc(x,y,24,0,6.3); c.fill(); c.set_source_rgb(*INK); c.arc(x,y,10,0,6.3); c.fill()
        if t>2: line(c,[(300,300),(300,180)],10,(0.3,0.22,0.15)); text(c,'in use here',300,170,30,RED)
        # operator at section 3 tests line 1
        tx=1100; ty0=900; ty=ty0-(ty0-300)*ease((t-6)/3)
        line(c,[(tx,1000),(tx,ty+18)],8,(0.3,0.22,0.15)); c.set_source_rgb(*BRASS); c.arc(tx,ty,14,0,6.3); c.fill()
        if t>9 and t<14:
            text(c,'click!',tx+150,290,64,RED,TFONT,True,False)
        cap='Line 1 is plugged in at section 1. Its jack rims change on every section.' if t<6 else ('The operator touches the rim of line 1 with her plug tip...' if t<9 else 'Click! Line 1 is busy. No click would mean: go ahead.')
        caption(c,cap)
    enc(out,int(dur*FPS),d)
if __name__=='__main__':
    which=sys.argv[1:] or ['drop','jack','cord','busy']
    if 'drop' in which: drop('anim/drop.mp4')
    if 'jack' in which: jack('anim/jack.mp4')
    if 'cord' in which: cord('anim/cord.mp4')
    if 'busy' in which: busy('anim/busy.mp4')
