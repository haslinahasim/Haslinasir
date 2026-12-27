"""6 sebab berat tak turun walau dah kontrol makan & bersenam — brown aesthetic, senarai bernombor dengan gambar sebenar + suara AI CH (ElevenLabs v3).
img/: Kerepek, Dessert (gambar-makanan-almari), Senaman (gambar-senaman/3), NasiKandar (gambar-makanan), Karipap (gambar-kuih), Air (gambar-sayur/Air Kosong); Komuniti = crop gambar group komuniti klien (klien: "last tu"), ch = crop gambar event Herbalife klien (tidak di-commit).
Ayat ikut skrip klien (diringkaskan sedikit). CTA DM CANTIK."""
import json, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-6-sebab-berat-tak-turun.mp4"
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
TOTAL = words[-1]["e"] + 2.2
# (start, image, name, point, point2 time, point2, circle image)
ITEMS = [(4.08, "Kerepek", "Makan Terlampau Kurang", "Lapar, last-last tambah dengan JAJAN", None, None, None),
         (7.52, "Senaman", "Senaman = Lesen Makan", "Dah bersenam, rasa boleh makan banyak", None, None, "NasiKandar"),
         (10.84, "Dessert", "Hari Cuti = Hunting Kafe", "Makan-makan, dessert, kek", 16.76, "Pergi mall bukan jalan-jalan, tapi makan!", None),
         (20.12, "Karipap", "\u201cTak Apa, Sikit Je\u201d", "Rasa makan sikit, tapi BERKALI-KALI", None, None, None),
         (27.856, "Air", "Air Kosong Tak Cukup", "Musuh ketat sebab takut kencing", 32.32, "Orang fit memang KAKI KENCING!", None),
         (36.667, "Komuniti", "Tiada Komuniti", "Tak ada kawan untuk sama-sama buat", None, None, None)]
OUTRO_AT, CTA_AT = 39.227, 41.11
SEG = [(it[0], ITEMS[i + 1][0] if i + 1 < len(ITEMS) else OUTRO_AT) for i, it in enumerate(ITEMS)]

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

def load(name):
    p = f"img/{name}.png"
    if os.path.exists(p): return Image.open(p).convert("RGB")
    im = Image.new("RGB", (400, 400), (235, 225, 210)); ImageDraw.Draw(im).text((200, 200), name, font=F(XB, 40), fill=MOCHA, anchor="mm"); return im

def photo_card(name, size):
    p = ImageEnhance.Sharpness(load(name).resize((size - 44, size - 44), Image.LANCZOS)).enhance(1.6)
    im = Image.new("RGBA", (size + 60, size + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 46, size + 30, size + 46], 56, fill=(80, 50, 30, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([30, 30, size + 30, size + 30], 56, fill=(255, 252, 247), outline=CARAMEL, width=6)
    m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, p.width - 1, p.height - 1], 40, fill=255)
    im.paste(p, (52, 52), m); return im

def circle(name, size):
    p = load(name).resize((size, size), Image.LANCZOS)
    im = Image.new("RGBA", (size + 30, size + 30), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([15, 22, size + 15, size + 22], fill=(80, 50, 30, 100)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    m = Image.new("L", p.size, 0); ImageDraw.Draw(m).ellipse([0, 0, size - 1, size - 1], fill=255)
    im.paste(p, (15, 15), m); ImageDraw.Draw(im).ellipse([15, 15, size + 15, size + 15], outline=CARAMEL, width=5); return im

def qmark(size):
    im = Image.new("RGBA", (size + 30, size + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([15, 15, size + 15, size + 15], fill=ESP, outline=CARAMEL, width=5)
    d.text(((size + 30) / 2, (size + 30) / 2), "7?", font=F(PFI, int(size * 0.42)), fill=CREAM, anchor="mm"); return im

def pill(t, font, fg, bg, padx=40, h=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=font); h = h or int(font.size * 1.8)
    im = Image.new("RGBA", (int(tw) + padx * 2 + 20, h + 20), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 14, tw + padx * 2 + 10, h + 14], h // 2, fill=(60, 35, 20, 90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, tw + padx * 2 + 10, h + 10], h // 2, fill=bg)
    d.text((10 + padx + tw / 2, 10 + h / 2), t, font=font, fill=fg, anchor="mm"); return im

def stamp(t="KAKI KENCING!"):
    im = Image.new("RGBA", (470, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, 462, 122], 22, fill=BLUSH, outline=CREAM, width=5)
    d.text((235, 65), t, font=fit(t, BLK, 46, 420), fill=CREAM, anchor="mm")
    return im.rotate(8, resample=Image.BICUBIC, expand=True)

def dots(i):
    im = Image.new("RGBA", (6 * 56, 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for j in range(6):
        x = 28 + j * 56
        if j == i: d.rounded_rectangle([x - 22, 8, x + 22, 32], 12, fill=CARAMEL)
        else: d.ellipse([x - 10, 10, x + 10, 30], fill=ESP if j < i else (205, 185, 160))
    return im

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

# hook pieces (semua kelihatan pada frame 0)
HOOK = [(stext("6 SEBAB", F(BLK, 150), ESP), 400), (stext("berat tak turun", F(PFI, 86), CARAMEL), 540),
        (stext("walaupun dah", F(XB, 52), MOCHA), 650), (stext("KONTROL MAKAN & BERSENAM", fit("KONTROL MAKAN & BERSENAM", BLK, 70, 860), ESP), 735)]
HOOK_TAG = pill("Anda yang mana satu?", F(XB, 44), CREAM, BLUSH)
THUMB = [circle(it[1], 200) for it in ITEMS]
GRID = [circle(it[1], 210) for it in ITEMS]
def grid_pos(j, cy):
    row, k = divmod(j, 3); return CX + (k - 1) * 250, cy + row * 250
CARDS = [photo_card(it[1], 460) for it in ITEMS]
NUMS = [stext(str(i + 1), F(PFI, 190), CARAMEL) for i in range(6)]
NOMBOR = stext("SEBAB", F(XB, 38), MOCHA, track=10)
NAMES = [stext(it[2], fit(it[2], PF, 84, 860), ESP) for it in ITEMS]
POINTS = [pill(it[3], fit(it[3], XB, 42, 780), ESP, (255, 250, 242)) for it in ITEMS]
POINTS2 = [pill(it[5], fit(it[5], XB, 42, 780), CREAM, CARAMEL) if it[5] else None for it in ITEMS]
SIDE = [circle(it[6], 190) if it[6] else None for it in ITEMS]
STAMP = stamp()
def cta():
    im = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 30, W - 170, 500], 48, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 14, W - 170, 484], 48, fill=(255, 250, 242), outline=CARAMEL, width=5)
    d.text((CX, 110), "Nak saya bantu?", font=F(PF, 76), fill=ESP, anchor="mm")
    fg = fit("kurus, cantik & sihat", GV, 100, 740)
    d.text((CX, 240), "kurus, cantik & sihat", font=fg, fill=CARAMEL, anchor="mm")
    d.rounded_rectangle([CX - 240, 360, CX + 240, 446], 43, fill=ESP); d.text((CX, 403), "DM “CANTIK”", font=F(BLK, 52), fill=CREAM, anchor="mm")
    return im
CTA = cta()
# client's photo behind the CTA: cover-fit, warm brown grade, soft bottom fade (face stays clear above the card)
_p = Image.open("img/ch.png").convert("RGB"); _sc = max(W / _p.width, H / _p.height) * 1.05
_p = _p.resize((int(_p.width * _sc), int(_p.height * _sc)), Image.LANCZOS)
_a = np.asarray(_p).astype(np.float32); _a = _a * 0.82 + np.array([120, 80, 55]) * 0.18
_fy = np.linspace(0, 1, _a.shape[0])[:, None, None]; _a = _a * (1 - 0.35 * np.clip((_fy - 0.5) / 0.5, 0, 1))
CH_BG = Image.fromarray(np.clip(_a, 0, 255).astype(np.uint8)).convert("RGBA")
OUT_T1 = stext("Sebab tu la", F(PF, 80), ESP)
OUT_T2 = stext("susah nak dapat RESULT!", F(BLK, 76), CARAMEL)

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
    if t < ITEMS[0][0]:                                           # hook (penuh pada frame 0)
        o = ease((ITEMS[0][0] - t) / 0.3); pulse = 1 + 0.02 * np.sin(t * 5)
        for k, (im, y) in enumerate(HOOK): paste(img, im, CX, y, o, pulse if k == 0 else 1)
        for j, th in enumerate(THUMB):
            x, y = grid_pos(j, 950); paste(img, th, x, y + 6 * np.sin(t * 3 + j), o)
        paste(img, HOOK_TAG, CX, 1300, o, 1, -3)
    elif t < OUTRO_AT:                                            # the 7 items
        for i, (a, b) in enumerate(SEG):
            if a <= t < b:
                lt = t - a; o = ease((b - t) / 0.25)
                paste(img, dots(i), CX, 325, o)
                paste(img, NOMBOR, CX, 395, ease(lt / 0.3) * o)
                p = back(lt / 0.45); paste(img, NUMS[i], CX, 500, min(1, ease(lt / 0.2)) * o, 0.6 + 0.4 * min(p, 1.1))
                p = back((lt - 0.15) / 0.5); shake = 6 * np.sin(lt * 40) * max(0, 1 - abs(lt - 2.1) / 0.4) if i == 6 else 0
                paste(img, CARDS[i], CX, 880 + 60 * (1 - min(p, 1)), min(1, ease((lt - 0.15) / 0.2)) * o, 0.75 + 0.25 * min(p, 1.04), shake)
                paste(img, NAMES[i], CX, 1185, ease((lt - 0.4) / 0.4) * o)
                paste(img, POINTS[i], CX, 1290, ease((lt - 1.2) / 0.4) * o * ((1 - ease((t - ITEMS[i][4]) / 0.2)) if ITEMS[i][4] else 1))
                if SIDE[i] is not None:
                    q = back((lt - 0.9) / 0.4); paste(img, SIDE[i], CX + 270, 1010, min(1, ease((lt - 0.9) / 0.2)) * o, 0.4 + 0.6 * min(q, 1.08))
                if POINTS2[i] is not None and t >= ITEMS[i][4]:
                    l2 = t - ITEMS[i][4]; q = back(l2 / 0.4); paste(img, POINTS2[i], CX, 1290, min(1, ease(l2 / 0.2)) * o, 0.6 + 0.4 * min(q, 1.06))
                    if i == 4:
                        q = back((l2 - 0.6) / 0.35); paste(img, STAMP, CX + 250, 640, min(1, ease((l2 - 0.6) / 0.15)) * o, 0.4 + 0.6 * min(q, 1.12))
    elif t < CTA_AT:                                              # outro: all seven
        lt = t - OUTRO_AT; o = ease((CTA_AT - t) / 0.3)
        paste(img, OUT_T1, CX, 430, ease(lt / 0.4) * o); paste(img, OUT_T2, CX, 530, ease((lt - 0.4) / 0.3) * o)
        for j, th in enumerate(GRID):
            x, y = grid_pos(j, 800); p = back((lt - 0.2 - j * 0.1) / 0.4)
            paste(img, th, x, y, min(1, ease((lt - 0.2 - j * 0.1) / 0.2)) * o, 0.4 + 0.6 * min(p, 1.08))
    else:
        lt = t - CTA_AT; z = 0.95 + 0.05 * min(lt / 8, 1)
        paste(img, CH_BG, W / 2, H / 2 + 40, ease(lt / 0.6), z)
        p = ease((lt - 0.3) / 0.5); paste(img, CTA, W / 2, 1300 + 30 * (1 - p), p, 0.95 + 0.05 * p)
    for ph in PHR:
        if ph[0]["s"] - 0.05 <= t < ph[-1]["e"] + 0.25 and t < CTA_AT:
            k = max(j for j, w in enumerate(ph) if w["s"] - 0.05 <= t) if t >= ph[0]["s"] - 0.05 else 0
            paste(img, cap_img(ph, k), CX, 1430); break
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s")
