> 🛒 **User decision 2026-12-07: Amazon affiliate links in descriptions** (long videos and Shorts of Yesterday's Oddities, from now on). After ABOUT THE FILM add a block «📚 Want more? (affiliate links)» with 1–2 links that genuinely match the video's topic — a restored DVD/Blu-ray edition of the film, or a history book on the subject. Use Amazon SEARCH links with the tag (no Chrome needed): `https://www.amazon.com/s?k=<url-encoded search words>&tag=backyardhom03-20`, e.g. "A Christmas Carol 1910 silent film DVD". Never invent a product title, price or rating; describe the link generically ("Restored silent-film collections on Amazon"). End the block with: "As an Amazon Associate I earn from qualifying purchases." No link shorteners. Shorts: only one link, in the description, not in the pinned comment. Kids-safe wording; never on videos marked "made for kids".

> 🎙 **User decision 2026-12-07 (project review): voice → Google Chirp 3 HD instead of Piper** (viewers complain about the robotic Piper voice). Use `en-US-Chirp3-HD-Charon` (calm male narrator), speaking rate 0.95, via the same synth approach as Grandpa (tools/gs/bedtime/synth.py; key from Drive doc 1EDvxq_WgghRtmx-z1Aw-ObcL-_HsQR4-lXwokHdWkwY → ~/.secrets/gtts_key, never print it). TTS quota is shared (free 1M chars/month for Chirp3 HD) with Архивные досье, TWM and Grandpa: before synthesis read tools/docs/queue.json → tts_month and append this run's chars there; if the month total would pass 900k, fall back to Piper for that run and say so in the report. Description line becomes "Narration voice: Google Cloud Text-to-Speech (AI voice)."
> 🎄 **User decision 2026-12-07: "no narration" versions of the Christmas films** (a viewer asked for «Night Before Christmas» without narration). Special long-video days (they count as that day's long video, 19:00): 16.12 «The Night Before Christmas (1905) — Restored, No Narration, Music Only»; 18.12 «A Christmas Carol (1910) — Restored, No Narration, Music Only». Same archive.org film + LOC jukebox music, NO voice, chapter list in the description, title card only at start. The daily-film task makes these instead of a new narrated film on those dates.
> 📱 **User decision 2026-12-07: film clips for TikTok/Instagram (1 min+)** — whenever the daily-film task finishes a long video, also cut one 60–90 s vertical clip (strongest scene, with narration and burned-in captions, end card "Full film on YouTube: Yesterday's Oddities") into the uploads branch as clip_<date>.mp4 and schedule it via Metricool (blogId of the Oddities brand, Instagram Reels + TikTok, 20:30 Europe/Berlin next day). Public-domain footage only. If Metricool has no Oddities TikTok/IG connected, just leave the file and say so in the report.

> 🔢 **User decision 2026-12-07 (OVERRIDES every other cadence rule for Yesterday's Oddities, incl. the 🎄🎄 block and task prompts): max 1 long video + 1 Short per day.**
> - Long: the daily film at 19:00 is the only long video of the day. If a long video is already scheduled on a date (e.g. a special/compilation), that date counts as filled — the daily-film task moves to the next free date.
> - Short: exactly one per day, 16:00 Europe/Berlin (the daily-film task's Short goes to the film's date at 16:00 instead of 21:00). **If a Short is already scheduled on that date, the daily-film task makes NO Short.**
> - Task «Oddities: weekly extras» (Wed list / Sun 2-hour compilation): PAUSED — do nothing, write the report «пауза по решению 07.12» and stop. Exception: the 24.12 Christmas films marathon may replace that day's film.
> - Separate Shorts batches (Christmas Shorts batch, Hollywood vs History trailers): no new batches; already-built ones are spread one per day.
> - Re-planned 07.12 (one Short per day): 07.12 Wrong Santa Short, 08.12 Easter eggs, 09.12 Scrooge, 10.12 Pirates, 11.12 'Yes Virginia' September, 12.12 Who wrote Yes Virginia, 13.12 Christmas letter, 14.12 Carol sold out (all daily film Shorts 07–14.12 are already covered → daily-film task makes NO Short for these dates). 14 non-Christmas oddity Shorts moved to 07.01–20.01.2027. Long «Yes, Virginia» PIXVfDkZ0to → 10.12 19:00 (date filled); long «Why the Ball Drops» oN8SzsfsvTY → 30.12 19:00 (date filled). NY Shorts ny_short_ball/kaiser/silent (uploads-hvh) → 29.12, 31.12, 01.01 16:00 (upload task 15.12).

> 🎄🎄 **User decision 2026-12-06 (OVERRIDES everything else until 06.01.2027):** Christmas/New Year videos got by far the most views (Night Before Christmas 1905 — 16.4k, Christmas Carol 1910 — 11k in 48 h). Until 06.01.2027 **everything on Yesterday's Oddities is Christmas / New Year / winter themed**:
> - Daily long film: only Christmas/winter/New Year films (top of `queue.json → next`); after 25.12 — winter & New Year.
> - Shorts: Christmas/New Year stories from old newspapers. Ideas: the Eggnog Riot at West Point (1826); NORAD Santa Tracker born from a misprinted Sears ad (1955); "Jingle Bells" written for Thanksgiving (1857); first electric Christmas tree lights (Edward Johnson, 1882); Christmas tree candle fires & insurance warnings (1900s papers); Rudolph created as a Montgomery Ward giveaway (1939); Christmas banned in Boston (1659–1681); Teddy Roosevelt's "no Christmas tree" White House & Archie's hidden tree (1902); Victorian Krampus postcards; mail-order Christmas — kids sent by parcel post; 1900s department-store Santa scandals; Christmas Day 1914 truce football; Coca-Cola didn't invent red Santa (Nast 1860s, Puck covers); New Year: Times Square ball 1907, 1919 Prohibition "last drink" parties, Polar Bear Club Coney Island 1903, strange New Year's resolutions in 1900s papers.
> - Wednesday list video → «10 Strangest Christmas Traditions From Old Newspapers», «10 Weird Christmas Gifts of the 1900s», «10 Bizarre New Year's Eve Stories From History».
> - Sunday compilation → «2 Hours of Christmas Stories From Old Newspapers | Cozy Christmas History to Fall Asleep To» (13.12, 20.12) and «… New Year's Eve Stories …» (27.12, 03.01). A compilation of the Christmas FILMS («Old Christmas Movies Marathon»: Night Before Christmas 1905 + Christmas Carol 1910 + Santa Claus 1898 + …, re-cut, no new narration) on 24.12 at 15:00.
> - Every title contains Christmas / New Year / Winter. Playlist «Old Christmas Movies & Stories» for everything.

# Yesterday's Oddities — daily long video ("Full Film + Hidden Stories")

> ❄️ **User decision 2026-12-05 — US winter holidays Jan–Feb 2027 (Yesterday's Oddities):** after Christmas/New Year (until 06.01) give priority to holiday stories from old newspapers (Chronicling America / LOC, PD):
> - 1–6 Jan: strange New Year's resolutions, Polar Bear plunges (Coney Island 1903), Twelfth Night.
> - January: winter oddities — Great Blizzard of 1888, ice palaces (St Paul Winter Carnival 1886), 1910s ski-jumping, frozen Niagara 1912; old winter films on archive.org.
> - **Groundhog Day (2 Feb):** Short series 26 Jan–2 Feb — Punxsutawney 1887 origins, "groundhog picnics", groundhog meat recipes in 1900s papers; a long «Groundhog Day: the strangest weather prophets in old newspapers» on 01.02.
> - **Super Bowl week (~8–14 Feb):** oddities of early football — 1905 deadly season & Roosevelt, the first Super Bowl 1967 (newspapers only, no NFL footage/logos).
> - **Valentine's (1–14 Feb):** "vinegar valentines" (insulting Victorian cards, PD scans), strange love ads/lonely-hearts columns, 1900s proposal stunts; long video on 12–13 Feb.
> - **Mardi Gras (9 Feb 2027):** Edison/LOC Mardi Gras films 1898–1900s, old parade photos.
> - **Presidents' Day (15 Feb):** presidential pets & White House oddities (already a Short series — make a long compilation).
> - Lunar New Year (6 Feb): Chinatown celebrations in 1900s papers, respectful tone.
> Holiday words go into titles (e.g. «Valentine's Day 1905: …»).

> 🆕 **User decision 2026-12-02 (competitor research — OVERRIDES the task prompt and older rules where they differ):**
> - **Pick films by RECOGNIZABLE TITLE (search demand), not by age.** Data: A Christmas Carol (1910) 6,500 views, Frankenstein (1910) 442 — obscure films (A Trap for Santa Claus, The Night Before Christmas 1905) 12–68. Full-film channels (PizzaFlix 755k subs, Cult Cinema Classics "Alice in Wonderland 1915" 776k) win with famous titles.
>   Priority = famous story/character/author (Dickens, Shelley, Stevenson, Baum, Carroll, Irving, Andersen, Grimm, Twain, Verne, Poe, Stowe, Robin Hood, Cinderella, Snow White, Peter Pan, Sherlock Holmes…) — US public domain, AND still passing the COPYRIGHT RULE (no Méliès/Keaton/Chaplin/Lloyd/McCay/Felix, no known Blu-ray restoration by the listed companies → web-search first). Title format: "<Famous title> (<year>) | <hook> | Full Film + Hidden Stories".
>   Candidates to check first: The Wonderful Wizard of Oz (1910), Dr. Jekyll and Mr. Hyde (1912, Thanhouser), Alice in Wonderland (1915), Rip Van Winkle (1903), Jack and the Beanstalk (1902), Uncle Tom's Cabin (1903), Snow White (1916 — check restoration), Cinderella (1914 — check), Robin Hood (1912), The Legend of Sleepy Hollow / Headless Horseman (1922 — check), Treasure Island (1920 — check), Sherlock Holmes Baffled (1900), The Fall of the House of Usher (1928 — check), 20,000 Leagues Under the Sea (1916 — check). Until 25 Dec: famous Christmas titles first (Scrooge/Christmas Carol versions, 'Twas the Night Before Christmas, The Night Before Christmas).
> 🥊 **Rubric "Fight History" (user decision 2026-12-02):** every **Friday** the daily long video is a fight-history film instead of the normal queue order — take the first `next` item with `"rubric": "Fight History"`. Format as usual ("<Fight> (<year>) | <hook> | Full Fight Film + Hidden Stories"), playlist "Fight History: The Oldest Fights on Film" (create if missing). Sources: pre-1929 fight films on archive.org / LOC (US public domain) + public-domain photos; samurai/ninja/Shaolin topics only with ukiyo-e prints and old photos. NEVER UFC/modern boxing footage, never modern restorations (check claims as for films). Biographies told from documented facts only — no invented "stories" about real people. The Friday teaser Short = the most surprising fact of that fight. Wednesday list video may sometimes be fight-themed ("10 Strangest Boxing Matches Before 1930").

> - **Every Short must link to a full video**: Studio field «Связанное видео / Related video» → the latest long video (or the long video it came from), and end-card text "Full film on our channel".
> - **Extra formats (separate scheduled task "Oddities: weekly extras")**: Sunday 2-hour compilation "2 Hours of the Strangest Stories From Old Newspapers" (re-built from tools/yt/yq.json Shorts stories, calm pacing, Piper voice) and Wednesday 15-min list video ("10 Bizarre Things Newspapers Reported in the 1920s" style), both scheduled 19:00 but on those days the daily film moves to 17:00.


Free tools only: archive.org film + LOC National Jukebox music (public domain), Piper TTS voice, ffmpeg. No AI images.

> ⚠️ **Copyright rule (2026-12-01).** "A Trip to the Moon (1902)" was blocked worldwide by a Content ID claim ("Le Voyage Extraordinaire", CPR Agency for MK2) and was deleted. Public-domain films can still be claimed when a company owns a modern restoration. Never use Méliès, Keaton, Chaplin, Lloyd, Winsor McCay or Felix the Cat films, or any film with a known restoration by Lobster Films, MK2, Flicker Alley, Kino Lorber, BFI, Criterion, Milestone, Cohen Film, Roy Export or Murnau-Stiftung. Web-search "<film> restoration Blu-ray" before choosing; if such a restoration exists, move the film to `skipped` in queue.json and take the next one. Prefer lesser-known Edison/Biograph/Vitagraph films (1900–1915, Library of Congress Paper Print Collection). After upload, wait for the Studio copyright check: a claim that BLOCKS the video → keep it private, do not publish, report claim + claimant to the user; a monetization-only claim → may publish, mention it in the report.

## 1. Pick the film
- `queue.json` → first item of `next` (respect `rules`). Until 25 Dec prefer Christmas/winter films.
- Find a copy on archive.org (advancedsearch API). Use a plain B&W/original-tint copy with NO modern music, credits, restoration logos or watermarks.
  Check: `ffmpeg -i src.mp4 -vf "fps=1/20,scale=320:-2,tile=6x5" sheet.jpg` and look at it.
- Download to `/home/claude/long/<slug>/src.mp4` (shell can reach archive.org).
- Silent films shot at 16–18 fps look too fast at 24 fps: use `"speed": 0.9` (or 0.8) if movement looks sped up.

## 2. Research (facts only from pages you opened)
Wikipedia + archive.org + LOC/film archives. Write 12–18 cues: chapter title + 1–3 sentence narration tied to what is on screen at that time.
Hook intro (~20 s): the most surprising fact first. Outro: what happened next + "Subscribe for more lost films…" + question.

## 3. Spec + build
- Copy a spec in `specs/` (e.g. `1902-trip-to-the-moon.json`), adjust src/trim/speed/intro clips/cues/outro/music.
- Set `"outro_frame"` to a good frame near the end (films often end on black).
- Music: 3–4 LOC jukebox recordings from archive.org (`collection:loc-jukebox` or identifiers `loc-jukebox-…`), mood-matched, recorded before 1925. `./setup.sh <ids…>` downloads them and the voice.
- `python3 build_long.py specs/<file>.json` (10–40 min). Then check frames (title card, a mid frame, outro) and loudness.
- Thumbnail: `python3 thumb.py src.mp4 <sec> thumb.jpg "BIG|LINE2" "small line" <year>` — look at it.

## 4. Upload (YouTube Studio via Claude in Chrome, channel UC_d2KmhbQ6dbCDJ6RXQBlWw)
- Compress: 2-pass x264 ~1.2–2 Mbit/s + `-af loudnorm=I=-15:TP=-1.5`, aac 128k, faststart.
- GitHub raw is the file source (Chrome file_upload can't read the container). Files must be < 95 MB each:
  `split -b 90M video.mp4 part_` → push parts + thumb.jpg to the orphan branch `uploads` of ilieraducan/backyard (force-push, replace old files).
- In the Studio upload dialog run JS: fetch every raw part (`https://raw.githubusercontent.com/ilieraducan/backyard/uploads/<file>`), `new Blob(parts,{type:'video/mp4'})` → `File` → DataTransfer → `input[type=file]`.files → dispatch `change`.
- Title/description via `document.execCommand('insertText')` into `ytcp-uploads-dialog #textbox` [0]=title [1]=description; thumbnail via the image `input[type=file]`.
- Description: hook paragraph, CHAPTERS (from `<out>.chapters.txt`), ABOUT THE FILM (+ archive.org link), MUSIC credits, "Narration voice: Piper TTS, LibriTTS voice (CC BY 4.0).", question, 5 hashtags.
- Playlist "Lost Films: Full Silent Movies + Hidden Stories"; "No, it's not made for kids"; schedule 19:00 Europe/Berlin (pick the time from the list with JS click on `tp-yt-paper-item`).
- Add the pinned-comment line for the video to the scheduled task "Oddities: закреплённые комментарии" (or it writes one itself).

## 5. Bookkeeping
Move the film from `next` to `done` in `queue.json`, commit spec + queue, push main.
