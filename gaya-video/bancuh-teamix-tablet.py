"""USJ Osaka travel vlog: merged clips + photos, elegant titles, location labels, hashtag end card."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SRC, OUT = 1080, 1920, 30, "base.mp4", "reel-bancuh-teamix.mp4"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK = (255, 255, 255), (255, 214, 120), (255, 170, 200)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
CX = (W - 60) / 2
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)

def txt(t, font, col, glow=False):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font)
    pad = 40; im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, 235))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    if glow:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((pad - l, pad - tp), t, font=font, fill=col + (200,))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col); return im

def label(t, sub=None):
    f = F(PFI, 54); fs = F(XB, 34); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    w = int(max(d.textlength(t, font=f), d.textlength(sub, font=fs) if sub else 0)) + 110; h = 96 + (52 if sub else 0)
    im = Image.new("RGBA", (w + 40, h + 44), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, w + 20, h + 26], 48, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 18, w + 20, h + 18], 48, fill=(25, 15, 22, 225), outline=GOLD + (200,), width=3)
    d.ellipse([46, 58, 62, 74], fill=GOLD); d.text((w / 2 + 30, 66), t, font=f, fill=WHITE, anchor="mm")
    if sub: d.text((w / 2 + 30, 122), sub, font=fs, fill=GOLD, anchor="mm")
    return im

def tag():
    im = Image.new("RGBA", (400, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 8, 390, 72], 32, fill=(25, 15, 22, 200), outline=GOLD + (170,), width=2)
    d.text((200, 40), "TEA MIX HERBALIFE", font=F(XB, 32), fill=GOLD, anchor="mm"); return im

TITLE = [(txt("Cara bancuh", F(PF, 96), WHITE), 330, 0.1), (txt("TEA MIX", F(BLK, 180), GOLD), 500, 0.35),
         (txt("HERBALIFE", F(BLK, 140), (140, 220, 90)), 670, 0.6), (txt("perisa honey ginger", F(GV, 100), WHITE, True), 820, 0.9)]
TITLE_END = 4.2
def pill(t, w):
    im = Image.new("RGBA", (W, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([CX - w / 2 + 30, 10, CX + w / 2 + 30, 100], 45, fill=(225, 30, 40))
    d.text((CX + 30, 56), t, font=F(XB, 50), fill=WHITE, anchor="mm"); return im
def badge(a, b):
    im = Image.new("RGBA", (W, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([CX - 260 + 30, 15, CX + 260 + 30, 155], 70, fill=(30, 120, 60), outline=GOLD, width=5)
    d.text((CX + 30, 70), a, font=F(XB, 62), fill=WHITE, anchor="mm"); d.text((CX + 30, 125), b, font=F(PFI, 40), fill=GOLD, anchor="mm"); return im
LABELS = [(4.4, 7.6, label("1. Sediakan air dalam mug"), 1400), (7.8, 11.5, label("2. Masukkan Tea Mix"), 1400),
          (11.7, 15.2, label("3. Kacau sampai sebati"), 1400), (15.6, 17.1, label("Siap untuk diminum!"), 1400)]
GAG_END = 17.1
GAG = [(15.7, badge("6 KALORI", "sahaja segelas"), 420)]
# why tablets: (start, end, [(img, y, delay)])
WHY = [(17.5, 20.3, [(txt("Kenapa saya ambil", F(PF, 84), WHITE), 1180, 0.0), (txt("TABLETS?", F(BLK, 170), GOLD), 1340, 0.35)]),
       (20.5, 23.4, [(txt("Sebab ada GAP nutrien", F(BLK, 82), WHITE), 1180, 0.0), (txt("yang badan perlukan", F(PFI, 76), GOLD), 1300, 0.4)]),
       (23.6, 26.5, [(txt("Makin berusia,", F(PF, 84), WHITE), 1180, 0.0), (txt("kena lah ADD ON!", F(BLK, 104), GOLD), 1320, 0.4)])]
END_AT = 33.0
PROD_AT = 26.6
DISC = Image.new("RGBA", (W, 60), (0, 0, 0, 0)); _d = ImageDraw.Draw(DISC)
_d.rounded_rectangle([90, 4, W - 150, 56], 18, fill=(0, 0, 0, 170))
_d.text((CX, 30), "This product is not intended to treat and cure any disease.", font=F(XB, 25), fill=(235, 235, 240), anchor="mm")
END = [(txt("Nak cuba Tea Mix", F(PF, 80), WHITE), 520, 0.0), (txt("& tablet Herbalife?", F(BLK, 88), GOLD), 650, 0.3),
       (txt("Boleh hubungi saya", F(GV, 120), PINK, True), 795, 0.6), (pill("DM “PRODUK”", 480), 940, 0.9), (DISC, 1480, 1.0)]

# ---------- product showcase ----------
U = "/root/.claude/uploads/3ae3b5b0-992e-568f-9118-f4bdb807456a/"
def back(v):
    v = min(max(v, 0), 1); c1 = 1.6; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
def prod_img(path, crop_frac=None):
    im = Image.open(U + path).convert("RGB")
    if crop_frac: im = im.crop((0, 0, int(im.width * crop_frac), im.height))
    a = np.asarray(im).astype(int); mask = (a.min(axis=2) < 232)
    ys, xs = np.where(mask); return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
PRODS = [("e8e6fd88-image.webp", "Tea Mix", None), ("8ca95a56-image.png", "Calcium Plus", None), ("34a7dbc5-image.jpg", "Multivitamin", None),
         ("45d0238c-image.webp", "Celactivo", None), ("7a2d8a44-image.jpg", "TurmeriX", None), ("b38193d5-image.jpg", "TC Formula", 0.62),
         ("a1387cea-image.jpg", "Omega 3", None)]
def tile(path, name, crop, w, h, fs):
    t = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0)); sh = Image.new("RGBA", t.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 22, w + 15, h + 22], 34, fill=(40, 60, 30, 90)); t.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(t); d.rounded_rectangle([15, 15, w + 15, h + 15], 34, fill=(255, 255, 255, 255), outline=(120, 190, 70, 255), width=4)
    p = prod_img(path, crop); sc = min((w - 40) / p.width, (h - fs - 70) / p.height); p = p.resize((int(p.width * sc), int(p.height * sc)), Image.LANCZOS)
    t.paste(p, (int(15 + (w - p.width) / 2), int(30 + (h - fs - 60 - p.height) / 2)))
    d.text((15 + w / 2, h - 10), name, font=F(BLK, fs), fill=(35, 95, 40), anchor="mm"); return t
TILES = [(tile(*PRODS[0], 500, 430, 44), W / 2, 680, 0.0)]
for k, (pth, nm, cr) in enumerate(PRODS[1:]):
    TILES.append((tile(pth, nm, cr, 285, 300, 30), W / 2 + (k - (k // 3) * 3 - 1) * 312, 1080 + (k // 3) * 318, 0.45 + 0.3 * k))
yy3 = np.linspace(0, 1, H)[:, None]
PBG = Image.fromarray(np.dstack([(250 - 18 * yy3).repeat(W, 1), (248 - 8 * yy3).repeat(W, 1), (238 - 30 * yy3).repeat(W, 1)]).astype(np.uint8)).convert("RGBA")
def ptxt(t, font, col):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font)
    im = Image.new("RGBA", (r - l + 60, b - tp + 60), (0, 0, 0, 0)); ImageDraw.Draw(im).text((30 - l, 30 - tp), t, font=font, fill=col); return im
PT1 = ptxt("Produk yang saya amalkan", F(PF, 70), (35, 95, 40)); PT2 = ptxt("setiap hari", F(GV, 110), (200, 140, 40))
def prod_frame(t):
    img = PBG.copy(); lt = t - PROD_AT
    p = ease(lt / 0.5); paste(img, PT1, W / 2, 300 + 20 * (1 - p), p); paste(img, PT2, W / 2, 405, ease((lt - 0.2) / 0.5))
    for im, cx, cy, dl in TILES:
        if lt - 0.3 - dl > 0:
            q = back((lt - 0.3 - dl) / 0.5); paste(img, im, cx, cy, min(1, ease((lt - 0.3 - dl) / 0.25)), 0.6 + 0.4 * min(q, 1.08))
    return img
WMG = ptxt("© haslina.nasir", F(XB, 30), (35, 95, 40))
WM = txt("© haslina.nasir", F(XB, 30), (255, 255, 255))
TAG = tag()

yy = np.linspace(0, 1, H)[:, None]
GRAD = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - yy / 0.62, 0, 1) ** 1.4 * 170).astype(np.uint8).repeat(W, 1)[..., None]]), "RGBA")

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a", "-shortest",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; img = Image.frombytes("RGB", (W, H), raw).convert("RGBA")
    if t >= PROD_AT: img = Image.blend(img, prod_frame(min(t, END_AT)), ease((t - PROD_AT) / 0.5))
    if t >= END_AT:
        e = ease((t - END_AT) / 0.7); bl = img.filter(ImageFilter.GaussianBlur(14))
        bl = Image.blend(bl, Image.new("RGBA", (W, H), (15, 8, 14, 255)), 0.45); img = Image.blend(img, bl, e)
    ga = max(ease((TITLE_END - t) / 0.5) if t < TITLE_END else 0, ease((t - END_AT) / 0.6) if t >= END_AT else 0)
    if ga > 0:
        g = GRAD if ga >= 1 else GRAD.copy(); 
        if ga < 1: g.putalpha(GRAD.getchannel("A").point(lambda v: int(v * ga)))
        img.alpha_composite(g)
    if t < TITLE_END:
        out = ease((TITLE_END - 0.1 - t) / 0.4)
        for im, y, dl in TITLE:
            p = ease((t - dl) / 0.7)
            if p > 0: paste(img, im, CX, y + 30 * (1 - p), p * out, 0.94 + 0.06 * p)
    elif t < END_AT:
        paste(img, TAG, CX, 200, ease((t - TITLE_END - 0.2) / 0.5) * ease((END_AT - t) / 0.4))
    for a, b, im, y in LABELS:
        if a <= t < b:
            p = ease((t - a) / 0.45); paste(img, im, CX + 40 * (1 - p), y, p * ease((b - t) / 0.3))
    for a0, b0, its in WHY:
        if a0 <= t < b0:
            o = ease((b0 - t) / 0.3)
            for im, y, dl in its:
                p = ease((t - a0 - dl) / 0.4)
                if p > 0: paste(img, im, CX, y + 20 * (1 - p), p * o, 1.12 - 0.12 * p)
    paste(img, WMG if PROD_AT + 0.3 <= t < END_AT else WM, CX, 1590, 0.85)
    if 15.5 <= t < GAG_END:
        o = ease((GAG_END - t) / 0.3)
        for st0, im, y in GAG:
            p = ease((t - st0) / 0.35)
            if p > 0: paste(img, im, CX, y + 20 * (1 - p), p * o, 1.15 - 0.15 * p)
    if t >= END_AT:
        for im, y, dl in END:
            p = ease((t - END_AT - dl) / 0.7)
            if p > 0: paste(img, im, CX, y + 30 * (1 - p), p, 0.94 + 0.06 * p)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("frames", n, "->", OUT)
