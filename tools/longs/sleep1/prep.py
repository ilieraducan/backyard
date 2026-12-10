from PIL import Image,ImageFilter,ImageOps,ImageEnhance
import os,sys
W,H=1920,1080
def sepia(im):
    g=ImageOps.grayscale(im)
    return ImageOps.colorize(g,black=(38,26,18),white=(246,236,214),mid=(150,120,90))
def build(src,dst):
    im=Image.open(src).convert('RGB')
    fg=sepia(im)
    s=min(1500/fg.width,900/fg.height,2.8)
    fg=fg.resize((int(fg.width*s),int(fg.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
    bg=sepia(im).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
    bg=ImageEnhance.Brightness(bg).enhance(0.38)
    m=16;mat=Image.new('RGB',(fg.width+2*m,fg.height+2*m),(240,228,204));mat.paste(fg,(m,m))
    sh=Image.new('RGBA',(mat.width+60,mat.height+60),(0,0,0,0));
    from PIL import ImageDraw
    d=ImageDraw.Draw(sh);d.rectangle([30,30,30+mat.width,30+mat.height],fill=(0,0,0,170));sh=sh.filter(ImageFilter.GaussianBlur(18))
    x=(W-mat.width)//2;y=(H-mat.height)//2
    out=bg.convert('RGBA');out.alpha_composite(sh,(x-20,y-14));out=out.convert('RGB');out.paste(mat,(x,y))
    out.save(dst)
if __name__=='__main__':
    import glob
    for f in glob.glob('/home/claude/sleep1/img/*.jpg'):
        build(f,'/home/claude/sleep1/frames/'+os.path.basename(f)[:-4]+'.png')
    print('done')
