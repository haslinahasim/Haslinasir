"""Narration in Coach Haslina's cloned voice with OmniVoice (k2-fsa/OmniVoice, supports Malay 'ms').

Setup (once):  python3 -m venv ov-venv && ov-venv/bin/pip install omnivoice
Usage:         ov-venv/bin/python narasi-omnivoice.py skrip.txt narasi.wav
               (skrip.txt: one sentence/paragraph per line; lines are joined with short pauses)

Voice prompt: suara-ai/suara_haslina.pt (made from suara-ai/sampel-suara-haslina.wav,
text "Hanya sarapan yang nak dibetulkan. Lain, kekal sama jangan ubah.").
CPU speed here: ~85 s per sentence. Tip: write numbers as words (e.g. "tiga", not "3")."""
import sys, os, numpy as np, torch, soundfile as sf
from omnivoice import OmniVoice, VoiceClonePrompt

HERE = os.path.dirname(os.path.abspath(__file__))
PROMPT = os.path.join(HERE, "..", "suara-ai", "suara_haslina.pt")
src, out = sys.argv[1], sys.argv[2]
lines = [l.strip() for l in open(src, encoding="utf-8") if l.strip()]
torch.set_num_threads(os.cpu_count() or 4)
dev = "cuda:0" if torch.cuda.is_available() else "cpu"
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map=dev, dtype=torch.float16 if dev != "cpu" else torch.float32, asr_device="cpu")
prompt = VoiceClonePrompt.load(PROMPT)
pause = np.zeros(int(24000 * 0.35), dtype=np.float32)
parts = []
for i, line in enumerate(lines, 1):
    audio = model.generate(text=line, voice_clone_prompt=prompt, language="ms")[0]
    parts += [audio.astype(np.float32), pause]; print(f"{i}/{len(lines)} siap: {line[:50]}", flush=True)
sf.write(out, np.concatenate(parts), 24000); print("->", out)
