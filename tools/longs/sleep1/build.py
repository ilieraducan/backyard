import cv2, numpy as np, subprocess, glob, os, json
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1920,1080,15
XF=2.0; CHGAP=3.5; PGAP=0.8; TEMPO=0.92
MAP={'00':'C_frontis,C_oldchristmas_0065top,D_fig_147a','01':'D_frontise_a,C_oldchristmas_0083,D_fig54,D_fig17','02':'H_i_173fp,C_oldchristmas_0076,H_i_191fp,D_fig_121',
'03':'H_i_239fp,C_oldchristmas_0178,C_oldchristmas_0128,D_fig59','04':'H_i_275fp,D_fig_070a,C_oldchristmas_0166,D_fig52','05':'D_fig68,C_oldchristmas_0028,C_oldchristmas_0057',
'06':'H_i_031fp,D_fig62,D_fig63,D_fig64,C_oldchristmas_0091,C_oldchristmas_0079','07':'D_fig_111,H_i_295fp,H_i_300fp,H_i_286fp,D_fig60,H_i_267fp',
'08':'C_oldchristmas_0042,H_i_170fp,H_i_355fp,H_i_163fp,C_oldchristmas_0106','09':'H_i_302fp,H_i_224,D_fig65a,D_fig66,D_fig51','10':'D_fig_119,H_i_134fp,H_i_046fp,H_i_029fp',
'11':'H_i_197fp,H_i_157fp,D_fig_271a,H_i_290fp,C_oldchristmas_0119','12':'H_i_347fp,H_i_343fp,H_i_065fp,H_i_331fp,D_fig_149','13':'C_oldchristmas_0102,D_fig71,D_fig_057a'}
TITLES={'00':'Welcome','01':'The Yule Log and the Christmas Candle','02':'Bringing in the Green','03':'Stories by the Fire','04':'The Wassail Bowl','05':'Wassailing the Apple Trees',
'06':'Snapdragon and Fireside Games','07':'The Christmas Feast','08':'Home by Coach','09':'Christmas Boxes','10':'Cards and the Christmas Tree','11':'The Waits','12':'Twelfth Night','13':'Goodnight'}
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
os.makedirs('build',exist_ok=True)
def audio():
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t',str(PGAP),'-c:a','pcm_s16le','build/pg.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t',str(CHGAP),'-c:a','pcm_s16le','build/cg.wav'],check=True)
    chs=[]; lst=[]
    for k in sorted(MAP):
        fs=sorted(glob.glob(f'aud/{k}_*.wav'))
        assert fs, k
        l=[]
        for f in fs: l+=[os.path.abspath(f),os.path.abspath('build/pg.wav')]
        open(f'build/c{k}.txt','w').write(''.join(f"file '{x}'\n" for x in l[:-1]))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'build/c{k}.txt','-af',f'atempo={TEMPO}','-c:a','pcm_s16le',f'build/ch{k}.wav'],check=True)
        lst+=[os.path.abspath(f'build/ch{k}.wav'),os.path.abspath('build/cg.wav')]
        chs.append((k,dur(f'build/ch{k}.wav')+CHGAP))
    open('build/all.txt','w').write(''.join(f"file '{x}'\n" for x in lst))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','build/all.txt','-af','loudnorm=I=-18:TP=-2:LRA=9','-ar','48000','-ac','1','build/voice.wav'],check=True)
    T=dur('build/voice.wav')
    mus=['christmas-fantasy','memories-of-christmas','andante-cantabile','largo','andante']
    mf=[glob.glob(f'/home/claude/long/music/*-{m}.mp3')[0] for m in mus]
    open('build/m.txt','w').write(''.join(f"file '{x}'\n" for x in mf*6))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','build/m.txt','-t',str(T),'-af','lowpass=f=3200,highpass=f=80,loudnorm=I=-34:TP=-9,afade=t=in:d=4,afade=t=out:st=%.1f:d=8'%(T-8),'-ar','48000','-ac','1','build/music.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i','build/voice.wav','-i','build/music.wav','-filter_complex','amix=inputs=2:normalize=0:duration=first','-c:a','aac','-b:a','160k','build/mix.m4a'],check=True)
    json.dump(chs,open('build/chs.json','w'))
    return chs
def title_img(t):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf',46)
    w=d.textlength(t,font=f); d.rounded_rectangle((60,H-130,60+w+60,H-60),18,fill=(20,14,10,150)); d.text((90,H-125),t,font=f,fill=(240,228,205,255))
    a=np.array(im); return a[...,:3][...,::-1].astype(np.float32), a[...,3:].astype(np.float32)/255
def video(chs):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','build/video.mp4'],stdin=subprocess.PIPE)
    # flat list of (img, start, dur) with crossfades
    shots=[]; t=0
    for k,d in chs:
        ims=MAP[k].split(','); per=d/len(ims)
        for i,n in enumerate(ims): shots.append((n,t+i*per,per,k if i==0 else None));
        t+=d
    total=t; N=int(total*FPS)
    cache={}
    def img(n):
        if n not in cache:
            im=cv2.imread(f'frames/{n}.png'); cache.clear(); cache[n]=(im.astype(np.float32)*0.9).astype(np.uint8)
        return cache[n]
    imgs={n:(cv2.imread(f'frames/{n}.png').astype(np.float32)*0.9).astype(np.uint8) for n,_,_,_ in shots}
    titles={k:title_img(TITLES[k]) for k in MAP}
    def render(si,tt):
        n,s,d,_=shots[si]; f=min(1,max(0,(tt-s)/(d+XF))); f=f*f*(3-2*f)
        z=1.0+0.06*f; dx=(si%2*2-1)*25*f; dy=-12*f
        M=np.array([[z,0,(1-z)*W/2+dx],[0,z,(1-z)*H/2+dy]],np.float32)
        return cv2.warpAffine(imgs[n],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    si=0
    for i in range(N):
        tt=i/FPS
        while si+1<len(shots) and tt>=shots[si+1][1]: si+=1
        fr=render(si,tt)
        if si+1<len(shots) and tt>shots[si+1][1]-XF:
            a=(tt-(shots[si+1][1]-XF))/XF
            fr=cv2.addWeighted(fr,1-a,render(si+1,tt),a,0)
        if tt<1.5: fr=(fr.astype(np.float32)*(tt/1.5)).astype(np.uint8)
        if tt>total-4: fr=(fr.astype(np.float32)*max(0,(total-tt)/4)).astype(np.uint8)
        # chapter title
        cs=0
        for k,d in chs:
            if cs<=tt<cs+6:
                al=min(1,(tt-cs)/0.8,(cs+6-tt)/0.8); rgb,aa=titles[k]
                fr=(fr*(1-aa*al)+rgb*(aa*al)).astype(np.uint8); break
            cs+=d
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    chs=audio(); print(chs, sum(d for _,d in chs)/60, flush=True)
    video(chs)
    subprocess.run(['ffmpeg','-v','error','-y','-i','build/video.mp4','-i','build/mix.m4a','-c','copy','-shortest','-movflags','+faststart','sleep1.mp4'],check=True)
    print('done',dur('sleep1.mp4'))
