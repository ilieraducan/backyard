# Grandpa's Bedtime Stories (Grandpa's Sketchbook) — pilot 2026-12-02
Audio-only sleep stories: Grandpa voice (Google Chirp3-HD en-US Enceladus, rate 0.85, per-paragraph synth, 1.6 s gaps, 4.5 s between stories) over an animated night-sky loop (sky.py: 120 s seamless loop, 15 fps, twinkling stars, drifting clouds, moon, shooting star, cottage with flickering window).
Build: put 00_intro.txt..05_outro.txt in a folder, `python3 synth.py en-US-Chirp3-HD-Enceladus 0.85` -> voice.wav; `python3 sky.py` -> loop.mp4; loudnorm -18 LUFS; `ffmpeg -stream_loop -1 -i loop.mp4 -i voice.m4a -c copy -t <dur>`.
Content: public-domain tales (Grimm, Andersen, Aesop, Kipling), retold in our own words, calm, no scary parts. Made for kids = YES. Cost: 0 credits.
Pilot: https://youtu.be/knTPExv3_GM (18 min). Decision after 3 days (05.12).
