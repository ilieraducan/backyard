# Grandpa's Sketchbook — Christmas bedtime stories (daily until 2026-12-26)

YouTube: **Grandpa's Sketchbook** (@GrandpasSketchbook). Kids audience (US, English). **Made for kids = YES** (required by law for kids content).
Format: a warm grandpa voice reads a public-domain story; each old public-domain illustration is first **sketched in pencil**
(a pencil moves across the page), then **coloured in like watercolour**, then gently "comes alive" (slow zoom, falling snow in winter scenes).
Daily output during the Christmas season: **1 long story (4–8 min) + 2 Shorts (30–45 s)**. Decision 2026-12-01 by the user
(the channel was nearly dead with ~1 view per Short; Christmas bedtime stories are a seasonal search topic).
Approved pilot: `episodes/night-before-christmas/` (spec + notes).

## 0. Setup
- `pip install --break-system-packages pillow numpy`; ffmpeg is preinstalled.
- Fonts in `fonts/` (Patrick Hand, Fredoka): copy to `~/.fonts` and `fc-cache -f` (captions use them by name).
- Voice key: see `../docs/README.md` → "Voice key" (Drive doc → `~/.secrets/gtts_key`, chmod 600; never print/commit).
- Voice: **en-US-Chirp3-HD-Algenib, rate 0.9** (the grandpa). The Chirp quota (≈1M chars/month) is shared with «Архивные досье» and The World Meanwhile — keep a story ≤ ~4,500 characters.
- Music (public domain, LOC National Jukebox): `../longs/setup.sh loc-jukebox-647545-christmas-fantasy loc-jukebox-659763-memories-of-christmas loc-jukebox-733583-christmas-bells` (files go to /home/claude/long/music). Other pre-1925 instrumental Christmas/lullaby items from `collection:loc-nationaljukebox` are fine; avoid vocals over the narration.

## 1. Pick the story
First item of `queue.json` → `next`. Text: public domain (pre-1931 US publication). Pictures: one pre-1931 illustrated edition on archive.org
whose illustrator died before 1956 (PD in US and EU). Download page images: `https://archive.org/download/<id>/page/n<N>.jpg`, make a contact sheet,
pick 8–14 full illustrations (skip text pages, library stamps, modern covers). `gs_build.autocrop()` trims the page; two-page spreads can be joined side by side.
Long stories: retell faithfully but simply for 3–8-year-olds (short sentences), split into episodes of 4–8 minutes. No sad endings, no smoking on screen, nothing scary.

## 2. Spec (copy `episodes/night-before-christmas/spec.json`)
- `pages`: [{img, text, cap?, snow?, box?}] — `text` is what Grandpa says while that picture is on screen (2–5 sentences), `cap` the on-screen text (use \n for lines; default = text).
- First page = Grandpa's warm intro ("Well, hello there, little ones…", what story, how old it is, "watch the pictures draw themselves").
  Last page = outro: a tiny question for kids, "Sleep tight, little ones", "Grandpa will have another Christmas story for you very soon. Merry Christmas!". Never ask kids to comment; "ask a grown-up to subscribe" at most once.
- `title_page` {img}, `title`, `subtitle` ("Grandpa's Sketchbook · a Christmas bedtime story"), `endcard`.
- `shorts`: 2 entries {out, hook (ALL CAPS, `\\N` for a line break, ≤ 2 short lines), pages: 2–3 pages}; last page ends with "Watch the whole story with Grandpa on our channel!"

## 3. Build & check
`python3 gs_build.py spec.json` then `--short 0`, `--short 1`. Contact sheet of ~10 frames (pencil visible while sketching, colours appear, no blank/black frames, captions readable),
loudness ≈ −16 LUFS (`ebur128`). Thumbnail 1280×720: the best coloured illustration on the paper background + big Fredoka title (2–4 words) + "Bedtime Story" tag.

## 4. Upload (Claude in Chrome)
Switch channel via `https://www.youtube.com/channel_switcher` → Grandpa's Sketchbook. Studio upload as in `../longs/README.md`,
but push the parts to the orphan branch **`uploads-gs`** (never `uploads`, `uploads-docs`, `uploads-twm`).
Audience: **"Yes, it's made for kids"**. Title e.g. "'Twas the Night Before Christmas 🎄 Christmas Bedtime Story for Kids | Grandpa's Sketchbook";
description: 2 sentences about the story, "Story: <author, year> (public domain). Pictures: <illustrator, year> (public domain). Music: <LOC recordings> (public domain). Narration voice is AI-generated.", 3–5 hashtags (#christmasstory #bedtimestory #kidsstories).
Playlist "Christmas Bedtime Stories" (create once). Schedule (Europe/Berlin): Short 1 16:00, Short 2 20:00, long story 23:00 (US early evening = bedtime-story time).
If Studio says "Загрузка недоступна… через 24 часа" — keep the files on `uploads-gs`, note it in queue.json, tell the user; next run uploads them first.

## 5. Bookkeeping
Move the story to `done` with the date and video ids, commit `episodes/<slug>/` (spec.json, notes.md with sources — no media), push main.
Switch YouTube back to the channel that was active before.
