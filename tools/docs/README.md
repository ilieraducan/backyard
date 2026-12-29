> 🎞️ **Решение пользователя 29.12.2026 («сохраняй и применяй»): Vidmud для архивной хроники.** Для старой PD-плёнки/фото (мутные, шумные, низкое разрешение) пробовать бесплатный онлайн-улучшатель https://www.vidmud.com (Video Enhancer: без регистрации, без водяного знака, ≤200 МБ, ≤20 мин; Photo Enhancer/restore для фото). Работает только через браузер (Claude in Chrome, своя вкладка, закрыть после): загрузить клип → скачать результат → сравнить кадр до/после (ffmpeg кадр в одну картинку) и брать улучшенную версию только если реально чётче и без артефактов/«пластиковых» лиц. Только материалы из общественного достояния, никаких личных фото. Первый тест — ближайший ролик Grandfather's Machines (31.12): 1–2 самых мутных клипа, результат сравнения записать в отчёт. Если сайт недоступен/просит оплату/вход — пропустить и отметить в отчёте.

> 🆕🆕🆕 **User decision 2026-12-26 11:58 («ок, примени рекомендации, посмотрим что изменится») — OVERRIDES every cadence/title/thumbnail rule below (incl. 07.12 «каждый день длинное» and the Christmas-title rule) and the device-locked task prompt:**
> Diagnosis 26.12 (Studio, 7 days): long videos 1.6k impressions, CTR 1.6 % (norm 4–8 %), avg view 1:17 of 12–15 min; 16 of 23 titles start «РОЖДЕСТВО 19xx», all thumbnails one dark 4-line template with «СЕКРЕТНО» → look identical in the feed. Shorts fine (300–1,400 views each, 29k/28 days) but 0 returning viewers.
> 1. **Long videos only Tue and Sat 19:00** (2 a week), **20–30 min**, ONE big operation/case with a strong story (start with queue `next`: Новочеркасск 1962, Чернобыль, Кыштым, Дятлов, Гордиевский…). Christmas/New Year rule is CANCELLED — no «Рождество»/date in the title.
> 2. **Every day 1 Short** (21:00) as before (trailer rules of 05.12/12.12). On days without a new long video the Short teases the latest long case or the next one (no new long build). Keep linking Shorts → long («Видео по теме»).
> 3. **Titles = one intrigue phrase, no year in front.** Examples: «КГБ скрывал это 30 лет: расстрел в Новочеркасске», «Почему ЦРУ узнало о Чернобыле раньше Москвы», «Что на самом деле нашли на перевале Дятлова». The year goes at the end after «|» or only in the description. ≤ 70 characters, max 1–2 words in CAPS. Never invent; the promise must be answered in the video.
> 4. **Thumbnails: `python3 thumb_ru2.py bg.jpg out.jpg "СЛОВО|*СЛОВО" [--right]`** — ONE big face/object (archive photo, close crop), 2–3 huge words (≠ the title words), yellow accent; NO «СЕКРЕТНО» stamp (`--stamp` at most on 1 of 5). Look at it next to the last 3 thumbnails — it must look different.
> 5. **First 30 s:** start with the most shocking documented fact + the question the video answers; title card after that; no slow intro. Re-run script_lint.
> 6. **Report** each long video: CTR and avg view after 48 h vs. the 26.12 baseline (CTR 1.6 %, 1:17). Already scheduled videos are not touched.

> ✅ **2026-12-15 (user: «все применяй»): before TTS every script goes through tools/SCRIPT_QA.md + `python3 tools/script_lint.py <txt dir> --lang <en|ru|de> --wps <voice speed>` (hook by 2/3/5 s, no AI-slop phrases, ≤3 names per 15 s, hostile-editor second pass, weekly batch read). On upload: honest «синтетический контент» tick where AI people/voices look real; German audio track on new long videos (ft, dd) — see SCRIPT_QA.md §2.**

> 🔗 **User decision 2026-12-12 (OVERRIDES the Short time of 07.12 and the task prompt): Shorts get ~1,000 views but nobody goes to the long videos — fix the funnel.**
> - **NEXT RUN FIRST (one-time catch-up):** advanced features are ON since 08.12, but «Видео по теме» was never set (06.12 catch-up was cancelled for lack of verification). In Studio open EVERY Short of the channel → «Видео по теме» → pick the long video of the same case (or the latest long case if it has none). Record `fixes_2026_12_12: "done, N Shorts linked"` in queue.json. Also make sure every Short's description starts with «▶ Полное дело: https://youtu.be/<id длинного>».
> - **Daily Short now at 21:00** (after the 19:00 long video is public), not 16:00. Still exactly 1 long + 1 Short a day.
> - **Every run, at the START:** link yesterday's Short (and any Short of the last 7 days without a link) to its long video — by now the long one is public.
> - Short = trailer by the rules of 05.12: hook 2 s → 2–3 escalating facts → STOP before the outcome. Last line spoken + on screen: «Чем всё закончилось — в полном деле. Жмите на ссылку под видео». Title starts with the case name.
> - In the report: «Shorts связаны: N из N». If YouTube refuses the link, say why in one line.

> ✅ **2026-12-08: «Продвинутые функции» ВКЛЮЧЕНЫ** (проверено в Studio → Настройки → Канал → Доступность функций на Oddities, TWM и Архивных досье). Дневной лимит загрузок больше не мешает; внешние ссылки и «Видео по теме» у Shorts работают. Старые пометки про «канал не подтверждён / лимит» устарели.

> 🔢🎄 **User decision 2026-12-07 19:07 (OVERRIDES every cadence rule below and the task prompt):** «каждый день одно длинное видео и один шорт, пока не наберём аудиторию»; «сначала про Рождество и Новый год — рассекреченные архивы на эту тему»; «Голицына оставь на потом».
> - **Every day: exactly 1 long video (19:00) + 1 Short (16:00, a trailer of that day's long case or of the latest long case).** No 3-Shorts days, no Tue/Thu/Sat-only longs, no Sunday compilations until the user says otherwise.
> - Until 06.01.2027 every long case is a **Christmas / New Year** declassified-archive story (title MUST contain «Рождество» and/or «Новый год» — or «Дед Мороз» (user 07.12 19:07/19:10); «Сочельник»/«новогодн…» only in addition). Use `holiday_dated` topics and add more of the same kind; the dates in `holiday_dated` are now just order, not fixed days.
> - **Golitsyn (built, uploads-docs gol_*) — postponed:** do not upload until the user asks; skip it in the order. Penkovsky Short D — also leave.
> - Long 12–20 min (rule of 07.12), TTS budget shared (`tts_month`).
> - **NEXT RUN FIRST: upload `pending_upload[0]` (Afghanistan Christmas 1979, already built, files on uploads-docs afg_*) as that day's long 19:00 + Short 21:00, and build NOTHING new that day.** If Studio again says «Загрузка недоступна», stop and report: the user must enable the channel's advanced features (video verification) in Studio → Настройки → Канал → Доступность функций (phone is already verified).

> 🎄 **User decision 2026-12-06 — Christmas/New Year season:** on the dates in `queue.json → holiday_dated` the long case is THAT topic (overrides `next`). Titles must contain «Рождество»/«Новый год» (or «Сочельник»/«перед Рождеством»). Shorts of those days = trailers of that case (rules of 05.12). Playlist «Рождественские и новогодние тайны» in addition. 31.12 = compilation (no new TTS except links).

# «Архивные досье» — daily Russian documentary (YouTube channel UC_rG3G6Jhh6HGsUBj7TRSSA, @RassekrechenoeDelo)
> 🆕🆕 **User decision 2026-12-05 (after analytics: Shorts ~1,000–1,450 views each, long videos 56 impressions / 0–9 views; OVERRIDES the blocks below where they differ):**
> Diagnosis: no clickable path from Shorts to long videos («Видео по теме» is empty — it needs one-time phone verification of the channel, the user will do it himself), Shorts tell the WHOLE story so nobody needs the long one, and long videos get almost no impressions. Long-video retention is fine (avg 4:48 of 8:50) — the content is OK, the funnel is broken. Shorts audience: 41 % Germany, 17 % Ukraine, 11 % Russia, men 65+.
> 1. **Shorts = trailers, not summaries.** Hook in the first 2 s → 2–3 escalating facts → STOP before the outcome/answer. Last spoken line and on-screen text: «Чем всё закончилось — в полном деле. Ссылка — под видео» (or «…в полном выпуске на канале»). Never reveal the ending in a Short. Title of every Short starts with the case name so it is searchable, e.g. «ДЕЛО ПЕНЬКОВСКОГО: …#shorts».
> 2. **Order:** a case's Shorts are scheduled only AFTER its long video is public (long 19:00 → Shorts from 21:00 the same day and the next 2 days). On days without a new long video the Shorts tease the LATEST long case (new trailer angles), not a new story.
> 3. **Link every Short:** in Studio open the Short → «Видео по теме» → pick its long video. If YouTube shows «Пройдите разовую проверку» — press «Отмена», do NOT try to verify, and say once in the report «канал ещё не подтверждён — связка Shorts не работает». Always also: description first line «Полное дело: «<название длинного видео>» — на канале» and a pinned comment «Полное дело (≈N мин): <youtu.be link>».
> 4. **Playlists:** every long video → «Рассекреченные дела — полные истории»; every Short → the playlist of its case topic or «Рассекреченные дела — полные истории» as well (create if missing). Sunday compilations → «Секретные дела — для сна».
> 5. **End screens on every long video** (Studio → Редактор → Конечная заставка): «Подписаться» + «Лучшее для зрителя» (or the previous long case), last 20 s.
> 6. **One-time catch-up (next run after 2026-12-05):** for all existing videos — add the playlists (4), end screens (5), and try the «Видео по теме» link (3) on all Shorts; record in queue.json → "fixes_2026_12_05": "done".

> 🆕 **User decision 2026-12-02 (after competitor research — OVERRIDES everything below and the task prompt):**
> ⏱ **User decision 2026-12-07 (project review): long episodes 12–20 min** (not 40–60 / 38 min — retention collapsed and the TTS budget is shared with Oddities/TWM/Grandpa). 8–12 chapters, ~10–14k chars of narration. Shorts unchanged. This overrides the "LONG case 40–60 min" line below.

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
