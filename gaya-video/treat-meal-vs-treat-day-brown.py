"""Treat Day vs Treat Meal (bahan PDF TPFM) — brown aesthetic, gambar dari PDF, suara AI CH, kapsyen, muzik lembut, CTA DM CANTIK."""
import json, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-treat-meal-vs-treat-day.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
CREAM, LATTE, CARAMEL, MOCHA, ESP = (247, 238, 225), (226, 205, 180), (184, 124, 74), (120, 80, 55), (58, 36, 26)
GOLD, GREEN, RED, ROSE = (240, 196, 120), (58, 128, 78), (186, 52, 46), (214, 120, 120)
CX = (W - 60) / 2
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.7; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2

words = json.load(open("words.json")); CAPW = json.load(open("cap.json"))
WT = {i: w["s"] for i, w in enumerate(words)}
TOTAL = words[-1]["e"] + 3.6

# ---------- latar: krim → latte, cahaya hangat, grain, bulatan lembut ----------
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
# percikan (sprinkles) terapung
rng = np.random.default_rng(7)
SPR = [(rng.uniform(40, W - 40), rng.uniform(250, 1650), rng.uniform(0, 6.28), rng.uniform(0.25, 0.6), [CARAMEL, ROSE, GOLD, (200, 170, 140)][k % 4]) for k in range(26)]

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
def pill(t, font, fg, bg, padx=40, h=None, outline=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=font); h = h or int(font.size * 1.8)
    im = Image.new("RGBA", (int(tw) + padx * 2 + 20, h + 24), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 16, tw + padx * 2 + 10, h + 16], h // 2, fill=(60, 35, 20, 90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, tw + padx * 2 + 10, h + 10], h // 2, fill=bg, outline=outline, width=4 if outline else 0)
    d.text((10 + padx + tw / 2, 10 + h / 2), t, font=font, fill=fg, anchor="mm"); return im
def stamp(t, col, size=70):
    f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f)
    im = Image.new("RGBA", (int(tw) + 110, int(size * 1.9)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, im.width - 8, im.height - 8], 22, fill=(255, 250, 242, 235), outline=col, width=8)
    d.rounded_rectangle([20, 20, im.width - 20, im.height - 20], 14, outline=col, width=3)
    d.text((im.width / 2, im.height / 2), t, font=f, fill=col, anchor="mm"); return im.rotate(-6, resample=Image.BICUBIC, expand=True)
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

# ---------- gambar dari PDF ----------
def load(p, box=None):
    im = Image.open(p).convert("RGB"); im = im.crop(box) if box else im
    return ImageEnhance.Color(ImageEnhance.Sharpness(im).enhance(1.2)).enhance(1.06)
PH = {"hook": load("pdfimg/im-000.png"), "day": load("pdfimg/im-001.png", (0, 200, 1080, 1080)),
      "meal": load("pdfimg/im-002.png", (40, 120, 1040, 1070)), "diet": load("pdfimg/im-013.png", (40, 330, 1040, 860))}
LOGO = Image.open("pdfimg/im-003.png").convert("RGBA"); LOGO.putalpha(Image.open("pdfimg/im-004.png").convert("L"))

class Card:
    """kad gambar putih berbingkai karamel, gambar dalam zoom perlahan (Ken Burns)"""
    def __init__(s, src, w, h, r=46, fy=0.5):
        s.src, s.w, s.h, s.r, s.fy = src, w, h, r, fy
        fr = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0)); sh = Image.new("RGBA", fr.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([40, 56, w + 40, h + 56], r, fill=(80, 50, 30, 120)); fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
        ImageDraw.Draw(fr).rounded_rectangle([26, 26, w + 54, h + 54], r + 8, fill=(255, 252, 247), outline=CARAMEL, width=5)
        s.frame = fr; s.mask = Image.new("L", (w, h), 0); ImageDraw.Draw(s.mask).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
        sc = max(w / src.width, h / src.height); s.base = src.resize((int(src.width * sc) + 1, int(src.height * sc) + 1), Image.LANCZOS)
    def img(s, p):
        z = 1 + 0.08 * p; b = s.base; cw, ch = s.w / z, s.h / z
        x = (b.width - cw) / 2; y = (b.height - ch) * s.fy
        ph = b.resize((s.w, s.h), Image.BILINEAR, box=(x, y, x + cw, y + ch))
        im = s.frame.copy(); im.paste(ph, (40, 40), s.mask); return im

def chip(t, col, w=None, icon=None, f=None):
    f = f or F(XB, 46); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f); ic = 70 if icon else 0
    w = w or int(tw) + 90 + ic; h = 104
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 30, w + 20, h + 30], 30, fill=(60, 35, 20, 100)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, w + 20, h + 20], 30, fill=(255, 250, 242), outline=col, width=4)
    if icon:
        d.ellipse([46, 42, 106, 102], fill=col); cx, cy = 76, 72
        if icon == "ok": d.line([(cx - 15, cy + 1), (cx - 4, cy + 12), (cx + 16, cy - 12)], fill=CREAM, width=8, joint="curve")
        elif icon == "x": d.line([(cx - 12, cy - 12), (cx + 12, cy + 12)], fill=CREAM, width=8); d.line([(cx - 12, cy + 12), (cx + 12, cy - 12)], fill=CREAM, width=8)
        else: d.text((cx, cy), icon, font=F(BLK, 38), fill=CREAM, anchor="mm")
    d.text((20 + (w + ic) / 2 + (10 if icon else 0), 20 + h / 2), t, font=f, fill=ESP, anchor="mm"); return im

def arrow(col=CARAMEL):
    im = Image.new("RGBA", (80, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([32, 0, 48, 34], fill=col); d.polygon([(12, 30), (68, 30), (40, 66)], fill=col); return im

def timebar(p):
    """bar Pagi → Malam, matahari ke bulan"""
    im = Image.new("RGBA", (860, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([120, 60, 740, 90], 15, fill=(232, 214, 190))
    if p > 0: d.rounded_rectangle([120, 60, 120 + 620 * p, 90], 15, fill=CARAMEL)
    d.ellipse([20, 35, 100, 115], fill=GOLD)                                     # matahari
    for k in range(8):
        a = k * math.pi / 4; d.line([(60 + 48 * math.cos(a), 75 + 48 * math.sin(a)), (60 + 58 * math.cos(a), 75 + 58 * math.sin(a))], fill=GOLD, width=5)
    d.ellipse([760, 35, 840, 115], fill=MOCHA); d.ellipse([782, 28, 852, 98], fill=(0, 0, 0, 0))  # bulan sabit
    d.text((140, 130), "PAGI", font=F(BLK, 30), fill=MOCHA, anchor="lm"); d.text((720, 130), "MALAM", font=F(BLK, 30), fill=MOCHA, anchor="rm")
    return im

HDR = lambda t, col=ESP: pill(t, F(BLK, 42), CREAM, col, padx=46)
# ---------- babak ----------
# (mula, tamat, [(masa, jenis, objek, cx, cy)])  jenis: up / pop / stamp / card / bar
S_DAY, S_MEAL, S_WHY, S_BEN, S_TIP, S_TPFM, S_CTA = WT[10] - 0.15, WT[39] - 0.15, WT[65] - 0.15, WT[84] - 0.15, WT[99] - 0.15, WT[111] - 0.15, words[-1]["e"] + 0.1
C_H1 = Card(PH["day"], 420, 540); C_H2 = Card(PH["meal"], 420, 540, fy=0.4); C_DAY = Card(PH["day"], 780, 500); C_MEAL = Card(PH["meal"], 700, 600, fy=0.45); C_DIET = Card(PH["diet"], 760, 400)
SCENES = [
 (0, S_DAY, [
   (0.0, "up", stext("Treat Day", F(PF, 112), ESP), CX, 360), (0.35, "pop", stext("vs", F(GV, 120), CARAMEL), CX, 470),
   (0.6, "up", stext("Treat Meal", F(PF, 112), CARAMEL), CX, 575),
   (0.2, "card", (C_H1, 5), CX - 205, 990), (0.45, "card", (C_H2, -5), CX + 205, 990),
   (WT[5], "pop", pill("SAMA KE?", F(BLK, 54), CREAM, ESP, padx=50), CX, 1290),
   (WT[7], "stamp", stamp("TAK SAMA TAU!", RED, 70), CX, 1000)]),
 (S_DAY, S_MEAL, [
   (S_DAY, "pop", HDR("TREAT DAY"), CX, 330),
   (S_DAY + 0.15, "up", stext("Cuti diet 1 hari suntuk", fit("Cuti diet 1 hari suntuk", PF, 76, 840), ESP), CX, 440),
   (S_DAY + 0.1, "card", C_DAY, CX, 760),
   (WT[18], "bar", None, CX, 1090),
   (WT[28], "stamp", stamp("TAK SALAH", GREEN, 58), CX - 170, 1200),
   (WT[30], "stamp", stamp("TAPI TAK DIGALAKKAN", RED, 52), CX + 60, 1320),
   (WT[33], "up", chip("Terutama yang tak aktif bersenam", MOCHA, icon="!", f=F(XB, 40)), CX, 1075)]),
 (S_MEAL, S_WHY, [
   (S_MEAL, "pop", HDR("TREAT MEAL", MOCHA), CX, 330),
   (S_MEAL + 0.15, "up", stext("Cuti diet 1 meal je", fit("Cuti diet 1 meal je", PF, 80, 840), ESP), CX, 440),
   (S_MEAL + 0.1, "card", C_MEAL, CX - 150, 790),
   (WT[50], "pop", chip("Sarapan", CARAMEL, w=300), 790, 600),
   (WT[51], "pop", chip("Lunch", CARAMEL, w=300), 790, 760),
   (WT[53], "pop", chip("Dinner", CARAMEL, w=300), 790, 920),
   (WT[56], "pop", pill("TREAT", F(BLK, 34), CREAM, RED, padx=26), 870, 860),
   (WT[59], "pop", pill("SIHAT", F(BLK, 34), CREAM, GREEN, padx=26), 870, 540),
   (WT[61], "pop", pill("SIHAT", F(BLK, 34), CREAM, GREEN, padx=26), 870, 700),
   (WT[56], "up", chip("Treat masa dinner?", ESP, f=F(XB, 42)), CX, 1160),
   (WT[59], "up", stext("Sarapan & lunch makan sihat", fit("Sarapan & lunch makan sihat", PFI, 60, 820), GREEN), CX, 1280)]),
 (S_WHY, S_BEN, [
   (S_WHY, "pop", HDR("KENAPA TREAT MEAL?"), CX, 330),
   (S_WHY + 0.1, "card", C_DIET, CX, 590),
   (WT[71], "up", chip("Terlalu tahan diri", MOCHA, w=720, f=F(XB, 48)), CX, 880),
   (WT[74], "pop", arrow(), CX, 975),
   (WT[75], "up", chip("Mudah putus asa", MOCHA, w=720, f=F(XB, 48)), CX, 1070),
   (WT[78], "pop", arrow(RED), CX, 1165),
   (WT[79], "stamp", stamp("BERAT NAIK BALIK!", RED, 58), CX, 1275)]),
 (S_BEN, S_TIP, [
   (S_BEN, "pop", HDR("DENGAN TREAT MEAL", MOCHA), CX, 330),
   (S_BEN + 0.2, "up", stext("anda lebih bahagia", F(GV, 110), CARAMEL), CX, 470),
   (WT[87], "up", chip("Craving lebih terkawal", GREEN, w=780, icon="ok"), CX, 680),
   (WT[90], "up", chip("Kurang stres diet", GREEN, w=780, icon="ok"), CX, 840),
   (WT[93], "up", chip("Esok lagi semangat diet", GREEN, w=780, icon="ok"), CX, 1000),
   (WT[93] + 0.3, "up", chip("& senaman", GREEN, f=F(XB, 40)), CX + 210, 1135)]),
 (S_TIP, S_TPFM, [
   (S_TIP, "pop", HDR("TIPS"), CX, 330),
   (S_TIP + 0.15, "up", stext("Bila nak treat meal?", fit("Bila nak treat meal?", PF, 78, 840), ESP), CX, 450),
   (WT[100], "up", chip("Masa keluar jalan-jalan dengan family", GREEN, w=860, icon="ok", f=F(XB, 40)), CX, 650),
   (WT[104], "up", chip("Bukan masa duduk rumah", RED, w=860, icon="x", f=F(XB, 40)), CX, 810),
   (WT[107], "up", chip("Makan besar SEKALI je", GREEN, w=860, icon="ok", f=F(XB, 40)), CX, 970),
   (WT[109], "stamp", stamp("BUKAN 5–6 KALI", RED, 52), CX + 120, 1130)]),
 (S_TPFM, S_CTA, [
   (S_TPFM, "pop", HDR("PROGRAM TPFM"), CX, 330),
   (S_TPFM + 0.1, "logo", None, CX, 680),
   (WT[118], "pop", stext("2x", F(BLK, 210), CARAMEL), CX - 230, 1090),
   (WT[120], "up", stext("treat meal", F(PFI, 86), ESP), CX + 110, 1050),
   (WT[122], "up", stext("sebulan", F(PF, 80), MOCHA), CX + 110, 1150),
   (WT[122] + 0.3, "up", pill("sampai capai berat ideal", F(XB, 42), CREAM, CARAMEL), CX, 1270)]),
]
def cta():
    im = Image.new("RGBA", (W, 560), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 30, W - 170, 520], 48, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 14, W - 170, 504], 48, fill=ESP); d.rounded_rectangle([128, 32, W - 188, 486], 36, outline=GOLD + (150,), width=2)
    d.text((CX, 100), "Nak saya bantu", font=F(PF, 66), fill=CREAM, anchor="mm")
    d.text((CX, 200), "kurus, cantik & sihat?", font=fit("kurus, cantik & sihat?", GV, 96, 740), fill=GOLD, anchor="mm")
    d.text((CX, 295), "Join Program Coaching TPFM", font=F(XB, 40), fill=LATTE, anchor="mm")
    d.rounded_rectangle([CX - 250, 350, CX + 250, 446], 48, fill=CREAM); d.text((CX, 398), "DM “CANTIK”", font=F(BLK, 56), fill=ESP, anchor="mm")
    return im
TITLE_S = stext("Treat Meal", F(PF, 96), ESP); LOGO_S = LOGO.resize((330, 330), Image.LANCZOS); LOGO_B = LOGO.resize((640, 640), Image.LANCZOS)
CARD_END = Card(PH["meal"], 620, 520, r=40, fy=0.4)
GL = stext("Good luck!", F(PF, 96), ESP); TM_BIG = pill("TREAT MEAL", F(BLK, 60), CREAM, ESP, padx=56)
DESERVE = stext("you deserve your", F(GV, 120), CARAMEL)

# ---------- kapsyen ----------
def phrases(ws, n=4):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= n or w["w"][-1] in ".,!?": out.append(cur); cur = []
    if cur: out.append(cur)
    return out
PHR = phrases(CAPW)
def cap_img(ws, k):
    f = F(XB, 48); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); txt = " ".join(w["w"] for w in ws)
    while d.textlength(txt, font=f) > 820: f = F(XB, f.size - 2)
    tw = d.textlength(txt, font=f); im = Image.new("RGBA", (int(tw) + 90, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 12, tw + 90, 108], 40, fill=ESP + (232,)); x = 45
    for i, w in enumerate(ws):
        d.text((x, 60), w["w"], font=f, fill=GOLD if i == k else CREAM, anchor="lm"); x += d.textlength(w["w"] + " ", font=f)
    return im
CAPC = {}

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi.wav", "-stream_loop", "-1", "-i", "music_soft.wav", "-filter_complex",
    "[1:a]highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad,asplit[v][sc];"
    "[2:a]volume=1.6[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=" + f"{TOTAL - 1.2:.2f}" + ":d=1.2,alimiter=limit=0.9[a]",
    "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy(); d = ImageDraw.Draw(img)
    for (x, y, ph, sp, col) in SPR:                                  # percikan
        yy2 = (y - t * 22 * sp) % 1500 + 220; a = math.sin(t * sp * 2 + ph); x2 = x + 14 * math.sin(t * 0.8 + ph)
        L = 16; dx, dy = L * math.cos(a), L * math.sin(a); d.line([(x2 - dx, yy2 - dy), (x2 + dx, yy2 + dy)], fill=col + (120,), width=7)
    for (st, en, els) in SCENES:
        if not (st - 0.01 <= t < en + 0.35): continue
        out = ease((t - en) / 0.35) if t > en else 0                   # keluar: naik + pudar
        for (ti, kind, obj, cx, cy) in els:
            p = (t - ti) / 0.45
            if p < 0: continue
            a = ease(p) * (1 - out); dy = -60 * out
            if kind == "up": paste(img, obj, cx, cy + 50 * (1 - ease(p)) + dy, a)
            elif kind == "pop": paste(img, obj, cx, cy + dy, a, back(p))
            elif kind == "stamp":
                q = ease((t - ti) / 0.28); paste(img, obj, cx, cy + dy, min(1, (t - ti) / 0.15) * (1 - out), 1.7 - 0.7 * q)
            elif kind == "card":
                cd, rr = obj if isinstance(obj, tuple) else (obj, 0)
                paste(img, cd.img(min(1, (t - st) / max(en - st, 1))), cx, cy + 70 * (1 - ease(p)) + dy, a, 0.92 + 0.08 * ease(p), rot=rr)
            elif kind == "_": paste(img, obj.img(min(1, (t - st) / max(en - st, 1))), cx, cy + 70 * (1 - ease(p)) + dy, a, 0.92 + 0.08 * ease(p))
            elif kind == "bar": paste(img, timebar(ease((t - ti) / 1.6)), cx, cy + dy, a * (1 - ease((t - WT[33] + 0.1) / 0.3)))
            elif kind == "logo":
                q = (t - ti); paste(img, LOGO_B, cx, cy + 8 * math.sin(q * 2.2) + dy, a, back(p), rot=3 * math.sin(q * 1.3))
    # CTA penutup
    if t >= S_CTA:
        p = (t - S_CTA) / 0.5
        paste(img, GL, CX, 360, ease(p)); paste(img, CARD_END.img(min(1, (t - S_CTA) / 3.5)), CX, 790, ease(p), 0.9 + 0.1 * ease(p))
        paste(img, DESERVE, CX, 1150 + 40 * (1 - ease((t - S_CTA - 0.5) / 0.6)), ease((t - S_CTA - 0.5) / 0.6))
        paste(img, TM_BIG, CX, 1290, ease((t - S_CTA - 0.9) / 0.5), back((t - S_CTA - 0.9) / 0.5))
    # kapsyen
    for gi, g in enumerate(PHR):
        nxt = PHR[gi + 1][0]["s"] if gi + 1 < len(PHR) else TOTAL
        if g[0]["s"] - 0.05 <= t < nxt - 0.02 and t < S_CTA:
            k = max([i for i, w in enumerate(g) if w["s"] <= t] or [0])
            key = (gi, k); CAPC.setdefault(key, cap_img(g, k))
            paste(img, CAPC[key], CX, 1475, ease((t - g[0]["s"] + 0.05) / 0.15))
            break
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("siap", OUT, TOTAL)
