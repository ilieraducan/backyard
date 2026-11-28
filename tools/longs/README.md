# Yesterday's Oddities — daily long video ("Full Film + Hidden Stories")

Free tools only: archive.org film + LOC National Jukebox music (public domain), Piper TTS voice, ffmpeg. No AI images.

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
