import json, sys, urllib.request, urllib.parse
UA={'User-Agent':'TWM-pilot/1.0'}
def api(**p):
    p.update(format='json')
    return json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p),headers=UA),timeout=60))
def search(q,n=6):
    d=api(action='query',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='url|extmetadata|size',iiurlwidth=1920)
    out=[]
    for p in (d.get('query',{}).get('pages',{}) or {}).values():
        ii=p['imageinfo'][0]; m=ii.get('extmetadata',{})
        lic=m.get('LicenseShortName',{}).get('value','?'); art=m.get('Artist',{}).get('value','')[:40]
        out.append((p['title'][5:][:70], ii['width'], ii['height'], lic))
    return out
for q in sys.argv[1:]:
    print('#',q)
    for r in search(q): print('  ',r)
