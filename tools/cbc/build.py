import random
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import inch
from art import ART, COLORS
from art2 import NEW
ART.update(NEW)
COLORS['D']=('navy',(0.11,0.19,0.43)); COLORS['L']=('gray',(0.63,0.65,0.69))
pdfmetrics.registerFont(TTFont("D","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DB","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
PW,PH=letter
SHEETS=[
 ("snowman","Snowy Snowman","Color by Number","Grades K–1",{"B":1,"W":2,"K":3,"R":4,"O":5},"num"),
 ("candycane","Candy Cane","Color by Number","Grades K–1",{"B":1,"W":2,"R":3,"G":4},"num"),
 ("mitten","Cozy Mitten","Addition within 10","Grade 1",{"B":4,"W":7,"R":9,"Y":6},"add10"),
 ("hat","Winter Hat","Addition within 10","Grade 1",{"B":5,"W":8,"R":10,"G":3},"add10"),
 ("penguin","Happy Penguin","Addition within 20","Grades 1–2",{"B":13,"W":16,"K":11,"O":18},"add20"),
 ("owl","Snowy Owl","Addition within 20","Grades 1–2",{"B":12,"W":14,"N":15,"K":17,"O":11,"Y":13},"add20"),
 ("tree","Christmas Tree","Subtraction within 10","Grades 1–2",{"B":2,"W":7,"G":5,"R":3,"Y":8,"N":6},"sub10"),
 ("igloo","Igloo Night","Subtraction within 10","Grades 1–2",{"D":4,"Y":9,"W":2,"L":6,"K":1,"B":7},"sub10"),
 ("cocoa","Hot Cocoa","Subtraction within 20","Grade 2",{"B":9,"W":12,"R":7,"N":14,"Y":11},"sub20"),
 ("polarbear","Polar Bear","Subtraction within 20","Grade 2",{"D":8,"Y":13,"W":5,"K":11,"B":6},"sub20"),
 ("snowflake","Sparkly Snowflake","Two-Digit Addition (no regrouping)","Grade 2",{"B":58,"W":79,"D":96},"add100"),
 ("sled","Red Sled","Two-Digit Addition (no regrouping)","Grade 2",{"B":47,"W":68,"R":89,"Y":75,"N":36},"add100"),
 ("gingerbread","Gingerbread Friend","Multiplication Facts","Grade 3",{"B":24,"W":18,"N":12,"R":20},"mul"),
 ("present","Holiday Present","Multiplication Facts","Grade 3",{"B":36,"W":16,"Y":18,"R":24,"G":12},"mul"),
 ("cardinal","Winter Cardinal","Division Facts","Grade 3",{"B":6,"W":9,"R":4,"K":7,"O":3,"N":8},"div"),
]
def prob(a,kind,rng):
    if kind=="num": return str(a)
    if kind=="add10":
        x=rng.randint(1,a-1); return f"{x}+{a-x}"
    if kind=="add20":
        x=rng.randint(max(2,a-9),min(9,a-2)); return f"{x}+{a-x}"
    if kind=="sub10":
        m=rng.randint(a+1,10); return f"{m}−{m-a}"
    if kind=="sub20":
        m=rng.randint(max(a+2,11),20); return f"{m}−{m-a}"
    if kind=="add100":
        T,O=divmod(a,10); t=rng.randint(1,T-1); o=rng.randint(0,O)
        x=t*10+o; return f"{x}+{a-x}"
    if kind=="div":
        d=rng.randint(2,9); return f"{a*d}÷{d}"
    if kind=="mul":
        pairs=[(x,a//x) for x in range(2,11) if a%x==0 and 2<=a//x<=10]
        x,y=rng.choice(pairs); return f"{x}×{y}"
CELL=0.46*inch; GX=(PW-15*CELL)/2; GY=0.55*inch
def footer(c,n):
    c.setFont("D",7.5); c.setFillGray(0.45)
    c.drawCentredString(PW/2,0.3*inch,"Winter Color by Code · © 2026 · For personal, homeschool and single-classroom use. Do not resell or share digitally.")
    c.drawRightString(PW-0.5*inch,0.3*inch,str(n))
def sheet(c,i,key,page):
    name,title,skill,grade,amap,kind=SHEETS[i]
    rng=random.Random(100+i); art=ART[name]
    top=PH-0.5*inch
    c.setFillColorRGB(0.12,0.3,0.55); c.setFont("DB",22)
    c.drawString(0.6*inch,top-0.25*inch,title+("  — Answer Key" if key else ""))
    c.setFont("D",11); c.setFillGray(0.3)
    c.drawString(0.6*inch,top-0.5*inch,f"{skill} · {grade}")
    if not key:
        c.setFillGray(0); c.setFont("D",11)
        c.drawString(PW-3.4*inch,top-0.25*inch,"Name: ________________________")
        c.setFont("D",9.5); c.setFillGray(0.25)
        msg="Solve the problem in each box. Color the box using the color code." if kind!="num" else "Color each box using the color code."
        c.drawString(0.6*inch,top-0.75*inch,msg)
    # legend
    items=sorted(amap.items(),key=lambda t:t[1])
    lw=(PW-1.2*inch)/len(items); ly=top-1.35*inch
    for j,(L,val) in enumerate(items):
        x=0.6*inch+j*lw
        c.setStrokeGray(0.2); c.setLineWidth(1)
        c.setFillColorRGB(*COLORS[L][1]); c.roundRect(x,ly,0.32*inch,0.32*inch,4,fill=1,stroke=1)
        c.setFillGray(0); c.setFont("DB",13); c.drawString(x+0.4*inch,ly+0.17*inch,f"{val}")
        c.setFont("D",9); c.drawString(x+0.4*inch,ly+0.02*inch,COLORS[L][0])
    for y,row in enumerate(art):
        for x,L in enumerate(row):
            X=GX+x*CELL; Y=GY+(17-y)*CELL
            if key: c.setFillColorRGB(*COLORS[L][1])
            else: c.setFillGray(1)
            c.setStrokeGray(0.35); c.setLineWidth(0.6)
            c.rect(X,Y,CELL,CELL,fill=1,stroke=1)
            p=prob(amap[L],kind,rng)
            if key:
                dark=L in "KGNRD"; c.setFillGray(1 if dark else 0.35) 
            else: c.setFillGray(0)
            c.setFont("D",12 if kind=="num" else (8.5 if len(p)>=5 else 9.5))
            c.drawCentredString(X+CELL/2,Y+CELL/2-3.2,p)
    c.setStrokeGray(0); c.setLineWidth(1.5); c.rect(GX,GY,15*CELL,18*CELL)
    footer(c,page)
def cover(c):
    c.setFillColorRGB(0.12,0.3,0.55); c.setFont("DB",30)
    c.drawCentredString(PW/2,PH-1.1*inch,"Winter Color by Code")
    c.setFont("D",13); c.setFillGray(0.3)
    c.drawCentredString(PW/2,PH-1.45*inch,"15 math mystery pictures · Grades K–3 · with answer keys")
    s=0.065*inch; w=15*s+0.3*inch; hh=18*s+0.22*inch
    for n,(name,*_) in enumerate(SHEETS):
        ox=PW/2-2.5*w+(n%5)*w+0.15*inch; oy=PH-2.95*inch-(n//5)*hh
        for y,row in enumerate(ART[name]):
            for x,L in enumerate(row):
                c.setFillColorRGB(*COLORS[L][1]); c.rect(ox+x*s,oy+(17-y)*s,s,s,fill=1,stroke=0)
    y=PH-6.15*inch; c.setFillGray(0); c.setFont("DB",13); c.drawString(0.9*inch,y,"What's inside")
    c.setFont("D",9.5)
    for k,(name,title,skill,grade,_,_) in enumerate(SHEETS):
        c.drawString(1.0*inch,y-0.27*inch-k*0.19*inch,f"p.{k+2}   {title} — {skill} ({grade})")
    c.drawString(1.0*inch,y-0.27*inch-15*0.19*inch,"p.17–31   Answer keys (full color)")
    c.setFont("DB",12); c.drawString(0.9*inch,y-3.5*inch,"How to use")
    c.setFont("D",9.5)
    c.drawString(1.0*inch,y-3.72*inch,"Print on US Letter (A4: use 'Fit to page'). Color names are on every code, so black-and-white printing works.")
    c.drawString(1.0*inch,y-3.92*inch,"Great for morning work, math centers, early finishers, sub plans, homeschool and winter break.")
    footer(c,1)
c=canvas.Canvas("Winter_Color_by_Code_Grades_K-3.pdf",pagesize=letter)
c.setTitle("Winter Color by Code – Grades K-3"); c.setAuthor("")
cover(c); c.showPage()
for i in range(15): sheet(c,i,False,i+2); c.showPage()
for i in range(15): sheet(c,i,True,i+17); c.showPage()
c.save()
# free sample: snowman + key
c=canvas.Canvas("FREE_Snowman_Color_by_Number.pdf",pagesize=letter)
sheet(c,0,False,1); c.showPage(); sheet(c,0,True,2); c.showPage(); c.save()
