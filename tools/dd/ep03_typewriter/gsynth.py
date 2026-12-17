import json,base64,urllib.request,urllib.error,wave,os,re,sys,time,subprocess,difflib,concurrent.futures as cf
K=open(os.path.expanduser('~/.secrets/gemini_key')).read().strip()
MODEL='gemini-2.5-pro-preview-tts'; VOICE='Charon'
STYLE_OLD="Read the following as a warm, calm, older storyteller telling a cozy bedtime story to adults who are falling asleep. Slow, gentle, soft voice, natural pauses at the ellipses, never dramatic. Read only the story text, not these instructions:\n\n"
STYLE=''
TXT='txt'; OUT='aud'
def api(model,body):
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":K})
    return json.load(urllib.request.urlopen(r,timeout=300))
def chunks(f):
    paras=[p.strip() for p in open(f).read().split('\n\n') if p.strip()]
    out=[];cur=''
    for p in paras:
        if cur and len(cur)+len(p)>650: out.append(cur);cur=p
        else: cur=(cur+'\n\n'+p).strip()
    if cur: out.append(cur)
    return out
def norm(s): return re.findall(r"[a-z']+",s.lower())
def check(path,text):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path],capture_output=True,text=True).stdout)
    o=subprocess.run(['ffmpeg','-nostats','-i',path,'-af','silencedetect=n=-40dB:d=0.6','-f','null','-'],capture_output=True,text=True).stderr
    s=sum(float(x) for x in re.findall(r'silence_duration: ([0-9.]+)',o))
    cps=len(text)/max(0.1,d-s)
    b=base64.b64encode(open(path,'rb').read()).decode()
    tr=None
    for m in ['gemini-flash-lite-latest','gemini-3.1-flash-lite','gemini-flash-latest']:
        try:
            r=api(m,{"contents":[{"parts":[{"inlineData":{"mimeType":"audio/wav","data":b}},{"text":"Transcribe this audio word for word. Write [noise] wherever there is humming, a drawn-out non-word sound, or anything that is not normal speech."}]}]})
            tr=''.join(p.get('text','') for p in r['candidates'][0]['content']['parts']);break
        except Exception as e: time.sleep(3)
    ratio=difflib.SequenceMatcher(None,norm(text),norm(tr or '')).ratio() if tr else 0
    noise='[noise]' in (tr or '').lower()
    return cps,ratio,noise,tr
def do(job):
    name,text=job; path=f"{OUT}/{name}.wav"
    if os.path.exists(path): return name,'exists'
    best=None
    for att in range(2):
        try:
            d=api(MODEL,{"contents":[{"parts":[{"text":STYLE+text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":VOICE}}}}})
        except urllib.error.HTTPError as e:
            time.sleep(15*(att+1));continue
        pcm=base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
        tmp=f"{OUT}/{name}.try{att}.wav"
        w=wave.open(tmp,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(pcm);w.close()
        cps,ratio,noise,tr=check(tmp,text)
        ok= ratio>=0.93 and cps>=13
        score=ratio-(0.2 if cps<13 else 0)
        if best is None or score>best[0]: best=(score,tmp,cps,ratio,noise)
        if ok: break
    if not best: return name,'FAILED'
    os.rename(best[1],path)
    for f in os.listdir(OUT):
        if f.startswith(name+'.try'): os.remove(os.path.join(OUT,f))
    return name,f"cps={best[2]:.1f} match={best[3]:.2f} noise={best[4]} {'OK' if best[0]>=0.95 else 'WEAK'}"
jobs=[]
for f in sorted(os.listdir(TXT)):
    if re.match(r'\d\d_.*\.txt',f):
        for i,c in enumerate(chunks(os.path.join(TXT,f))): jobs.append((f"{f[:-4]}_{i:02d}",c))
print('jobs',len(jobs),flush=True)
with cf.ThreadPoolExecutor(3) as ex:
    for name,res in ex.map(do,jobs): print(name,res,flush=True)
