# «Архивные досье» — daily Russian documentary (YouTube channel UC_rG3G6Jhh6HGsUBj7TRSSA, @RassekrechenoeDelo)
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
