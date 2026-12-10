import cairocffi as cairo, math, subprocess, sys, random
W,H,FPS=1920,1080,24
BG=(0.937,0.902,0.824); INK=(0.17,0.13,0.09); STEAM=(0.85,0.45,0.17); EXH=(0.55,0.60,0.66); WATER=(0.55,0.68,0.75)
SERIF='Crimson Text'; CAPS='Cinzel'

def pipe(name,n):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',name],stdin=subprocess.PIPE)

def base(ctx):
    ctx.set_source_rgb(*BG); ctx.paint()
    # soft vignette
    g=cairo.RadialGradient(W/2,H/2,300,W/2,H/2,1150); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0.3,0.2,0.1,0.35)
    ctx.set_source(g); ctx.paint()

def label(ctx,x,y,t,size=30,font=CAPS,color=INK,align='l',alpha=1):
    ctx.select_font_face(font,0,0); ctx.set_font_size(size)
    e=ctx.text_extents(t)
    xb,yb,ew,eh,_,_=e
    if align=='c': x-=ew/2+xb
    if align=='r': x-=ew+xb
    ctx.set_source_rgba(*color,alpha); ctx.move_to(x,y); ctx.show_text(t); ctx.new_path()

def leader(ctx,x1,y1,x2,y2):
    ctx.set_source_rgba(*INK,0.8); ctx.set_line_width(2); ctx.move_to(x1,y1); ctx.line_to(x2,y2); ctx.stroke()
    ctx.arc(x2,y2,4,0,2*math.pi); ctx.fill()

def rect(ctx,x,y,w,h,fill=None,stroke=True,lw=4):
    ctx.rectangle(x,y,w,h)
    if fill: ctx.set_source_rgb(*fill); ctx.fill_preserve() if stroke else ctx.fill()
    if stroke: ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()

def title(ctx,t):
    label(ctx,W/2,110,t,52,CAPS,align='c')
    ctx.set_source_rgba(*INK,0.6); ctx.set_line_width(2); ctx.move_to(W/2-260,135); ctx.line_to(W/2+260,135); ctx.stroke()

# ---------------- 1. cylinder & slide valve ----------------
def cylinder(out,secs=26,period=6.5):
    n=int(secs*FPS); p=pipe(out,n)
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); ctx=cairo.Context(surf)
    cx,cy,r,L=1650,690,150,520; e=40
    puffs=[]; prevL=None
    for i in range(n):
        t=i/FPS; th=2*math.pi*t/period - math.pi/2*0  # theta
        base(ctx); title(ctx,'THE CYLINDER AND THE SLIDE VALVE')
        xc=cx-r*math.cos(th)-math.sqrt(L*L-(r*math.sin(th))**2)  # crosshead
        xp=xc-520; v=e*math.sin(th)
        leftSteam = v>0; rightSteam = v<0
        # steam chest
        rect(ctx,440,400,520,130,fill=tuple(0.75*a+0.25*b for a,b in zip(BG,STEAM)))
        # seat block
        rect(ctx,440,530,520,50,fill=(0.80,0.76,0.68))
        # passages
        def passage(x1,x2,xa,xb,col):
            ctx.move_to(x1,530); ctx.line_to(x2,530); ctx.line_to(xb,600); ctx.line_to(xa,600); ctx.close_path()
            ctx.set_source_rgb(*col); ctx.fill()
        cL=STEAM if leftSteam else EXH; cR=STEAM if rightSteam else EXH
        if abs(v)<2: cL=cR=(0.70,0.66,0.60)
        passage(600,640,520,560,cL); passage(780,820,880,920,cR)
        # exhaust port and outlet
        ctx.rectangle(690,530,40,50); ctx.set_source_rgb(*EXH); ctx.fill()
        ctx.rectangle(400,548,290,22); ctx.fill()
        # cylinder body
        rect(ctx,500,600,440,200,fill=None,lw=5)
        ctx.rectangle(505,605,xp-20-505,190); ctx.set_source_rgb(*cL); ctx.fill()
        ctx.rectangle(xp+20,605,935-(xp+20),190); ctx.set_source_rgb(*cR); ctx.fill()
        rect(ctx,500,600,440,200,lw=5)
        # piston
        rect(ctx,xp-20,606,40,188,fill=(0.35,0.30,0.25),lw=3)
        # piston rod, gland, crosshead, guides
        ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.move_to(xp+20,700); ctx.line_to(xc,700); ctx.stroke()
        rect(ctx,940,670,30,60,fill=(0.6,0.55,0.48),lw=3)
        ctx.set_line_width(4); ctx.move_to(1040,662); ctx.line_to(1420,662); ctx.move_to(1040,738); ctx.line_to(1420,738); ctx.stroke()
        rect(ctx,xc-35,666,70,68,fill=(0.45,0.40,0.34),lw=3)
        # wheel + crank
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.arc(cx,cy,230,0,2*math.pi); ctx.stroke()
        ctx.set_line_width(3);
        for k in range(12):
            a=th+k*math.pi/6; ctx.move_to(cx,cy); ctx.line_to(cx+225*math.cos(a),cy+225*math.sin(a))
        ctx.stroke()
        px,py=cx-r*math.cos(th),cy-r*math.sin(th)*1.0
        # (pin moves on circle; crosshead stays on line y=700 approx)
        ctx.set_source_rgb(0.25,0.2,0.15); ctx.set_line_width(18); ctx.move_to(xc,700); ctx.line_to(px,py); ctx.stroke()
        ctx.arc(px,py,16,0,2*math.pi); ctx.set_source_rgb(*BG); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(cx,cy,20,0,2*math.pi); ctx.fill()
        # eccentric
        ex,ey=cx+e*math.sin(th),cy-e*math.cos(th)
        ctx.arc(ex,ey,62,0,2*math.pi); ctx.set_source_rgba(0.6,0.5,0.35,0.6); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        # valve + stem + eccentric rod
        vx=600+v
        ctx.move_to(vx,530); ctx.line_to(vx,470); ctx.line_to(vx+220,470); ctx.line_to(vx+220,530); ctx.line_to(vx+180,530); ctx.line_to(vx+180,505); ctx.line_to(vx+40,505); ctx.line_to(vx+40,530); ctx.close_path()
        ctx.set_source_rgb(0.42,0.36,0.30); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.set_line_width(8); ctx.move_to(vx+220,488); ctx.line_to(1010+v,488); ctx.stroke()
        ctx.set_line_width(7); ctx.move_to(1010+v,488); ctx.line_to(ex,ey); ctx.stroke()
        # exhaust puffs
        curL=leftSteam
        if prevL is not None and curL!=prevL:
            for k in range(14): puffs.append([400,559,-random.uniform(3,7),random.uniform(-1.5,1.5),0])
        prevL=curL
        for pf in puffs:
            pf[0]+=pf[2]; pf[1]+=pf[3]; pf[4]+=1
            a=max(0,1-pf[4]/40); ctx.arc(pf[0],pf[1],10+pf[4]*0.6,0,2*math.pi); ctx.set_source_rgba(*EXH,0.5*a); ctx.fill()
        puffs=[q for q in puffs if q[4]<40]
        # labels
        label(ctx,470,385,'STEAM CHEST',28); label(ctx,1000,445,'SLIDE VALVE',28); leader(ctx,995,450,vx+200,478)
        label(ctx,60,540,'EXHAUST',28); label(ctx,60,572,'to the chimney',26,SERIF)
        label(ctx,480,712,'CYLINDER',28,align='r'); label(ctx,xp,880,'PISTON',26,align='c'); leader(ctx,xp,855,xp,790)
        label(ctx,1100,640,'CROSSHEAD',24); label(ctx,cx,960,'CRANK AND WHEEL',28,align='c')
        label(ctx,cx-40,410,'ECCENTRIC',26,align='r'); leader(ctx,cx-40,415,ex-20,ey-40)
        # legend
        ctx.rectangle(80,960,40,26); ctx.set_source_rgb(*STEAM); ctx.fill(); label(ctx,130,983,'live steam from the boiler',28,SERIF)
        ctx.rectangle(520,960,40,26); ctx.set_source_rgb(*EXH); ctx.fill(); label(ctx,570,983,'used steam, going out',28,SERIF)
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()

# ---------------- 2. draft through the boiler ----------------
def draft(out,secs=26,period=1.6):
    n=int(secs*FPS); p=pipe(out,n)
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); ctx=cairo.Context(surf)
    random.seed(3); parts=[]
    tubes=[470+k*26 for k in range(6)]
    def path_point(s,lane):
        # s in [0,1]: grate(up) -> firebox -> tubes(left) -> smokebox -> stack(up)
        ty=tubes[lane]
        pts=[(1480+lane*12,900),(1480+lane*12,760),(1470,ty),(1350,ty),(440,ty),(330,ty),(330,540),(330,360),(330,150)]
        seg=[math.dist(pts[k],pts[k+1]) for k in range(len(pts)-1)]; tot=sum(seg); d=s*tot
        for k,sl in enumerate(seg):
            if d<=sl: f=d/sl; return (pts[k][0]+(pts[k+1][0]-pts[k][0])*f, pts[k][1]+(pts[k+1][1]-pts[k][1])*f)
            d-=sl
        return pts[-1]
    for k in range(70): parts.append([random.random(),random.randrange(6)])
    chuffs=[]
    for i in range(n):
        t=i/FPS; ph=(t%period)/period; pulse=math.exp(-ph*7)
        base(ctx); title(ctx,'HOW THE ENGINE FANS ITS OWN FIRE')
        # water in barrel and firebox legs
        ctx.rectangle(440,440,910,200); ctx.set_source_rgb(*WATER); ctx.fill()
        ctx.rectangle(1350,420,260,360); ctx.fill()
        ctx.set_source_rgb(*BG); ctx.rectangle(1380,450,200,310); ctx.fill()
        # steam space
        ctx.rectangle(440,420,910,20); ctx.set_source_rgba(1,1,1,0.5); ctx.fill()
        # dome
        ctx.move_to(900,420); ctx.curve_to(900,350,1020,350,1020,420); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        # tubes
        for ty in tubes:
            ctx.rectangle(440,ty-7,940,14); ctx.set_source_rgb(0.92,0.86,0.76); ctx.fill()
            ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.move_to(440,ty-7); ctx.line_to(1380,ty-7); ctx.move_to(440,ty+7); ctx.line_to(1380,ty+7); ctx.stroke()
        # outlines
        rect(ctx,440,420,910,220,lw=5); rect(ctx,1350,420,260,360,lw=5); rect(ctx,1380,450,200,310,lw=3)
        rect(ctx,240,420,200,240,fill=None,lw=5)  # smokebox
        ctx.move_to(295,420); ctx.line_to(280,200); ctx.line_to(380,200); ctx.line_to(365,420); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        # grate + fire
        ctx.set_line_width(6)
        for gx in range(1390,1580,24): ctx.move_to(gx,760); ctx.line_to(gx+12,760)
        ctx.stroke()
        for k in range(9):
            fx=1395+k*21; fh=40+30*pulse+15*math.sin(t*9+k*1.7)
            ctx.move_to(fx-14,758); ctx.curve_to(fx-10,758-fh*0.6,fx-2,758-fh,fx,758-fh); ctx.curve_to(fx+2,758-fh,fx+10,758-fh*0.6,fx+14,758)
            ctx.set_source_rgba(0.95,0.55-0.2*pulse,0.15,0.85); ctx.fill()
        rect(ctx,1380,800,200,40,lw=3)  # ash pan
        # nozzle
        ctx.move_to(315,660); ctx.line_to(320,560); ctx.line_to(340,560); ctx.line_to(345,660); ctx.set_source_rgb(0.4,0.35,0.3); ctx.fill()
        # exhaust jet
        jl=380*pulse
        if jl>5:
            ctx.move_to(322,560); ctx.line_to(300,560-jl); ctx.line_to(360,560-jl); ctx.line_to(338,560); ctx.close_path()
            ctx.set_source_rgba(*EXH,0.7*pulse+0.1); ctx.fill()
        if ph<0.03 and (not chuffs or t-chuffs[-1][0]>0.5): chuffs.append([t])
        for c in chuffs:
            a=t-c[0]
            if a<1.2:
                ctx.arc(330,170-a*90,30+a*60,0,2*math.pi); ctx.set_source_rgba(*EXH,0.5*(1-a/1.2)); ctx.fill()
                label(ctx,420,170-a*60,'chuff',36,SERIF,alpha=max(0,1-a/1.0))
        # particles
        speed=0.0025+0.012*pulse
        for pt in parts:
            pt[0]=(pt[0]+speed)%1.0
            x,y=path_point(pt[0],pt[1])
            hot=pt[0]>0.12
            ctx.arc(x,y,5,0,2*math.pi)
            ctx.set_source_rgba(*( (0.85,0.35,0.1) if hot and pt[0]<0.75 else (0.35,0.35,0.4)),0.85); ctx.fill()
        # labels
        label(ctx,1640,620,'FIREBOX',28); label(ctx,1640,780,'GRATE',26); leader(ctx,1635,772,1580,762)
        label(ctx,1640,880,'air comes in here',26,SERIF); leader(ctx,1635,872,1530,880)
        label(ctx,760,700,'TUBES, SURROUNDED BY WATER',28); label(ctx,940,340,'DOME',26)
        label(ctx,60,720,'SMOKE BOX',28); label(ctx,60,790,'EXHAUST NOZZLE',26); leader(ctx,300,782,330,640)
        label(ctx,430,240,'CHIMNEY',28)
        label(ctx,W/2,980,'Each puff of used steam pulls a fresh rush of air through the fire.',34,SERIF,align='c')
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()

# ---------------- 3. two cranks at right angles ----------------
def cranks(out,secs=22,period=5.5):
    n=int(secs*FPS); p=pipe(out,n)
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); ctx=cairo.Context(surf)
    for i in range(n):
        t=i/FPS; th=2*math.pi*t/period
        base(ctx); title(ctx,'TWO CRANKS, A QUARTER TURN APART')
        for side,(cx,name,off) in enumerate([(620,'RIGHT SIDE',0),(1400,'LEFT SIDE',math.pi/2)]):
            cy=600; a=th+off; r=130
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.arc(cx,cy,200,0,2*math.pi); ctx.stroke()
            px,py=cx-r*math.cos(a),cy-r*math.sin(a)
            xc=cx-r*math.cos(a)-math.sqrt(420**2-(r*math.sin(a))**2)
            dead=abs(math.sin(a))<0.12
            col=(0.75,0.15,0.1) if dead else (0.25,0.2,0.15)
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.move_to(cx-560,562); ctx.line_to(cx-180,562); ctx.move_to(cx-560,638); ctx.line_to(cx-180,638); ctx.stroke()
            ctx.set_source_rgb(*col); ctx.set_line_width(16); ctx.move_to(xc,600); ctx.line_to(px,py); ctx.stroke()
            ctx.set_line_width(10); ctx.move_to(cx,cy); ctx.line_to(px,py); ctx.stroke()
            rect(ctx,xc-30,568,60,64,fill=(0.45,0.40,0.34),lw=3)
            ctx.arc(px,py,14,0,2*math.pi); ctx.set_source_rgb(*BG); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
            label(ctx,cx-150,880,name,32,align='c')
            if dead: label(ctx,cx-150,450,'DEAD POINT',38,color=(0.7,0.12,0.08),align='c')
            else: label(ctx,cx-150,450,'pushing',34,SERIF,align='c',alpha=0.8)
        label(ctx,W/2,990,'When one side is stuck on a dead point, the other side is pushing hardest.',34,SERIF,align='c')
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()

if __name__=='__main__':
    w=sys.argv[1]
    {'cyl':lambda:cylinder('anim_cyl.mp4'),'draft':lambda:draft('anim_draft.mp4'),'crank':lambda:cranks('anim_crank.mp4')}[w]()
