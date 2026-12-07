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
