"""Kenali TC Formula + kebaikan ikut label katalog MY (tenaga badan, antioksidan teh, Halal IFANCA, kandungan, cara ambil) — brown aesthetic, pek dari herbalife-library, gambar bahan Canva, suara AI CH, kapsyen, penafian produk, CTA DM PRODUK."""
import json, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, OUT = 1080, 1920, 30, "reel-tc-formula-kebaikan.mp4"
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

words = json.load(open("t2.json")); CAPW = [dict(w, w=w["w"].replace("prodak", "produk")) for w in words]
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

def blob(col, r=330):
    im = Image.new("RGBA", (r * 2 + 80, r * 2 + 80), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse([40, 40, 40 + 2 * r, 40 + 2 * r], fill=col + (60,))
    ImageDraw.Draw(im).ellipse([70, 70, 10 + 2 * r, 10 + 2 * r], outline=col + (150,), width=4); return im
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
GRN = (96, 160, 60)
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
def emoji(e, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((80, 80), e, font=F(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)
BOT_B = cut("dl/pc-0077-my.png", 560); BOT_M = cut("dl/pc-0077-my.png", 380); BOT_S = cut("dl/pc-0077-my.png", 300)
def roundimg(path, d=440, ring=CARAMEL):
    p = Image.open(path).convert("RGB"); s = min(p.size); p = p.crop(((p.width - s) // 2, (p.height - s) // 2, (p.width + s) // 2, (p.height + s) // 2)).resize((d, d), Image.LANCZOS)
    p = p.filter(ImageFilter.UnsharpMask(2, 80, 2))
    m = Image.new("L", (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255)
    im = Image.new("RGBA", (d + 60, d + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([30, 42, d + 30, d + 42], fill=(60, 35, 20, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(im).ellipse([22, 22, d + 38, d + 38], fill=ring); im.paste(p, (30, 30), m); return im
BAHAN = roundimg("bahan.png", 420)
def tablet():
    im = Image.new("RGBA", (200, 130), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([20, 30, 180, 115], fill=(60, 35, 20, 90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.ellipse([20, 18, 180, 104], fill=(250, 248, 240), outline=(200, 190, 175), width=4)
    d.line([(100, 26), (100, 96)], fill=(215, 205, 190), width=4); return im
TAB = tablet()
def tile(top, label, col):
    im = Image.new("RGBA", (300, 330), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 32, 280, 312], 40, fill=(60, 35, 20, 100)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, 280, 300], 40, fill=(255, 251, 245), outline=col, width=5)
    if isinstance(top, Image.Image): im.alpha_composite(top, (150 - top.width // 2, 120 - top.height // 2))
    else: d.text((150, 120), top, font=F(BLK, 110), fill=col, anchor="mm")
    d.text((150, 245), label, font=fit(label, XB, 40, 230), fill=ESP, anchor="mm"); return im
TILES = [tile(TAB.resize((170, 110)), "1 tablet", CARAMEL), tile(emoji("🍽️", 120), "lepas makan", GRN), tile("3x", "sehari", RED)]

H_K = stext("KENALI", F(BLK, 150), ESP); H_TC = stext("TC Formula", fit("TC Formula", GV, 200, 880), GRN); H_HB = stext("HERBALIFE", F(BLK, 112), CARAMEL)
H_KB = pill("KEBAIKAN", F(BLK, 46), CREAM, GRN, padx=44)
AMAL = stamp("SAYA AMALKAN!", RED, 50)
ING = [chip("Ekstrak teh hijau · 190 mg", GRN, w=860, icon="ok", f=F(XB, 42)), chip("Ekstrak halia · 110 mg", CARAMEL, w=860, icon="ok", f=F(XB, 42)),
       chip("Ekstrak teh hitam · 80 mg", MOCHA, w=860, icon="ok", f=F(XB, 42)), chip("Ekstrak teh oolong · 80 mg", (150, 120, 50), w=860, icon="ok", f=F(XB, 42))]
NOTE = stext("*setiap tablet (811 mg)", F(XB, 30), MOCHA, shadow=0)
KB_T = stext("Kebaikan", F(PF, 110), ESP); KB_S = stext("TC Formula", F(GV, 100), GRN)
KB = [chip("Bantu sokong tenaga badan", GRN, w=880, icon="1", f=F(XB, 44)), chip("Sifat antioksidan dari teh", CARAMEL, w=880, icon="2", f=F(XB, 44)),
      chip("Halal (IFANCA)", BLUE, w=880, icon="3", f=F(XB, 44))]
CA_T = stext("Cara Ambil", F(PF, 100), ESP); CA_S = stext("senang je!", F(GV, 100), CARAMEL)
LBL = pill("IKUT LABEL", F(BLK, 36), CREAM, MOCHA, padx=34)
S90 = stamp("90 TABLET", GRN, 76, sub="sebotol"); T90 = stext("Satu botol", F(PF, 90), ESP)

T_ING, T_KB, T_CA, T_90, T_CTA = WT[9] - 0.1, WT[23] - 0.1, WT[39] - 0.1, WT[50] - 0.1, WT[56] - 0.05
def sc_alpha(t, st, en, fo=0.3):
    return ease((t - st) / 0.35) * (1 - ease((t - en) / fo))

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi.wav", "-stream_loop", "-1", "-i", "music_soft.wav", "-filter_complex",
    "[1:a]highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad,asplit[v][sc];"
    "[2:a]volume=1.6[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=" + f"{TOTAL - 1.2:.2f}" + ":d=1.2,alimiter=limit=0.9,aresample=48000[a]",
    "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy(); d = ImageDraw.Draw(img)
    for (x, y, ph, sp, col) in LEAF:
        y2 = (y - t * 20 * sp) % 1500 + 220; x2 = x + 16 * math.sin(t * 0.7 + ph)
        d.ellipse([x2 - 13, y2 - 6, x2 + 13, y2 + 6], fill=col + (90,))
    # HOOK — tajuk penuh frame 0
    if t < T_ING + 0.35:
        o = 1 - ease((t - T_ING) / 0.35)
        paste(img, H_K, CX, 360, o, 1 + 0.015 * math.sin(t * 3)); paste(img, H_TC, CX, 540, o); paste(img, H_HB, CX, 715, o)
        paste(img, H_KB, CX, 845, o)
        paste(img, BOT_B, CX - 40, 1170 + 10 * math.sin(t * 2), o, 0.84)
        q = (t - WT[5]) / 0.4; paste(img, AMAL, CX + 250, 1010, o * ease(q), back(q))
    # KANDUNGAN
    if T_ING <= t < T_KB + 0.3:
        a = sc_alpha(t, T_ING, T_KB); dy = -50 * ease((t - T_KB) / 0.3)
        paste(img, HDR("DALAM 1 TABLET", GRN), CX, 330 + dy, a, back((t - T_ING) / 0.45))
        q = (t - T_ING - 0.1) / 0.5; paste(img, BAHAN, CX - 130, 620 + dy, a * ease(q), back(q) * (1 + 0.02 * (t - T_ING)))
        paste(img, BOT_S, CX + 250, 660 + dy, a * ease(q))
        for k, ti in enumerate([WT[13], WT[16], WT[18], WT[21]]):
            q = (t - ti + 0.1) / 0.4; paste(img, ING[k], CX, 925 + 128 * k + dy + 40 * (1 - ease(q)), a * ease(q))
        paste(img, NOTE, CX + 250, 845 + dy, a * ease((t - WT[13]) / 0.4))
    # KEBAIKAN
    if T_KB <= t < T_CA + 0.3:
        a = sc_alpha(t, T_KB, T_CA); dy = -50 * ease((t - T_CA) / 0.3)
        paste(img, KB_T, CX - 80, 340 + dy, a); paste(img, KB_S, CX + 200, 450 + dy, a * ease((t - T_KB - 0.3) / 0.4))
        paste(img, BOT_M, CX, 720 + dy + 6 * math.sin(t * 2), a)
        for k, ti in enumerate([WT[25], WT[30], WT[36]]):
            q = (t - ti + 0.05) / 0.4; paste(img, KB[k], CX, 980 + 140 * k + dy, a * ease(q), back(q))
    # CARA AMBIL
    if T_CA <= t < T_90 + 0.3:
        a = sc_alpha(t, T_CA, T_90); dy = -50 * ease((t - T_CA - 99) / 0.3) - 50 * ease((t - T_90) / 0.3)
        paste(img, CA_T, CX - 60, 360 + dy, a); paste(img, CA_S, CX + 230, 470 + dy, a * ease((t - WT[41]) / 0.4))
        for k, ti in enumerate([WT[43], WT[45], WT[47]]):
            q = (t - ti + 0.05) / 0.4; paste(img, TILES[k], CX + (k - 1) * 300, 860 + dy, a * ease(q), back(q))
        paste(img, LBL, CX, 1130 + dy, a * ease((t - WT[49]) / 0.4))
    # 90 TABLET
    if T_90 <= t < T_CTA + 0.3:
        a = sc_alpha(t, T_90, T_CTA); dy = -50 * ease((t - T_CTA) / 0.3)
        paste(img, T90, CX, 360 + dy, a)
        paste(img, BOT_B, CX - 150, 820 + dy, a, 1 + 0.03 * ease((t - T_90) / 1.5))
        q = (t - WT[53]) / 0.4; paste(img, S90, CX + 220, 980 + dy, a * ease(q), back(q))
    # CTA
    if t >= T_CTA:
        p = (t - T_CTA) / 0.5
        paste(img, BOT_M, CX, 560 + 8 * math.sin(t * 2), ease(p), back(p))
        paste(img, CTA, CX, 1040 + 80 * (1 - ease(p)), ease(p))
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
