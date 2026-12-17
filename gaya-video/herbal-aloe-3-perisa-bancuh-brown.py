"""3 perisa Herbal Aloe Concentrate + cara bancuh + tip mix Tea Mix (ikut label katalog MY) — brown aesthetic, pek & minuman dari herbalife-library, suara AI CH, kapsyen, penafian produk, CTA DM PRODUK."""
import json, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, OUT = 1080, 1920, 30, "reel-herbal-aloe-3-perisa.mp4"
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

words = json.load(open("words.json")); CAPW = json.load(open("cap.json"))
WT = {i: w["s"] for i, w in enumerate(words)}
TOTAL = words[-1]["e"] + 2.8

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

FL = [("Original", "Herbal Aloe Concentrate", "dl/pc-0006-my.png", "dl/pp-hac-original.png", (88, 150, 80)),
      ("Mandarin", "dengan chamomile", "dl/pc-2631-my.png", "dl/pp-hac-mandarin.png", (230, 130, 40)),
      ("Mango", "Herbal Aloe Concentrate", "dl/pc-1065-my.png", "dl/pp-hac-mango.png", (220, 165, 30))]
PACK_S = [cut(f[2], 430) for f in FL]; PACK_B = [cut(f[2], 620) for f in FL]; PACK_XS = [cut(f[2], 200) for f in FL]
TEA = cut("dl/pc-2121-my.png", 330)
CUP_B = [cut(f[3], 500) for f in FL]; CUP_M = [cut(f[3], 300) for f in FL]; CUP_S = [cut(f[3], 230) for f in FL]

def blob(col, r=330):
    im = Image.new("RGBA", (r * 2 + 80, r * 2 + 80), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse([40, 40, 40 + 2 * r, 40 + 2 * r], fill=col + (60,))
    ImageDraw.Draw(im).ellipse([70, 70, 10 + 2 * r, 10 + 2 * r], outline=col + (150,), width=4); return im
BLOB = [blob(f[4]) for f in FL]
HDR = lambda t, col=ESP: pill(t, F(BLK, 42), CREAM, col, padx=46)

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

# ---------- langkah bancuh ----------
def step_card(n, title, sub, h=270, w=880):
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 32, w + 20, h + 32], 40, fill=(60, 35, 20, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, w + 20, h + 20], 40, fill=(255, 251, 245), outline=CARAMEL, width=4)
    d.ellipse([46, 46, 126, 126], fill=ESP); d.text((86, 86), str(n), font=F(BLK, 50), fill=CREAM, anchor="mm")
    d.text((395, 20 + h / 2 - 34), title, font=fit(title, BLK, 56, 490), fill=ESP, anchor="lm")
    d.text((395, 20 + h / 2 + 38), sub, font=fit(sub, XB, 36, 490), fill=MOCHA, anchor="lm"); return im
STEPS = [step_card(1, "Goncang botol", "sebelum guna"), step_card(2, "3 penutup", "= 15 ml"), step_card(3, "+ 120 ml air", "kacau & siap!")]
def capdraw():
    im = Image.new("RGBA", (90, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, 82, 62], 12, fill=(245, 245, 245), outline=(120, 170, 90), width=5)
    for k in range(6): d.line([(18 + k * 11, 14), (18 + k * 11, 56)], fill=(200, 205, 200), width=3)
    return im
CAPI = capdraw()
def spoon(rot):
    im = Image.new("RGBA", (260, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([118, 20, 136, 150], 9, fill=(170, 170, 178)); d.ellipse([84, 130, 172, 220], fill=(190, 190, 198), outline=(140, 140, 150), width=3)
    d.ellipse([104, 150, 152, 196], fill=(150, 95, 50))                                   # serbuk teh
    return im.rotate(rot, resample=Image.BICUBIC)
def glass(p, hot):
    im = Image.new("RGBA", (220, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    top, bot = 30, 230; lvl = bot - (bot - top - 30) * p
    def xw(y): return 30 + (y - top) * 0.12, 190 - (y - top) * 0.12
    if p > 0:
        a, b = xw(lvl); c, e = xw(bot); d.polygon([(a, lvl), (b, lvl), (e, bot), (c, bot)], fill=(150, 200, 235, 170) if not hot else (235, 190, 150, 170))
    d.line([(30, top), (54, bot), (166, bot), (190, top)], fill=(120, 110, 105), width=6, joint="curve")
    return im
def swirl(t):
    im = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(3):
        a0 = t * 360 + k * 120; d.arc([30, 30, 170, 170], a0, a0 + 70, fill=CARAMEL, width=8)
    return im

def cap_img(ws, k):
    f = F(XB, 48); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); txt = " ".join(w["w"] for w in ws)
    while d.textlength(txt, font=f) > 820: f = F(XB, f.size - 2)
    tw = d.textlength(txt, font=f); im = Image.new("RGBA", (int(tw) + 90, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 12, tw + 90, 108], 40, fill=ESP + (232,)); x = 45
    for i, w in enumerate(ws):
        d.text((x, 60), w["w"], font=f, fill=GOLD if i == k else CREAM, anchor="lm"); x += d.textlength(w["w"] + " ", font=f)
    return im
def phrases(ws, n=4):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= n or w["w"][-1] in ".,!?": out.append(cur); cur = []
    if cur: out.append(cur)
    return out
PHR = phrases(CAPW); CAPC = {}

def disc():
    t1, t2 = "Produk ini tidak bertujuan untuk mendiagnosis, merawat,", "menyembuh atau mencegah sebarang penyakit."
    f = F(XB, 27); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t1, font=f)
    im = Image.new("RGBA", (int(tw) + 50, 84), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, tw + 50, 83], 26, fill=(58, 36, 26, 190))
    d.text((25 + tw / 2, 24), t1, font=f, fill=CREAM, anchor="mm"); d.text((25 + tw / 2, 60), t2, font=f, fill=CREAM, anchor="mm"); return im
DISC = disc()

def cta():
    im = Image.new("RGBA", (W, 470), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 30, W - 170, 440], 48, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 14, W - 170, 424], 48, fill=ESP); d.rounded_rectangle([128, 32, W - 188, 406], 36, outline=GOLD + (150,), width=2)
    d.text((CX, 100), "Nak dapatkan", font=F(PF, 66), fill=CREAM, anchor="mm")
    d.text((CX, 200), "produk Herbalife?", font=fit("produk Herbalife?", GV, 100, 740), fill=GOLD, anchor="mm")
    d.rounded_rectangle([CX - 250, 280, CX + 250, 376], 48, fill=CREAM); d.text((CX, 328), "DM “PRODUK”", font=F(BLK, 56), fill=ESP, anchor="mm")
    return im
CTA = cta()

# ---------- masa babak ----------
# ayat "habiskan dalam 30 hari" dibuang (klien) — peta indeks lama → baharu
WT = {i: words[i if i <= 60 else i - 6]["s"] for i in list(range(61)) + list(range(67, 93))}
T_P1, T_P2, T_P3, T_AV, T_CB, T_INFO, T_TIP, T_Q, T_CTA = WT[7] - 0.1, WT[9] - 0.1, WT[11] - 0.1, WT[13] - 0.1, WT[18] - 0.1, WT[46] - 0.1, WT[67] - 0.1, WT[81] - 0.1, WT[86] - 0.05
T_FLAV = [T_P1, T_P2, T_P3]; T_END = [T_P2, T_P3, T_AV]
H_K = stext("KENALI", F(BLK, 150), ESP); H_TEA = stext("Herbal Aloe", fit("Herbal Aloe", GV, 210, 880), (78, 140, 70)); H_HB = stext("HERBALIFE", F(BLK, 112), CARAMEL)
H_3 = pill("3 PERISA", F(BLK, 46), CREAM, (78, 140, 70), padx=44)
NAME = [stext(f[0], fit(f[0], PF, 120, 820), ESP) for f in FL]; SUB = [stext(f[1], fit(f[1], PFI, 56, 820), f[4]) for f in FL]
NUM = [HDR(f"PERISA {k + 1}", FL[k][4]) for k in range(3)]
LBL = [pill(f[0], F(BLK, 34), CREAM, f[4], padx=26) for f in FL]
AV_T = stext("Semua diperbuat", F(PF, 80), ESP); AV_T2 = stext("daripada aloe vera", F(GV, 110), (88, 150, 80))
HALAL = chip("Halal (IFANCA)", GREEN, icon="ok", f=F(XB, 40))
T_CB_T = stext("Cara Bancuh", F(PF, 96), ESP); T_CB_S = stext("senang je!", F(GV, 100), CARAMEL)
INFO = [chip("Sebelum atau selepas makan", CARAMEL, w=860, icon="1", f=F(XB, 40)), chip("2 kali sehari (dewasa)", CARAMEL, w=860, icon="2", f=F(XB, 40)),
        chip("Lepas buka, simpan dalam peti sejuk", BLUE, w=860, icon="3", f=F(XB, 38))]
PLUS = stext("+", F(BLK, 130), CARAMEL)
TIP_T = stext("boleh mix dengan Tea Mix!", fit("boleh mix dengan Tea Mix!", PFI, 66, 860), ESP); TIP_S = stext("lagi sedap, lagi segar!", fit("lagi sedap, lagi segar!", GV, 110, 860), CARAMEL)
Q_T = stext("Anda suka perisa", F(PF, 80), ESP); Q_T2 = stext("yang mana?", F(GV, 120), CARAMEL); Q_C = pill("Komen 1, 2 atau 3!", F(BLK, 44), CREAM, ESP, padx=40)
SHARE = pill("SHARE dengan kawan anda!", F(BLK, 40), CREAM, CARAMEL, padx=40)
NUMP = [pill(str(k + 1), F(BLK, 44), CREAM, FL[k][4], padx=22) for k in range(3)]

def sc_alpha(t, st, en, fo=0.3):
    return ease((t - st) / 0.35) * (1 - ease((t - en) / fo))

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi.wav", "-stream_loop", "-1", "-i", "music_soft.wav", "-filter_complex",
    "[1:a]highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad,asplit[v][sc];"
    "[2:a]volume=1.6[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=" + f"{TOTAL - 1.2:.2f}" + ":d=1.2,alimiter=limit=0.9[a]",
    "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

def row3(img, imgs, y, t0, a, dy, gap=300, lbl=None, ly=None):
    for k in range(3):
        q = (t0 - k * 0.12) / 0.45
        paste(img, imgs[k], CX + (k - 1) * gap, y + dy, a * ease(q), back(q))
        if lbl: paste(img, lbl[k], CX + (k - 1) * gap, ly + dy, a * ease(q))

for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy(); d = ImageDraw.Draw(img)
    for (x, y, ph, sp, col) in LEAF:
        y2 = (y - t * 20 * sp) % 1500 + 220; x2 = x + 16 * math.sin(t * 0.7 + ph)
        d.ellipse([x2 - 13, y2 - 6, x2 + 13, y2 + 6], fill=col + (90,))
    # HOOK — tajuk penuh dari frame pertama (thumbnail WhatsApp)
    if t < T_P1 + 0.35:
        o = 1 - ease((t - T_P1) / 0.35); br = 1 + 0.015 * math.sin(t * 3)
        paste(img, H_K, CX, 360, o, br)
        paste(img, H_TEA, CX, 540, o)
        paste(img, H_HB, CX, 715, o)
        q = (t - WT[4] + 0.1) / 0.45; paste(img, H_3, CX, 845, o * ease(q), back(q))
        for k in range(3):
            paste(img, PACK_S[k], CX + (k - 1) * 250, 1125 + 10 * math.sin(t * 2 + k), o, 0.95)
    # PERISA 1–3
    for k in range(3):
        st, en = T_FLAV[k], T_END[k]
        if not (st <= t < en + 0.3): continue
        a = sc_alpha(t, st, en); p = (t - st) / 0.45; dy = -50 * ease((t - en) / 0.3)
        paste(img, NUM[k], CX, 330 + dy, a, back(p))
        paste(img, BLOB[k], CX, 800 + dy, a * 0.9, 0.85 + 0.15 * ease(p))
        paste(img, PACK_B[k], CX - 190, 790 + dy + 60 * (1 - ease(p)), a, rot=2 * math.sin(t * 1.5))
        paste(img, CUP_B[k], CX + 170, 860 + dy, a * ease((t - st - 0.2) / 0.35), back((t - st - 0.2) / 0.4))
        paste(img, NAME[k], CX, 1185 + dy + 40 * (1 - ease(p)), a)
        paste(img, SUB[k], CX, 1295 + dy, a * ease((t - st - 0.2) / 0.4))
    # ALOE VERA
    if T_AV <= t < T_CB + 0.3:
        a = sc_alpha(t, T_AV, T_CB); dy = -50 * ease((t - T_CB) / 0.3)
        paste(img, AV_T, CX, 360 + dy, a); paste(img, AV_T2, CX, 470 + dy, a * ease((t - WT[15]) / 0.4))
        row3(img, CUP_M, 780, t - T_AV, a, dy, lbl=LBL, ly=975)
        paste(img, HALAL, CX, 1150 + dy, a * ease((t - T_AV - 0.8) / 0.4))
    # CARA BANCUH
    if T_CB <= t < T_INFO + 0.3:
        a = sc_alpha(t, T_CB, T_INFO); dy = -50 * ease((t - T_INFO) / 0.3)
        paste(img, T_CB_T, CX - 90, 330 + dy, a); paste(img, T_CB_S, CX + 250, 420 + dy, a * ease((t - T_CB - 0.3) / 0.4))
        for k, (ti, y) in enumerate([(WT[23], 640), (WT[27], 930), (WT[35], 1220)]):
            q = (t - ti + 0.1) / 0.45
            if q <= 0: continue
            aa = a * ease(q); yy0 = y + dy + 60 * (1 - ease(q)); paste(img, STEPS[k], CX, yy0, aa)
            ix = CX - 235
            if k == 0:
                sh = 14 * math.sin((t - ti) * 22) if t < WT[26] + 0.6 else 0
                paste(img, PACK_XS[0], ix - 20 + sh, yy0, aa, 1.05, rot=sh * 0.8)
            elif k == 1:
                paste(img, PACK_XS[0], ix - 70, yy0, aa, 0.95)
                for c in range(3):
                    qq = (t - WT[29] - c * 0.18) / 0.3
                    if qq > 0: paste(img, CAPI, ix + 15 + (c % 2) * 30, yy0 - 55 + c * 50, aa * ease(qq), back(qq) * 0.75)
            else:
                paste(img, CUP_S[0], ix - 10, yy0 + 5, aa, 0.9); paste(img, swirl(t - ti), ix - 15, yy0 - 10, aa * ease((t - WT[43]) / 0.3) * 0.9, 0.6)
    # INFO (ikut label)
    if T_INFO <= t < T_TIP + 0.3:
        a = sc_alpha(t, T_INFO, T_TIP); dy = -50 * ease((t - T_TIP) / 0.3)
        paste(img, HDR("IKUT LABEL", MOCHA), CX, 330 + dy, a, back((t - T_INFO) / 0.45))
        row3(img, CUP_S, 560, t - T_INFO, a, dy, gap=280)
        for k, ti in enumerate([WT[48], WT[52], WT[57]]):
            q = (t - ti) / 0.45; paste(img, INFO[k], CX, 820 + 160 * k + dy + 50 * (1 - ease(q)), a * ease(q))
    # TIPS mix Tea Mix
    if T_TIP <= t < T_Q + 0.3:
        a = sc_alpha(t, T_TIP, T_Q); dy = -50 * ease((t - T_Q) / 0.3)
        paste(img, HDR("TIPS", RED), CX, 330 + dy, a, back((t - T_TIP) / 0.45))
        q1 = (t - WT[68]) / 0.45; paste(img, PACK_S[0], CX - 260, 720 + dy, a * ease(q1), back(q1) * 1.05)
        q2 = (t - WT[72]) / 0.35; paste(img, PLUS, CX, 730 + dy, a * ease(q2), back(q2))
        q3 = (t - WT[73]) / 0.45; paste(img, TEA, CX + 250, 730 + dy, a * ease(q3), back(q3))
        paste(img, TIP_T, CX, 1040 + dy, a * ease((t - WT[70]) / 0.4))
        paste(img, TIP_S, CX, 1180 + dy, a * ease((t - WT[77]) / 0.4), back((t - WT[77]) / 0.45))
    # SOALAN
    if T_Q <= t < T_CTA + 0.3:
        a = sc_alpha(t, T_Q, T_CTA); dy = -50 * ease((t - T_CTA) / 0.3)
        paste(img, Q_T, CX, 360 + dy, a); paste(img, Q_T2, CX, 480 + dy, a * ease((t - T_Q - 0.25) / 0.4))
        for k in range(3):
            q = (t - T_Q - 0.15 - k * 0.1) / 0.4
            paste(img, CUP_M[k], CX + (k - 1) * 300, 800 + dy, a * ease(q), back(q))
            paste(img, NUMP[k], CX + (k - 1) * 300, 990 + dy, a * ease(q))
        paste(img, Q_C, CX, 1150 + dy, a * ease((t - T_Q - 0.4) / 0.3), back((t - T_Q - 0.4) / 0.4))
    # CTA
    if t >= T_CTA:
        p = (t - T_CTA) / 0.5
        for k in range(3):
            q = (t - T_CTA - k * 0.12) / 0.45; paste(img, PACK_S[k], CX + (k - 1) * 250, 560 + 8 * math.sin(t * 2 + k), ease(q), back(q) * 0.85)
        paste(img, CTA, CX, 1040 + 80 * (1 - ease(p)), ease(p))
        paste(img, SHARE, CX, 1330, ease((t - WT[90]) / 0.4), back((t - WT[90]) / 0.45))
    for gi, g in enumerate(PHR):
        nxt = PHR[gi + 1][0]["s"] if gi + 1 < len(PHR) else TOTAL
        if g[0]["s"] - 0.05 <= t < nxt - 0.02 and t < T_CTA:
            k = max([i for i, w in enumerate(g) if w["s"] <= t] or [0])
            key = (gi, k); CAPC.setdefault(key, cap_img(g, k))
            paste(img, CAPC[key], CX, 1405, ease((t - g[0]["s"] + 0.05) / 0.15))
            break
    paste(img, DISC, CX, 1525)
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("siap", OUT, TOTAL)
