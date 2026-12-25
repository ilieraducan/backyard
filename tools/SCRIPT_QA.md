# Script & channel QA — applies to ALL channels (user decision 2026-12-15: «да, все применяй»)

Source: lessons from an AI-YouTube operator's public notes, adopted for our pipelines.

## 1. Before TTS — every script
Run `python3 tools/script_lint.py <script files or folder> --lang en|ru|de --wps <words per second>` and fix everything it flags.
- **Hook timing.** The lint prints what the viewer hears by second 2, 3 and 5 (from the voice's real speed). By second 3 the viewer must already hear the shocking fact / question — not the city, year or season.
- **No AI "slop".** Banned phrasings (lint flags them): "But here's the thing", "here's where it gets interesting", "let that sink in", "it's not X, it's Y" chains, "in a world where", "buckle up", "little did they know"; RU: «но есть один нюанс», «и вот тут начинается самое интересное», «давайте разберёмся»; endless lists of three; strings of 2–4-word sentences "for drama"; moralising summary at the end.
- **One-listen check.** Max 2–3 new proper names per 15 seconds; every «he/she/they» must be unambiguous; dates and numbers one at a time. Read it as a listener eating dinner, not as an editor.
- **Two-pass writing.** Write the draft, then do a separate review pass as a hostile editor: list clichés, weak lines, unclear pronouns, facts without a source — then rewrite.
- **Weekly batch read.** Once a week read ALL scripts of the channel for that week together: the same joke/opening/ending repeated across videos = rewrite.
- **Plan the visual for each claim** (e.g. a tape measure comparing truck lengths), not just narration over pictures.

## 2. Upload
- Tick «Изменённый или синтетический контент» = Yes when the video contains realistic AI-generated people/voices (androids podcast, AI narration over real footage counts as AI voice — say it in the description too). Honest labelling is allowed and safe; low-effort mass uploads are what YouTube cuts.
- **German audio track** on every new long video of Once Upon a Darker Time and Grandfather's Machines (and Oddities when it has narration): translate the script (quotes from German PD originals where they exist, e.g. Grimm 1857), Gemini TTS Charon, fit each chapter to the English chapter length with atempo (0.85–1.25), loudnorm −14, upload in Studio → Языки → Добавить перевод → Немецкий → Аудио + German title/description. Pilot: ft ep01 Cinderella, 2026-12-15 (workspace /home/claude/ft/ep1_de). Test result decides whether to extend. **25.12 RESULT: no effect (19 views/28 days) — user decided: stop German tracks on all channels.**

## 3. Numbers — every Friday (task «YouTube: пятничный разбор»)
Per channel, for videos 7+ days old and new ones at the same age:
impressions → (Shorts) swiped-away % → retention curve drop point → shares and subs per 1 000 engaged views → cost (credits/tokens/minutes).
Compare with the **channel median at the same age**, Shorts with Shorts, long with long. ≥3× median → make 2–3 similar videos, changing ONE thing each time. Write the hypothesis in the channel's queue/README **before** publishing. Once a month: per channel — invest more / keep / change format / pause / close.
