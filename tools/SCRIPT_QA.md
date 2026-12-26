# Script & channel QA — applies to ALL channels (user decision 2026-12-15: «да, все применяй»)

Source: lessons from an AI-YouTube operator's public notes, adopted for our pipelines.

## 1. Before TTS — every script
Run `python3 tools/script_lint.py <script files or folder> --lang en|ru|de --wps <words per second>` and fix everything it flags.
- **Hook timing.** The lint prints what the viewer hears by second 2, 3 and 5 (from the voice's real speed). By second 3 the viewer must already hear the shocking fact / question — not the city, year or season.
- **No AI "slop".** Banned phrasings (lint flags them): "But here's the thing", "here's where it gets interesting", "let that sink in", "it's not X, it's Y" chains, "in a world where", "buckle up", "little did they know"; RU: «но есть один нюанс», «и вот тут начинается самое интересное», «давайте разберёмся»; endless lists of three; strings of 2–4-word sentences "for drama"; moralising summary at the end.
- **One-listen check.** Max 2–3 new proper names per 15 seconds; every «he/she/they» must be unambiguous; dates and numbers one at a time. Read it as a listener eating dinner, not as an editor.
- **Two-pass writing.** Write the draft, then do a separate review pass as a hostile editor: list clichés, weak lines, unclear pronouns, facts without a source — then rewrite.
- **Weekly batch read.** Once a week read ALL scripts of the channel for that week together: the same joke/opening/ending repeated across videos = rewrite.
- **Mini-quests in every chapter (user decision 2026-12-26, Danny Why video).** A long video is not one promise paid off at the end. Every chapter (every ~1.5–3 min) opens its own small question/problem and pays it off inside that chapter, while the big question of the video stays open until the finale. Before TTS, list the chapters as «question → payoff» pairs; a chapter with no question of its own = rewrite. Shorts: one question, paid off in the last 2 s. The intro is a short "tutorial": by second 15 the viewer knows why to stay.
- **Plan the visual for each claim** (e.g. a tape measure comparing truck lengths), not just narration over pictures.

## 2. Upload
- Tick «Изменённый или синтетический контент» = Yes when the video contains realistic AI-generated people/voices (androids podcast, AI narration over real footage counts as AI voice — say it in the description too). Honest labelling is allowed and safe; low-effort mass uploads are what YouTube cuts.
- **German audio track** on every new long video of Once Upon a Darker Time and Grandfather's Machines (and Oddities when it has narration): translate the script (quotes from German PD originals where they exist, e.g. Grimm 1857), Gemini TTS Charon, fit each chapter to the English chapter length with atempo (0.85–1.25), loudnorm −14, upload in Studio → Языки → Добавить перевод → Немецкий → Аудио + German title/description. Pilot: ft ep01 Cinderella, 2026-12-15 (workspace /home/claude/ft/ep1_de). Test result decides whether to extend. **25.12 RESULT: no effect (19 views/28 days) — user decided: stop German tracks on all channels.**

## 2b. Publishing time and safety check (user decision 2026-12-26, from Shukur Nabiev video — applies to ALL English/US channels: Oddities, Once Upon, Human vs Bugs, Grandfather's Machines, If I Were Human)
- **US evening.** Do not publish when the US is asleep or at work. Schedule every long video and Short for **01:00–03:00 Europe/Berlin** (= 19:00–21:00 US Eastern, 16:00–18:00 Pacific). Longs at 01:00, Shorts at 02:00/03:00. Even when a task says «publish now»/«публикуй сразу» — upload and SCHEDULE for the next 01:00–03:00 slot instead (that also covers the next point). Russian channel «Архивные досье» keeps its own times (19:00/21:00 Berlin).
- **Check before public.** A scheduled (or unlisted) upload is not public, and YouTube runs its copyright/restriction checks meanwhile. Before the publish time open Studio → «Ограничения»/Checks; if a claim or restriction appears — fix or replace the video before it goes public, and report it.
- **Auto-dubbing** is switched on in each channel's upload defaults (Studio → Настройки → Загрузка видео → Расширенные настройки → «Разрешить автоматический дубляж»), done 26.12 — leave it on, no manual German tracks.
- **Topic research** (weekly task «YouTube: поиск тем»): vidIQ outliers — channels ≤ 5k subs, outlier ≥ 50, views ≥ 50k, US/UK/EU topics (not low-RPM countries) → table on Drive; pick episode topics from that table.
- Judge a new channel only after 15–20 videos.

## 2c. After publishing (user decision 2026-12-26, Volgin video — ALL channels incl. «Архивные досье»)
- **48-hour rule.** Never change a video's title, thumbnail, description keywords or tags in the first 48 hours after it goes public. Early numbers are YouTube still testing the video on different viewers; panic edits remove what new viewers might like. Packaging tests only after 48 h, with a reason (CTR well below the channel baseline at the same age).
- **End = one specific video.** The last 15–20 s of every long video send the viewer to ONE named video of the same channel ("Watch next: <title> — it's on screen now"), not "like and comment". In Studio add an end screen (Конечные заставки) with that one video (or "best for viewer" if no fit) + subscribe. Shorts: first description line links the full video (already done).
- **Pinned question.** Under every new long video post one comment from the channel with a simple question about the story (in the video's language) and pin it. The nightly comments task answers replies by its rules.

## 2d. One-click subscribe link (user decision 2026-12-26)
Every new video description (long and Short) ends with a line "Subscribe: https://www.youtube.com/@<handle>?sub_confirmation=1" (RU channels: "Подписаться: …"), and the pinned question comment (§2c) ends with the same link. The link is also in each channel's profile links (Studio → Настройка канала → Ссылки), set 26.12.
Handles: Yesterday's Oddities @YesterdaysOddities-g6i · Once Upon a Darker Time @OnceUponADarkerTime · Grandfather's Machines @GrandfathersMachines · Human vs Bugs @HumanvsBugs · If I Were Human @IfIWereHumanPodcast · Архивные досье @RassekrechenoeDelo · Pismo+ @PismoPlusDE · World of Lives @WorldOfLivesGame.
Never use third-party "subscribe link generator" sites and never re-upload other channels' viral Shorts (reused content = no monetization / strikes).

## 3. Numbers — every Friday (task «YouTube: пятничный разбор»)
Per channel, for videos 7+ days old and new ones at the same age:
impressions → (Shorts) swiped-away % → retention curve drop point → shares and subs per 1 000 engaged views → cost (credits/tokens/minutes).
Compare with the **channel median at the same age**, Shorts with Shorts, long with long. ≥3× median → make 2–3 similar videos, changing ONE thing each time. Write the hypothesis in the channel's queue/README **before** publishing. Once a month: per channel — invest more / keep / change format / pause / close.
