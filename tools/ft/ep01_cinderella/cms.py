import json,sys,urllib.request,urllib.parse,time
UA={'User-Agent':'GMbot/1.0 (research)'}
def api(p):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for k in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
        except Exception as e: time.sleep(3)
for q in sys.argv[1:]:
    d=api({'action':'query','generator':'search','gsrsearch':q,'gsrnamespace':6,'gsrlimit':12,'prop':'imageinfo','iiprop':'url|size|extmetadata','iiurlwidth':1600,'format':'json'})
    print('##',q)
    for p in sorted((d or {}).get('query',{}).get('pages',{}).values(),key=lambda x:x.get('index',0)):
        ii=p['imageinfo'][0]; m=ii.get('extmetadata',{})
        lic=m.get('LicenseShortName',{}).get('value',''); art=m.get('Artist',{}).get('value','')[:40]; dt=m.get('DateTimeOriginal',{}).get('value','')[:30]
        print(' ',p['title'][5:80],'|',lic,'|',ii['width'],'x',ii['height'],'|',dt,'|',ii.get('thumburl',ii['url']))
    time.sleep(1)
