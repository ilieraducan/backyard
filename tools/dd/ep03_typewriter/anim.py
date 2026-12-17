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

STEEL=(0.42,0.43,0.46); RIB=(0.55,0.12,0.1)
def rrect(c,x,y,w,h,col,stroke=True,lw=3):
    c.set_source_rgb(*col); c.rectangle(x,y,w,h); c.fill()
    if stroke: c.set_source_rgb(*INK); c.set_line_width(lw); c.rectangle(x,y,w,h); c.stroke()
def circ(c,x,y,r,col,stroke=True,lw=3):
    c.new_path(); c.set_source_rgb(*col); c.arc(x,y,r,0,6.3); c.fill()
    if stroke: c.set_source_rgb(*INK); c.set_line_width(lw); c.arc(x,y,r,0,6.3); c.stroke()

# A1 side section: key lever -> wire -> type bar swings up to platen (upstrike)
def keybar(out,dur=15):
    def d(c,t):
        title(c,'ONE KEY, ONE TYPE BAR')
        ph=(t%5)/5
        p=ease(ph/0.16) if ph<0.3 else 1-ease((ph-0.3)/0.16)
        piv=(1500,860); ang=p*math.radians(4)
        def rot(x,y):
            dx,dy=x-piv[0],y-piv[1]; ca,sa=math.cos(-ang),math.sin(-ang)
            return (piv[0]+dx*ca-dy*sa, piv[1]+dx*sa+dy*ca)
        k1=rot(420,860)
        line(c,[k1,piv],12,DARK); circ(c,*piv,12,BRASS); text(c,'key lever',900,920,34)
        c.set_source_rgb(*INK); c.rectangle(k1[0]-45,k1[1]-36,90,30); c.fill(); text(c,'key',k1[0],k1[1]-56,42)
        bp=(1150,700); L=300
        a=math.radians(180+90*ease(min(1,p)))
        tip=(bp[0]+L*math.cos(a),bp[1]+L*math.sin(a))
        crank=(bp[0]+60*math.cos(a+math.pi),bp[1]+60*math.sin(a+math.pi))
        lp=rot(1150,860)
        line(c,[crank,lp],4,RED); text(c,'connecting wire',1330,790,32,RED)
        line(c,[crank,tip],14,STEEL); circ(c,*bp,12,BRASS)
        c.save(); c.translate(*tip); c.rotate(a); c.set_source_rgb(*INK); c.rectangle(-10,-20,30,40); c.fill(); c.restore()
        text(c,'type bar',bp[0]-330,bp[1]+60,38)
        circ(c,1150,305,80,(0.2,0.18,0.16)); text(c,'roller (paper wraps round it)',1440,300,34)
        line(c,[(900,392),(1400,392)],8,RIB); text(c,'ribbon',840,400,34,RIB)
        if 0.12<ph<0.26:
            c.set_source_rgba(*LAMP,0.6); c.arc(1150,390,40,0,6.3); c.fill()
        caption(c,'Press the key: the lever pulls the wire, the bar swings up and strikes from below.')
    enc(out,int(dur*FPS),d)

# A2 type basket: front view, bars fan in a half circle, different bars fly to the centre
def basket(out,dur=14):
    letters='QWERTYUIOPASDFGHJKL'
    N=len(letters); cx,cy=W/2,330; R=470
    seq=[7,2,11,11,14,4]
    def d(c,t):
        title(c,'THE TYPE BASKET')
        k=int(t/1.2)%len(seq); f=(t%1.2)/1.2
        act=seq[k]; up=ease(f/0.35) if f<0.5 else 1-ease((f-0.5)/0.35)
        for i in range(N):
            ang=math.pi*(0.08+0.84*i/(N-1))
            bx,by=cx+R*math.cos(ang),cy+R*math.sin(ang)
            s=up if i==act else 0
            tx,ty=bx+(cx-bx)*s*0.97,by+(cy-by)*s*0.97
            line(c,[(bx,by),(tx,ty) if s>0 else (bx+(cx-bx)*0.25,by+(cy-by)*0.25)],8 if i==act else 6,RED if i==act else STEEL)
            circ(c,bx,by,7,BRASS,False)
            text(c,letters[i],bx+(bx-cx)*0.09,by+(by-cy)*0.09+14,30,INK,FONT,True,False)
        c.set_source_rgb(*INK); c.arc(cx,cy,10,0,6.3); c.fill()
        text(c,'printing point',cx,cy-40,38)
        typed='HELLO'[:min(5,k)] if k<5 else 'HELLO'
        caption(c,'Every bar flies to the same spot. The paper moves, not the bars.')
    enc(out,int(dur*FPS),d)

# A3 escapement: wheel + rigid dog + loose dog on rocker; carriage moves one letter per stroke
def escape(out,dur=24):
    cx,cy,R,NT=860,600,200,16
    P=2*math.pi/NT
    def dog(c,angle,col,lift,label,lx,ly):
        x=cx+(R-28+lift)*math.cos(angle); y=cy+(R-28+lift)*math.sin(angle)
        c.save(); c.translate(x,y); c.rotate(angle+math.pi/2)
        c.set_source_rgb(*col); c.move_to(-14,0); c.line_to(14,0); c.line_to(14,-120); c.line_to(-14,-120); c.close_path(); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(3); c.stroke(); c.restore()
        text(c,label,lx,ly,36,col)
    def d(c,t):
        title(c,'THE ESCAPEMENT')
        cyc=4.0; n=int(t/cyc); f=(t%cyc)/cyc
        down=ease((f-0.15)/0.12) if f<0.55 else 1-ease((f-0.55)/0.07)
        turn=ease((f-0.62)/0.2) if f>0.62 else 0
        rot=(n+turn)*P
        circ(c,1640,600,110,BRASS); text(c,'main spring',1640,760,36)
        line(c,[(1530,600),(cx+R+20,600)],5,DARK); text(c,'always pulling',1290,570,32)
        c.save(); c.translate(cx,cy); c.rotate(rot)
        c.set_source_rgb(*BRASS); c.new_path()
        for i in range(NT*2):
            aa=i*math.pi/NT-math.pi/2; r=R if i%2==0 else R-40
            x,y=r*math.cos(aa),r*math.sin(aa); (c.move_to if i==0 else c.line_to)(x,y)
        c.close_path(); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        circ(c,0,0,22,DARK); c.restore()
        text(c,'escapement wheel',cx,cy+R+60,38)
        top=-math.pi/2
        # rigid dog: in a notch only while key is down
        dog(c,top-1.5*P,RED,90*(1-down),'rigid dog',cx-330,cy-R-110)
        # loose dog: rest in notch top+0.5P; key down -> lifted, jumps one notch back (top-0.5P); key up -> drops in and rides wheel back
        if f<0.15: la,ll=top+0.5*P,0
        elif f<0.55: s=ease((f-0.15)/0.12); la,ll=top+0.5*P-P*s,45*math.sin(math.pi*s)
        elif f<0.62: la,ll=top-0.5*P,0
        else: la,ll=top-0.5*P+P*turn,0
        dog(c,la,(0.2,0.45,0.7),ll,'loose dog',cx+300,cy-R-110)
        # rocker stop
        sx=cx+(R-20)*math.cos(top+0.5*P)+26
        line(c,[(sx,cy-R-170),(sx,cy-R-30)],10,DARK); text(c,'stop',sx+60,cy-R-150,30)
        word='ESCAPEMENT'; shown=word[:min(len(word),n+(1 if f>0.62 else 0))]
        text(c,'typed: '+shown,1500,300,46,INK,FONT,True,False)
        msg='Rest: the loose dog holds the wheel.' if f<0.15 else ('Key down: the rigid dog holds the wheel, the loose dog jumps one notch ahead.' if f<0.55 else 'Key up: the wheel turns one tooth, the carriage moves one letter.')
        caption(c,msg)
    enc(out,int(dur*FPS),d)

# A4 shift: bar tip with two letters, cylinder forward/back
def shift(out,dur=14):
    def d(c,t):
        title(c,'TWO LETTERS ON EVERY BAR')
        ph=(t%7)/7; back=ease((ph-0.45)/0.1) if ph<0.9 else 1-ease((ph-0.9)/0.08)
        # tip block
        bx,by=820,620
        line(c,[(bx-300,by+300),(bx,by)],18,STEEL)
        rrect(c,bx-60,by-150,120,220,(0.25,0.24,0.24))
        text(c,'A',bx,by-70,90,(0.95,0.9,0.8),TFONT,True,False); text(c,'a',bx,by+40,100,(0.95,0.9,0.8),FONT,True,False)
        # cylinder position
        cyx=bx+40; cyy=by-15-110*back
        circ(c,cyx+230,cyy,170,(0.2,0.18,0.16)); 
        c.set_source_rgba(*LAMP,0.5); c.rectangle(bx-60,cyy-50,120,100); c.fill()
        text(c,'cylinder '+('back: CAPITALS' if back>0.5 else 'forward: small letters'),1350,300,44)
        caption(c,'The shift key moves the cylinder, so the other letter on the tip meets the paper.')
    enc(out,int(dur*FPS),d)

# A5 ribbon spools, moving and reversing
def ribbon(out,dur=14):
    def d(c,t):
        title(c,'THE SELF-REVERSING RIBBON')
        ph=(t%14)/14; dirn=1 if ph<0.5 else -1
        f=ph/0.5 if ph<0.5 else (ph-0.5)/0.5
        rl=60+140*(1-f) if dirn==1 else 60+140*f
        rr=60+140*f if dirn==1 else 60+140*(1-f)
        for x,r,a in [(500,rl,1),(1420,rr,-1)]:
            circ(c,x,520,r,RIB); circ(c,x,520,40,BRASS)
            c.save(); c.translate(x,520); c.rotate(t*2*dirn); line(c,[(0,0),(r*0.9,0)],4,(0.9,0.8,0.7)); c.restore()
        line(c,[(500,520-rl),(960,380),(1420,520-rr)],10,RIB)
        c.set_source_rgb(*INK); c.arc(960,380,10,0,6.3); c.fill(); text(c,'printing point',960,340,36)
        for k in range(8):
            xx=(k*120+t*60*dirn)%920+500; 
        text(c,'→' if dirn==1 else '←',960,460,80,INK,FONT,True,False)
        caption(c,'Driven by the main spring. When a spool is empty, the gears swap and it winds back.')
    enc(out,int(dur*FPS),d)

# A6 line end: carriage moves left, bell, lock, return
def lineend(out,dur=16):
    def d(c,t):
        title(c,'END OF THE LINE')
        ph=t/dur
        x=1500-900*ease(min(1,ph/0.6))
        if ph>0.72: x=600+900*ease((ph-0.72)/0.15)
        rrect(c,x-500,420,1000,120,DARK); circ(c,x-520,480,45,BRASS); circ(c,x+520,480,45,BRASS)
        c.set_source_rgb(0.97,0.95,0.9); c.rectangle(x-420,300,840,120); c.fill()
        n=int(min(1,ph/0.6)*30); text(c,('the quick brown fox jumps over th'[:n]),x-400,380,40,INK,FONT,False,False)
        line(c,[(960,560),(960,640)],6); text(c,'printing point',960,690,34)
        if 0.5<ph<0.62: text(c,'DING!',1350,260,90,RED,TFONT,True,False)
        if 0.6<ph<0.72: text(c,'keys locked',600,260,60,RED)
        if ph>0.72: text(c,'carriage lever: line space + return',W/2,260,50)
        caption(c,'A bell a few letters before the margin, then the keys lock until you return the carriage.')
    enc(out,int(dur*FPS),d)

if __name__=='__main__':
    which=sys.argv[1:] or ['keybar','basket','escape','shift','ribbon','lineend']
    for w in which: globals()[w](f'anim/{w}.mp4'); print(w,flush=True)
