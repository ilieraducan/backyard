#!/usr/bin/env bash
# Free local video QC (idea adapted from Blotato ContentSkills quality-check, MIT).
# Usage: video_qc.sh video.mp4 [target_lufs=-14] [vertical|horizontal]
set -u
f="$1"; T="${2:--14}"; O="${3:-vertical}"
echo "== $f"
W=$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of default=nw=1:nk=1 "$f")
H=$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of default=nw=1:nk=1 "$f")
D=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$f")
echo "size ${W}x${H}, ${D}s"
fail=0
if [ "$O" = vertical ] && [ "$W" -ge "$H" ]; then echo "FAIL format: expected vertical 9:16"; fail=1; fi
if [ "$O" = horizontal ] && [ "$W" -le "$H" ]; then echo "FAIL format: expected horizontal 16:9"; fail=1; fi
ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$f" | grep -q . || { echo "FAIL no audio track"; fail=1; }
L=$(ffmpeg -nostats -i "$f" -af loudnorm=print_format=json -f null - 2>&1 | grep -o '"input_i" : "[^"]*"' | grep -o -- '-\?[0-9.]*')
echo "loudness ${L} LUFS (target ${T})"
python3 - "$L" "$T" <<'P' || fail=1
import sys
l,t=float(sys.argv[1]),float(sys.argv[2])
if abs(l-t)>2: print(f"FAIL loudness off by {l-t:+.1f} LU"); sys.exit(1)
P
B=$(ffmpeg -nostats -i "$f" -vf blackdetect=d=0.4:pix_th=0.08 -an -f null - 2>&1 | grep -c black_start)
[ "$B" -gt 0 ] && { echo "WARN black frames: $B segment(s)"; ffmpeg -nostats -i "$f" -vf blackdetect=d=0.4:pix_th=0.08 -an -f null - 2>&1 | grep -o 'black_start:[0-9.]* black_end:[0-9.]*'; }
Z=$(ffmpeg -nostats -i "$f" -vf freezedetect=n=0.002:d=1.5 -an -f null - 2>&1 | grep -o 'freeze_start: [0-9.]*' )
[ -n "$Z" ] && echo "WARN frozen picture >1.5s at: $Z"
S=$(ffmpeg -nostats -i "$f" -af silencedetect=n=-45dB:d=1.2 -vn -f null - 2>&1 | grep -o 'silence_start: [0-9.]*')
[ -n "$S" ] && echo "WARN dead air >1.2s at: $S"
echo "contact sheet: /tmp/qc_sheet.jpg (check captions/graphics vs faces & safe zone by eye)"
ffmpeg -loglevel error -y -i "$f" -vf "fps=1/$(python3 -c "print(max(1,round(float('$D')/8,2)))"),scale=240:-1,tile=8x1" -frames:v 1 /tmp/qc_sheet.jpg
[ $fail -eq 0 ] && echo "RESULT: PASS (review WARN lines and the sheet)" || echo "RESULT: FAIL"
exit $fail
