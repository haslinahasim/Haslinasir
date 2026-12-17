"""Topik 2: Jenis-Jenis Diet (PDF TPFM) — brown aesthetic, suara AI CH (1.05x), 6 diet: kad gambar dari PDF/Canva + cip + cop, prinsip defisit kalori, 3 kombinasi TPFM + flexible dieting, penutup "diet tak ada tarikh luput". Tiada DM CTA, tiada claim perubatan."""
import json, math, subprocess, sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
OUT = "reel-jenis-jenis-diet.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
CREAM, LATTE, CARAMEL, MOCHA, ESP = (247, 238, 225), (226, 205, 180), (184, 124, 74), (120, 80, 55), (58, 36, 26)
GOLD, GREEN, RED, BLUE = (240, 196, 120), (58, 128, 78), (186, 52, 46), (70, 130, 180)
CX = (W - 60) / 2
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.7; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
# ---------- latar ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
grad = (yy / H)[..., None]
base = np.array(CREAM) * (1 - grad) + np.array(LATTE) * grad
glow = np.exp(-(((xx - W / 2) / 650) ** 2 + ((yy - 820) / 800) ** 2))[..., None] * np.array([9, 7, 3])
vig = (1 - 0.18 * np.clip((((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2.2, 0, 1))[..., None]
grain = np.random.default_rng(3).normal(0, 3.0, (H, W, 1))
BG = Image.fromarray(np.clip((base + glow) * vig + grain, 0, 255).astype(np.uint8)).convert("RGBA")
dec = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(dec)
dd.ellipse([-260, -220, 380, 420], fill=CARAMEL + (34,)); dd.ellipse([760, 1500, 1360, 2100], fill=CARAMEL + (30,))
dd.ellipse([820, 160, 1100, 440], outline=CARAMEL + (70,), width=3); dd.ellipse([-80, 1600, 200, 1880], outline=CARAMEL + (60,), width=3)
BG.alpha_composite(dec.filter(ImageFilter.GaussianBlur(2)))
rng = np.random.default_rng(11)   # daun teh kecil terapung
LEAF = [(rng.uniform(40, W - 40), rng.uniform(250, 1650), rng.uniform(0, 6.28), rng.uniform(0.3, 0.7), [(120, 160, 90), CARAMEL, GOLD, (200, 170, 140)][k % 4]) for k in range(20)]

def stext(t, font, col, shadow=60, stroke=0, sc=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font, stroke_width=stroke); pad = 30
    im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 6), t, font=font, fill=(60, 35, 20, shadow), stroke_width=stroke)
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col, stroke_width=stroke, stroke_fill=sc); return im
def fit(t, path, size, maxw):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); f = F(path, size)
    while d.textlength(t, font=f) > maxw: f = F(path, f.size - 2)
    return f
def pill(t, font, fg, bg, padx=40, h=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=font); h = h or int(font.size * 1.8)
    im = Image.new("RGBA", (int(tw) + padx * 2 + 20, h + 24), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 16, tw + padx * 2 + 10, h + 16], h // 2, fill=(60, 35, 20, 90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, tw + padx * 2 + 10, h + 10], h // 2, fill=bg)
    d.text((10 + padx + tw / 2, 10 + h / 2), t, font=font, fill=fg, anchor="mm"); return im
def stamp(t, col, size=70, sub=None):
    f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f)
    hh = int(size * 1.9) + (50 if sub else 0)
    im = Image.new("RGBA", (int(tw) + 110, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, im.width - 8, im.height - 8], 22, fill=(255, 250, 242, 240), outline=col, width=8)
    d.rounded_rectangle([20, 20, im.width - 20, im.height - 20], 14, outline=col, width=3)
    d.text((im.width / 2, int(size * 0.95)), t, font=f, fill=col, anchor="mm")
    if sub: d.text((im.width / 2, hh - 52), sub, font=F(XB, 36), fill=MOCHA, anchor="mm")
    return im.rotate(-6, resample=Image.BICUBIC, expand=True)
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

def cut(path, hgt):
    p = Image.open(path).convert("RGBA"); p = p.crop(p.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())
    p = p.resize((int(p.width * hgt / p.height), hgt), Image.LANCZOS)
    im = Image.new("RGBA", (p.width + 60, p.height + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((70, 45, 25, 110), (30, 46), p.getchannel("A")); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(p, (30, 30)); return im
def chip(t, col, w=None, icon=None, f=None):
    f = f or F(XB, 44); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f); ic = 70 if icon else 0
    w = w or int(tw) + 90 + ic; h = 104
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 30, w + 20, h + 30], 30, fill=(60, 35, 20, 100)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, w + 20, h + 20], 30, fill=(255, 250, 242), outline=col, width=4)
    if icon:
        d.ellipse([46, 42, 106, 102], fill=col); cx, cy = 76, 72
        if icon == "ok": d.line([(cx - 15, cy + 1), (cx - 4, cy + 12), (cx + 16, cy - 12)], fill=CREAM, width=8, joint="curve")
        else: d.text((cx, cy), icon, font=F(BLK, 38), fill=CREAM, anchor="mm")
    d.text((20 + (w + ic) / 2 + (10 if icon else 0), 20 + h / 2), t, font=f, fill=ESP, anchor="mm"); return im



VO = 0.3; WD = json.load(open("words.json")); wt = lambda i: WD[i]["s"] + VO
TOTAL = WD[-1]["e"] + VO + 2.2
pop = lambda t, t0, d=0.35: back((t - t0) / d) if t >= t0 else 0
G = "/home/user/Haslinasir/gaya-video/"; PI = sys.argv[1] if len(sys.argv) > 1 else G + "gambar-jenis-diet/"

def photo(path, w, h, crop=None, border=14):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    r = max(w / im.width, h / im.height); im = im.resize((int(im.width * r * 1.12) + 1, int(im.height * r * 1.12) + 1), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    return im
def card(src, w, h, t, t0, rot=0):
    """kad gambar Ken Burns: src (imej sudah besar 12%), zoom perlahan"""
    z = 1 + 0.08 * min(max((t - t0) / 6, 0), 1); cw, ch = int(w * 1.12 / z), int(h * 1.12 / z)
    s = src.width / (w * 1.12); cx, cy = src.width / 2, src.height / 2
    fr = src.crop((int(cx - cw * s / 2), int(cy - ch * s / 2), int(cx + cw * s / 2), int(cy + ch * s / 2))).resize((w, h), Image.BILINEAR)
    im = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 46, w + 50, h + 56], 34, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).rounded_rectangle([26, 26, w + 54, h + 54], 34, fill=(255, 251, 245))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 24, fill=255); im.paste(fr, (40, 40), m)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True) if rot else im
def rcard(path, d):
    im = Image.open(path).convert("RGBA"); s = min(im.size); im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    im = im.resize((d, d), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2)); out = Image.new("RGBA", (d + 80, d + 80), (0, 0, 0, 0)); sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([30, 46, d + 50, d + 66], fill=(60, 35, 20, 120)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(out).ellipse([24, 24, d + 56, d + 56], fill=(255, 251, 245)); ImageDraw.Draw(out).ellipse([28, 28, d + 52, d + 52], outline=CARAMEL, width=4)
    m = Image.new("L", (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255); out.paste(im, (40, 40), m); return out

LOGO = rcard(G + "gambar-treat-meal/im-003.png", 230)
EC = photo(PI + "im-005.jpg", 760, 520, crop=(0, 160, 630, 876))
AT = photo(PI + "im-008.jpg", 760, 520)
KK = photo(PI + "im-010.jpg", 760, 520)
KT = photo(PI + "im-018.jpg", 760, 520)
IFI = rcard(PI + "if.png", 440); D365 = rcard(PI + "d365.png", 440)
HC = [photo(PI + "im-005.jpg", 300, 380, crop=(0, 160, 630, 876)), photo(PI + "im-008.jpg", 300, 380, crop=(120, 0, 820, 540)), photo(PI + "im-018.jpg", 300, 380)]

# ---------- hook (frame 0 penuh) ----------
def hook_static():
    im = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
    paste(im, pill("TOPIK 2", F(BLK, 46), CREAM, RED, padx=44), CX, 50)
    paste(im, stext("JENIS-JENIS", fit("JENIS-JENIS", BLK, 138, 820), ESP), CX, 185)
    paste(im, stext("Diet", F(GV, 230), CARAMEL, shadow=50), CX, 360)
    return im
HOOK = hook_static()
SIX = stamp("6 DIET!", RED, 70)
TPF = pill("TEAM POWERFIT MALAYSIA", F(BLK, 40), CREAM, ESP, padx=40)

def hdr(k, name):
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0))
    paste(im, pill(f"DIET {k}", F(BLK, 44), CREAM, ESP, padx=44), CX, 48)
    paste(im, stext(name, fit(name, BLK, 100, 840), ESP), CX, 170); return im
S = [wt(i) for i in (7, 19, 35, 49, 64, 80, 96)]
SC = [  # (nama, gambar, [(masa, teks, ikon, warna)], cop)
    ("EAT CLEAN", ("c", EC), [(wt(11), "Makanan dekat dengan asal", "ok", GREEN), (wt(17), "Tak diproses", "ok", GREEN)], None),
    ("ATKINS", ("c", AT), [(wt(22), "Sekat karbohidrat", "ok", GREEN), (wt(25), "Badan bakar lemak", "ok", GREEN)], (wt(28), "SUSAH JANGKA PANJANG", CARAMEL)),
    ("KIRA KALORI", ("c", KK), [(wt(41), "Ramai tak kisah khasiat", "!", RED)], (wt(47), "AWAS MALNUTRISI!", RED)),
    ("KETO", ("c", KT), [(wt(52), "Tinggi lemak", "ok", GREEN), (wt(54), "Rendah karbo", "ok", GREEN)], (wt(56), "KIRA BETUL-BETUL!", RED)),
    ("PUASA INTERMITTENT", ("r", IFI), [(wt(67), "Atur bila makan & berhenti", "ok", GREEN), (wt(73), "Biasanya 12–16 jam", "ok", GREEN)], None),
    ("DIET 365 HARI", ("r", D365), [(wt(91), "Diet hari-hari…", "!", RED), (wt(93), "…tapi tak kurus-kurus", "!", RED)], (wt(88), "PALING BAHAYA!", RED)),
]
HDRS = [hdr(i + 1, s[0]) for i, s in enumerate(SC)]
CHIPS = [[chip(c[1], c[3], icon=c[2]) for c in s[2]] for s in SC]
STAMPS = [stamp(s[3][1], s[3][2], 54) if s[3] else None for s in SC]

# prinsip
P0, P1 = wt(96), wt(104)
PR1 = stext("Semua diet, prinsipnya SAMA:", fit("Semua diet, prinsipnya SAMA:", XB, 60, 820), ESP)
def pcard():
    im = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 40, W - 170, 300], 48, fill=(30, 18, 12, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 20, W - 170, 280], 48, fill=ESP); d.rounded_rectangle([128, 38, W - 188, 262], 36, outline=GOLD + (150,), width=2)
    d.text((CX, 100), "DEFISIT", font=F(BLK, 110), fill=GOLD, anchor="mm"); d.text((CX, 210), "KALORI", font=F(BLK, 90), fill=CREAM, anchor="mm"); return im
PRC = pcard()
CMP = [rcard(PI + "im-033.jpg", 1)] if False else None
# TPFM
T0, TM, TE = wt(104), wt(127), wt(152)
# ---------- suntikan Mounjaro (klien tambah) ----------
TJ, TF = wt(152), wt(193)
MJ = [pill("SUNTIKAN KURUS?", F(BLK, 44), CREAM, RED, padx=44), stext("Mounjaro", F(GV, 150), ESP, shadow=50)]
INJ = rcard(PI + "inject.png", 280)
MJC = [(wt(162), chip("Tak cukup protein = boleh kurang otot", RED, icon="!", f=F(XB, 38))),
       (wt(169), chip("Nak ambil? Tak ada masalah", GREEN, icon="ok", f=F(XB, 38))),
       (wt(176), chip("Tetap perlukan meal replacement", GREEN, icon="ok", f=F(XB, 38))),
       (wt(182), chip("Bantu sokong pengambilan protein", GREEN, icon="ok", f=F(XB, 38)))]
MJS = stamp("MASIH BOLEH JOIN PROGRAM!", RED, 50)
# ---------- pengalaman CH (penutup) ----------
TK = wt(208)
KH = pill("PENGALAMAN SAYA", F(BLK, 44), CREAM, ESP, padx=44)
K20 = stext("20 TAHUN", F(BLK, 150), CARAMEL)
KM = chip("Makan macam biasa", GREEN, icon="ok")
def kcard():
    w, h = 820, 300; im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 34, w + 20, h + 34], 40, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, w + 20, h + 20], 40, fill=ESP); d.rounded_rectangle([36, 36, w + 4, h + 4], 30, outline=GOLD + (150,), width=2)
    p = cut(PI + "pc-4470-my.png", 250); im.alpha_composite(p, (40, 20 + (h - p.height) // 2 + 10))
    x = 20 + 290 + (w - 300) / 2
    d.text((x, 20 + 80), "Ganti 1–2 meal", font=F(BLK, 58), fill=GOLD, anchor="mm")
    d.text((x, 20 + 160), "dengan meal replacement", font=fit("dengan meal replacement", XB, 40, 430), fill=CREAM, anchor="mm")
    d.text((x, 20 + 225), "Herbalife", font=F(GV, 80), fill=GOLD, anchor="mm"); return im
KC2 = kcard()
KS = [pill("SIMPLE", F(BLK, 50), CREAM, GREEN, padx=46), pill("MUDAH", F(BLK, 50), CREAM, BLUE, padx=46)]
KK2 = stamp("KEKAL SAMPAI BILA-BILA!", RED, 52)
def disc():
    f = F(XB, 26); l1 = "Produk ini tidak bertujuan untuk mendiagnosis, merawat,"; l2 = "menyembuh atau mencegah sebarang penyakit."
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = int(max(d.textlength(l1, font=f), d.textlength(l2, font=f))) + 60
    im = Image.new("RGBA", (w, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, 95], 26, fill=(40, 25, 18, 200))
    d.text((w / 2, 30), l1, font=f, fill=CREAM, anchor="mm"); d.text((w / 2, 66), l2, font=f, fill=CREAM, anchor="mm"); return im
DISC = disc()
MJN = pill("Ambil di bawah nasihat doktor", F(XB, 30), CREAM, ESP, padx=30)
# ---------- konsep meal replacement ----------
MRH = [stext("KONSEP", F(BLK, 64), ESP), stext("Meal Replacement", fit("Meal Replacement", GV, 130, 840), CARAMEL, shadow=50)]
def tile(num, label, path):
    w, h = 360, 260; im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 32, w + 20, h + 32], 36, fill=(60, 35, 20, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, w + 20, h + 20], 36, fill=(255, 250, 242), outline=CARAMEL, width=4)
    try: r = rcard(path, 150)
    except Exception: r = Image.new("RGBA", (250, 250), (0, 0, 0, 0))
    im.alpha_composite(r, (0, 20 + (h - r.height) // 2 + 6))
    d.text((282, 20 + h / 2 - 40), num, font=fit(num, BLK, 92, 170), fill=RED, anchor="mm")
    d.text((282, 20 + h / 2 + 52), label, font=fit(label, XB, 44, 170), fill=ESP, anchor="mm"); return im
MRT = [(wt(135), tile("2x", "Shake", PI + "pp-f1-summer-berries.png")), (wt(138), tile("1x", "Meal", PI + "mealplan.png")),
       (wt(140), tile("1x", "Snacking", PI + "snack.png")), (wt(142), tile("1x", "Buah", PI + "buah.png")),
       (wt(144), tile("3L", "Air", PI + "air.png")), (wt(148), tile("30 min", "Bersenam", PI + "senam.png"))]
K3 = pill("3 KOMBINASI", F(BLK, 48), CREAM, RED, padx=46)
KC = [(wt(112), chip("Kalori individu", GREEN, w=640, icon="ok")), (wt(114), chip("Macros & micros", GREEN, w=640, icon="ok")), (wt(118), chip("Saiz hidangan", GREEN, w=640, icon="ok"))]
FLX = stamp("FLEXIBLE DIETING", CARAMEL, 62)
NASI = chip("Nasi pun boleh, dalam moderation", ESP, f=F(XB, 40))
# penutup
def endc():
    im = Image.new("RGBA", (W, 560), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([100, 40, W - 160, 530], 48, fill=(30, 18, 12, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([100, 20, W - 160, 510], 48, fill=ESP); d.rounded_rectangle([118, 38, W - 178, 492], 36, outline=GOLD + (150,), width=2)
    d.text((CX, 115), "Diet terbaik?", font=F(GV, 120), fill=GOLD, anchor="mm")
    d.text((CX, 235), "Diet yang TAK ADA", font=fit("Diet yang TAK ADA", BLK, 66, 720), fill=CREAM, anchor="mm")
    d.text((CX, 320), "TARIKH LUPUT", font=F(BLK, 84), fill=GOLD, anchor="mm")
    paste(im, pill("sebab dah jadi gaya hidup selamanya!", fit("sebab dah jadi gaya hidup selamanya!", XB, 38, 640), ESP, CREAM, padx=30), CX, 430); return im
END = endc()

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "music_soft.wav", "-i", "narasi.wav", "-filter_complex",
    f"[2:a]adelay={int(VO*1000)}:all=1,highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-15:TP=-1.5,apad,asplit[v][sc];"
    f"[1:a]aloop=loop=-1:size=2e9,volume=1.6,atrim=0:{TOTAL},afade=t=in:d=0.5[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];"
    f"[v][md]amix=inputs=2:duration=first:normalize=0,atrim=0:{TOTAL},afade=t=out:st={TOTAL-1.5}:d=1.5,alimiter=limit=0.95,aresample=48000[a]", "-map", "0:v", "-map", "[a]",
    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
def fade(t, a, b, d=0.25): return ease((t - a) / d) * (1 - ease((t - b + d) / d))
for fi in range(int(TOTAL * FPS)):
    t = fi / FPS; img = BG.copy(); dl = ImageDraw.Draw(img)
    for (x, y, ph, sp, col) in LEAF[:12]:
        yy2 = (y - t * 30 * sp) % 1500 + 250; dl.ellipse([x - 7 + 6 * math.sin(t + ph), yy2 - 4, x + 7 + 6 * math.sin(t + ph), yy2 + 4], fill=col + (90,))
    if t < S[0]:
        a = 1 - ease((t - S[0] + 0.3) / 0.3) if t > S[0] - 0.3 else 1
        paste(img, HOOK, W / 2, 300 + 260, a=a)
        for j, (dx, rot) in enumerate([(-270, 7), (0, 0), (270, -7)]):
            c = card(HC[j], 300, 380, t, 0, rot=rot); paste(img, c, CX + dx, 1080 + (30 if j != 1 else 0), a=a)
        paste(img, TPF, CX, 1400, a=a)
        if t > wt(4): paste(img, SIX, CX + 230, 1290, sc=pop(t, wt(4), 0.45), a=a)
    for k in range(6):
        a0, a1 = S[k], S[k + 1]
        if not (a0 <= t < a1): continue
        a = fade(t, a0, a1); u = ease((t - a0) / 0.4)
        paste(img, HDRS[k], W / 2 + 60 * (1 - u), 300 + 130, a=a)
        kind, src = SC[k][1]
        if kind == "c": paste(img, card(src, 760, 520, t, a0, rot=-2 if k % 2 else 2), CX, 820, a=a, sc=0.9 + 0.1 * u)
        else: paste(img, src, CX, 800, a=a, sc=0.9 + 0.1 * u)
        for j, (ct, *_ ) in enumerate(SC[k][2]):
            if t >= ct: paste(img, CHIPS[k][j], CX, 1170 + j * 120, sc=pop(t, ct), a=a)
        if SC[k][3] and t >= SC[k][3][0]:
            sy = 1430 if k != 5 else 1060
            paste(img, STAMPS[k], CX + (60 if k != 5 else 150), sy, sc=pop(t, SC[k][3][0], 0.45), a=a)
    if P0 <= t < P1:
        a = fade(t, P0, P1); paste(img, PR1, CX, 760, a=a * ease((t - P0) / 0.35)); paste(img, PRC, W / 2, 960, sc=pop(t, wt(102), 0.45), a=a)
        paste(img, LOGO, CX, 470, sc=0.8 * pop(t, P0, 0.4), a=a)
    if T0 <= t < TM:
        a = fade(t, T0, TM); paste(img, LOGO, CX, 470, a=a, sc=0.8)
        paste(img, TPF, CX, 660, a=a * ease((t - T0) / 0.3))
        if t >= wt(110): paste(img, K3, CX, 780, sc=pop(t, wt(110)), a=a)
        for j, (ct, c) in enumerate(KC):
            if t >= ct: paste(img, c, CX, 905 + j * 118, sc=pop(t, ct), a=a)
        if t >= wt(120): paste(img, FLX, CX, 1290, sc=pop(t, wt(120), 0.45), a=a)
        if t >= wt(122): paste(img, NASI, CX, 1440, sc=pop(t, wt(122)), a=a)
    if TM <= t < TE:
        a = fade(t, TM, TE); u = ease((t - TM) / 0.4)
        paste(img, TPF, CX, 330, a=a * u); paste(img, MRH[0], CX, 425, a=a * u); paste(img, MRH[1], CX, 535, sc=0.9 + 0.1 * u, a=a * u)
        for j, (ct, tl) in enumerate(MRT):
            if t >= ct: paste(img, tl, CX + (-190 if j % 2 == 0 else 190), 790 + (j // 2) * 280, sc=pop(t, ct, 0.4), a=a)
    if TJ <= t < TF:
        a = fade(t, TJ, TF); u = ease((t - TJ) / 0.4)
        paste(img, MJ[0], CX, 330, a=a * u); paste(img, MJ[1], CX, 445, sc=0.9 + 0.1 * u, a=a * u)
        paste(img, INJ, CX, 690, sc=pop(t, TJ + 0.2, 0.45), a=a)
        for j, (ct, c) in enumerate(MJC):
            if t >= ct: paste(img, c, CX, 950 + j * 112, sc=pop(t, ct), a=a)
        if t >= wt(186): paste(img, MJS, CX, 1415, sc=pop(t, wt(186), 0.45), a=a)
        paste(img, MJN, CX, 1530, a=a * ease((t - TJ - 0.5) / 0.4))
    if TF <= t < TK:
        a = 1 - ease((t - TK + 0.3) / 0.3) if t > TK - 0.3 else 1
        paste(img, LOGO, CX, 560, sc=0.75 * pop(t, TF, 0.4), a=a); paste(img, END, W / 2, 950, sc=pop(t, TF + 0.1, 0.5), a=a)
    if t >= TK:
        u = ease((t - TK) / 0.4)
        paste(img, KH, CX, 330, a=u)
        if t >= wt(212): paste(img, K20, CX, 470, sc=pop(t, wt(212), 0.45))
        if t >= wt(215): paste(img, KM, CX, 650, sc=pop(t, wt(215)))
        if t >= wt(219): paste(img, KC2, CX, 880, sc=pop(t, wt(219), 0.45))
        if t >= wt(228): paste(img, KS[0], CX - 150, 1130, sc=pop(t, wt(228)))
        if t >= wt(229): paste(img, KS[1], CX + 150, 1130, sc=pop(t, wt(229)))
        if t >= wt(232): paste(img, KK2, CX, 1280, sc=pop(t, wt(232), 0.45))
        if t >= wt(223): paste(img, DISC, CX, 1480, a=ease((t - wt(223)) / 0.4))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", OUT, TOTAL)
