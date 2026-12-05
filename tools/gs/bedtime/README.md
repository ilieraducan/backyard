# Grandpa's Bedtime Stories (Grandpa's Sketchbook) — pilot 2026-12-02
Audio-only sleep stories: Grandpa voice (Google Chirp3-HD en-US Enceladus, rate 0.85, per-paragraph synth, 1.6 s gaps, 4.5 s between stories) over an animated night-sky loop (sky.py: 120 s seamless loop, 15 fps, twinkling stars, drifting clouds, moon, shooting star, cottage with flickering window).
Build: put 00_intro.txt..05_outro.txt in a folder, `python3 synth.py en-US-Chirp3-HD-Enceladus 0.85` -> voice.wav; `python3 sky.py` -> loop.mp4; loudnorm -18 LUFS; `ffmpeg -stream_loop -1 -i loop.mp4 -i voice.m4a -c copy -t <dur>`.
Content: public-domain tales (Grimm, Andersen, Aesop, Kipling), retold in our own words, calm, no scary parts. Made for kids = YES. Cost: 0 credits.
Pilot: https://youtu.be/knTPExv3_GM (18 min). Decision after 3 days (05.12).

## 🎄 Christmas & New Year season (user decision 2026-12-05) — until 2027-01-01
Pilot was the channel's best video (16 views, mostly «suggested»), the illustrated Christmas compilation got 1 → keep THIS format (night sky + Grandpa voice), only the stories become festive.
- One new 18–25 min episode every 2 days, published 00:30 Europe/Berlin (= 18:30 New York, US bedtime). Made for kids = YES. No Shorts.
- 2–3 gentle public-domain stories per episode, retold in our own words, happy endings only (no Little Match Girl, no sad Fir Tree ending, no scary parts).
- Order (tick off in queue.json → "bedtime_done"): 1) Christmas Every Day (W.D. Howells 1892) + The Elves' Christmas Gift-style short Grimm tale (pick a Grimm/Andersen winter tale not used in ep1) + 'Twas the Night Before Christmas (C.C. Moore 1823, read in full — PD); 2) The Life and Adventures of Santa Claus (Baum 1902) part 1; 3) Baum part 2; 4) The Nutcracker (Hoffmann 1816) part 1; 5) Nutcracker part 2; 6) Why the Chimes Rang (Alden 1908) + Mother Holle (Grimm, snow!) ; 7) The Snow Queen part 1 (gentle); 8) Snow Queen part 2 (24.12 — Christmas Eve special, "A Christmas Eve Bedtime Story"); 9) The Twelve Months (Slavic, Němcová) — New Year special published 30.12/31.12; then back to normal tales.
- Title pattern: «<Story> | Christmas Bedtime Story for Kids 🎄 | Grandpa Reads (25 min)»; description like desc.txt with chapters, sources, «Grandpa's voice is AI-generated (synthesized).», hashtags #christmasstories #bedtimestories #sleepstories. Playlist «Christmas Bedtime Stories» (create if missing).
- Night sky: add gentle falling snow to sky.py for these episodes (keep it calm, no flashes).

## ❄️ After the season (user decision 2026-12-05): January–February 2027
- January = «Winter Bedtime Stories»: The Mitten (Ukrainian folk tale), The Snow-Maiden (Snegurochka, gentle version), Mother Holle (if not used), The Twelve Dancing Princesses, The Fisherman and His Wife, The Little Snowdrop/Snow-White and Rose-Red (Grimm), The Ice Maiden? (no — sad), Jack Frost tales, Kipling Just So Stories (winter-ish: How the First Letter Was Written). Title words: «Winter Bedtime Story».
- Early Feb (Groundhog Day 2 Feb): animal tales — The Hare and the Hedgehog, Peter Rabbit (Potter), Squirrel Nutkin.
- 7–14 Feb = «Valentine's Bedtime Stories» about friendship & kindness (not romance for kids): The Frog Prince, Beauty and the Beast (Lang, gentle), The Selfish Giant (Wilde 1888), The Velveteen Rabbit (Williams 1922 — PD in US), Hansel & Gretel kindness version (no scary witch details). Title words: «Valentine's Day Bedtime Story for Kids».
- Same cadence (every 2 days, 00:30 Berlin), same night-sky format; snow stays until end of Feb, add soft hearts/stars motif for Valentine's week.
