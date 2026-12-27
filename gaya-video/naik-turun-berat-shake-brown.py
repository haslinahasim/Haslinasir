"""Naik berat ke turun berat? Shake meal replacement — brown aesthetic; official product + lifestyle photos from herbalife-library.web.app;
family berbuka scene from Canva AI. Coach Haslina's cloned voice drives timing; DM PRODUK CTA + product disclaimer."""
import json, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-shake-naik-turun-berat.mp4"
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



# ---------------- naik / turun berat ----------------
GREEN, RED = (46, 125, 70), (186, 52, 46)
INTRO_END, SUM_AT, CTA_AT = 5.4, 30.1, 35.16
# (mula, masa cop, tamat, jenis, tajuk kad, sebab)
SIT = [(5.4, 7.58, 11.92, "T", "Shake ganti sarapan", "Kalori sarapan rendah, tetap dapat protein"),
       (11.92, 15.36, 17.7, "N", "Sarapan biasa + shake", "Itu kalori tambahan"),
       (17.7, 19.83, 23.36, "T", "Shake ganti makan malam", "Kalori harian pun kurang"),
       (23.36, 27.253, 30.1, "N", "3 kali makan + shake", "Kalori bertambah, bukan berkurang")]

def circ(path, d):
    p = Image.open(path).convert("RGB"); s = min(p.size); p = p.crop(((p.width - s) // 2, (p.height - s) // 2, (p.width + s) // 2, (p.height + s) // 2))
    p = ImageEnhance.Sharpness(p.resize((d, d), Image.LANCZOS)).enhance(1.3)
    im = Image.new("RGBA", (d + 24, d + 24), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.ellipse([0, 0, d + 23, d + 23], fill=(255, 252, 247), outline=CARAMEL, width=4)
    m = Image.new("L", (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255); im.paste(p, (12, 12), m); return im
def cross(im):
    im = im.copy(); d = ImageDraw.Draw(im); w, h = im.size; k = 0.2
    for a, b in (((w * k, h * k), (w * (1 - k), h * (1 - k))), ((w * (1 - k), h * k), (w * k, h * (1 - k)))): d.line([a, b], fill=RED + (235,), width=16)
    return im
def arrow(w=90, col=MOCHA):
    im = Image.new("RGBA", (w, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 27, w - 32, 43], fill=col); d.polygon([(w - 40, 8), (w, 35), (w - 40, 62)], fill=col); return im
def plus(s=70, col=MOCHA):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); t = s // 5
    d.rectangle([0, (s - t) // 2, s, (s + t) // 2], fill=col); d.rectangle([(s - t) // 2, 0, (s + t) // 2, s], fill=col); return im
SHAKE = cutout(L + "pp-f1-summer-berries.png", 250)
SHAKE_S = cutout(L + "pp-f1-summer-berries.png", 190)

def row(items, cw, ch):
    gap = 18; tw = sum(i.width for i in items) + gap * (len(items) - 1)
    im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); x = (cw - tw) // 2
    for i in items: im.alpha_composite(i, (x, (ch - i.height) // 2)); x += i.width + gap
    return im
def card(comp, title):
    w, h = 800, 520; im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 46, w + 30, h + 46], 46, fill=(80, 50, 30, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([30, 30, w + 30, h + 30], 46, fill=(255, 252, 247), outline=CARAMEL, width=5)
    im.alpha_composite(comp, (30, 40))
    d.line([90, h - 70, w - 30, h - 70], fill=LATTE, width=3)
    d.text((30 + w / 2, h - 10), title, font=fit(title, PF, 62, w - 80), fill=ESP, anchor="mm"); return im
CW, CH = 800, 400
nl, na = circ("img/Nasi Lemak.png", 230), circ("img/Nasi Ayam.png", 230)
three = [circ(f"img/{f}.png", 130) for f in ("Roti Canai", "Nasi Ayam", "Nasi Kandar")]
COMPS = [row([cross(nl), arrow(), SHAKE], CW, CH), row([nl, plus(), SHAKE], CW, CH),
         row([cross(na), arrow(), SHAKE], CW, CH), row(three + [plus(56), SHAKE_S], CW, CH)]
CARDS = [card(c, s[4]) for c, s in zip(COMPS, SIT)]
SITP = [pill(f"SITUASI {i + 1}", F(BLK, 38), CREAM, ESP) for i in range(4)]
REASON = [pill(s[5], fit(s[5], XB, 40, 780), ESP, (255, 250, 242)) for s in SIT]

def stamp(kind, sc=1.0):
    col, txt = (GREEN, "TURUN") if kind == "T" else (RED, "NAIK")
    w, h = 360, 150; im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, w + 10, h + 10], 24, fill=(255, 252, 247), outline=col, width=9)
    ax, ay = 70, 85
    if kind == "T": d.rectangle([ax - 9, ay - 40, ax + 9, ay + 10], fill=col); d.polygon([(ax - 30, ay + 5), (ax + 30, ay + 5), (ax, ay + 42)], fill=col)
    else: d.rectangle([ax - 9, ay - 10, ax + 9, ay + 40], fill=col); d.polygon([(ax - 30, ay - 5), (ax + 30, ay - 5), (ax, ay - 42)], fill=col)
    d.text((230, 72), txt, font=fit(txt, BLK, 64, 230), fill=col, anchor="mm"); d.text((230, 127), "BERAT", font=F(XB, 34), fill=col, anchor="mm")
    return im.rotate(-10 if kind == "T" else 10, resample=Image.BICUBIC, expand=True)
STAMP = {"T": stamp("T"), "N": stamp("N")}

BW, BH = 380, 170
BX = {"T": CX - 200, "N": CX + 200}; BY = 400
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
BOARDS = {(k, n): board(k, n) for k in "TN" for n in range(3)}
SLOT = lambda kind, k: (BX[kind] - BW / 2 - 15 + 33 + k * 182 + 83 + 15 - 15, BY - BH / 2 - 15 + 127 + 15 - 15)
MINI = [c.resize((150, int(150 * c.height / c.width)), Image.LANCZOS) for c in CARDS]
for i, s in enumerate(SIT):
    m = MINI[i]; m2 = Image.new("RGBA", (166, 82), (0, 0, 0, 0)); m2.alpha_composite(m.crop((0, (m.height - 82) // 2, 150, (m.height - 82) // 2 + 82)), (8, 0)); MINI[i] = m2
FLY = 0.6
def landed(t):
    out = []
    for i, s in enumerate(SIT):
        if t >= s[2]: out.append(i)
    return out

HK1 = stext("Naik berat ke", F(PF, 100), ESP); HK2 = stext("turun berat?", F(GV, 130), CARAMEL)
HKP = pill("Shake meal replacement", F(XB, 46), CREAM, ESP)
HKA = pill("Ikut cara anda ambil!", F(BLK, 46), ESP, (255, 250, 242))
PACK = cutout(L + "pc-4470-my.png", 300); GLASS = cutout(L + "pp-f1-summer-berries.png", 210)
SM_T = stext("Shake sama,", F(PF, 84), ESP); SM_T2 = stext("cara ambil yang beza", F(GV, 104), CARAMEL)
def sumrow(lines, right, col):
    im = Image.new("RGBA", (860, 210), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, 840, 196], 36, fill=(60, 35, 20, 100)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 16, 840, 186], 36, fill=(255, 252, 247), outline=col, width=6)
    f = F(PF, 52); y0 = 101 - (len(lines) - 1) * 31
    for k, l in enumerate(lines): d.text((60, y0 + k * 62), l, font=f, fill=ESP, anchor="lm")
    d.rounded_rectangle([515, 56, 815, 146], 30, fill=col); d.text((665, 101), right, font=fit(right, BLK, 40, 270), fill=CREAM, anchor="mm"); return im
SUM1 = sumrow(["Ganti makanan"], "TURUN BERAT", GREEN)
SUM2 = sumrow(["Tambah dalam", "makanan harian"], "NAIK BERAT", RED)
NOTE = multiline(["*Hasil berbeza mengikut individu. Amalkan pemakanan", "seimbang & gaya hidup aktif."], F(XB, 26), MOCHA)

def cta():
    im = Image.new("RGBA", (W, 490), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 30, W - 170, 470], 48, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 14, W - 170, 454], 48, fill=(255, 250, 242), outline=CARAMEL, width=5)
    d.text((CX, 90), "Nak saya bantu", font=F(PF, 64), fill=ESP, anchor="mm")
    d.text((CX, 180), "join program?", font=F(GV, 96), fill=CARAMEL, anchor="mm")
    d.text((CX, 268), "Makan 5 kali sehari", font=F(XB, 46), fill=MOCHA, anchor="mm")
    d.rounded_rectangle([CX - 240, 328, CX + 240, 414], 43, fill=ESP); d.text((CX, 371), "DM “CANTIK”", font=F(BLK, 52), fill=CREAM, anchor="mm")
    return im
CTA = cta()
DW = multiline(["Hasil berbeza mengikut individu. Produk ini tidak bertujuan untuk", "mendiagnosis, merawat, menyembuh atau mencegah sebarang penyakit."], F(XB, 24), CREAM)
DISC_PILL = Image.new("RGBA", (DW.width + 50, DW.height + 10), (0, 0, 0, 0))
ImageDraw.Draw(DISC_PILL).rounded_rectangle([0, 0, DISC_PILL.width - 1, DISC_PILL.height - 1], 24, fill=(30, 18, 12, 175)); DISC_PILL.alpha_composite(DW, ((DISC_PILL.width - DW.width) // 2, 5))

#ENC
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi.mp3", "-map", "0:v", "-map", "1:a",
    "-af", "highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad",
    "-t", str(TOTAL), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

CARD_Y = 850
for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy()
    if t < INTRO_END:
        o = ease((INTRO_END - t) / 0.3)
        paste(img, HK1, CX, 410, ease(t / 0.3) * o)
        p = back((t - 0.5) / 0.45); paste(img, HK2, CX, 545, min(1, ease((t - 0.5) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.06))
        paste(img, HKP, CX, 680, ease((t - 1.0) / 0.3) * o)
        p = back((t - 0.6) / 0.5); paste(img, PACK, CX - 110, 1130 - PACK.height / 2, min(1, ease((t - 0.6) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.05))
        q = back((t - 0.9) / 0.5); paste(img, GLASS, CX + 120, 1130 - GLASS.height / 2, min(1, ease((t - 0.9) / 0.2)) * o, 0.6 + 0.4 * min(q, 1.05))
        q = back((t - 3.32) / 0.4); paste(img, HKA, CX, 1240, min(1, ease((t - 3.32) / 0.2)) * o, 0.6 + 0.4 * min(q, 1.06))
    elif t < SUM_AT:
        done = [i for i, s in enumerate(SIT) if t >= s[2]]
        for kind in "TN":
            cnt = sum(1 for i in done if SIT[i][3] == kind)
            bo = ease((t - (INTRO_END - 0.2)) / 0.35) * ease((SUM_AT - t) / 0.3)
            paste(img, BOARDS[(kind, cnt)], BX[kind], BY, bo)
            for k, i in enumerate([i for i in done if SIT[i][3] == kind]):
                sx, sy = SLOT(kind, k); paste(img, MINI[i], sx, sy, bo)
        for i, s in enumerate(SIT):
            a, st, b, kind = s[0], s[1], s[2], s[3]
            if not (a <= t < b): continue
            lt = t - a; fly = (t - (b - FLY)) / FLY
            paste(img, SITP[i], CX, 560, ease(lt / 0.25) * ease((b - FLY - t) / 0.2))
            if fly < 0:
                p = back(lt / 0.5); paste(img, CARDS[i], CX, CARD_Y + 40 * (1 - min(p, 1)), min(1, ease(lt / 0.2)), 0.85 + 0.15 * min(p, 1.03))
                if t >= st:
                    ps = ease((t - st) / 0.25); paste(img, STAMP[kind], CX + 250, CARD_Y - 240, ps, 1.7 - 0.7 * ps)
                    q = back((t - st - 0.5) / 0.4); paste(img, REASON[i], CX, 1200, min(1, ease((t - st - 0.5) / 0.2)), 0.6 + 0.4 * min(q, 1.06))
            else:
                e = ease(fly); k = sum(1 for j in range(i) if SIT[j][3] == kind); sx, sy = SLOT(kind, k)
                sc = 1 - e * (1 - 166 / CARDS[i].width)
                paste(img, CARDS[i], CX + (sx - CX) * e, CARD_Y + (sy - CARD_Y) * e, 1, sc)
                paste(img, REASON[i], CX, 1200, 1 - e)
    elif t < CTA_AT:
        lt = t - SUM_AT; o = ease((CTA_AT - t) / 0.3)
        paste(img, SM_T, CX, 520, ease(lt / 0.3) * o)
        p = back((lt - 0.4) / 0.4); paste(img, SM_T2, CX, 640, min(1, ease((lt - 0.4) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.06))
        a1 = 31.0 - SUM_AT; p = back((lt - a1) / 0.45); paste(img, SUM1, CX, 860 + 40 * (1 - min(p, 1)), min(1, ease((lt - a1) / 0.2)) * o, 0.85 + 0.15 * min(p, 1.03))
        a2 = 32.8 - SUM_AT; p = back((lt - a2) / 0.45); paste(img, SUM2, CX, 1100 + 40 * (1 - min(p, 1)), min(1, ease((lt - a2) / 0.2)) * o, 0.85 + 0.15 * min(p, 1.03))
    else:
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
