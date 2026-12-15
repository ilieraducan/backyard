> ✅ **2026-12-15 (user: «все применяй»): before TTS every script goes through tools/SCRIPT_QA.md + `python3 tools/script_lint.py <txt dir> --lang <en|ru|de> --wps <voice speed>` (hook by 2/3/5 s, no AI-slop phrases, ≤3 names per 15 s, hostile-editor second pass, weekly batch read). On upload: honest «синтетический контент» tick where AI people/voices look real; German audio track on new long videos (ft, dd) — see SCRIPT_QA.md §2.**

# The World Meanwhile — daily English history channel

> 🎯 **User decision 2026-12-12 (OVERRIDES the 10.12 «only Shorts» rule, the 07.12 rule and the task prompt): every day 1 LONG video + 1 SHORT.** The long video earns watch hours (needed for monetization), the Short exists to send viewers to it.
> - Long video: 8–10 min, 19:00 Europe/Berlin, thumbnail as before (Christmas/holiday rules below still apply to titles and playlists).
> - ONE Short = a TEASER of today's long video, scheduled **20:00** the same day (after the long one is public). Rules: hook in the first 2 s; tell the most gripping moment but **do NOT give the ending** — stop on an open question («…and what he found in the tent changed the war»); last 3 s on-screen text «FULL STORY ▶ ON OUR CHANNEL» + voice «The full story is on our channel.» Title = same event name as the long video + #shorts. Description first line: «▶ Full episode: https://youtu.be/<LONG_ID>» (the long video's id is known right after its upload).
> - «Видео по теме» (Related video): at the START of every run, open yesterday's Short in Studio and set its related video to yesterday's long video (both are public by then), if not set yet. Today's Short can't link yet (the long one is still scheduled).
> - TTS ≈ long + ~400 chars/day. Move the item to `done` with the long id and the Short id.

> 🩳 ~~SUPERSEDED 12.12~~ **User decision 2026-12-10 (OVERRIDES every older rule above and the task prompt): NO long videos any more — only Shorts.** Stats 12.11–09.12: long videos get 1–10 views, Shorts 100–250. Each daily run takes today's topic (christmas_dated → winter_dated → `next`, as before) and makes **2 Shorts** (30–50 s, strongest beat + a MEANWHILE beat), scheduled 14:00 and 17:00 Europe/Berlin, word "Christmas" (or the holiday) in the title, playlist «Christmas in History» in season. No long video, no thumbnail. TTS budget ≈1–1.5k chars/day. The separate «second Christmas long video» chain is stopped (10.12). Move the item to `done` with the two Short ids.

> ✅ **2026-12-08: «Продвинутые функции» ВКЛЮЧЕНЫ** (проверено в Studio → Настройки → Канал → Доступность функций на Oddities, TWM и Архивных досье). Дневной лимит загрузок больше не мешает; внешние ссылки и «Видео по теме» у Shorts работают. Старые пометки про «канал не подтверждён / лимит» устарели.


> 🔢 **User decision 2026-12-07 (OVERRIDES the task prompt «1 long + 3 Shorts» and every older rule): only ONE Short per day** — build and upload just 1 Short (the strongest of the episode), scheduled 17:00 Europe/Berlin; long video stays 19:00. Reason: daily upload limit (channel's advanced features under review since 07.12). The second Christmas long video (21:30, separate task) stays.

> 🎄 **User decision 2026-12-05 — Christmas season (OVERRIDES §1 on these dates):** if `queue.json → christmas_dated` has an entry whose `date` equals the episode's publish date, make THAT episode instead of the first `next` item (the regular queue simply waits). **The word "Christmas" must be in the title of the long video AND of all 3 Shorts** (e.g. «Christmas Night 1776: … #shorts»). Add them to the playlist «Christmas in History» (create if missing) as well. The «MEANWHILE…» rubric stays. 24.12 = compilation re-cut from the Christmas episodes (no long new TTS). Images: PD paintings, US Army / NASA photos (PD). Since the 19:39 update every day 06.12–31.12 has a dated Christmas episode, plus a SECOND Christmas video per day (6–8 min, no Shorts, 21:30) from `christmas_pool`, made by a separate chained task — the daily task only does the dated one. After 31.12 continue the normal queue, BUT `queue.json → winter_dated` (Jan–Feb 2027: New Year's Day 1863, MLK Day, Lunar New Year, Black History Month, Mardi Gras, Valentine's, Lincoln/Washington birthdays, Presidents' Day) works exactly like christmas_dated: the holiday name goes into every title; playlist «American Holidays in History».
> ⚙️ Bookkeeping: always run `add_repo(owner="ilieraducan", repo="backyard", access="push")` BEFORE cloning, otherwise push is rejected (3–5.12 runs could not update queue.json).


YouTube: **The World Meanwhile**, @TheWorldMeanwhile, channel id `UCdYOm7H27roYk6r3KolSilw`. US audience, English only.
Format: one great commander / conqueror / turning-point battle per episode, told as a story with animated maps and battle diagrams,
plus the signature rubric **"MEANWHILE…"**: mid-story the globe spins to 1–2 things happening *in the same year* elsewhere in the world.
Daily output: **1 long video (8–10 min) + 3 Shorts (30–45 s)**.
Free tools only: Google TTS Chirp 3 HD (free tier), ffmpeg, PIL, Natural Earth (public domain), public-domain paintings from Wikimedia Commons,
LOC National Jukebox recordings via archive.org (pre-1925, public domain).

Reference episode (pilot, approved by the user): `episodes/gaugamela/` (script.md, spec, credits, description).

## 0. Setup in a fresh session
- `pip install --break-system-packages pillow numpy` (ffmpeg is preinstalled; check `which ffmpeg`).
- Fonts are in `fonts/` (Cinzel, Cormorant Garamond). Copy to `~/.fonts` and `fc-cache -f` (captions use them by name).
- Voice key: see `tools/docs/README.md` → "Voice key" (Drive doc → `~/.secrets/gtts_key`, chmod 600; never print, never commit).
- Voice: **en-US-Chirp3-HD-Charon**, rate 1.0 (user-approved). Budget: free tier ≈1M chars/month is shared with «Архивные досье» — keep a long script ≈1,400–1,600 words.
- Music: `../longs/setup.sh <ids>` downloads LOC Jukebox mp3s to /home/claude/long/music. Pilot used
  loc-jukebox-135258-rienzi-overture, loc-jukebox-130495-marche-slave, loc-jukebox-121490-tannh-user-overture, loc-jukebox-134379-ride-of-the-valkyries. Vary the selection between episodes (search archive.org `collection:loc-nationaljukebox` for orchestral/band pieces).

## 1. Pick the episode
Take the first item of `queue.json` → `next`. Research it (WebSearch/WebFetch; primary/ancient sources named in the description).
Verify every "meanwhile" event: it must be dated to the same year (or say honestly "that same year or soon after"). Never invent quotes or numbers;
where ancient sources disagree, say so ("ancient writers claim…"). Pick 2 meanwhile events on other continents/regions when possible.

## 2. Script (`episodes/<slug>/script.md`)
Same block format as the pilot: `[HOOK]`, `[CH: <chapter>]`…, `[MEANWHILE]` intro, `[MEANWHILE 1: <place>]`, `[MEANWHILE 2: <place>]`, then 2–3 chapters, `[OUTRO]`
(subscribe + one question for the comments). 1,400–1,600 words, plain spoken English, numbers written as words when they are years ("three hundred thirty-one BC").
Hook: 3–4 sentences, a concrete stake ("By sunset, the largest empire the world had yet seen was finished.").

## 3. Visuals
- **Animations** (`episodes/<slug>/anim_ep.py`, `import sys; sys.path.insert(0, '<tools/twm>'); from anim import *`):
  - `Map(...)` + `route_clip` for campaigns/routes, capitals; write per-episode stops (lon, lat).
  - battle diagrams: copy the pattern of `battle_state`/`battle_clip` in anim.py (units as blocks, 4–5 phase clips: deploy, manoeuvre, key moment, breakthrough, end).
  - `globe_clip(name, frm, to, dur, place, big, small, home=(lon, lat, 'Battle site'))` for each MEANWHILE.
  - `cards_clip(name, [(BIG, small), ...], dur, header)` for text beats (use for meanwhile stories without good public-domain images).
  - Clips have fade-in only; build.py holds the last frame if a shot is longer than the clip.
- **Images**: public-domain paintings/mosaics/engravings only (Commons licence must be Public domain / PD-old / CC0). `python3 commons.py "query"` searches;
  download via `upload.wikimedia.org/wikipedia/commons/thumb/<h0>/<h0h1>/<File>/1920px-<File>` (md5 of the underscored file name), 6+ s between requests,
  UA `TWM/1.0 (educational video)`. Commons often answers 429: back off, retry later, and fall back to crops of images you already have + cards/animations.
  Store into `/home/claude/twm_work/<slug>/img/` with a credits.json. No modern film stills, no game art, no photos of people under copyright.

## 4. Build
Spec = copy of `episodes/gaugamela/gaugamela.json` (keys: out, workdir, title, subtitle, title_bg, title_after, intro_chapter, voice, music, endcard, segments[], shorts[]).
`python3 build.py <spec>` (long, 1920×1080) then `python3 build.py <spec> --short 0|1|2` (1080×1920). Rebuilds reuse cached TTS.
Check: contact sheet of ~12 frames (no black/empty shots, labels not overlapping), loudness ≈ −16 LUFS (`ebur128`), chapters file `<out>.chapters.txt`.
Thumbnail 1280×720 like `episodes/gaugamela` (two faces / key image left-right, big Cinzel title "THE DAY AN EMPIRE FELL"-style, gold + white, place · year line).

Shorts: 3 per episode, each one self-contained story beat with its own hook text (`hook`, ALL CAPS, ≤ 22 chars): one battle moment, one MEANWHILE, one surprising fact.
Last line "Follow for more." Title ends with `#shorts`.

## 5. Upload (Claude in Chrome)
Switch channel first: `https://www.youtube.com/channel_switcher` → click "The World Meanwhile". Then `studio.youtube.com/channel/UCdYOm7H27roYk6r3KolSilw/videos/upload?d=ud`.
Same file transfer method as `tools/longs/README.md` (raw URLs from branch uploads-twm) (2-pass x264 2 Mbit/s for the long, split < 95 MB, push to the orphan branch **`uploads-twm`** (own branch — `uploads` belongs to Yesterday's Oddities, never touch it), JS fetch → Blob → DataTransfer → `ytcp-uploads-file-picker input[type=file]`).
Title/description via `execCommand('insertText')` into `ytcp-uploads-dialog #textbox` [0]/[1]; thumbnail via the image file input; "No, it's not made for kids".
Description: hook paragraph, "In this video" bullets, CHAPTERS, SOURCES, IMAGES (public domain) list, MUSIC credits, "Narration voice is AI-generated.", question, 5 hashtags.
**Schedule (Europe/Berlin), same day:** Short 1 at 14:00, Short 2 at 15:30, Short 3 at 17:00, long video at 19:00 (user's wish: Shorts first, long in the evening).
If the dialog says "Загрузка недоступна… через 24 часа" (daily limit) — stop, keep files on the `uploads-twm` branch, report to the user; retry next run.
After upload: wait for Studio's copyright check; a claim that BLOCKS the video → keep it private and report; monetization-only claim → may publish, mention it.

## 6. Bookkeeping
Move the episode from `next` to `done` in `queue.json` (with date and video ids), commit `episodes/<slug>/` (script, spec, credits, description, anim_ep.py — no media), push main.
Finally switch the YouTube channel back to the one that was active before.
