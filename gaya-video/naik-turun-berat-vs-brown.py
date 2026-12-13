"""Naik berat ke turun berat? Versi VS (mee goreng vs bihun sup, nasi goreng vs nasi putih) — brown aesthetic; official product + lifestyle photos from herbalife-library.web.app;
family berbuka scene from Canva AI. Coach Haslina's cloned voice drives timing; DM PRODUK CTA + product disclaimer."""
import json, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-vs-naik-turun-berat.mp4"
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


words = json.load(open("words.json"))
TOTAL = words[-1]["e"] + 2.4
L = "lib/"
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
# client's photo behind the CTA: cover-fit, warm brown grade, soft bottom fade (face stays clear above the card)
_p = Image.open("img/ch.png").convert("RGB"); _sc = max(W / _p.width, H / _p.height) * 1.25
_p = _p.resize((int(_p.width * _sc), int(_p.height * _sc)), Image.LANCZOS)
_a = np.asarray(_p).astype(np.float32); _a = _a * 0.82 + np.array([120, 80, 55]) * 0.18
_fy = np.linspace(0, 1, _a.shape[0])[:, None, None]; _a = _a * (1 - 0.35 * np.clip((_fy - 0.5) / 0.5, 0, 1))
CH_BG = Image.fromarray(np.clip(_a, 0, 255).astype(np.uint8)).convert("RGBA")
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))


GREEN, RED = (46, 125, 70), (186, 52, 46)
BW, BH = 380, 170
BX = {"T": CX - 200, "N": CX + 200}; BY = 400
def circ(path, d):
    p = Image.open(path).convert("RGB"); s = min(p.size); p = p.crop(((p.width - s) // 2, (p.height - s) // 2, (p.width + s) // 2, (p.height + s) // 2))
    p = ImageEnhance.Sharpness(p.resize((d, d), Image.LANCZOS)).enhance(1.3)
    im = Image.new("RGBA", (d + 24, d + 24), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.ellipse([0, 0, d + 23, d + 23], fill=(255, 252, 247), outline=CARAMEL, width=4)
    m = Image.new("L", (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255); im.paste(p, (12, 12), m); return im
def stamp(kind, sc=1.0):
    col, txt = (GREEN, "TURUN") if kind == "T" else (RED, "NAIK")
    w, h = 360, 150; im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, w + 10, h + 10], 24, fill=(255, 252, 247), outline=col, width=9)
    ax, ay = 70, 85
    if kind == "T": d.rectangle([ax - 9, ay - 40, ax + 9, ay + 10], fill=col); d.polygon([(ax - 30, ay + 5), (ax + 30, ay + 5), (ax, ay + 42)], fill=col)
    else: d.rectangle([ax - 9, ay - 10, ax + 9, ay + 40], fill=col); d.polygon([(ax - 30, ay - 5), (ax + 30, ay - 5), (ax, ay - 42)], fill=col)
    d.text((230, 72), txt, font=fit(txt, BLK, 64, 230), fill=col, anchor="mm"); d.text((230, 127), "BERAT", font=F(XB, 34), fill=col, anchor="mm")
    return im.rotate(-10 if kind == "T" else 10, resample=Image.BICUBIC, expand=True)
def board(kind, n):
    col, txt = (GREEN, "TURUN BERAT") if kind == "T" else (RED, "NAIK BERAT")
    im = Image.new("RGBA", (BW + 30, BH + 30), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 22, BW + 15, BH + 22], 28, fill=(60, 35, 20, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([15, 15, BW + 15, BH + 15], 28, fill=ESP + (240,))
    d.ellipse([33, 30, 73, 70], fill=col); cx_, cy_ = 53, 50
    if kind == "T": d.polygon([(cx_ - 12, cy_ - 4), (cx_ + 12, cy_ - 4), (cx_, cy_ + 12)], fill=CREAM); d.rectangle([cx_ - 4, cy_ - 14, cx_ + 4, cy_ - 3], fill=CREAM)
    else: d.polygon([(cx_ - 12, cy_ + 4), (cx_ + 12, cy_ + 4), (cx_, cy_ - 12)], fill=CREAM); d.rectangle([cx_ - 4, cy_ + 3, cx_ + 4, cy_ + 14], fill=CREAM)
    d.text((86, 50), txt, font=F(BLK, 34), fill=CREAM, anchor="lm")
    d.rounded_rectangle([BW - 52, 28, BW + 2, 72], 14, fill=col); d.text((BW - 25, 50), str(n), font=F(BLK, 34), fill=CREAM, anchor="mm")
    for k in range(2):
        x0 = 33 + k * 182; d.rounded_rectangle([x0, 86, x0 + 166, 168], 16, outline=(120, 90, 70), width=3)
    return im
def cta():
    im = Image.new("RGBA", (W, 490), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 30, W - 170, 470], 48, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 14, W - 170, 454], 48, fill=(255, 250, 242), outline=CARAMEL, width=5)
    d.text((CX, 90), "Nak saya bantu", font=F(PF, 64), fill=ESP, anchor="mm")
    d.text((CX, 180), "join program?", font=F(GV, 96), fill=CARAMEL, anchor="mm")
    d.text((CX, 268), "Makan 5 kali sehari", font=F(XB, 46), fill=MOCHA, anchor="mm")
    d.rounded_rectangle([CX - 240, 328, CX + 240, 414], 43, fill=ESP); d.text((CX, 371), "DM “CANTIK”", font=F(BLK, 52), fill=CREAM, anchor="mm")
    return im

INTRO_END, SUM_AT, CTA_AT = 4.30, 30.12, 33.8
# (mula, tamat, label, [(nama, gambar, jenis, masa cop, kcal, sebab)] x2)
PAIRS = [(4.30, 16.92, "PERTAMA", [("Mee Goreng", "Mee Goreng", "N", 7.253, "±500+ kcal", "digoreng berminyak"),
                                   ("Bihun Sup", "Bihun Sup", "T", 12.76, "±300 kcal", "berkuah, kurang minyak")]),
         (16.92, 30.12, "KEDUA", [("Nasi Goreng", "Nasi Goreng", "N", 20.053, "±600 kcal", "minyak banyak"),
                                  ("Nasi Putih", "Nasi Putih", "T", 24.78, "±200 kcal", "1 cawan, lauk pilih")])]
CARD_Y, COLX = 885, (CX - 205, CX + 205)
def vscard(foods):
    w, h = 860, 560; im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 46, w + 30, h + 46], 46, fill=(80, 50, 30, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([30, 30, w + 30, h + 30], 46, fill=(255, 252, 247), outline=CARAMEL, width=5)
    d.line([30 + w / 2, 70, 30 + w / 2, h - 10], fill=LATTE, width=3)
    for k, f in enumerate(foods):
        cx = 30 + w / 4 + k * w / 2; c = circ(f"img/{f[1]}.png", 250); im.alpha_composite(c, (int(cx - c.width / 2), 50))
        d.text((cx, 370), f[0], font=fit(f[0], PF, 54, 380), fill=ESP, anchor="mm")
        col = GREEN if f[2] == "T" else RED
        d.rounded_rectangle([cx - 165, 415, cx + 165, 545], 26, fill=(250, 243, 233), outline=col, width=5)
        d.text((cx, 455), f[4], font=fit(f[4], BLK, 50, 300), fill=col, anchor="mm"); d.text((cx, 512), f[5], font=fit(f[5], XB, 30, 300), fill=MOCHA, anchor="mm")
    d.ellipse([30 + w / 2 - 52, 175 - 52, 30 + w / 2 + 52, 175 + 52], fill=ESP); d.text((30 + w / 2, 175), "VS", font=F(BLK, 48), fill=CREAM, anchor="mm")
    return im
CARDS = [vscard(p[3]) for p in PAIRS]
LBL = [pill(p[2], F(BLK, 38), CREAM, ESP) for p in PAIRS]
STAMP = {"T": stamp("T"), "N": stamp("N")}
for k in list(STAMP): STAMP[k] = STAMP[k].resize((int(STAMP[k].width * 0.72), int(STAMP[k].height * 0.72)), Image.LANCZOS)
BOARDS = {(k, n): board(k, n) for k in "TN" for n in range(3)}
SLOT = lambda kind, k: (BX[kind] - BW / 2 - 15 + 33 + k * 182 + 83, BY - BH / 2 - 15 + 127)
MINI = {f[1]: circ(f"img/{f[1]}.png", 62) for p in PAIRS for f in p[3]}
FLY = 0.6
HK1 = stext("Naik berat ke", F(PF, 100), ESP); HK2 = stext("turun berat?", F(GV, 130), CARAMEL)
HKP = [pill("Mee goreng vs bihun sup", F(XB, 44), CREAM, ESP), pill("Nasi goreng vs nasi putih", F(XB, 44), CREAM, ESP)]
HFOOD = [circ(f"img/{f[1]}.png", 170) for p in PAIRS for f in p[3]]
SM_T = stext("Pilih yang berkuah", F(PF, 76), ESP); SM_T2 = stext("atau tak bergoreng", F(GV, 100), CARAMEL)
SM_P = pill("Kalori pun jimat!", F(BLK, 48), CREAM, ESP)
NOTE = multiline(["*Nilai kalori anggaran umum. Saiz hidangan &", "keperluan setiap orang berbeza."], F(XB, 26), MOCHA)
CTA = cta()
DW = multiline(["Nilai kalori anggaran umum. Keperluan setiap orang berbeza.", "Hasil berbeza mengikut individu."], F(XB, 24), CREAM)
DISC_PILL = Image.new("RGBA", (DW.width + 50, DW.height + 10), (0, 0, 0, 0))
ImageDraw.Draw(DISC_PILL).rounded_rectangle([0, 0, DISC_PILL.width - 1, DISC_PILL.height - 1], 24, fill=(30, 18, 12, 175)); DISC_PILL.alpha_composite(DW, ((DISC_PILL.width - DW.width) // 2, 5))
#MAIN
#ENC
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi.mp3", "-map", "0:v", "-map", "1:a",
    "-af", "highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad",
    "-t", str(TOTAL), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy()
    if t < INTRO_END:
        o = ease((INTRO_END - t) / 0.3)
        paste(img, HK1, CX, 410, ease(t / 0.3) * o)
        p = back((t - 0.4) / 0.45); paste(img, HK2, CX, 545, min(1, ease((t - 0.4) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.06))
        for j, fd in enumerate(HFOOD):
            dl = 0.1 + (j // 2) * 1.25 + (j % 2) * 0.45; p = back((t - dl) / 0.4)
            paste(img, fd, CX + (-200 if j % 2 == 0 else 200), 780 + (j // 2) * 310, min(1, ease((t - dl) / 0.2)) * o, 0.4 + 0.6 * min(p, 1.08))
        for j in range(2):
            dl = 0.1 + j * 1.25; paste(img, HKP[j], CX, 920 + j * 310, ease((t - dl - 0.6) / 0.25) * o)
    if INTRO_END <= t < CTA_AT:
        done = [f for p in PAIRS if t >= p[1] for f in p[3]]
        bo = ease((t - (INTRO_END - 0.2)) / 0.35) * ease((CTA_AT - t) / 0.3)
        for kind in "TN":
            mine = [f for f in done if f[2] == kind]
            paste(img, BOARDS[(kind, len(mine))], BX[kind], BY, bo)
            for k, f in enumerate(mine):
                sx, sy = SLOT(kind, k); paste(img, MINI[f[1]], sx, sy, bo)
        for i, (a, b, lbl, foods) in enumerate(PAIRS):
            if not (a <= t < b): continue
            lt = t - a; fly = (t - (b - FLY)) / FLY
            paste(img, LBL[i], CX, 535, ease(lt / 0.25) * ease((b - FLY - t) / 0.2))
            if fly < 0:
                p = back(lt / 0.5); paste(img, CARDS[i], CX, CARD_Y + 40 * (1 - min(p, 1)), min(1, ease(lt / 0.2)), 0.85 + 0.15 * min(p, 1.03))
                for k, f in enumerate(foods):
                    if t >= f[3]:
                        ps = ease((t - f[3]) / 0.25); paste(img, STAMP[f[2]], COLX[k] + (-75 if k == 0 else 75), CARD_Y - 75, ps, 1.7 - 0.7 * ps)
            else:
                e = ease(fly); paste(img, CARDS[i], CX, CARD_Y, 1 - e)
                for k, f in enumerate(foods):
                    kk = sum(1 for p in PAIRS[:i] for g in p[3] if g[2] == f[2]); sx, sy = SLOT(f[2], kk)
                    x0, y0 = COLX[k], CARD_Y - 280 + 145
                    big = circ(f"img/{f[1]}.png", 250)
                    paste(img, big, x0 + (sx - x0) * e, y0 + (sy - y0) * e, 1, 1 - e * (1 - 86 / big.width))
    if SUM_AT <= t < CTA_AT:
        lt = t - SUM_AT; o = ease((CTA_AT - t) / 0.3)
        paste(img, SM_T, CX, 760, ease(lt / 0.3) * o)
        p = back((lt - 0.8) / 0.4); paste(img, SM_T2, CX, 885, min(1, ease((lt - 0.8) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.06))
        q = back((lt - 2.5) / 0.4); paste(img, SM_P, CX, 1030, min(1, ease((lt - 2.5) / 0.2)) * o, 0.6 + 0.4 * min(q, 1.06))
    if t >= CTA_AT:
        lt = t - CTA_AT; z = 0.95 + 0.05 * min(lt / 8, 1)
        paste(img, CH_BG, W / 2, H / 2 + 40, ease(lt / 0.6), z)
        p = ease((lt - 0.3) / 0.5); paste(img, CTA, W / 2, 1290 + 30 * (1 - p), p, 0.95 + 0.05 * p)
        paste(img, DISC_PILL, CX, 1575, ease((lt - 0.6) / 0.4))
    if INTRO_END <= t < CTA_AT: paste(img, NOTE, CX, 1530, 0.85)
    for ph in PHR:
        if ph[0]["s"] - 0.05 <= t < ph[-1]["e"] + 0.25 and t < CTA_AT:
            k = max(j for j, w in enumerate(ph) if w["s"] - 0.05 <= t) if t >= ph[0]["s"] - 0.05 else 0
            paste(img, cap_img(ph, k), CX, 1430); break
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s")
