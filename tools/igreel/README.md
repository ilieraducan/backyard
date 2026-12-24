# Instagram Reels from carousel slides (decision 2026-12-24)

Instagram photo carousels on @silace.vance got 0 views on all posts (08–24.12), so Instagram now gets a Reel
made from the same 9:16 TikTok slides.

    bash tools/igreel/mkreel.sh tiktok/<id>-reel.mp4 tools/igreel/les-patineurs-waltz.mp3 tiktok/<id>-1.jpg tiktok/<id>-2.jpg ...

3.6 s per slide, slow zoom, 0.4 s fades, music faded in/out. Music: "Les patineurs waltz", LOC National Jukebox
via archive.org (loc-jukebox-121020-les-patineurs-waltz), Public Domain Mark 1.0.
Use the 9:16 slides (tiktok/<id>-N.jpg or .png), not the -ig 4:5 ones.
