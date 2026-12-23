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
HEAD_Y = 650
# ---------- masa
PTS = [1.98, 5.0, 7.72, 11.18, 14.88, 20.83, 24.22]; CTA_T = 27.54
TOT = 30.4; NT = int(TOT * FPS); TT = PTS[0]
RATE = 1.5  # 0.75x laju sebenar (slow.mp4 = 0.5x)
P1 = (N - 1) / FPS / RATE  # pusingan 1: seluruh klip
SK0, SKL = 19.9, 2.4  # langkau muka masam (masa slow.mp4)
P2S = (N - 1) / FPS - (TOT - P1) * RATE - SKL  # pusingan 2 mula di sini, tamat pada lambai
T_SKIP = P1 + (SK0 - P2S) / RATE
def vframe(t):
    if t < P1: s = t * RATE
    else:
        s = P2S + (t - P1) * RATE
        if s >= SK0: s += SKL
    return min(int(s * FPS), N - 1)
def pulse(t):  # zoom in laju setiap ayat keluar, kemudian zoom out perlahan
    ev = [0.0] + PTS + [CTA_T, T_SKIP]; p = 0
    for e in ev:
        u = t - e
        if 0 <= u < 3.0: p = max(p, (1 - np.exp(-u * 9)) * np.exp(-u * 0.9))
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
TITLE = [(stext("7 CARA SPEED UP", F(BLK, 84), WHITE), 340), (stext("TURUN BERAT", F(BLK, 104), GOLD), 452),
         (pill("47 tahun · 54 kg · 158 cm", F(MED, 30)), 562)]
POINTS = [("KURANGKAN", "karbo ringkas", "sebanyak mungkin"),
          ("SKIP", "air manis", "order air kosong je"),
          ("BRISK WALK", "30 minit", "setiap hari, jangan miss!"),
          ("MEAL", "replacement", "defisit kalori tanpa berlapar"),
          ("MINUM", "Tea Mix Herbalife", "sedikit kafein dari teh · 6 kalori je, jimat kalori!"),
          ("DIET", "yang mudah", "senang buat hari-hari, diet susah memang tak boleh"),
          ("MAKAN", "sayur hijau", "berbatang hijau & tinggi serat · makan sebanyak mana nak!")]
PT = []
for i, (a, b, c) in enumerate(POINTS):
    PT.append([(stext(f"CARA {i + 1}", F(XB, 40), GOLD), 1000), (fit(a, BLK, 104, WHITE), 1085),
               (fit(b, PFI, 96, GOLD), 1195), (fit(c, PFI, 44, SOFT, 820), 1300)])
DISC = [stext(t, F(MED, 25), (235, 235, 235), 3, 5) for t in ("Produk ini tidak bertujuan untuk mendiagnosis, merawat,", "menyembuh atau mencegah sebarang penyakit.")]
CTA = [(stext("Nak saya bantu", F(PFI, 64), WHITE), 1030), (stext("kurus, cantik & sihat?", F(PFI, 64), WHITE), 1115),
       (pill("DM  \"CANTIK\"", F(BLK, 72), (40, 24, 10), (240, 200, 125, 255), WHITE), 1250)]
yy = np.arange(H, dtype=np.float32)
al = np.maximum(np.clip((yy - 860) / 160, 0, 1) * np.clip((1550 - yy) / 160, 0, 1) * 0.28, np.clip(1 - np.abs(yy - 450) / 260, 0, 1) * 0.3)
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat((al * 255).astype(np.uint8)[:, None], W, 1)]), "RGBA")
def group(img, items, t0, t, out_t=None):
    for j, (im, y) in enumerate(items):
        q = (t - t0 - j * 0.12) / 0.4
        if q <= 0: continue
        a = ease(q)
        if out_t is not None and t > out_t - 0.25: a *= max(0, (out_t - t) / 0.25)
        paste(img, im, CX, y + 40 * (1 - ease(q)), a, back(q) if j in (1, 2) else 1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narasi2.wav", "-af", f"highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-15:TP=-1.5,apad=whole_dur={TOT}", "-ar", "48000", "-ac", "2", "mix.wav"], check=True)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "mix.wav",
    "-map", "0:v", "-map", "1:a", "-shortest", "-vf", "eq=saturation=1.38:contrast=1.08:brightness=0.03:gamma=1.04,colorbalance=rs=0.04:gs=0.01:bs=-0.03:rm=0.03:bm=-0.02,unsharp=5:5:0.4", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "reel-7-cara-speed-up-turun-berat.mp4"], stdin=subprocess.PIPE)
cur, buf = -1, None
for fi in range(NT):
    t = fi / FPS; vi = vframe(t)
    if vi < cur:
        dec.kill(); dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(vi / FPS), "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); cur = vi - 1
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
    for im, y in TITLE: paste(img, im, CX, y)
    for i in range(7):
        t0 = PTS[i]; t1 = PTS[i + 1] if i < 6 else CTA_T
        if t0 <= t < t1: group(img, PT[i], t0, t, t1)
    if t >= CTA_T: group(img, CTA, CTA_T, t)
    u = t - P1
    if -0.12 < u < 0.25:  # flash antara pusingan
        img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.85 * (1 - abs(u - 0.0) / 0.25 if u > 0 else (u + 0.12) / 0.12))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print("done")
