#!/usr/bin/env python3
"""Jana satu klip suara Coach Haslina (ElevenLabs) untuk setiap ayat.
Guna: python3 jana_suara.py lines.json outdir [--excited-from N] [--only 3,5]
Kunci API dimasukkan oleh proxy (network secret); header xi-api-key dummy.
"""
import json, subprocess, sys, os, argparse
VOICE = "GZzlFKmn9zR2G12FObHP"  # "Coach Haslina"
ap = argparse.ArgumentParser()
ap.add_argument("lines"); ap.add_argument("outdir")
ap.add_argument("--excited-from", type=int, default=10**9)
ap.add_argument("--only", default="")
ap.add_argument("--key", default=os.environ.get("ELEVENLABS_API_KEY", "dummy"))
a = ap.parse_args()
lines = json.load(open(a.lines))
only = {int(x) for x in a.only.split(",") if x}
os.makedirs(a.outdir, exist_ok=True)
for i, t in enumerate(lines):
    if only and i not in only: continue
    exc = i >= a.excited_from
    body = {"text": t, "model_id": "eleven_turbo_v2_5", "language_code": "ms",
            "voice_settings": {"stability": 0.36 if exc else 0.44, "similarity_boost": 0.8,
                               "style": 0.42 if exc else 0.28, "use_speaker_boost": True}}
    out = os.path.join(a.outdir, f"v{i:02d}.mp3")
    r = subprocess.run(["curl", "-s", "-w", "%{http_code}", "-o", out, "-H", f"xi-api-key: {a.key}",
                        "-H", "Content-Type: application/json", "-d", json.dumps(body),
                        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128"],
                       capture_output=True, text=True)
    print(i, r.stdout, t, flush=True)
    if r.stdout != "200": print(open(out, errors="ignore").read()[:300]); sys.exit(1)
