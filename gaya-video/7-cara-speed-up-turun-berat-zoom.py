"""7 cara speed up turun berat — atas video slow motion CH berjalan (slow.mp4 0.5x + mattes.npy MODNet).
Bingkai 'dekat sikit': zoom ikut badan (atas kepala dikunci y≈560, badan di tengah), zoom in/out denyut setiap ayat keluar.
Semua teks bawah dagu y≈990–1480. Tajuk frame 0, CARA 1–7 satu-satu, penafian produk semasa no 4–5, CTA DM CANTIK."""
import subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
SRC = "../v87/slow.mp4"; M = np.load("../v87/mattes.npy"); N = len(M); S = W / M.shape[2]
FT = "/root/.fonts/"; ID = "/usr/share/fonts/opentype/inter/"
GV, PF, PFI = FT + "Great_Vibes_.woff2", FT + "Playfair_Display_wght_800_.woff2", FT + "Playfair_Display_ital_wght_1_700_.woff2"
BLK, XB, MED = ID + "InterDisplay-Black.otf", ID + "InterDisplay-ExtraBold.otf", ID + "InterDisplay-Medium.otf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
GOLD, WHITE, SOFT = (240, 200, 125), (255, 255, 255), (238, 230, 220)
def g1d(a, sg):
    r = int(sg * 3); k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * sg * sg)); k /= k.sum()
    return np.convolve(np.pad(a, r, mode="edge"), k, mode="valid")
cx = np.zeros(N); top = np.zeros(N); bot = np.zeros(N)
for i, m in enumerate(M):
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 128).astype(np.uint8))
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); x0, y0, w, h, _ = st[k]
    ys, xs = np.nonzero(lab[y0:y0 + int(h * 0.4)] == k); cx[i] = xs.mean() * S; top[i] = y0 * S; bot[i] = min((y0 + h) * S, H)
cx, top, bot = g1d(cx, 8), g1d(top, 8), g1d(bot, 8)
# zoom asas: badan ±1250px tinggi, had 1.18–1.7
Z = g1d(np.clip(1250 / np.maximum(bot - top, 1), 1.18, 1.7), 10)
HEAD_Y = 560
# ---------- masa
TOT = 27.0; NT = int(TOT * FPS); TT = 2.8; STEP = 2.9; CTA_T = TT + 7 * STEP
def vframe(t): return min(int(t * (N - 1) / TOT), N - 1)
def pulse(t):  # zoom in laju setiap ayat keluar, kemudian zoom out perlahan
    ev = [0.0] + [TT + i * STEP for i in range(7)] + [CTA_T]; p = 0
    for e in ev:
        u = t - e
        if 0 <= u < STEP: p = max(p, (1 - np.exp(-u * 9)) * np.exp(-u * 0.9))
    return 1 + 0.13 * p
# ---------- teks
def stext(t, font, col, sw=6, blur=10, a=215):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font); pad = 36
    im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, a), stroke_width=sw)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col); return im
def fit(t, path, size, col, maxw=860):
    while True:
        im = stext(t, F(path, size), col)
        if im.width - 72 <= maxw or size < 30: return im
        size -= 4
def pill(t, font, fg=WHITE, bg=(20, 14, 10, 200), bd=GOLD):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font)
    w, h = r - l + 56, b - tp + 30; im = Image.new("RGBA", (w + 4, h + 4), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([2, 2, w + 1, h + 1], h // 2, fill=bg, outline=bd, width=3); dr.text((28 - l + 2, 15 - tp + 2), t, font=font, fill=fg); return im
def paste(base, im, x, y, a=1.0, sc=1.0):
    if a <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.7; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2
TITLE = [(stext("7 CARA", F(BLK, 66), SOFT), 1120), (stext("Speed Up", F(GV, 170), WHITE), 1245),
         (stext("TURUN BERAT", F(BLK, 112), GOLD), 1385), (pill("47 tahun · 54 kg · 158 cm", F(MED, 34)), 1495)]
POINTS = [("KURANGKAN", "karbo ringkas", "sebanyak mungkin"),
          ("SKIP", "air manis", "order air kosong je"),
          ("BRISK WALK", "30 minit", "setiap hari, jangan miss!"),
          ("MEAL", "replacement", "defisit kalori tanpa berlapar"),
          ("MINUM", "Tea Mix Herbalife", "bertenaga, tak craving · kafein tak tinggi · antioksidan"),
          ("DIET", "yang mudah", "senang buat hari-hari, diet susah memang tak boleh"),
          ("MAKAN", "sayur hijau", "berbatang hijau & tinggi serat · makan sebanyak mana nak!")]
PT = []
for i, (a, b, c) in enumerate(POINTS):
    PT.append([(stext(f"CARA {i + 1}", F(XB, 40), GOLD), 1110), (fit(a, BLK, 104, WHITE), 1195),
               (fit(b, PFI, 96, GOLD), 1305), (fit(c, PFI, 44, SOFT, 820), 1410)])
DISC = [stext(t, F(MED, 25), (235, 235, 235), 3, 5) for t in ("Produk ini tidak bertujuan untuk mendiagnosis, merawat,", "menyembuh atau mencegah sebarang penyakit.")]
CTA = [(stext("Nak saya bantu", F(PFI, 64), WHITE), 1140), (stext("kurus, cantik & sihat?", F(PFI, 64), WHITE), 1225),
       (pill("DM  \"CANTIK\"", F(BLK, 72), (40, 24, 10), (240, 200, 125, 255), WHITE), 1360)]
yy = np.arange(H, dtype=np.float32)
al = np.clip((yy - 980) / 160, 0, 1) * np.clip((1700 - yy) / 120, 0, 1) * 0.55
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat((al * 255).astype(np.uint8)[:, None], W, 1)]), "RGBA")
def group(img, items, t0, t, out_t=None):
    for j, (im, y) in enumerate(items):
        q = (t - t0 - j * 0.12) / 0.4
        if q <= 0: continue
        a = ease(q)
        if out_t is not None and t > out_t - 0.25: a *= max(0, (out_t - t) / 0.25)
        paste(img, im, CX, y + 40 * (1 - ease(q)), a, back(q) if j in (1, 2) else 1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "../v87/music.wav", "-af", f"aecho=0.8:0.6:60:0.2,lowpass=f=6000,atrim=0:{TOT},loudnorm=I=-18:TP=-2,afade=t=in:d=0.3,afade=t=out:st={TOT - 2}:d=2", "-ar", "48000", "-ac", "2", "mix.wav"], check=True)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "mix.wav",
    "-map", "0:v", "-map", "1:a", "-shortest", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "reel-7-cara-speed-up-turun-berat.mp4"], stdin=subprocess.PIPE)
cur, buf = -1, None
for fi in range(NT):
    t = fi / FPS; vi = vframe(t)
    while cur < vi:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        buf = np.frombuffer(b, np.uint8).reshape(H, W, 3); cur += 1
    z = Z[vi] * pulse(t)
    # sumber -> output: x' = (x - x0)*z ; kepala ke HEAD_Y, badan ke tengah
    x0 = cx[vi] - 540 / z; y0 = top[vi] - HEAD_Y / z
    x0 = np.clip(x0, 0, W - W / z); y0 = np.clip(y0, 0, H - H / z)
    A = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    fr = cv2.warpAffine(buf, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    img = Image.fromarray(fr).convert("RGBA"); img.alpha_composite(SCRIM)
    if t < TT: group(img, TITLE, -1, t, TT)
    for i in range(7):
        t0 = TT + i * STEP
        if t0 <= t < t0 + STEP: group(img, PT[i], t0, t, t0 + STEP)
    if TT + 3 * STEP <= t < TT + 5 * STEP:
        paste(img, DISC[0], CX, 330); paste(img, DISC[1], CX, 362)
    if t >= CTA_T: group(img, CTA, CTA_T, t)
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print("done")
