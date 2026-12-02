# «Архивные досье» — daily Russian documentary (YouTube channel UC_rG3G6Jhh6HGsUBj7TRSSA, @RassekrechenoeDelo)
> 🆕 **User decision 2026-12-02 (after competitor research — OVERRIDES everything below and the task prompt):**
> Long videos of 6–10 min get 0–4 views; Shorts get 200–1,200. Russian niche hits are 40 min – 2 h (АБАДДОН, ХРОНИКА АРХИВА, Утерянные страницы СССР), compilations 2–9 h.
> **New schedule (Europe/Berlin):**
> - **Tue, Thu, Sat — LONG case 40–60 min** (18–30 chapters) at 19:00. Not every day.
> - **Every day — 3 Shorts** (13:00, 16:00, 21:00), 30–45 s, from the current/latest case. **Each Short must be linked to its full video** in Studio (field «Связанное видео» / Related video) and end with on-screen text «Полное дело — на канале». Pinned comment on each Short: «Полное дело (≈50 мин): <youtu.be link>».
> - **Sun — compilation 2–3 h** «Секретные дела КГБ и ЦРУ — <тема> | на вечер / для сна» re-cut from the week's long videos (reuse rendered audio/video, NO new TTS), calm, 10-s fades between cases.
> - On Mon/Wed/Fri (no long video) the run only makes the 3 Shorts (new facts from the latest long case or a short case of its own) — keep TTS small.
> - **Topics: at least half Soviet** — архивы КГБ Украины/Литвы/Латвии, НКВД, перебежчики, советские спецоперации, катастрофы, которые скрывали (official Soviet docs are not copyrighted, RU art. 1259(6)) — alternate with CIA/US cases.
> - **Titles more emotional** (still truthful): «ДЕЛО №…», «Что скрывал КГБ:…», «Рассекречено:…», part in CAPS, e.g. «ДЕЛО К-129: как ЦРУ тайно подняло советскую подлодку | Полная история».
> - Playlists: «Рассекреченные дела — полные истории» (long), «Секретные дела — для сна» (Sun). TTS budget: Google Chirp ≤ 1M chars/month shared with The World Meanwhile — long ≈ 50k chars, keep a running estimate in queue.json ("tts_month").

> ⚠️ **User decision 2026-12-01 (overrides the older task prompt where they differ — the prompt is device-locked and could not be edited):**
> 1 long video + **3 Shorts** per case (build `--short 0`, `--short 1`, `--short 2`); schedule long 19:00, Short A 21:00 same day, Short B next day 13:00, Short C next day 16:00.
> Upload files go to the branch **`uploads-docs`** only (never `uploads` = Oddities, never `uploads-twm`). Keep the long video 6–8 min (TTS quota is shared with The World Meanwhile).


Format: one declassified case per day — 1 long video (6–10 min) + 3 Shorts (since 2026-12-02; Shorts get the most views on this channel). Russian narration, Google Chirp 3 HD voice **ru-RU-Chirp3-HD-Zephyr** (user's choice).
Free only: public-domain documents/photos/film + LOC National Jukebox music (pre-1925) + Google TTS free tier (1M chars/month).

## Sources (public domain / official documents only)
- CIA Reading Room mirror on archive.org (`identifier:cia-readingroom-document-*`, collection `ciareadingroom`), with OCR text (`_djvu.txt`, `_hocr_searchtext.txt.gz` + `_hocr_pageindex.json.gz` to find the page of a quote).
- NARA catalog (catalog.archives.gov), FBI records mirrored on archive.org, US gov photos/film on Wikimedia Commons (check license = Public domain; fetch slowly, use /thumb/ or /transcoded/ URLs — Commons rate-limits).
- Official Soviet documents (not protected by copyright under RU law art. 1259(6)); KGB archives of Ukraine/Lithuania/Latvia when reachable.
- NOT: newspaper clippings as visuals (copyrighted text), fan sites, other YouTubers, paintings by artists. Facts only from sources actually opened. Never invent quotes.

## Voice key
Google API key: env `GTTS_KEY` or file `~/.secrets/gtts_key` (chmod 600). In a fresh session read it from the user's Google Doc
(Drive file id `1EDvxq_WgghRtmx-z1Aw-ObcL-_HsQR4-lXwokHdWkwY`) with the Drive connector and write it to that file. Never print it, never commit it.

## Build
- Spec: copy `specs/azorian.json`. Hook segment first (title card goes after it, `title_after`: 1), 10–14 chapters, `quote` = Russian translation of the document line on screen, last segment with the subscribe/comment call, `endcard`.
- Shots: `{"img": path, "box": [x0,y0,x1,y1]}` (render PDF pages with `pdftoppm -r 150`), `{"clip": path, "ss": sec}`. Avoid frames showing human remains.
- Text: write normally (ЦРУ, К-129, numbers OK for Chirp). Shorts get `cap` (subtitle text) per segment.
- `python3 build_doc.py specs/<case>.json` then `--short 0` and `--short 1`. Check frames + loudness (≈ −16 LUFS).
- Thumbnail: `python3 thumb_ru.py bg.jpg thumb.jpg "WHITE|WHITE|*RED|*RED" "subline"` (custom thumbnails need the channel phone-verified).
- Fonts: Russo One + Oswald in ~/.fonts (download from github.com/google/fonts if missing, then `fc-cache -f`).

## Upload (Claude in Chrome, YouTube Studio of this channel)
Same method as tools/longs/README.md (split < 95 MB parts → OWN branch **`uploads-docs`** — never `uploads` (Oddities) or `uploads-twm` → JS fetch → DataTransfer). Title in Russian, description: hook paragraph, ГЛАВЫ, ИСТОЧНИКИ with links, music credits, «Озвучка: синтезированный голос», subscribe + question, 5 hashtags. «Нет, это видео не для детей». Schedule: long 19:00, Short A 21:00 same day, Short B next day 13:00, Short C next day 16:00 (Europe/Berlin). Spec has 3 entries in `shorts` (build with --short 0/1/2), each a different hook/fact of the case.
