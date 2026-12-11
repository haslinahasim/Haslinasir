"""Soft lo-fi piano/pad bed, synthesized (royalty-free). 76 BPM, Cmaj7-Am7-Fmaj7-G6."""
import numpy as np, wave
SR, BPM, DUR = 44100, 76, 64.0
beat = 60 / BPM; N = int(SR * DUR); out = np.zeros((N, 2))
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def epiano(f, dur, vel):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 1.6) * (1 - np.exp(-t * 200))
    s = (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*3) + 0.12*np.sin(2*np.pi*3*f*t)*np.exp(-t*5))
    s *= 1 + 0.08*np.sin(2*np.pi*4.5*t)                     # gentle tremolo
    return s * env * vel
def pad(f, dur):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.2)
    return sum(np.sin(2*np.pi*f*(1+d)*t) for d in (-0.003, 0, 0.003)) / 3 * env
def add(sig, start, pan=0.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if i >= N: return
    out[i:j, 0] += sig[:j-i] * (1 - pan) ; out[i:j, 1] += sig[:j-i] * (1 + pan)
chords = [[48, 55, 59, 64], [45, 52, 55, 60], [41, 48, 52, 57], [43, 50, 52, 59]]
bar = beat * 4; rng = np.random.default_rng(7)
k = 0; t0 = 0.0
while t0 < DUR:
    c = chords[k % 4]
    add(pad(hz(c[0] - 12), bar + 0.6) * 0.10, t0)
    for n in c[1:]: add(pad(hz(n), bar + 0.6) * 0.035, t0, rng.uniform(-.3, .3))
    for b, n in enumerate([c[1], c[2], c[3], c[2] + 12, c[3], c[2], c[1] + 12, c[3]]):   # soft 8th-note arpeggio
        add(epiano(hz(n + 12), 2.2, 0.10 if b % 2 == 0 else 0.07), t0 + b * beat / 2 + rng.uniform(0, .015), (b % 3 - 1) * 0.3)
    t0 += bar; k += 1
out += np.random.default_rng(1).normal(0, 0.002, out.shape)                               # light vinyl hiss
fade = np.ones(N); f = int(SR * 2.5); fade[:int(SR*1.5)] = np.linspace(0, 1, int(SR*1.5)); fade[-f:] = np.linspace(1, 0, f)
out *= fade[:, None]; out /= np.abs(out).max() * 1.12
with wave.open("music.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
