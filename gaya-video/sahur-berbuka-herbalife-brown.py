"""Produk Herbalife untuk sahur & berbuka — brown aesthetic; official product + lifestyle photos from herbalife-library.web.app;
family berbuka scene from Canva AI. Coach Haslina's cloned voice drives timing; DM PRODUK CTA + product disclaimer."""
import json, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-sahur-berbuka-herbalife.mp4"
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
# (start, section, name, point, lifestyle photo, pack, prepared drink or None)
ITEMS = [(6.54, "WAKTU SAHUR", "Formula 1 Shake", "Sahur ringkas: protein, vitamin & mineral", "h1_f1.jpg", "pc-4470-my.png", "pp-f1-summer-berries.png"),
         (12.56, "WAKTU SAHUR", "Formula 3 Protein (Whey)", "Tambah dalam shake untuk protein lebih", "h2_f3.jpg", "pc-0242-my.png", None),
         (17.56, "WAKTU SAHUR", "Fibre Inulin", "Senang tambah serat dalam diet harian", "h3_fibre.jpg", "pc-2865-my.png", None),
         (21.74, "WAKTU SAHUR", "Multivitamin & Minerals", "Lengkapkan vitamin & mineral harian", "h4_multi.jpg", "pc-3115-my.png", None),
         (27.536, "WAKTU BERBUKA", "Herbal Aloe", "Campur air — segar, senang minum air lebih", "h5_aloe.jpg", "pc-0006-my.png", "pp-hac-original.png"),
         (32.0, "WAKTU BERBUKA", "Tea Mix", "6 kalori segelas · segar & bertenaga", "h6_tea.jpg", "pc-2121-my.png", "pp-htc-honey-ginger.png")]
SAHUR_AT, BERBUKA_AT, MAGHRIB_AT, OUTRO_AT, CTA_AT = 5.36, 26.0, 37.80, 42.34, 44.6
SEG = []
for i, it in enumerate(ITEMS):
    end = ITEMS[i + 1][0] if i + 1 < len(ITEMS) else MAGHRIB_AT
    if it[0] < BERBUKA_AT < end: end = BERBUKA_AT
    SEG.append((it[0], end))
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


LIFE = [photo_card(cover("img/" + it[4], 800, 470), 800, 470) for it in ITEMS]
# saiz relatif sebenar: F1 & Aloe paling tinggi; F3, Fibre, Tea Mix ~separuh; Multivitamin rendah sikit dari F3
REL = [1.0, 0.55, 0.55, 0.48, 1.0, 0.55]
PACK = [cutout(L + it[5], int(320 * r)) for it, r in zip(ITEMS, REL)]
BASE = 1170  # garis dasar bawah produk
PREP = [cutout(L + it[6], int(320 * r * 0.7)) if it[6] else None for it, r in zip(ITEMS, REL)]  # gelas lebih kecil dari pek
GAPX = 36
POS = []
for pk, pr in zip(PACK, PREP):
    tw = pk.width + (GAPX + pr.width if pr else 0); x0 = CX - tw / 2
    POS.append((x0 + pk.width / 2, x0 + pk.width + GAPX + pr.width / 2 if pr else None))
NAMES = [stext(f"{i + 1}. {it[2]}", fit(f"{i + 1}. {it[2]}", PF, 70, 860), ESP) for i, it in enumerate(ITEMS)]
POINTS = [pill(it[3], fit(it[3], XB, 40, 780), ESP, (255, 250, 242)) for it in ITEMS]
SECT = {k: pill(k, F(BLK, 40), CREAM, ESP if k == "WAKTU SAHUR" else CARAMEL) for k in ("WAKTU SAHUR", "WAKTU BERBUKA")}
fam = ImageEnhance.Sharpness(Image.open("img/Keluarga_hd.jpg").convert("RGB").resize((640, 640), Image.LANCZOS)).enhance(1.1)
FAMILY = photo_card(fam, 640, 640)
HOOK = [(stext("Sahur & Berbuka", F(PF, 96), ESP), 390, 0.0),
        (stext("dengan Herbalife", F(GV, 100), CARAMEL), 505, 0.6)]
HOOK_Q = pill("Apa yang saya amalkan?", F(XB, 46), CREAM, ESP)
THUMBS = [cutout(L + it[5], int(150 * r)) for it, r in zip(ITEMS, REL)]
SPL = {"WAKTU SAHUR": (stext("WAKTU", F(XB, 54), MOCHA, track=12), stext("SAHUR", F(BLK, 170), ESP), stext("sebelum subuh", F(PFI, 64), CARAMEL)),
       "WAKTU BERBUKA": (stext("WAKTU", F(XB, 54), MOCHA, track=12), stext("BERBUKA", F(BLK, 150), CARAMEL), stext("bila azan maghrib", F(PFI, 64), ESP))}
MG_T = stext("Lepas solat Maghrib,", F(PF, 76), ESP); MG_T2 = stext("baru makan berat", F(GV, 104), CARAMEL)
OUT_T = stext("Sekeluarga boleh", F(PF, 76), ESP); OUT_T2 = stext("amalkan sama-sama!", F(GV, 104), CARAMEL)
DISC = multiline(["Produk ini tidak bertujuan untuk mendiagnosis, merawat,", "menyembuh atau mencegah sebarang penyakit."], F(XB, 26), MOCHA)

def cta():
    im = Image.new("RGBA", (W, 440), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 30, W - 170, 420], 48, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 14, W - 170, 404], 48, fill=(255, 250, 242), outline=CARAMEL, width=5)
    d.text((CX, 95), "Nak dapatkan", font=F(PF, 66), fill=ESP, anchor="mm")
    d.text((CX, 190), "produk Herbalife?", font=F(GV, 92), fill=CARAMEL, anchor="mm")
    d.rounded_rectangle([CX - 240, 280, CX + 240, 366], 43, fill=ESP); d.text((CX, 323), "DM “PRODUK”", font=F(BLK, 52), fill=CREAM, anchor="mm")
    return im
CTA = cta()
DISC_PILL = Image.new("RGBA", (DISC.width + 50, DISC.height + 10), (0, 0, 0, 0))
ImageDraw.Draw(DISC_PILL).rounded_rectangle([0, 0, DISC_PILL.width - 1, DISC_PILL.height - 1], 24, fill=(30, 18, 12, 175))
DISC_W = multiline(["Produk ini tidak bertujuan untuk mendiagnosis, merawat,", "menyembuh atau mencegah sebarang penyakit."], F(XB, 26), CREAM)
DISC_PILL.alpha_composite(DISC_W, ((DISC_PILL.width - DISC_W.width) // 2, 5))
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

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi.mp3", "-map", "0:v", "-map", "1:a",
    "-af", "highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad",
    "-t", str(TOTAL), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy()
    if t < SAHUR_AT:                                               # hook
        o = ease((SAHUR_AT - t) / 0.3)
        for im, y, dl in HOOK:
            p = back((t - dl) / 0.5); paste(img, im, CX, y + 30 * (1 - min(p, 1)), min(1, ease((t - dl) / 0.3)) * o, 0.9 + 0.1 * min(p, 1.05))
        p = back((t - 0.3) / 0.6); paste(img, FAMILY, CX, 950, min(1, ease((t - 0.3) / 0.3)) * o, (0.85 + 0.15 * min(p, 1.03)) * 0.78)
        for j, th in enumerate(THUMBS):
            dl = 2.9 + j * 0.15; p = back((t - dl) / 0.4)
            paste(img, th, CX + (j - 2.5) * 140, 1375 - th.height / 2, min(1, ease((t - dl) / 0.2)) * o, 0.4 + 0.6 * min(p, 1.08))
        p = back((t - 1.5) / 0.4)
        paste(img, HOOK_Q, CX, 615, min(1, ease((t - 1.5) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.06))
    elif SAHUR_AT <= t < ITEMS[0][0] or BERBUKA_AT <= t < ITEMS[4][0]:   # section splash
        k = "WAKTU SAHUR" if t < BERBUKA_AT else "WAKTU BERBUKA"; a0 = SAHUR_AT if k == "WAKTU SAHUR" else BERBUKA_AT
        b0 = ITEMS[0][0] if k == "WAKTU SAHUR" else ITEMS[4][0]; lt = t - a0; o = ease((b0 - t) / 0.2)
        a, b, c = SPL[k]
        paste(img, a, CX, 560, ease(lt / 0.25) * o)
        p = back(lt / 0.4); paste(img, b, CX, 700, min(1, ease(lt / 0.2)) * o, 0.6 + 0.4 * min(p, 1.08))
        paste(img, c, CX, 840, ease((lt - 0.3) / 0.3) * o)
        if k == "WAKTU BERBUKA": paste(img, FAMILY, CX, 1130, ease((lt - 0.2) / 0.3) * o, 0.55)
    elif t < MAGHRIB_AT:                                           # products
        for i, (a, b) in enumerate(SEG):
            if a <= t < b:
                lt = t - a; o = ease((b - t) / 0.25); it = ITEMS[i]
                paste(img, SECT[it[1]], CX, 325, o)
                p = back(lt / 0.5); paste(img, LIFE[i], CX, 615 + 40 * (1 - min(p, 1)), min(1, ease(lt / 0.2)) * o, 0.85 + 0.15 * min(p, 1.03))
                p = back((lt - 0.35) / 0.45); paste(img, PACK[i], POS[i][0], BASE - PACK[i].height / 2 + 30 * (1 - min(p, 1)), min(1, ease((lt - 0.35) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.06))
                if PREP[i]:
                    q = back((lt - 0.6) / 0.45); paste(img, PREP[i], POS[i][1], BASE - PREP[i].height / 2, min(1, ease((lt - 0.6) / 0.2)) * o, 0.6 + 0.4 * min(q, 1.06))
                paste(img, NAMES[i], CX, 1225, ease((lt - 0.5) / 0.35) * o)
                paste(img, POINTS[i], CX, 1315, ease((lt - 1.0) / 0.35) * o)
    elif t < CTA_AT:                                               # outro: family
        o = ease((CTA_AT - t) / 0.3); lm = t - MAGHRIB_AT
        p = back(lm / 0.5); paste(img, FAMILY, CX, 760, min(1, ease(lm / 0.25)) * o, 0.85 + 0.15 * min(p, 1.03))
        if t < OUTRO_AT:                                           # makan berat lepas Maghrib
            om = ease((OUTRO_AT - t) / 0.25)
            paste(img, MG_T, CX, 1150, ease((lm - 0.3) / 0.3) * om)
            q = back((lm - 0.6) / 0.4); paste(img, MG_T2, CX, 1260, min(1, ease((lm - 0.6) / 0.2)) * om, 0.7 + 0.3 * min(q, 1.06))
        lt = t - OUTRO_AT
        if t >= OUTRO_AT: paste(img, OUT_T, CX, 1150, ease((lt - 0.1) / 0.3) * o)
        if t >= OUTRO_AT: q = back((lt - 0.6) / 0.4); paste(img, OUT_T2, CX, 1260, min(1, ease((lt - 0.6) / 0.2)) * o, 0.7 + 0.3 * min(q, 1.06))
    else:
        lt = t - CTA_AT; z = 0.95 + 0.05 * min(lt / 8, 1)
        paste(img, CH_BG, W / 2, H / 2 + 40, ease(lt / 0.6), z)
        p = ease((lt - 0.3) / 0.5); paste(img, CTA, W / 2, 1290 + 30 * (1 - p), p, 0.95 + 0.05 * p)
        paste(img, DISC_PILL, CX, 1545, ease((lt - 0.6) / 0.4))
    if ITEMS[0][0] <= t < CTA_AT: paste(img, DISC, CX, 1525, 0.85)
    for ph in PHR:
        if ph[0]["s"] - 0.05 <= t < ph[-1]["e"] + 0.25 and t < CTA_AT:
            k = max(j for j, w in enumerate(ph) if w["s"] - 0.05 <= t) if t >= ph[0]["s"] - 0.05 else 0
            paste(img, cap_img(ph, k), CX, 1430); break
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s")
