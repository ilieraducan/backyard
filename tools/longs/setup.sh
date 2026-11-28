#!/bin/bash
# Prepare a fresh cloud session for build_long.py (free tools only).
set -e
pip install -q --break-system-packages piper-tts onnxruntime pillow >/dev/null 2>&1 || true
V=/home/claude/odd/voice; mkdir -p $V
B=https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/libritts/high
[ -s $V/en_US-libritts-high.onnx ] || curl -sL -o $V/en_US-libritts-high.onnx $B/en_US-libritts-high.onnx
[ -s $V/en_US-libritts-high.onnx.json ] || curl -sL -o $V/en_US-libritts-high.onnx.json $B/en_US-libritts-high.onnx.json
mkdir -p /home/claude/long/music
# music: archive.org LOC National Jukebox items (public domain), named loc-jukebox-<id>-<slug>.mp3
# usage: ./setup.sh loc-jukebox-121020-les-patineurs-waltz ...
for id in "$@"; do
  f=/home/claude/long/music/$id.mp3
  [ -s "$f" ] && continue
  name=$(curl -s https://archive.org/metadata/$id | python3 -c "import json,sys;print([x['name'] for x in json.load(sys.stdin)['files'] if x['name'].endswith('.mp3')][0])")
  curl -sL -o "$f" "https://archive.org/download/$id/$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$name")"
done
fc-list | grep -qi anton || echo "WARN: Anton font missing"
echo setup ok
