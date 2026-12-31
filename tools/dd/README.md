> 🎞️ **Решение пользователя 29.12.2026 («сохраняй и применяй»): Vidmud для архивной хроники.** Для старой PD-плёнки/фото (мутные, шумные, низкое разрешение) пробовать бесплатный онлайн-улучшатель https://www.vidmud.com (Video Enhancer: без регистрации, без водяного знака, ≤200 МБ, ≤20 мин; Photo Enhancer/restore для фото). Работает только через браузер (Claude in Chrome, своя вкладка, закрыть после): загрузить клип → скачать результат → сравнить кадр до/после (ffmpeg кадр в одну картинку) и брать улучшенную версию только если реально чётче и без артефактов/«пластиковых» лиц. Только материалы из общественного достояния, никаких личных фото. Первый тест — ближайший ролик Grandfather's Machines (31.12): 1–2 самых мутных клипа, результат сравнения записать в отчёт. Если сайт недоступен/просит оплату/вход — пропустить и отметить в отчёте.

> 🆕 РЕШЕНИЕ 25.12 (пятничный разбор, «да»): добавить 2 Shorts в неделю формата «Why does X …?» — вопрос о механизме в заголовке и первом кадре (образец: «Why Does a Typewriter Move Exactly One Letter» — 1 201 просмотр при медиане Shorts 2). Немецкая дорожка — не делать (тест на Once Upon эффекта не дал).

> ✅ **2026-12-15 (user: «все применяй»): before TTS every script goes through tools/SCRIPT_QA.md + `python3 tools/script_lint.py <txt dir> --lang <en|ru|de> --wps <voice speed>` (hook by 2/3/5 s, no AI-slop phrases, ≤3 names per 15 s, hostile-editor second pass, weekly batch read). On upload: honest «синтетический контент» tick where AI people/voices look real; German audio track on new long videos (ft, dd) — see SCRIPT_QA.md §2.**

> 🎙️ **User decision 2026-12-28 («перейти на бесплатный Chirp»): Grandfather's Machines narration from ep06 = Google Chirp 3 HD `en-US-Chirp3-HD-Charon`, speed 0.95 (free tier, shared monthly budget — see chirp-tts-budget rules: count chars into tools/docs/queue.json tts_month, stop at 900k/month). Gemini TTS is no longer used (API prepaid credits depleted). German track: Chirp `de-DE-Chirp3-HD-Charon`. Description: «Narration voice: Google Cloud Text-to-Speech (AI voice).»**
> ⚙️ **User decision 2026-12-12 (OVERRIDES «weekly»): Grandfather's Machines — 2 long episodes a week + Shorts.** Long explainers (10–15 min, same quality as ep01: Prelinger/PD footage + PD manual engravings + simple mechanism animations, Gemini TTS Charon) publish **Tue and Sat 19:00 Berlin**. Each run also makes **1 teaser Short** (30–45 s, one mechanism moment, stop before the answer, end «Full explainer on our channel», description line 1 «▶ Full episode: https://youtu.be/<id>») published **20:00 the same day**; at the START of every run set «Видео по теме» on earlier Shorts that have none. Built by a chained task in the main chat: run Mon → Tue episode, run Thu → Sat episode. Order: ep02 telephone exchange (Tue 15.12), then next topics from the plan doc. Track in tools/dd/queue_gm.json (create: next/done).

> ❄️ **2026-12-10: The Declassified Desk is FROZEN (user decision).** Stats 12.11–09.12: 1.4k views, 5 subs; 40-min documentaries got 3–17 views. The regular task is switched off; nothing on the channel is deleted. Stargate (10.12) was the last upload.

# The Declassified Desk — long-form format (from 2026-12-02)

Channel: The Declassified Desk, @DeclassifiedDeskFiles, id UCmGm6vaielSHGwr3A8wueig. English, US audience.
User decision 2026-12-02 (after competitor research): stop 2–8 min episodes; **a new long video every 2–3 days**
(Tue, Thu, Sat), Shorts only as teasers. Free tools only.

## Why (competitor research 02.12.2026)
Niche views go to LONG videos: Infographics Show "4 Hours Straight of Insane Declassified Documents" 3M,
Real Stories "2+ Hours Of Secrets The CIA Doesn't Want You To Know" 2.2M, FINAiUS "Black Budget – The ENTIRE
History of CIA" (46 min) 2.1M, Forgotten History 94 min 433k. Closest model: **Sleepy Mystery Channel**
(faceless, 56 videos, 30.5k subs): "Top Secret Files | Hidden Mysteries to Fall Asleep To" 2h44 — 247k.
Our 2–8 min videos get 8–37 views. Tags matter little; title, thumbnail and length decide.

## Rotation (by the queue, `queue.json`)
- **Type A — documentary, 40–60 min**, one big declassified topic told completely ("The ENTIRE story of …").
  Tue and Thu.
- **Type B — sleep compilation, 2–3 h**, Saturday: calm re-cut of the last 2–4 Type A videos (reuse their
  rendered narration/visuals from the uploads branch or rebuild from specs — no new TTS needed), slower pacing,
  darker grade, soft LOC music bed, no loud stingers, 10-s fade between parts, intro line "Settle in…".
  Title pattern: "<N> Hours of Declassified <Theme> Files to Fall Asleep To | Cold War Secrets".
  Until 2 Type A exist, a B may be built from 3–4 shorter new chapters on one theme (e.g. Cold War spy tech).
- **Teaser Short** (30–50 s, vertical) from every A: the single most surprising fact, hook in the first 2 s,
  end card "Full documentary on our channel". Same day 21:00.

## Sources & rules
Same as tools/docs/README.md (CIA Reading Room on archive.org, NARA, FBI Vault, NRO, Wikimedia Commons PD only,
US gov film on archive.org). Facts only from sources actually opened; never invent quotes; show the real
document page when quoting; no human remains on screen. Avoid modern copyrighted clips/music.
Music: LOC National Jukebox (pre-1925) via tools/longs/setup.sh <ids>.

## Voice
Piper TTS, English (free, unlimited): use the same LibriTTS voice as earlier DD/Oddities videos
(tools/longs/setup.sh installs it; spec voice {"model": <path>, "length_scale": 1.08}; for Type B 1.15).
Do NOT use Google Chirp here (its free quota is reserved for Архивные досье / The World Meanwhile).

## Build
Use tools/docs/build_doc.py (supports Piper voice; English text works the same). Spec copied from
tools/docs/specs/azorian.json, English texts, 18–30 chapters for 40–60 min. Workdir under /home/claude/dd/<slug>/.
Check frames + loudness (≈ −16 LUFS). Thumbnail: tools/docs/thumb_ru.py works with English text
(big white/red lines + subline) — or tools/longs/thumb.py.

## Upload
YouTube Studio via Claude in Chrome, method as tools/longs/README.md §4, but parts go to the orphan branch
**`uploads-dd`** only (never uploads / uploads-twm / uploads-docs / uploads-pismo).
Title (A): "<Topic>: The Entire Declassified Story | Full Documentary" (≤100 chars).
Description: hook paragraph, CHAPTERS, SOURCES with links, music credits, "Narration voice: Piper TTS,
LibriTTS voice (CC BY 4.0).", question for comments, 5 hashtags (#declassified #cia #coldwar #documentary #history).
Not made for kids. Playlists: "Full Declassified Documentaries" (A) / "Declassified Files to Fall Asleep To" (B)
— create if missing. Schedule 19:00 Europe/Berlin on the target date. Wait for the copyright check:
blocking claim → keep private and report.

## Bookkeeping
queue.json: move the item from next to done with date + youtu.be links. Commit spec + queue, push main.
If `next[0]` has `"status": "built …, NOT uploaded"` (a run without Claude in Chrome), do NOT rebuild it: take the parts,
thumbnail and Short from branch `uploads-dd`, the title/description from the fields of the item, and only upload + schedule.
Specs, chapters and descriptions live in tools/dd/specs/.

## 2026-12-10 rebrand
Channel renamed to **Grandfather's Machines** (@GrandfathersMachines). Avatar/banner: tools/dd/brand/. New format: weekly explainers on old machines from Prelinger PD films. Plan doc: https://claude.ai/artifact/2dUxV8qp3JoRojZsz8xUcx. Old videos (18 long + 30 Shorts) set to Unlisted on 2026-12-10 (user yes). Playlists "Full Declassified Documentaries" and "Declassified Files to Fall Asleep To" unlisted. Still public: "Season 1: Maple Hollow", "Pepper & Friends" (empty).

## Episodes
- ep01 "How a Steam Locomotive Actually Worked (Explained From an 1874 Manual)" — youtu.be/V53d4xj9pO8, 14:04, scheduled 2026-12-12 19:00 Berlin. Voice: gemini-2.5-pro-preview-tts Charon (separate daily quota from 3.8-flash). Files: tools/dd/ep01_steam, upload parts on branch uploads-gm. Next: ep02 telephone exchange (Sat 19.12).
- Note: channel upload defaults still carry the old Declassified Desk description — override per upload (or user changes defaults).
- ep01 Steam locomotive — long V53d4xj9pO8 (12.12 19:00); teaser Short VCUuozjPE7o «Why Does a Steam Locomotive Go "Chuff"?» (13.12 20:00, related → V53d4xj9pO8). Build: /home/claude/gm1/sh1/build.sh (6 film shots 4:3→vertical blur bg, title top, end card 3.5 s).
- ep02 Telephone exchange — long riHal4XH-zI «How the Telephone Operator Connected Your Call (Explained From a 1919 Textbook)» 12:22, scheduled 15.12 19:00; Short SqUpY8_XXgI «How Did the Operator Know Your Line Was Busy?» 15.12 20:00 (related video NOT set yet: scheduled videos can't be picked — set at start of next run). Sources: Cyclopedia of Telephony & Telegraphy 1919 (PG 15617/33437), Casson 1910 (PG 819), Prelinger: Townandt1950, Operator1949, Operator1949_4, Speeding1950. Files tools/dd/ep02_telephone (cairo anims: drop, jack, cord lamps, busy test). Upload: 90 MB parts on uploads-gm joined in browser.
- ep03 Manual typewriter — long PG5Zy2B1rg4 «How a Manual Typewriter Actually Worked (Explained From a 1906 Manual)» 13:57, scheduled 19.12 19:00; Short cADt9gw5NFw «Why Does a Typewriter Move Exactly One Letter?» 19.12 20:00 (related video: set next run). Sources: Remington No. 6/7 manual 1906, Underwood Portable 1919, Weller 1918, Mares 1909 (archive.org); films Basic Typing Part I 1944 (bt), Office Etiquette 1950 (oe). Files tools/dd/ep03_typewriter (cairo anims: keybar, basket, escape, shift, ribbon, lineend). Upload: 90 MB parts on uploads-gm.
- ep04 Steam car — long rnJgBy789LA «How a Steam Car Actually Worked (Explained From a 1906 Manual)» 12:32, scheduled 22.12 19:00; Short SyiX4NQGRus «How Could a Steam Car Go Backward With One Lever?» 22.12 20:00 (related video: set next run). Sources: Homans, Self-Propelled Vehicles 1906 (archive selfpropelledveh00homa, ch. 32–42; page images via /page/n{leaf}, leaf = page+16), Stanley Steam Cars 1911 catalogue (archive stanley-steam-cars-1911), Besler Co. film (Prelinger BeslerCo1932; plane in flight ≈224–232 s, title card 236–243 s), Smithsonian NASM for the 12.04.1933 flight. Files tools/dd/ep04_steamcar (cairo anims: boiler, flash, engine, regulator, condenser). Upload: blobless shallow clone of uploads-gm (git clone --depth 1 --filter=blob:none --no-checkout; git read-tree HEAD; add parts) — keeps /tmp small.
- ep05 Car differential — long AHpguCQDjPU «How a Differential Works: Two Wheels, Two Speeds (1937 Film Explained)» 10:32, scheduled 26.12 19:00; Short imK3cklZ9mY «Why Your Car Wheels Turn at Different Speeds» 26.12 20:00 (related video: set next run). Source: Prelinger «Around the Corner» 1937 (archive Aroundth1937, public domain, 640x480, 570 s) — only source; script written from its narration. Files tools/dd/ep05_differential (cairo anims: corner, seesaw, diffgear, ice). Related video of ep04 Short set 24.12.
- ep06 Manual transmission — long 80v44NntIv8 «How a Manual Gearbox Works: One Engine, Three Speeds (1936 Film Explained)» 8:50, scheduled 02.01.2027 19:00; Short olk403XuKm4 «How Does a Car Go Backward With One Engine?» 02.01 20:00 (related video: set next run). Source: Prelinger «Spinning Levers» (1936). First episode voiced with Chirp 3 HD Charon 0.95. Files: tools/dd/ep06_transmission, upload parts on branch uploads-gm/ep06.
