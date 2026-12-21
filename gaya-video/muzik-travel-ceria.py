"""Muzik travel ceria 116 BPM dijana sendiri (numpy) — bebas lesen. Kunci major (C–G–Am–F), petikan gaya ukulele (Karplus-Strong),
bass melantun, kick/tepuk tangan ringan, shaker, melodi siulan. Keluar: music_travel.wav  (argv[1] = saat, lalai 30)"""
import sys, wave, numpy as np
SR, BPM = 44100, 116; DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
B = 60 / BPM; N = int(SR * DUR); out = np.zeros(N); rng = np.random.default_rng(11)
def add(sig, t, gain=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if 0 <= i < N: out[i:j] += sig[: j - i] * gain
def env(n, a, d):
    t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def pluck(f, dur=0.6, bright=0.5):   # Karplus-Strong — bunyi tali ukulele
    n = int(dur * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); y = np.zeros(n)
    for i in range(n):
        y[i] = buf[i % p]; buf[i % p] = 0.996 * (bright * buf[i % p] + (1 - bright) * buf[(i + 1) % p])
    return y * env(n, 0.001, dur * 0.6)
def kick():
    n = int(0.25 * SR); t = np.arange(n) / SR; f = 50 + 90 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)
def noise(n, hp):
    y = rng.normal(0, 1, n)
    for _ in range(hp): y = np.diff(np.concatenate([[0], y]))
    return y / (np.abs(y).max() + 1e-9)
def clap():
    n = int(0.16 * SR); s = np.zeros(n)
    for k, o in enumerate([0, 0.008, 0.017]): i = int(o * SR); s[i:] += noise(n - i, 1) * env(n - i, 0.001, 0.035) * (0.7 if k < 2 else 1)
    return s
def shaker():
    n = int(0.07 * SR); return noise(n, 3) * env(n, 0.01, 0.02)
def bass(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * env(n, 0.004, dur * 0.5)
def whistle(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR; vib = 1 + 0.006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(t / 0.15, 1)
    return np.sin(2 * np.pi * np.cumsum(f * vib) / SR) * np.minimum(t / 0.03, 1) * np.minimum((dur - t) / 0.05, 1).clip(0, 1)
C = {"C": (130.8, [261.6, 329.6, 392.0, 523.3]), "G": (98.0, [196.0, 246.9, 293.7, 392.0]), "Am": (110.0, [220.0, 261.6, 329.6, 440.0]), "F": (87.3, [174.6, 220.0, 261.6, 349.2])}
PROG = ["C", "G", "Am", "F"]
CACHE = {}
def strum(name, down=True, dur=0.45, g=1.0):
    key = (name, down, dur)
    if key not in CACHE:
        notes = C[name][1] if down else C[name][1][::-1]; n = int(dur * SR) + int(0.05 * SR); s = np.zeros(n)
        for k, f in enumerate(notes): i = int(k * 0.012 * SR); p = pluck(f, dur, 0.55); s[i:i + len(p)] += p[: n - i]
        CACHE[key] = s / 3
    return CACHE[key] * g
MEL = [(0, 659.3, .5), (.5, 784, .5), (1, 880, .75), (2, 784, .5), (2.5, 659.3, .5), (3, 587.3, 1),    # melodi siulan 2 bar
       (4, 587.3, .5), (4.5, 659.3, .5), (5, 784, .75), (6, 659.3, .5), (6.5, 587.3, .5), (7, 523.3, 1)]
bars = int(DUR / (4 * B)) + 1
for bar in range(bars):
    name = PROG[bar % 4]; root = C[name][0]; t0 = bar * 4 * B; intro = bar < 2
    for k, (off, dn) in enumerate([(0, 1), (1, 1), (1.5, 0), (2.5, 0), (3, 1), (3.5, 0)]):   # corak strum ukulele "D D U U D U"
        add(strum(name, bool(dn)), t0 + off * B, 0.55 if dn else 0.4)
    for b in range(4):
        add(shaker(), t0 + b * B + B / 2, 0.16); add(shaker(), t0 + b * B, 0.07)
        if not intro:
            if b in (0, 2): add(kick(), t0 + b * B, 0.7)
            if b in (1, 3): add(clap(), t0 + b * B, 0.42)
    if not intro:
        for off, mul in [(0, 1), (1.5, 1), (2, 2), (3, 1), (3.5, 1.5)]: add(bass(root * mul / 2 * 2, 0.3), t0 + off * B, 0.5)
    if bar >= 4 and (bar // 2) % 2 == 0:
        base = bar % 2 * 4
        for off, f, d in MEL[base * 1 // 4 * 6: base * 1 // 4 * 6 + 6]: add(whistle(f, d * B * 0.95), t0 + (off - base) * B, 0.16)
mix = np.tanh(out * 1.2); mix /= np.abs(mix).max() / 0.89
fi, fo = int(0.3 * SR), int(1.5 * SR); mix[:fi] *= np.linspace(0, 1, fi); mix[-fo:] *= np.linspace(1, 0, fo)
st = np.stack([mix, np.roll(mix, 180) * 0.96], 1)
with wave.open("music_travel.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print("music_travel.wav", DUR)
