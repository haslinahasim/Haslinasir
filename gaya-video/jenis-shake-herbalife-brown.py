"""Jenis shake Herbalife (7 perisa F1, F1 Select, Herbalife24 F1 Sport & RS Pro) — fakta ikut label katalog Herbalife MY, tiada medical claim. Brown aesthetic, suara AI CH."""
import json, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-shake-herbalife-jenis.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
CREAM, LATTE, CARAMEL, MOCHA, ESP, BLUSH = (247, 238, 225), (226, 205, 180), (184, 124, 74), (120, 80, 55), (58, 36, 26), (196, 82, 62)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.6; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
CX = (W - 60) / 2


words = json.load(open("words3.json"))
TOTAL = words[-1]["e"] + 2.4
# brown-aesthetic background: cream → latte gradient, warm glow, light paper grain
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
grad = (yy / H)[..., None]
base = np.array(CREAM) * (1 - grad) + np.array(LATTE) * grad
glow = np.exp(-(((xx - W / 2) / 650) ** 2 + ((yy - 800) / 800) ** 2))[..., None] * np.array([8, 6, 2])
vig = (1 - 0.18 * np.clip((((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2.2, 0, 1))[..., None]
grain = np.random.default_rng(3).normal(0, 3.2, (H, W, 1))
BG = Image.fromarray(np.clip((base + glow) * vig + grain, 0, 255).astype(np.uint8)).convert("RGBA")

def stext(t, font, col, shadow=60, track=0):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = sum(d.textlength(c, font=font) + track for c in t) - track if track else d.textlength(t, font=font)
    l, tp, r, b = d.textbbox((0, 0), t, font=font); pad = 30
    im = Image.new("RGBA", (int(tw) + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    def draw(dd, off, fill):
        if track:
            x = pad
            for c in t: dd.text((x, pad - tp + off), c, font=font, fill=fill); x += dd.textlength(c, font=font) + track
        else: dd.text((pad - l, pad - tp + off), t, font=font, fill=fill)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); draw(ImageDraw.Draw(sh), 6, (60, 35, 20, shadow))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7))); draw(ImageDraw.Draw(im), 0, col); return im

def fit(t, path, size, maxw):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); f = F(path, size)
    while d.textlength(t, font=f) > maxw: f = F(path, f.size - 2)
    return f


def cover(path, w, h, fy=0.35):
    p = Image.open(path).convert("RGB"); sc = max(w / p.width, h / p.height); p = p.resize((int(p.width * sc) + 1, int(p.height * sc) + 1), Image.LANCZOS)
    x = (p.width - w) // 2; y = int((p.height - h) * fy); return p.crop((x, y, x + w, y + h))

def photo_card(img, w, h, r=48):
    im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 44, w + 30, h + 44], r, fill=(80, 50, 30, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([24, 24, w + 36, h + 36], r + 6, fill=(255, 252, 247), outline=CARAMEL, width=5)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, img.width - 1, img.height - 1], r, fill=255)
    im.paste(img, (30, 30), m); return im

def cutout(path, hgt):
    p = Image.open(path).convert("RGBA"); a = p.getchannel("A")
    if a.getextrema()[0] == 255:                                  # opaque: knock out near-white background
        arr = np.asarray(p).astype(np.int16); wht = (arr[..., :3].min(axis=2) > 245)
        arr[..., 3] = np.where(wht, 0, 255); p = Image.fromarray(arr.astype(np.uint8), "RGBA")
    p = p.crop(p.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())
    p = p.resize((int(p.width * hgt / p.height), hgt), Image.LANCZOS)
    im = Image.new("RGBA", (p.width + 60, p.height + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((70, 45, 25, 110), (30, 44), p.getchannel("A")); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(p, (30, 30)); return im

def multiline(lines, font, col, gap=8):
    ims = [stext(l, font, col, shadow=0) for l in lines]; w = max(i.width for i in ims); h = sum(i.height - 40 for i in ims) + 40
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); y = 0
    for i in ims: out.alpha_composite(i, ((w - i.width) // 2, y)); y += i.height - 40
    return out
def pill(t, font, fg, bg, padx=40, h=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=font); h = h or int(font.size * 1.8)
    im = Image.new("RGBA", (int(tw) + padx * 2 + 20, h + 20), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 14, tw + padx * 2 + 10, h + 14], h // 2, fill=(60, 35, 20, 90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, tw + padx * 2 + 10, h + 10], h // 2, fill=bg)
    d.text((10 + padx + tw / 2, 10 + h / 2), t, font=font, fill=fg, anchor="mm"); return im

def cap_img(ws, k):
    f = F(XB, 50); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); txt = " ".join(w["w"] for w in ws)
    while d.textlength(txt, font=f) > 840: f = F(XB, f.size - 2)
    tw = d.textlength(txt, font=f); im = Image.new("RGBA", (int(tw) + 90, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 10, tw + 90, 110], 40, fill=ESP + (235,)); x = 45
    for i, w in enumerate(ws):
        d.text((x, 60), w["w"], font=f, fill=(240, 190, 120) if i == k else CREAM, anchor="lm"); x += d.textlength(w["w"] + " ", font=f)
    return im

def phrases(ws, n=4):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= n or w["w"][-1] in ".,!?": out.append(cur); cur = []
    if cur: out.append(cur)
    return out
PHR = phrases(words)
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))



def circ(path, d):
    p = Image.open(path).convert("RGB"); s = min(p.size); p = p.crop(((p.width - s) // 2, (p.height - s) // 2, (p.width + s) // 2, (p.height + s) // 2))
    p = ImageEnhance.Sharpness(p.resize((d, d), Image.LANCZOS)).enhance(1.3)
    im = Image.new("RGBA", (d + 24, d + 24), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.ellipse([0, 0, d + 23, d + 23], fill=(255, 252, 247), outline=CARAMEL, width=4)
    m = Image.new("L", (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255); im.paste(p, (12, 12), m); return im


_m = lambda i: i if i <= 15 else (i + 1 if i <= 106 else i - 1)   # nombor lama: "Banana Cream" +1, buang "black label" -2
WT = {i: words[_m(i)]["s"] for i in range(len(words) + 1) if i not in (107, 108) and _m(i) < len(words)}
S1, S2, S3, END = WT[9], WT[75], WT[104], WT[157]
GREEN = (86, 160, 60)

PACK = {}
def pack(sku, h):
    k = (sku, h)
    if k not in PACK: PACK[k] = cutout(f"img/pc-{sku}-my.png", h)
    return PACK[k]

def chip(t, w=None, bg=(255, 250, 242), fg=ESP, ol=CARAMEL, size=44):
    f = F(XB, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    if w is None: w = int(d.textlength(t, font=f)) + 90
    f = fit(t, XB, size, w - 70); h = 92
    im = Image.new("RGBA", (w + 30, h + 34), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 22, w + 15, h + 22], 46, fill=(60, 35, 20, 90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([15, 12, w + 15, h + 12], 46, fill=bg, outline=ol, width=4)
    d.text((15 + w / 2, 12 + h / 2), t, font=f, fill=fg, anchor="mm"); return im

# ---------- data ikut label ----------
F1 = [("4462", "Banana Cream", 15), ("4465", "Café Latte", 16), ("4467", "Cookies N' Cream", 18), ("1927", "Red Bean & Coix Seed", 21),
      ("4468", "Smooth Chocolate", 26), ("4470", "Summer Berries", 28), ("4466", "Vanilla Cream", 31)]
F1_CHIPS = [("221 kcal*", 44), ("18.5 g protein*", 51), ("24 vitamin & mineral", 57), ("4.5 g serat*", 63), ("Sesuai vegetarian", 69), ("Bebas gluten", 72)]
F1_NOTE = multiline(["*Bila dibancuh dengan 240 ml susu tanpa lemak (6 perisa).", "Red Bean & Coix Seed: 92 kcal, 10 g protein, 2 g serat (25 g serbuk)."], F(XB, 26), MOCHA)
SEL_CHIPS = [("Protein tumbuhan: kacang pea, beras & quinoa", 81, "full"), ("Sesuai vegan", 90, 0), ("10 g protein", 93, 1), ("6 g serat", 96, 0), ("90 kcal sehidang", 99, 1)]
SPORT_CHIPS = [("Untuk orang aktif & atlet", 115, "full"), ("Protein susu", 121, 0), ("850 mg L-Glutamine", 123, 1), ("14 vitamin & mineral", 125, 0), ("95 kcal sehidang", 127, 1)]
RS_CHIPS = [("Shake tinggi protein lepas bersenam", 133, "full"), ("26 g protein sehidang", 138, 0), ("Whey + kasein + BCAA", 144, 1), ("Minum dalam 30 minit lepas aktiviti fizikal", 149, "full")]

def place(items, y0, gap=112):
    res = []; r = -1
    for t, wi, pos in items:
        if pos == "full": r += 1; res.append((chip(t, 820), CX, y0 + r * gap, WT[wi]))
        else:
            if pos == 0: r += 1
            res.append((chip(t, 400), CX - 210 + 420 * pos, y0 + r * gap, WT[wi]))
    return res
F1C = [(chip(t, 400), CX - 210 + 420 * (k % 2), 900 + (k // 2) * 108, WT[wi]) for k, (t, wi) in enumerate(F1_CHIPS)]
SELC = place(SEL_CHIPS, 1085, 104)
SPC = place(SPORT_CHIPS, 1110, 104)
RSC = place(RS_CHIPS, 1110, 104)

HDR = {k: pill(k, F(BLK, 40), CREAM, ESP) for k in ("JENIS 1", "JENIS 2", "JENIS 3")}
T1 = stext("Formula 1", F(PF, 96), ESP); T1b = stext("7 perisa", F(GV, 110), CARAMEL)
T2 = stext("Formula 1 Select", fit("Formula 1 Select", PF, 96, 820), ESP); T2b = pill("Perisa Vanilla", F(XB, 38), ESP, (255, 250, 242))
T3 = stext("Herbalife24", F(PF, 96), ESP); T3b = pill("SPORTS PERFORMANCE", F(BLK, 38), (240, 196, 120), (22, 22, 22))
LBL = {s: pill(n, fit(n, XB, 32, 200), ESP, (255, 250, 242), padx=14) for s, n, _ in F1}
SPL = pill("Formula 1 Sport", F(XB, 34), CREAM, (22, 22, 22)); RSL = pill("RS Pro", F(XB, 34), CREAM, (22, 22, 22))

HK = [(stext("SHAKE", fit("SHAKE", BLK, 200, 800), ESP), 520, 0.0), (stext("Herbalife", F(GV, 190), CARAMEL), 700, 0.35),
      (stext("ada berapa jenis?", F(PF, 70), MOCHA), 860, 0.75)]

def cta():
    im = Image.new("RGBA", (W, 440), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 30, W - 170, 420], 48, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 14, W - 170, 404], 48, fill=ESP)
    d.text((CX, 95), "Nak dapatkan", font=F(PF, 66), fill=CREAM, anchor="mm")
    d.text((CX, 190), "produk Herbalife?", font=F(GV, 96), fill=(240, 196, 120), anchor="mm")
    d.rounded_rectangle([CX - 250, 270, CX + 250, 360], 45, fill=CREAM); d.text((CX, 315), "DM “PRODUK”", font=F(BLK, 54), fill=ESP, anchor="mm")
    return im
CTA = cta()
DISC = multiline(["Produk ini tidak bertujuan untuk mendiagnosis, merawat,", "menyembuh atau mencegah sebarang penyakit."], F(XB, 26), MOCHA)

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi3.wav", "-stream_loop", "-1", "-i", "music_soft.wav", "-filter_complex",
    "[1:a]highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad,asplit[v][sc];"
    "[2:a][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]",
    "-map", "0:v", "-map", "[a]", "-t", str(TOTAL), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

def pop(img, im, x, y, t0, t, o=1.0, s0=0.6):
    le = t - t0
    if le < 0: return
    p = back(le / 0.4); paste(img, im, x, y + 24 * (1 - min(p, 1)), min(1, ease(le / 0.18)) * o, s0 + (1 - s0) * min(p, 1.05))
def head(img, key, ttl, sub, a, b, t, suby=560):
    lt = t - a; o = ease((b - t) / 0.3)
    paste(img, HDR[key], CX, 335, ease(lt / 0.25) * o)
    p = back((lt - 0.12) / 0.45); paste(img, ttl, CX, 440, min(1, ease((lt - 0.12) / 0.2)) * o, 0.7 + 0.3 * min(p, 1.05))
    pop(img, sub, CX, suby, a + 0.35, t, o)
    return o

for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy()
    if t < S1:
        o = ease((S1 - t) / 0.3)
        for im, y, dl in HK:
            p = back((t - dl) / 0.45); paste(img, im, CX, y, min(1, ease((t - dl) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.06))
        for j, (sku, x, hh) in enumerate((("4466", CX - 290, 360), ("072k", CX, 360), ("1459", CX + 290, 430))):
            pop(img, pack(sku, hh), x, 1380 - hh / 2, 0.9 + j * 0.2, t, o)
    elif t < S2:
        o = head(img, "JENIS 1", T1, T1b, S1, S2, t)
        sh = ease((t - WT[33]) / 0.5)                                # grid -> baris kecil
        for j, (sku, name, wi) in enumerate(F1):
            if j < 4: gx, gy = CX - 342 + 228 * j, 790
            else: gx, gy = CX - 228 + 228 * (j - 4), 1165
            sx, sy = CX - 396 + 132 * j, 720
            x = gx + (sx - gx) * sh; y = gy + (sy - gy) * sh; s = 1 - 0.43 * sh
            le = t - WT[wi]
            if le < 0: continue
            p = back(le / 0.4); a = min(1, ease(le / 0.18)) * o; sc = (0.6 + 0.4 * min(p, 1.05)) * s
            paste(img, pack(sku, 300), x, y, a, sc)
            paste(img, LBL[sku], x, y + 182 * s, a * (1 - sh), sc)
        for im, x, y, t0 in F1C: pop(img, im, x, y, t0, t, o)
        if t >= WT[44]: paste(img, F1_NOTE, CX, 1235, ease((t - WT[44]) / 0.3) * o)
    elif t < S3:
        o = head(img, "JENIS 2", T2, T2b, S2, S3, t, 545)
        pop(img, pack("072k", 420), CX, 805, S2 + 0.3, t, o, 0.5)
        for im, x, y, t0 in SELC: pop(img, im, x, y, t0, t, o)
    elif t < END:
        o = head(img, "JENIS 3", T3, T3b, S3, END, t, 545)
        ph = ease((t - WT[130]) / 0.4)                               # 0 = F1 Sport, 1 = RS Pro
        for sku, x, lab, foc, hh in (("1521", CX - 215, SPL, 1 - ph, 300), ("1459", CX + 215, RSL, ph, 400)):
            le = t - (S3 + 0.4 + (0.2 if sku == "1459" else 0))
            if le < 0: continue
            hl = 0.35 + 0.65 * foc if t >= WT[112] else 1
            p = back(le / 0.4); sc = (0.6 + 0.4 * min(p, 1.05)) * (0.9 + 0.1 * (foc if t >= WT[112] else 1))
            paste(img, pack(sku, hh), x, 985 - hh / 2, min(1, ease(le / 0.18)) * o * hl, sc)
            paste(img, lab, x, 1000, min(1, ease(le / 0.18)) * o * hl, sc)
        for im, x, y, t0 in SPC: pop(img, im, x, y, t0, t, o * (1 - ph))
        for im, x, y, t0 in RSC: pop(img, im, x, y, t0, t, o)
    else:
        lt = t - END
        allp = [s for s, _, _ in F1] + ["072k", "1521", "1459"]
        for j, sku in enumerate(allp):
            if j < 7: pop(img, pack(sku, 230), CX - 396 + 132 * j, 560, END + j * 0.06, t)
            else: hh = {"072k": 270, "1521": 230, "1459": 310}[sku]; pop(img, pack(sku, hh), CX - 260 + 260 * (j - 7), 1000 - hh / 2, END + j * 0.06, t)
        p = ease((lt - 0.5) / 0.5); paste(img, CTA, W / 2, 1230 + 30 * (1 - p), p, 0.95 + 0.05 * p)
    paste(img, DISC, CX, 1540, 0.9 if t < END else 1)
    for ph_ in PHR:
        if ph_[0]["s"] - 0.05 <= t < ph_[-1]["e"] + 0.25 and t < END and t >= S1:
            k = max(j for j, w in enumerate(ph_) if w["s"] - 0.05 <= t) if t >= ph_[0]["s"] - 0.05 else 0
            paste(img, cap_img(ph_, k), CX, 1430); break
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s")
