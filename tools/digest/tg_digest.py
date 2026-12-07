# Usage: python3 tools/digest/tg_digest.py 2026-12-07  -> /tmp/arsentev.json (posts of t.me/earsentev22 since date)
import re,subprocess,html,json,time
msgs={}
url="https://t.me/s/earsentev22"
import sys
SINCE=sys.argv[1] if len(sys.argv)>1 else "2000-01-01"
for i in range(80):
    h=subprocess.run(["curl","-s","-m","20","-A","Mozilla/5.0",url],capture_output=True,text=True).stdout
    blocks=re.split(r'<div class="tgme_widget_message_wrap',h)[1:]
    ids=[]
    for b in blocks:
        m=re.search(r'data-post="earsentev22/(\d+)"',b)
        if not m: continue
        pid=int(m.group(1)); ids.append(pid)
        t=re.search(r'<div class="tgme_widget_message_text[^"]*"[^>]*>(.*?)</div>',b,re.S)
        txt=html.unescape(re.sub(r'<br\s*/?>','\n',t.group(1))) if t else ''
        links=re.findall(r'href="(https?://[^"]+)"',t.group(1)) if t else []
        txt=re.sub(r'<[^>]+>','',txt)
        d=re.search(r'datetime="([^"]+)"',b)
        v=re.search(r'tgme_widget_message_views">([^<]+)',b)
        msgs[pid]={'id':pid,'date':d.group(1)[:10] if d else '','views':v.group(1) if v else '','text':txt.strip(),'links':[l for l in links if 't.me/earsentev22' not in l]}
    if not ids: break
    mn=min(ids)
    if mn<=1 or min(msgs[x]["date"] for x in ids)<SINCE: break
    url=f"https://t.me/s/earsentev22?before={mn}"
    time.sleep(0.5)
json.dump(sorted(msgs.values(),key=lambda x:-x['id']),open("/tmp/arsentev.json","w"),ensure_ascii=False,indent=0)
print(len(msgs), min(msgs), max(msgs))
