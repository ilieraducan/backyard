# Yesterday's Oddities — "Hollywood vs History" series

Format (user decision 2026-12-03): a famous movie based on true events vs what really happened.
NEVER show footage, stills, posters or audio from the film (Content ID / strikes). The film is only named.
Visuals: a drawn vintage TV in a dark room (screen flicker only, `tv.mp4`) as the recurring "watching the movie" scene,
`tv_news.mp4` (period newspaper on the TV screen) for "how it really was", then public-domain photos/newspapers
(LOC Prints & Photographs "no known restrictions", archive.org books published before 1930, Chronicling America).
On-screen line per chapter: `quote` = "MOVIE: … · REALITY: …". Ending: "Our take" verdict + "Which movie should we fact-check next?"

Build: `python3 build.py episodes/<slug>/<slug>.json` (long, 16:9) and `--short 0|1|2` (9:16). Voice: Piper LibriTTS speaker 6.
TV clips: regenerate with ffmpeg from `tv_frame.png` (screen box 630,240 520x400) — see episodes/titanic for commands in git history.
Upload: files on branch `uploads-hvh` (new branch; no force-push), Studio JS fetch → DataTransfer (same as longs/README.md).
Playlist: "Hollywood vs History: What Really Happened". Shorts end with "Full story on our channel" + link in description.
Related-video linking for Shorts needs a one-time channel verification by the user (Studio asks for it).

Done: Titanic (1997) — long https://youtu.be/KGqsNLIy9Co (published 2026-12-03),
Shorts -j7S8_w8UBg (12:00), nO3PcWHhUxg (14:00), 4seouJ79DAo (16:00) on 2026-12-04.
Christmas truce — Joyeux Noël (2005): long https://youtu.be/z66zx5w_Arg (scheduled 2026-12-05 17:00),
Shorts Xrr8CIKjed4 (cat, 06.12 12:00), Igcme-MR5Is (haircut, 06.12 14:00), MvSEo0ankt8 (football, 06.12 16:00).
Note: Bullets & Billets scan index = printed page + 3 (n99 = p.96 buttons, n100 = p.97 haircut).
Batch 2026-12-05 (built, waiting for upload — daily upload limit hit): dickens (Man Who Invented Christmas), yes-virginia, new-year.
Files + descs.json on branch uploads-hvh. Plan: longs 6/7/8 Dec 17:00, their Shorts next day 12/14/16.
