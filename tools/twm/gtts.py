#!/usr/bin/env python3
"""Google Cloud TTS helper (Chirp 3 HD). Key is read from env GTTS_KEY or ~/.secrets/gtts_key (never printed).
python3 gtts.py VOICE out.wav < text.txt      e.g. VOICE=ru-RU-Chirp3-HD-Charon
Long texts are split into <=4000-byte chunks at sentence ends and joined."""
import base64, json, os, re, subprocess, sys, urllib.request, wave

def key():
    k = os.environ.get("GTTS_KEY")
    if not k:
        k = open(os.path.expanduser("~/.secrets/gtts_key")).read().strip()
    return k

def synth_chunk(text, voice, rate=1.0):
    lang = "-".join(voice.split("-")[:2])
    body = {"input": {"text": text}, "voice": {"languageCode": lang, "name": voice},
            "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000, "speakingRate": rate}}
    req = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "X-Goog-Api-Key": key()})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    return base64.b64decode(d["audioContent"])[44:]  # strip WAV header

def synth(text, voice, out, rate=1.0):
    parts, cur = [], ""
    for s in re.split(r"(?<=[.!?…])\s+", text.strip()):
        if len((cur + " " + s).encode()) > 4000:
            parts.append(cur); cur = s
        else:
            cur = (cur + " " + s).strip()
    if cur: parts.append(cur)
    pcm = b"".join(synth_chunk(p, voice, rate) for p in parts)
    w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
    return len(pcm) / 2 / 24000

if __name__ == "__main__":
    print(round(synth(sys.stdin.read(), sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 1.0), 2))
