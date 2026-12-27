"""Slow motion + studio lighting + slim badan ±20% + panjangkan kaki.
slow.mp4 (minterpolate 0.5x) + mattes.npy (MODNet setiap frame). Badan dijejak dari matte (pusat x, atas kepala, kaki, lebar),
warp mendatar Gaussian (tengah badan 0.8x, tepi kembali normal, hanya baris badan), warp menegak (kaki x1.12, langit atas
kepala dimampatkan, kaki kekal di tempat), lampu studio: latar gelap sikit + kabur, badan terang + key light lembut pada muka
+ rim light tepi badan + bloom. Muzik lembut, tiada teks."""
import subprocess, numpy as np, cv2
def gaussian_filter1d(a, sg, mode="nearest"):
    r = int(sg * 3); k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * sg * sg)); k /= k.sum()
    return np.convolve(np.pad(a, r, mode="edge"), k, mode="valid").astype(a.dtype)
W, H, FPS = 1080, 1920, 30
SLIM, LEG = 0.80, 1.12
M = np.load("mattes.npy"); N = len(M); S = W / M.shape[2]
cx = np.zeros(N); top = np.zeros(N); bot = np.zeros(N); hw = np.zeros(N)
for i, m in enumerate(M):
    bw = (m > 128).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(bw)
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); x0, y0, w, h, _ = st[k]; body = lab == k
    rows = np.arange(y0, y0 + h); widths = body.sum(1)[rows]
    top[i] = y0 * S; bot[i] = (y0 + h) * S
    ys, xs = np.nonzero(body[y0 + int(h * 0.15):y0 + int(h * 0.6)]); cx[i] = xs.mean() * S
    hw[i] = np.percentile(widths[int(h * 0.15):], 80) * S / 2
sm = lambda a: gaussian_filter1d(a, 4, mode="nearest")
cx, top, bot, hw = sm(cx), sm(top), sm(bot), sm(hw)
bot = np.minimum(bot, H)
XX, YY = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
yv = np.arange(H, dtype=np.float32)
k = 1 / SLIM - 1
def maps(i):
    hip = top[i] + 0.47 * (bot[i] - top[i]); D = (LEG - 1) * (bot[i] - hip)
    o = [0, max(40, top[i] - 30 - D), hip - D, bot[i], H + 1]; s = [0, top[i] - 30, hip, bot[i], H + 1]
    if bot[i] >= H - 2: o[3] = s[3] = H - 1
    sy = gaussian_filter1d(np.interp(yv, o, s).astype(np.float32), 30, mode="nearest")
    # mendatar: hanya baris badan (kedudukan output)
    a, b = top[i] - D - 80, bot[i] + 40
    v = np.clip(np.minimum((yv - (a - 140)) / 140, ((b + 140) - yv) / 140), 0, 1)
    d = XX - cx[i]; sg = 1.5 * hw[i]
    dx = k * d * np.exp(-(d / sg) ** 2) * v[:, None]
    return (XX + dx).astype(np.float32), np.repeat(sy[:, None], W, 1)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "slow.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
TOTAL = N / FPS
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "music.wav", "-af", f"aecho=0.8:0.6:60:0.2,lowpass=f=6000,atrim=0:{TOTAL},loudnorm=I=-18:TP=-2,afade=t=in:d=0.5,afade=t=out:st={TOTAL - 2}:d=2", "-ar", "48000", "-ac", "2", "mix.wav"], check=True)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "mix.wav",
    "-map", "0:v", "-map", "1:a", "-shortest", "-vf", "eq=contrast=1.05:saturation=1.08,unsharp=5:5:0.35", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "reel-slowmo-studio.mp4"], stdin=subprocess.PIPE)
for i in range(N):
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    mx, my = maps(i)
    fr = cv2.remap(fr, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    m = cv2.resize(M[i], (W, H), interpolation=cv2.INTER_LINEAR)
    m = cv2.remap(m, mx, my, cv2.INTER_LINEAR).astype(np.float32) / 255
    m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]
    f = fr.astype(np.float32) / 255
    # latar: gelap & kabur sikit, kurang tepu
    bg = cv2.GaussianBlur(f, (0, 0), 2.2); g = bg.mean(2, keepdims=True); bg = (bg * 0.9 + g * 0.1) * 0.9
    # badan: lift exposure + key light lembut dari depan atas (muka)
    fg = f + (1 - f) * f * 0.35
    fy = top[i] + 0.07 * (bot[i] - top[i]); r = 0.55 * (bot[i] - top[i])
    key = np.exp(-(((XX - cx[i]) ** 2) + ((YY - fy) * 0.8) ** 2) / (2 * r * r))[..., None]
    fg = fg + key * 0.06 * (1 - f) * np.array([1.0, 0.97, 0.92])
    # rim light
    edge = np.clip(cv2.GaussianBlur(m[..., 0], (0, 0), 9) - m[..., 0] * 0.9, 0, 1)[..., None]
    out = fg * m + bg * (1 - m) + edge * 0.22 * np.array([1.0, 0.98, 0.95])
    # bloom
    hi = np.clip(out - 0.88, 0, 1); out = out + cv2.GaussianBlur(hi, (0, 0), 18) * 0.35
    # vignette studio
    vg = 1 - 0.25 * (((XX - W / 2) / (W * 0.75)) ** 2 + ((YY - H * 0.55) / (H * 0.7)) ** 2)[..., None]
    out = np.clip(out * vg, 0, 1)
    enc.stdin.write((out * 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print("done", N)
