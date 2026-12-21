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

# 1. fire-tube boiler section
def boiler(out,dur=16):
    rnd=random.Random(1); bub=[(rnd.uniform(0,1),rnd.uniform(0,1)) for _ in range(60)]
    def d(c,t):
        title(c,'A BOILER FULL OF COPPER TUBES')
        x0,y0,w,h=660,230,600,560
        rect(c,x0,y0,w,h,WATER,4)
        lvl=y0+110; rect(c,x0+2,y0+2,w-4,lvl-y0-2,STEAM,0,False)
        tubes=[x0+40+i*48 for i in range(12)]
        for i,tx in enumerate(tubes):
            rect(c,tx,y0,22,h,COPPER,2)
            for k in range(4):
                yy=y0+h-((t*180+k*140+i*37)%h)
                c.set_source_rgba(1,0.6,0.2,0.55); c.arc(tx+11,yy,8,0,6.3); c.fill()
        for k,(u,v) in enumerate(bub):
            gx=x0+30+u*(w-60); gy=y0+h-((t*90*(0.6+v)+v*h)%(h-110))
            if gy>lvl+8: c.set_source_rgba(1,1,1,0.7); c.arc(gx,gy,5,0,6.3); c.fill()
        for k in range(14): flame(c,x0+30+k*42,y0+h+120,90,t,k)
        rect(c,x0-20,y0+h+120,w+40,24,DARK)
        for i in range(10):
            yy=y0+30+i*52
            line(c,[(x0-6,yy),(x0+w+6,yy)],3,STEEL,0.6)
        line(c,[(x0+w,y0+50),(x0+w+300,y0+50)],14,STEEL)
        text(c,'steam to the engine',x0+w+300,y0+30,36)
        text(c,'298 copper tubes: hot gas rises inside',380,460,34); line(c,[(500,480),(x0+40,520)],2)
        text(c,'water around the tubes',1500,560,34); text(c,'piano-wire winding',1500,640,32,STEEL)
        text(c,'burner',x0-110,y0+h+140,34)
        text(c,'14 x 14 inches · 150–180 lb per sq. inch',W/2,1010,40)
    enc(out,int(dur*FPS),d)

# 2. flash generator coil: water in at top, steam out at bottom
def flash(out,dur=16):
    def d(c,t):
        title(c,'THE FLASH GENERATOR')
        n=8; x0,x1=660,1260; ytop=240; dy=70
        pts=[]
        for i in range(n):
            y=ytop+i*dy
            pts+= [(x0,y),(x1,y)] if i%2==0 else [(x1,y),(x0,y)]
        L=[0]
        for a,b in zip(pts,pts[1:]): L.append(L[-1]+math.dist(a,b))
        tot=L[-1]
        for a,b,la in zip(pts,pts[1:],L):
            seg=math.dist(a,b); fr=la/tot
            col=WATER if fr<0.4 else (STEAM if fr>0.55 else (0.7,0.78,0.85))
            line(c,[a,b],24,INK); line(c,[a,b],16,col)
        for k in range(30):
            s=((t*0.12+k/30)%1)*tot
            for a,b,la in zip(pts,pts[1:],L):
                if la<=s<=la+math.dist(a,b):
                    f=(s-la)/math.dist(a,b); px=a[0]+(b[0]-a[0])*f; py=a[1]+(b[1]-a[1])*f
                    c.set_source_rgba(*(INK if s/tot<0.45 else (1,1,1)),0.8); c.arc(px,py,5,0,6.3); c.fill(); break
        for k in range(14): flame(c,x0+k*44,ytop+n*dy+90,80,t,k)
        line(c,[(x0-200,ytop),(x0,ytop)],14,WATER); text(c,'water pumped in',x0-260,ytop-30,34)
        yb=ytop+(n-1)*dy; line(c,[(x0,yb),(x0-200,yb)],14,STEAM); text(c,'superheated steam out',x0-300,yb+60,34)
        text(c,'little water inside — it flashes into steam',1560,400,32); text(c,'stop the pump: no steam',1560,460,32,RED)
        text(c,'White: 12 coils of 1/4-inch steel tube · 200 lb working',W/2,1010,40)
    enc(out,int(dur*FPS),d)

# 3. double-acting cylinder + slide valve + crank
def engine(out,dur=18):
    def d(c,t):
        title(c,'STEAM PUSHES BOTH WAYS')
        th=t*2*math.pi/3.0
        cx,cy=1450,560; R=110
        crank=(cx+R*math.cos(th),cy+R*math.sin(th))
        Lr=430; pos=cx+R*math.cos(th)-math.sqrt(Lr**2-(R*math.sin(th))**2)
        x0=420; cl=520
        rect(c,x0,470,cl,180,(0.85,0.82,0.75),4)
        pxp=pos-240
        right=math.sin(th)<0
        lc=STEAM if not right else (0.8,0.78,0.72); rc=STEAM if right else (0.8,0.78,0.72)
        movingright=math.sin(th)<0
        if movingright: rect(c,x0+4,474,pxp-x0-4,172,STEAM,0,False)
        else: rect(c,pxp+40,474,x0+cl-pxp-44,172,STEAM,0,False)
        rect(c,pxp,480,40,160,STEEL,3)
        line(c,[(pxp+40,560),(x0+cl+20,560)],12,DARK)
        line(c,[(x0+cl+20,560),crank],12,DARK)
        circ(c,cx,cy,R+30,(0.8,0.75,0.65)); circ(c,*crank,16,BRASS); circ(c,cx,cy,14,INK)
        vx=x0+cl/2+ (40 if movingright else -40)
        rect(c,x0+40,360,cl-80,90,(0.88,0.85,0.78),3)
        rect(c,vx-90,380,180,50,BRASS,3)
        text(c,'slide valve',x0+cl/2,345,32)
        line(c,[(x0+cl/2,250),(x0+cl/2,360)],16,STEAM); text(c,'steam in',x0+cl/2,240,34)
        side=x0+30 if movingright else x0+cl-30
        line(c,[(side,450),(side,474)],12,STEAM)
        text(c,'cylinder',x0+cl/2,700,34); text(c,'piston',pxp+20,760,32)
        text(c,'crank to the chain sprocket',cx,cy+210,32)
        text(c,'Locomobile: 2 cylinders, cranks at 90°, 4–5 hp',W/2,1010,40)
    enc(out,int(dur*FPS),d)

# 4. fuel regulator: pressure up -> diaphragm -> needle closes -> flames shrink
def regulator(out,dur=18):
    def d(c,t):
        title(c,'THE FIRE THAT TURNS ITSELF DOWN')
        ph=(t%9)/9; p=ease(ph/0.45) if ph<0.5 else 1-ease((ph-0.5)/0.45)
        gx,gy=480,520; circ(c,gx,gy,150,(0.97,0.95,0.9),5)
        for k in range(9):
            a=math.radians(135+k*33.75); line(c,[(gx+120*math.cos(a),gy+120*math.sin(a)),(gx+140*math.cos(a),gy+140*math.sin(a))],4)
        a=math.radians(135+270*(0.35+0.4*p)); line(c,[(gx,gy),(gx+110*math.cos(a),gy+110*math.sin(a))],7,RED); circ(c,gx,gy,10,INK)
        text(c,'steam pressure',gx,gy+200,36)
        dx,dy=1000,420
        rect(c,dx-140,dy-60,280,120,(0.88,0.85,0.78),3)
        bow=40*p
        c.set_source_rgb(*BRASS); c.set_line_width(8); c.move_to(dx-140,dy); c.curve_to(dx-60,dy+bow,dx+60,dy+bow,dx+140,dy); c.stroke()
        line(c,[(dx,dy+bow*0.75),(dx,dy+150+bow)],10,STEEL)
        c.set_source_rgb(*STEEL); c.move_to(dx-16,dy+150+bow); c.line_to(dx+16,dy+150+bow); c.line_to(dx,dy+200+bow); c.close_path(); c.fill()
        rect(c,dx-120,dy+230,240,50,(0.85,0.82,0.75),3)
        text(c,'diaphragm',dx+260,dy+10,34); text(c,'needle valve',dx+280,dy+250,34)
        line(c,[(gx+150,gy-60),(dx-140,dy)],6,STEAM)
        fl=1-0.75*p
        for k in range(10): flame(c,1300+k*50,900,30+110*fl,t,k)
        rect(c,1280,900,520,22,DARK); text(c,'main burner',1540,960,34)
        line(c,[(dx+120,dy+255),(1300,dy+255),(1300,890)],6,(0.6,0.5,0.3))
        text(c,'pressure up → fire down · pressure down → fire up',W/2,1040,40)
    enc(out,int(dur*FPS),d)

# 5. condenser loop
def condenser(out,dur=16):
    def d(c,t):
        title(c,'THE CONDENSER: STEAM BACK INTO WATER')
        nodes={'boiler':(380,620),'engine':(900,380),'condenser':(1450,380),'tank':(1450,760),'pump':(900,760)}
        cols={'boiler':COPPER,'engine':STEEL,'condenser':(0.6,0.7,0.78),'tank':WATER,'pump':BRASS}
        loop=['boiler','engine','condenser','tank','pump','boiler']
        segc=[STEAM,STEAM,WATER,WATER,WATER]
        for i,(a,b) in enumerate(zip(loop,loop[1:])):
            A,B=nodes[a],nodes[b]; line(c,[A,B],26,INK); line(c,[A,B],18,segc[i])
            for k in range(6):
                f=((t*0.35+k/6)%1); px=A[0]+(B[0]-A[0])*f; py=A[1]+(B[1]-A[1])*f
                c.set_source_rgba(*(INK if segc[i]==WATER else (1,1,1)),0.85); c.arc(px,py,7,0,6.3); c.fill()
        for k,(x,y) in nodes.items():
            rect(c,x-110,y-60,220,120,cols[k],4); text(c,k,x,y+12,40,INK,FONT,True,False)
        for k in range(8): line(c,[(1350+k*28,300),(1350+k*28,460)],3,(0.3,0.4,0.5))
        for k in range(6): flame(c,320+k*24,700,40,t,k)
        text(c,'used steam is cooled into water and used again',W/2,1010,40)
    enc(out,int(dur*FPS),d)

if __name__=='__main__':
    import sys
    jobs={'boiler':boiler,'flash':flash,'engine':engine,'regulator':regulator,'condenser':condenser}
    for k in (sys.argv[1:] or jobs): jobs[k](f'anim/{k}.mp4'); print(k,flush=True)
