/* ---------- cloud sync (own Cloudflare store, private: needs the owner key) ---------- */
const SYNC_URL = "__SYNC_URL__";
const C = { on: false, key: null, busy: false, last: {}, dirty: {}, tomb: { quotes: {}, marks: {}, books: {} }, t: null };
const sortDeep = o => Array.isArray(o) ? o.map(sortDeep) : (o && typeof o === "object") ? Object.keys(o).sort().reduce((a, k) => (a[k] = sortDeep(o[k]), a), {}) : o;
const stable = o => JSON.stringify(sortDeep(o));
const bare = x => { const { u, ...r } = x; return stable(r); };
C.snap = {};
function resnap() { for (const k of ["books", "folders", "marks", "quotes"]) C.snap[k] = new Map((S[k] || []).map(x => [x.id, bare(x)])); }
function stamp(k) {
  if (k === "set") { S.set._at = Date.now(); return; }
  const list = S[k]; if (!Array.isArray(list) || !C.snap[k]) return;
  const now = Date.now();
  list.forEach(x => { const b = bare(x); if (C.snap[k].get(x.id) !== b) { x.u = now; C.snap[k].set(x.id, b); } });
}
function syncKey() {
  const m = location.hash.match(/(?:^#|&)key=([A-Za-z0-9_-]{16,})/);
  if (m) { localSet("key", m[1]); history.replaceState(null, "", location.pathname + location.search); }
  return localGet("key");
}
async function kv(method, name, body) {
  const r = await fetch(SYNC_URL + "/kv/" + encodeURIComponent(name), { method, headers: { "X-Key": C.key }, body, cache: "no-store" });
  if (r.status === 404 && method === "GET") return null;
  if (r.status === 403) { C.on = false; localSet("key", ""); setSync("nokey"); throw new Error("bad key"); }
  if (!r.ok) throw new Error("sync " + r.status);
  return method === "GET" ? r.text() : true;
}
const kvGet = async n => { const t = await kv("GET", n); return t == null ? null : t; };
const kvJson = async n => { const t = await kvGet(n); try { return t ? JSON.parse(t) : null; } catch (e) { return null; } };
const kvPut = (n, v) => kv("PUT", n, typeof v === "string" ? v : JSON.stringify(v));
const kvDel = n => kv("DELETE", n);
const group = k => (k === "books" || k === "folders" || k === "set") ? "meta" : k;
function cloudSave(k) {
  const g = group(k); C.dirty[g] = true;
  const due = Date.now() + (g === "pos" ? 20000 : 1500);
  if (C.t && C.due <= due) return;
  clearTimeout(C.t); C.due = due; C.t = setTimeout(() => { C.t = null; syncNow(); }, due - Date.now());
}
function setSync(s) {
  const el = document.getElementById("sync"); if (!el) return;
  const map = { local: "Только на этом устройстве", nokey: "Синхронизация выключена — нажмите, чтобы ввести ключ", busy: "Синхронизация…", ok: "Синхронизировано", err: "Нет связи — сохранено на устройстве" };
  el.textContent = map[s] || ""; el.dataset.s = s;
  el.style.cursor = (s === "nokey" || s === "local") ? "pointer" : "";
}
async function uploadBookAsset(meta, html) {
  if (!C.on) return false;
  try { await kvPut("book:" + meta.id, html); meta.asset = "kv"; return true; } catch (e) { console.warn("book upload", e); return false; }
}
async function decBooks(b64) {
  const raw = Uint8Array.from(atob(b64.trim()), c => c.charCodeAt(0));
  const h = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(C.key + "|chitalnya-books"));
  const k = await crypto.subtle.importKey("raw", h, "AES-GCM", false, ["decrypt"]);
  return new TextDecoder().decode(await crypto.subtle.decrypt({ name: "AES-GCM", iv: raw.slice(0, 12) }, k, raw.slice(12)));
}
async function fetchEnc(name) {
  const r = await fetch("books/" + name + ".enc", { cache: "no-cache" });
  if (!r.ok) throw new Error("book " + r.status);
  return decBooks(await r.text());
}
async function loadBuiltin(meta) {
  let md = await get("bi:" + meta.id, null);
  if (md) return md;
  if (!C.key) return null;
  toast("Загружаю книгу…");
  try { md = await fetchEnc(meta.id); } catch (e) { console.warn(e); md = null; }
  if (md) put("bi:" + meta.id, md);
  return md;
}
async function seedOnce() {
  if (localGet("seeded") === "1") return;
  try {
    const d = JSON.parse(await fetchEnc("_seed"));
    S.folders = mergeList(S.folders, d.folders || [], {});
    S.quotes = mergeList(S.quotes, d.quotes || [], {});
    S.marks = mergeList(S.marks, d.marks || [], {});
    for (const [k, v] of Object.entries(d.pos || {})) if (!S.pos[k] || (v.at || 0) > (S.pos[k].at || 0)) S.pos[k] = v;
    if (d.set && !S.set._at) S.set = { ...S.set, ...d.set };
    localSet("seeded", "1");
  } catch (e) { console.warn("seed", e); if (e.name === "OperationError") throw e; }
}
function noteDeletes() {
  // remember ids that disappeared locally, so other devices drop them too
  const now = Date.now();
  for (const [k, list] of [["quotes", S.quotes], ["marks", S.marks], ["books", S.books]]) {
    const have = new Set(list.map(x => x.id));
    (C.last[k] || []).forEach(id => { if (!have.has(id)) C.tomb[k][id] = now; });
    C.last[k] = [...have];
  }
}
function mergeList(local, remote, tomb) {
  const out = new Map();
  const ts = x => x.u || x.at || x.added || 0;
  [...(remote || []), ...local].forEach(x => {
    if (tomb[x.id]) return;
    const p = out.get(x.id);
    if (!p || ts(x) > ts(p)) out.set(x.id, { ...x });
  });
  return [...out.values()];
}
async function syncNow() {
  if (!C.on || C.busy) { if (C.on && !C.t) { C.due = Date.now() + 3000; C.t = setTimeout(() => { C.t = null; syncNow(); }, 3000); } return; }
  C.busy = true; setSync("busy");
  try {
    noteDeletes();
    const [rt, rm, rp, rk, rq] = await Promise.all(["tomb", "meta", "pos", "marks", "quotes"].map(kvJson));
    for (const k of ["quotes", "marks", "books"]) Object.assign(C.tomb[k], (rt || {})[k] || {});
    const beforeQ = new Map(S.quotes.map(q => [q.id, stable(q)]));
    // meta: books + folders + settings
    const md = rm || {};
    S.books = mergeList(S.books, md.books, C.tomb.books);
    S.folders = mergeList(S.folders, md.folders, {});
    if (md.set && (md.setAt || 0) > (S.set._at || 0) && !C.dirty.meta) S.set = { ...S.set, ...md.set, _at: md.setAt };
    // positions: newest wins per book
    for (const [k, v] of Object.entries((rp || {}).map || {})) if (!S.pos[k] || (v.at || 0) > (S.pos[k].at || 0)) S.pos[k] = { ...v };
    S.marks = mergeList(S.marks, (rk || {}).list, C.tomb.marks);
    S.quotes = mergeList(S.quotes, (rq || {}).list, C.tomb.quotes).sort((a, b) => (b.at || 0) - (a.at || 0));
    const changedQ = S.quotes.length !== beforeQ.size || S.quotes.some(q => beforeQ.get(q.id) !== stable(q));
    // push merged state
    const meta = { books: S.books, folders: S.folders, set: S.set, setAt: S.set._at || 0 };
    const puts = [];
    if (stable(meta) !== stable(md)) puts.push(kvPut("meta", meta));
    if (stable({ map: S.pos }) !== stable(rp || {})) puts.push(kvPut("pos", { map: S.pos }));
    if (stable({ list: S.marks }) !== stable(rk || {})) puts.push(kvPut("marks", { list: S.marks }));
    if (stable({ list: S.quotes }) !== stable(rq || {})) puts.push(kvPut("quotes", { list: S.quotes }));
    if (stable(C.tomb) !== stable(rt || { quotes: {}, marks: {}, books: {} })) puts.push(kvPut("tomb", C.tomb));
    await Promise.all(puts);
    C.dirty = {};
    ["books", "pos", "marks", "quotes", "folders", "set"].forEach(k => put(k, S[k]));
    C.last = { quotes: S.quotes.map(x => x.id), marks: S.marks.map(x => x.id), books: S.books.map(x => x.id) };
    resnap();
    if (changedQ && cur) {
      const ids = new Set(S.quotes.map(q => q.id));
      beforeQ.forEach((_, id) => { if (!ids.has(id)) unwrapQuote(id); });
      S.quotes.forEach(q => {
        if (q.book !== cur.meta.id) return;
        if (!document.querySelector(`mark.hl[data-q="${q.id}"]`)) applyHighlight(q); else recolor(q);
      });
    }
    if (!cur) { renderShelf(); applySettings(); }
    updateQCount(); if (!$("#pane-quotes").hidden) renderQuotes();
    setSync("ok");
  } catch (e) { console.warn("sync", e); if (C.on) setSync("err"); }
  finally { C.busy = false; }
}
async function initCloud() {
  C.key = syncKey();
  if (!C.key) return setSync("nokey");
  try { await seedOnce(); } catch (e) { localSet("key", ""); C.key = null; toast("Неверный ключ"); return setSync("nokey"); }
  C.on = true; resnap();
  C.last = { quotes: S.quotes.map(x => x.id), marks: S.marks.map(x => x.id), books: S.books.map(x => x.id) };
  await syncNow();
  // upload books that exist only on this device
  for (const b of S.books) {
    if (b.asset === "kv") continue;
    const html = await get("book:" + b.id, null);
    if (html && await uploadBookAsset(b, html)) cloudSave("books");
  }
  setInterval(() => { if (document.visibilityState === "visible") syncNow(); }, 45000);
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") syncNow(); else if (Object.keys(C.dirty).length) syncNow(); });
}
document.addEventListener("click", e => {
  const el = e.target.closest && e.target.closest("#sync");
  if (!el || (el.dataset.s !== "nokey" && el.dataset.s !== "local")) return;
  const k = prompt("Ключ синхронизации Читальни (один раз на каждом устройстве):");
  if (k && /^[A-Za-z0-9_-]{16,}$/.test(k.trim())) { localSet("key", k.trim()); initCloud(); }
});
