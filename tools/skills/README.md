# Vendored third-party skills (reviewed 2026-12-07, MIT licence, no network calls)

User decision 2026-12-07: «да. сделай, все применяй» — use these in content tasks.

- humanizer/SKILL.md (github.com/blader/humanizer, MIT) — remove AI-writing tells from any audience text
  (Pismo+ posts, captions, descriptions, KDP text). Read SKILL.md and apply its checklist; meaning, facts, numbers unchanged.
- instagram/skills/* (github.com/Jakeschincariol/instagram-agent-skill, MIT) — 13 skills. Most useful:
  - ig-reel: `python3 tools/skills/instagram/skills/ig-reel/hookscore.py hooks.txt` ranks hook options (one per line);
    hooks.json = 26 hook formulas. Use for every Reel/Short/TikTok hook and for the Oddities A/B/C hook test.
  - ig-caption: `python3 tools/skills/instagram/skills/ig-caption/caption.py caption.txt` lints a caption (first 125 chars matter).
  - ig-carousel, ig-human (humanize.py / detect.py), ig-viral, ig-plan.
  The skills expect a voice profile at ~/.claude/instagram/voice.md — instead use our files here:
  instagram/voice-silas.md, instagram/voice-oddities.md, instagram/voice-pismo.md (copy the right one to ~/.claude/instagram/voice.md before use).
  Never use ig-dm / ig-reply / ig-comment to message people automatically (our rule: no automatic messaging).

- drawing/ (github.com/cloveric/claude-drawing-skill, MIT, reviewed 2026-12-07: only numpy + Pillow + stdlib,
  no network, no subprocess, no file deletion; 84 style libs in lib/, 79k lines) — pictures DRAWN BY CODE stroke by
  stroke, no image model, free. 83 styles: pencilbook (warm coloured-pencil storybook), storybook (picture-book
  character animation with squash/stretch, GIF), sketchbook, crayon, grainbook, colorpencil, watercolor, gouache,
  chalk, cartoon, linocut, silhouette, etc. Each example script draws a picture and can write the drawing-in process
  as frames/GIF: `cd tools/skills/drawing/examples && python3 -I pencilbook_tortoise_crossing.py out.jpg [--stages DIR] [--gif out.gif]`
  (~100 s per 1920x1080 picture). SKILL.md (Chinese) describes each style's API. Sample: drawing/sample_pencilbook.jpg.
  Main use: Grandpa's Sketchbook (hand-drawn stories that come alive — use the stage frames as the "drawing appears"
  sequence), coloring-page spin-off (lineart), Porch Light thumbnails. Original characters only — never draw
  known/copyrighted characters (rubberhose = style only).
- NOT installed: huashu-art-motion (github.com/alchaincyf/huashu-art-motion) — 266 code files incl. a three.js engine,
  paid voice-API scripts and style presets copying copyrighted shows (Rick & Morty, South Park, Kirby, Ghibli, Pixar,
  Mario showcase); for animating public-domain paintings use our Picsart scene tools / visual-styles instead.
