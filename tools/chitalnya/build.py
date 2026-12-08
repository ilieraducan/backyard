import re, os, sys, json
src = open('/home/claude/chit/index.html', encoding='utf8').read()
sync_url = sys.argv[1]
out_dir = '/home/claude/chit_build/out'; priv = '/home/claude/chit_build/private'
os.makedirs(out_dir, exist_ok=True); os.makedirs(priv, exist_ok=True)
# 1. pull built-in books out (they go to the private store, not the public site)
books = {}
def cut(m):
    books[m.group(2)] = m.group(3); return ''
src, n = re.subn(r'(<script[^>]*id="book-([a-z]+)"[^>]*>)(.*?)</script>\s*', cut, src, flags=re.S)
assert n == 9, n
for k, v in books.items(): open(f'{priv}/{k}.md', 'w', encoding='utf8').write(v)
# 2. replace cloud sync section
i = src.index('/* ---------- cloud sync'); j = src.index('/* ---------- covers', i)
src = src[:i] + open('sync.js', encoding='utf8').read().replace('__SYNC_URL__', sync_url) + '\n' + src[j:]
# 3. edits
def rep(a, b, cnt=1):
    global src
    assert src.count(a) == cnt, (a, src.count(a)); src = src.replace(a, b)
rep('const save = k => { put(k, S[k]); if (C.on) cloudSave(k); };', 'const save = k => { if (C.on) stamp(k); put(k, S[k]); if (C.on) cloudSave(k); };')
rep('let md = document.getElementById(meta.src).textContent;', 'let md = await loadBuiltin(meta);\n    if (!md) return toast(C.key ? "Не удалось загрузить книгу — проверьте интернет" : "Введите ключ синхронизации (внизу на полке), чтобы открыть книгу");')
rep('if (gone?.asset && C.assets) { try { await C.assets.delete(gone.asset); } catch (e) {} }', 'if (gone?.asset === "kv" && C.on) { try { await kvDel("book:" + gone.id); } catch (e) {} }')
rep('try { const r = await fetch("/_blob/" + meta.asset); if (r.ok) { html = await r.text(); put("book:" + id, html); } } catch (e) {}', 'try { html = await kvGet("book:" + id); if (html) put("book:" + id, html); } catch (e) {}')
rep('if (C.on) { toast("Сохраняю в аккаунт…"); await uploadBookAsset(meta, book.html); }', 'if (C.on) { toast("Сохраняю в облако…"); await uploadBookAsset(meta, book.html); }')
assert 'window.claude' not in src and 'C.assets' not in src and 'C.db' not in src
# 4. head: PWA bits
head = '''<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Читальня">
<meta name="theme-color" content="#26575B">
<meta name="robots" content="noindex">
'''
rep('<title>Читальня</title>', '<title>Читальня</title>\n' + head)
rep('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
src = src.replace('<meta charset=utf8>', '<meta charset="utf-8">', 1)
src = src.replace('</body></html>', '<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js").catch(()=>{});</script>\n</body></html>')
open(f'{out_dir}/index.html', 'w', encoding='utf8').write(src)
print('ok', len(src.encode()), {k: len(v) for k, v in books.items()})
