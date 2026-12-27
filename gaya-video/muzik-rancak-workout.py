"""Muzik rancak 128 BPM dijana sendiri (numpy) — bebas lesen, boleh guna untuk ads. Keluar: music_rancak.wav  (argv[1] = saat, lalai 16)"""
import sys, wave, numpy as np
SR, BPM = 44100, 128; DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 16.0
B = 60 / BPM; N = int(SR * DUR); out = np.zeros(N); duck = np.ones(N); rng = np.random.default_rng(7)
def add(sig, t, gain=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i < N: out[i:j] += sig[: j - i] * gain
def env(n, a, d):
    t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def kick():
    n = int(0.35 * SR); t = np.arange(n) / SR; f = 45 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) + 0.3 * np.sin(2 * np.pi * np.cumsum(f) / SR * 2) * np.exp(-t * 30)
def noise(n, hp):
    x = rng.normal(0, 1, n); y = np.copy(x)
    for _ in range(hp): y = np.diff(np.concatenate([[0], y]))   # tapis lulus tinggi kasar
    return y / (np.abs(y).max() + 1e-9)
def clap():
    n = int(0.22 * SR); return noise(n, 1) * env(n, 0.002, 0.06)
def hat(open_=False):
    n = int((0.18 if open_ else 0.05) * SR); return noise(n, 3) * env(n, 0.001, 0.06 if open_ else 0.012)
def saw(freq, n, harm=8):
    t = np.arange(n) / SR; return sum(np.sin(2 * np.pi * freq * k * t) / k for k in range(1, harm + 1))
PROG = [(55.0, [220, 261.6, 329.6]), (43.65, [174.6, 220, 261.6]), (65.41, [196, 261.6, 329.6]), (49.0, [196, 246.9, 293.7])]   # Am F C G
bars = int(DUR / (4 * B)) + 1
for bar in range(bars):
    root, chord = PROG[bar % 4]; t0 = bar * 4 * B
    for b in range(4):
        tb = t0 + b * B; add(kick(), tb, 0.95)
        i = int(tb * SR); k = np.arange(min(int(0.25 * SR), max(0, N - i))); duck[i:i + len(k)] = np.minimum(duck[i:i + len(k)], 0.35 + 0.65 * (k / len(k)) ** 0.6) if len(k) else duck[i:i]
        if b in (1, 3): add(clap(), tb, 0.5)
        add(hat(), tb + B / 2, 0.22); add(hat(), tb + B / 4, 0.08); add(hat(), tb + 3 * B / 4, 0.08)
        n = int(B / 2 * SR); add(saw(root * 2, n, 6) * env(n, 0.005, 0.12), tb + B / 2, 0.28)   # bass luar rentak
    for s in [0, 0.75, 1.5, 2.5, 3.25]:   # chord stab
        n = int(0.3 * SR); st = sum(saw(f, n, 5) for f in chord) * env(n, 0.004, 0.09); add(st, t0 + s * B, 0.09)
    if bar % 2 == 1: add(hat(True), t0 + 3.5 * B, 0.18)
lead = [440, 523.3, 659.3, 523.3, 587.3, 523.3, 440, 392]   # melodi pendek
for bar in range(1, bars, 2):
    for k, f in enumerate(lead):
        n = int(B / 2 * SR); add(np.sign(np.sin(2 * np.pi * f * np.arange(n) / SR)) * env(n, 0.003, 0.08), (bar * 4 + k / 2) * B, 0.035)
mix = out * (0.6 + 0.4 * duck); mix = np.tanh(mix * 1.4); mix /= np.abs(mix).max() / 0.89
fade = int(0.8 * SR); mix[-fade:] *= np.linspace(1, 0, fade)
st = np.stack([mix, np.roll(mix, 220) * 0.97], 1)
with wave.open("music_rancak.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print("music_rancak.wav", DUR)
