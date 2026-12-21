"""Talking head "Sempat ke turun 10 kg sebelum RAYA?" — 6 step. Cover hook penuh frame 0 bawah dagu, kapsyen BM profesional
(transkrip whisper dibetulkan, BI diterjemah, kata kunci sorotan emas) y≈1440, zoom in perlahan setiap topik + punch-zoom kata kunci,
TRANSITION antara topik (flash putih + punch-zoom keluar + kad besar STEP n bawah dagu -> terbang jadi pengepala atas kepala),
cip/jubin gambar ikut sebutan, penafian produk semasa meal replacement, kad CTA akhir DM/komen CANTIK, bunyi asal."""
import json, math, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("src.mp4", "reel-sempat-turun-10kg-sebelum-raya.mp4")
IMG = "/home/user/Haslinasir/gaya-video/gambar-jangan-skip/"; IMG2 = "/home/user/Haslinasir/gaya-video/gambar-minuman/"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"; PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
GOLD, ESP, CREAM, RED, GREEN, ORANGE = (240, 196, 120), (58, 36, 26), (247, 238, 225), (200, 40, 50), (46, 140, 80), (245, 160, 50)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.7; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)
def stext(t, font, col, shadow=200, stroke=0, sc=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font, stroke_width=stroke); pad = 30
    im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, shadow), stroke_width=stroke + 5)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col, stroke_width=stroke, stroke_fill=sc); return im
def fit(t, path, size, maxw):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); f = F(path, size)
    while d.textlength(t, font=f) > maxw: f = F(path, f.size - 2)
    return f
def pill(t, font, fg, bg, padx=40, emo=None, maxw=900):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while d.textlength(t, font=font) + padx * 2 + (font.size + 14 if emo else 0) > maxw: font = F(font.path, font.size - 2)
    tw = d.textlength(t, font=font); h = int(font.size * 1.8); ew = font.size + 14 if emo else 0
    im = Image.new("RGBA", (int(tw) + ew + padx * 2 + 20, h + 24), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 16, tw + ew + padx * 2 + 10, h + 16], h // 2, fill=(0, 0, 0, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, tw + ew + padx * 2 + 10, h + 10], h // 2, fill=bg)
    if emo: e = emoji(emo, font.size + 4); im.alpha_composite(e, (10 + padx, 10 + (h - e.height) // 2))
    d.text((10 + padx + ew + tw / 2, 10 + h / 2), t, font=font, fill=fg, anchor="mm"); return im
def stamp(t, col, size=64):
    f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f)
    im = Image.new("RGBA", (int(tw) + 100, int(size * 1.9)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, im.width - 8, im.height - 8], 20, fill=(255, 250, 242, 245), outline=col, width=8)
    d.text((im.width / 2, im.height / 2), t, font=f, fill=col, anchor="mm"); return im.rotate(-6, resample=Image.BICUBIC, expand=True)
def tile(path, label, mark=None, sz=140):
    p = Image.open(path).convert("RGB"); s0 = min(p.size)
    p = p.crop(((p.width - s0) // 2, (p.height - s0) // 2, (p.width + s0) // 2, (p.height + s0) // 2)).resize((sz, sz), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sz - 1, sz - 1], 26, fill=255)
    W2 = sz + 60; im = Image.new("RGBA", (W2, sz + 92), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([24, 30, 24 + sz + 12, 30 + sz + 12], 32, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([24, 18, 24 + sz + 12, 18 + sz + 12], 32, fill=(255, 255, 255)); im.paste(p, (30, 24), m)
    f = fit(label, XB, 28, W2 - 6); d.text((W2 / 2, sz + 58), label, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    if mark: e = emoji("✅" if mark == "ok" else "❌", 46); im.alpha_composite(e, (W2 - e.width - 4, 4))
    return im

# ---------- kapsyen ----------
WD = json.load(open("words.json")); CAPS = []
for line in open("cap.txt", encoding="utf-8"):
    if not line.strip(): continue
    s, e, txt = line.strip().split("|"); s, e = float(s), float(e); ch = [c.strip() for c in txt.split("/")]
    ws = [w for w in WD if s - 0.15 <= w["s"] < e]; tot = sum(len(c) for c in ch); acc = 0
    for k, c in enumerate(ch):
        fr = acc / tot; acc += len(c)
        if ws: i = min(len(ws) - 1, int(round(fr * len(ws)))); st = ws[i]["s"] if k else s
        else: st = s + fr * (e - s)
        CAPS.append([st, c])
for k in range(len(CAPS)): CAPS[k].append(min(CAPS[k + 1][0], CAPS[k][0] + 4.5) if k + 1 < len(CAPS) else 221.6)
KEYW = {"kalori", "defisit", "BMR", "stevia", "kelapa", "Ramadan", "terawih", "brisk", "walk", "sahur", "protein", "serat", "kurma", "karbohidrat",
        "nutrien", "buffet", "gathering", "raya", "Maghrib", "kg", "kilo", "minit", "CANTIK", "SMART", "manis", "replacement"}
def cap_img(t):
    words = t.split(" "); f = fit(t, XB, 56, 870); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); sp = d.textlength(" ", font=f)
    HL = [w.strip(",.!?:;") in KEYW or w.strip(",.!?:;").lower() in KEYW or (w.isupper() and len(w.strip(",.!?&")) > 2) or any(ch.isdigit() for ch in w) for w in words]
    x = 40; X = []
    for w, h in zip(words, HL):
        if h: x += 12
        X.append(x); x += d.textlength(w, font=f) + (12 if h else 0) + sp
    im = Image.new("RGBA", (int(x) + 60, 120), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); d = ImageDraw.Draw(im)
    for w, xx in zip(words, X): ds.text((xx, 63), w, font=f, fill=(0, 0, 0, 230), anchor="lm", stroke_width=5)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    for w, xx, h in zip(words, X, HL):
        ww = d.textlength(w, font=f)
        if h: d.rounded_rectangle([xx - 10, 30, xx + ww + 10, 96], 14, fill=GOLD); d.text((xx, 63), w, font=f, fill=ESP, anchor="lm")
        else: d.text((xx, 63), w, font=f, fill=(255, 255, 255), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0))
    return im
CAPI = {}

# ---------- cover (frame 0) ----------
C1 = stext("Sempat ke", F(PF, 96), (255, 255, 255)); C2 = stext("TURUN 10 KG", F(BLK, 150), GOLD)
C3 = stext("sebelum RAYA?", F(BLK, 104), (255, 255, 255)); C4 = pill("6 STEP yang saya buat", F(BLK, 40), ESP, CREAM, padx=34, emo="👇")
MOON = emoji("🌙", 100)
T_COVER = 6.6

# ---------- topik ----------
T = [34.85, 56.31, 83.57, 110.51, 146.57, 173.29, 216.99]
NAMES = ["DEFISIT KALORI", "SKIP AIR MANIS", "JALAN LEPAS MAKAN", "SAHUR DENGAN SMART", "MEAL REPLACEMENT", "ELAK BUFFET & GATHERING"]
EMOS = ["🔥", "🥤", "🚶‍♀️", "🌙", "🥤", "🍽️"]
def big_card(k):
    im = Image.new("RGBA", (900, 330), (0, 0, 0, 0))
    s1 = stext(f"STEP {k + 1}", F(PFI, 110), GOLD); paste(im, s1, 450, 90)
    s2 = stext(NAMES[k], fit(NAMES[k], BLK, 92, 860), (255, 255, 255)); paste(im, s2, 450, 230); return im
def header(k):
    nm = NAMES[k]; f = fit(nm, BLK, 40, 600); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(nm, font=f)
    w = int(tw) + 160; im = Image.new("RGBA", (w + 30, 120), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 20, w + 15, 104], 42, fill=(0, 0, 0, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([15, 12, w + 15, 96], 42, fill=(22, 16, 12, 235), outline=GOLD, width=3)
    d.ellipse([25, 21, 91, 87], fill=GOLD); d.text((58, 54), f"{k + 1}", font=F(BLK, 40), fill=ESP, anchor="mm")
    d.text((112, 54), nm, font=f, fill=(255, 255, 255), anchor="lm"); return im
BIG = [big_card(k) for k in range(6)]; HEAD = [header(k) for k in range(6)]
BIG_DUR = 2.4

# ---------- elemen ikut sebutan: (mula, tamat, imej, y) ----------
Y1 = 1215
ELEM = [
    (9.6, 13.75, stamp("STEP #5 PALING PENTING!", RED, 54), Y1),
    (14.01, 19.91, pill("6 STEP turun 10 kg sebelum raya", F(BLK, 42), ESP, GOLD, 36), Y1),
    (20.43, 27.13, pill("SAVE & SHARE video ni!", F(BLK, 46), ESP, GOLD, 40, "📌"), Y1),
    (27.41, 29.9, pill("DM / komen “CANTIK”", F(BLK, 46), (255, 255, 255), RED, 40, "💬"), Y1),
    (41.37, 49.75, pill("Makan KURANG dari keperluan badan", F(BLK, 38), ESP, CREAM, 32), Y1),
    (50.15, 56.0, pill("Berat badan (kg) × 20 = kalori sehari", F(BLK, 38), ESP, GOLD, 32, "🧮"), Y1),
    (59.6, 67.47, pill("Air manis TINGGI KALORI", F(BLK, 42), (255, 255, 255), RED, 36, "❌"), Y1),
    (95.29, 110.3, pill("10–15 MINIT lepas makan berat", F(BLK, 40), ESP, GOLD, 34, "🚶‍♀️"), Y1),
    (143.09, 146.35, stamp("SAHUR SMART!", GREEN, 66), Y1),
    (163.71, 172.71, pill("Meal replacement → Maghrib → makan", F(BLK, 36), ESP, GOLD, 30), Y1),
    (177.17, 186.33, pill("Bulan 12 banyak makan-makan!", F(BLK, 40), ESP, CREAM, 34, "🍰"), Y1),
    (198.41, 209.33, pill("Elak buffet & gathering", F(BLK, 42), (255, 255, 255), RED, 36, "❌"), Y1),
    (213.55, 216.9, stamp("DISIPLIN DARI AWAL!", RED, 58), Y1),
    (217.0, 221.5, stamp("InsyaAllah SEMPAT!", GREEN, 66), Y1),
]
# kumpulan jubin gambar
GROUPS = [
    (68.19, 82.63, [(69.9, IMG + "Stevia.png", "Stevia", "ok"), (74.6, IMG2 + "Teh Tarik.png", "Air manis", "no"), (77.6, IMG + "Kopi.png", "Kopi + stevia", "ok")]),
    (113.6, 127.0, [(116.4, IMG + "Nasi.png", "Nasi", "no")]),
    (131.85, 142.9, [(133.9, IMG + "Ayam.png", "Protein", "ok"), (135.0, IMG + "Sawi.png", "Serat", "ok")]),
    (149.0, 163.6, [(149.0, IMG + "F1.png", "Meal replacement", "ok")]),
]
GR_IM = [[(ti, tile(p, lb, mk)) for ti, p, lb, mk in it] for _, _, it in GROUPS]
STAMP5 = stamp("PALING PENTING!", RED, 52)
INFO_L = ("Saya pernah turun 10 kg", "dalam masa 2 bulan setengah")
def info():
    f1, f2 = F(BLK, 44), F(XB, 36); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = int(max(d.textlength(INFO_L[0], font=f1), d.textlength(INFO_L[1], font=f2))) + 80
    im = Image.new("RGBA", (w + 30, 160), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 20, w + 15, 150], 34, fill=(0, 0, 0, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([15, 12, w + 15, 142], 34, fill=(20, 14, 10, 225), outline=GOLD, width=3)
    d.text((15 + w / 2, 52), INFO_L[0], font=f1, fill=GOLD, anchor="mm"); d.text((15 + w / 2, 106), INFO_L[1], font=f2, fill=(255, 255, 255), anchor="mm"); return im
INFO = info()
def disc():
    l = ["Produk ini tidak bertujuan untuk mendiagnosis, merawat,", "menyembuh atau mencegah sebarang penyakit."]; f = F(XB, 28)
    im = Image.new("RGBA", (860, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, 859, 95], 24, fill=(0, 0, 0, 150))
    d.text((430, 30), l[0], font=f, fill=(255, 255, 255), anchor="mm"); d.text((430, 66), l[1], font=f, fill=(255, 255, 255), anchor="mm"); return im
DISC = disc()
NOTE1 = stext("Anggaran umum, tanpa senaman. Keperluan setiap orang berbeza.", F(XB, 28), (255, 255, 255), 220)
def cta():
    im = Image.new("RGBA", (880, 330), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 30, 860, 316], 44, fill=(0, 0, 0, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 14, 860, 300], 44, fill=(255, 255, 255))
    d.text((440, 84), "Nak saya bantu kurus,", font=F(PF, 58), fill=ESP, anchor="mm"); d.text((440, 152), "cantik & sihat?", font=F(PF, 58), fill=ESP, anchor="mm")
    d.rounded_rectangle([150, 200, 730, 276], 38, fill=RED); d.text((440, 238), "DM / komen “CANTIK”", font=F(BLK, 42), fill=(255, 255, 255), anchor="mm"); return im
CTA = cta(); T_CTA = 221.6
yy = np.arange(H, dtype=np.float32); al = np.clip((yy - 1080) / 250, 0, 1) * 0.55 * np.clip((1780 - yy) / 200, 0, 1) ** 0.3
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat((al * 255).astype(np.uint8)[:, None], W, 1)]), "RGBA")

# ---------- zoom ----------
FACE = json.load(open("face.json")); FT = np.array([f[0] for f in FACE]); FXc = np.array([f[1] + f[3] / 2 for f in FACE]); FYc = np.array([f[2] + f[4] / 2 for f in FACE])
k = 25; FXs = np.convolve(np.pad(FXc, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), "valid"); FYs = np.convolve(np.pad(FYc, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), "valid")
PUNCH = [9.6, 41.6, 52.6, 59.6, 116.4, 133.9, 143.1, 149.0, 199.0, 213.6, 217.0]
SEGS = [0.0] + T[:-1] + [T_CTA]
def zoom(t):
    i = max(j for j in range(len(SEGS)) if SEGS[j] <= t) if t < SEGS[-1] else len(SEGS) - 1
    a = SEGS[i]; b = SEGS[i + 1] if i + 1 < len(SEGS) else a + 5
    z = 1.0 + 0.085 * ease((t - a) / (b - a)) ** 0.8          # zoom in perlahan sepanjang topik
    if t >= T_CTA: z = 1.085 - 0.085 * ease((t - T_CTA) / 0.8)  # zoom out penutup
    for p in PUNCH:
        if p <= t < p + 0.5: z += 0.06 * (1 - ease((t - p) / 0.5))
    return z
def trans(t):   # transition antara topik: zoom keluar laju dari 1.2 + flash + kabur gerak
    for p in T:
        if p - 0.12 <= t < p + 0.45: return p, (t - p + 0.12) / 0.57
    return None, 0

HOLD = 2.5
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", IN, "-vf", "scale=1080:1920:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.12:brightness=0.02", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
N = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", IN], capture_output=True, text=True).stdout.strip())
NT = N + int(HOLD * FPS); TOTAL = NT / FPS; last = None
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", IN,
    "-filter_complex", f"[1:a]aresample=48000,apad,atrim=0:{TOTAL:.3f},afade=t=out:st={TOTAL - 1:.2f}:d=1[a]", "-map", "0:v", "-map", "[a]",
    "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for fi in range(NT):
    t = fi / FPS
    b = dec.stdout.read(W * H * 3) if fi < N else b""
    if len(b) == W * H * 3: last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    img = Image.fromarray(last)
    z = zoom(t); tp, tq = trans(t)
    if tp is not None: z *= 1 + 0.22 * (1 - ease(tq))
    j = min(len(FT) - 1, np.searchsorted(FT, t)); fx, fy = FXs[j], FYs[j]
    if z > 1.001:
        cw, chh = W / z, H / z; x0 = min(max(fx - cw / 2, 0), W - cw); y0 = min(max(fy - chh * 0.42, 0), H - chh)
        img = img.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + chh), Image.BILINEAR)
    if tp is not None and tq < 0.6:
        bl = img.filter(ImageFilter.BoxBlur(int(14 * (1 - tq / 0.6)) + 1)); img = Image.blend(img, bl, 1 - tq / 0.6)
    img = img.convert("RGBA"); img.alpha_composite(SCRIM)
    if tp is not None:   # flash putih
        fl = max(0.0, 1 - abs(tq - 0.2) / 0.3) * 0.75
        if fl > 0: img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), fl)
    if t < T_COVER + 0.35:   # COVER — penuh pada frame 0
        o = 1 - ease((t - T_COVER) / 0.35); pul = 1 + 0.025 * math.sin(t * 4)
        paste(img, C1, CX, 1150, o); paste(img, C2, CX, 1275, o, pul); paste(img, C3, CX, 1405, o); paste(img, MOON, CX + C3.width / 2 + 10, 1395, o); paste(img, C4, CX, 1525, o)
    else:
        # topik semasa
        cur = max([k for k in range(6) if T[k] <= t < T[k + 1]], default=None)
        if cur is not None:
            dt = t - T[cur]
            if dt < BIG_DUR:   # kad besar bawah dagu -> mengecil & terbang ke atas jadi pengepala
                q = dt / 0.5; a = ease(q)
                if dt < BIG_DUR - 0.45: paste(img, BIG[cur], CX, 1290, a, back(q))
                else:
                    m = ease((dt - (BIG_DUR - 0.45)) / 0.45); paste(img, BIG[cur], CX, 1290 - 960 * m, 1 - m, 1 - 0.55 * m)
                    paste(img, HEAD[cur], CX, 330, m)
            else:
                paste(img, HEAD[cur], CX, 330, 1 - ease((t - (T[cur + 1] - 0.25)) / 0.25))
        busy_big = cur is not None and t - T[cur] < BIG_DUR
        if 29.13 <= t < 34.7: q = (t - 29.13) / 0.4; paste(img, INFO, CX, 330, ease(q) * (1 - ease((t - 34.4) / 0.3)), back(q))
        if not busy_big:
            for a0, a1, im, y in ELEM:
                if a0 <= t < a1 + 0.25: q = (t - a0) / 0.4; paste(img, im, CX, y, ease(q) * (1 - ease((t - a1) / 0.25)), back(q))
            for (g0, g1, _), ims in zip(GROUPS, GR_IM):
                if g0 <= t < g1 + 0.3:
                    n = len(ims); go = 1 - ease((t - g1) / 0.3)
                    for i, (ti, im) in enumerate(ims):
                        if t >= ti: q = (t - ti) / 0.4; paste(img, im, CX + (i - (n - 1) / 2) * 200, 1215, ease(q) * go, back(q))
            if 149.0 <= t < 152.0: q = (t - 149.3) / 0.35; paste(img, STAMP5, CX + 250, 1135, ease(q) * (1 - ease((t - 151.7) / 0.3)), back(q))
        if 50.15 <= t < 56.0: paste(img, NOTE1, CX, 1545, ease((t - 50.15) / 0.4))
        if 146.57 <= t < 173.0: paste(img, DISC, CX, 1550, ease((t - 146.57) / 0.4) * (1 - ease((t - 172.7) / 0.3)))
        if t < T_CTA:
            if not busy_big:
                for st, c, en in CAPS:
                    if st <= t < en: CAPI.setdefault(c, cap_img(c)); paste(img, CAPI[c], CX, 1440, ease((t - st) / 0.12)); break
        else:
            q = (t - T_CTA) / 0.45; paste(img, CTA, CX, 1300, ease(q), back(q))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", OUT, TOTAL)
