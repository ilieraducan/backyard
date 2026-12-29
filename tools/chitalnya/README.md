# Читальня — standalone PWA

Live: https://ilieraducan.github.io/backyard/chitalnya/ (installable app; works offline after first open).
Decision 08.12.2026: the user wanted the reader as its own service, not inside Claude artifacts.

- App = the old artifact (slug 036905b6-…) rebuilt by `build.py`: artifact sync (window.claude db/assets) replaced by `sync.js`.
- Sync: Cloudflare Worker `chitalnya-sync` (katovski32.workers.dev) + KV namespace CHITALNYA (10865482b7ec46a09eadd0d8152f71ab). Worker checks SHA-256 of header X-Key (only the hash is in `worker.js`). Keys in KV: meta, pos, marks, quotes, tomb, book:<id>.
- Built-in book summaries are NOT public: `chitalnya/books/*.enc` = AES-GCM, key = SHA-256(syncKey + "|chitalnya-books"). `_seed.enc` = quotes/positions migrated from the artifact (08.12).
- Sync key: ~/.secrets/chitalnya_key in the session (never commit, never print). The user enters it once per device (tap the grey sync status on the shelf) or opens the app link with #key=….
- Rebuild: put the artifact index.html in /home/claude/chit, run `python3 build.py https://chitalnya-sync.katovski32.workers.dev`, then `encrypt.py` (needs private/*.md + private/_seed.json), copy out/* to chitalnya/.
- Bible JSON (Synodal + interlinear) in chitalnya/bible/ (public domain).
- 29.12.2026: added built-in public-domain books «Книга Еноха» (enoch.enc, прот. А. Смирнов 1888) and «Книга Юбилеев» (jub.enc, Смирнов 1895), text from azbyka.ru, without translator notes; encrypted like the others (scheme in encrypt.py), entries in BUILTINS.
