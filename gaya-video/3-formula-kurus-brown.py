"""3 Formula Kurus Semua Orang Kena Ingat — defisit kalori, protein, air ikut berat badan. Brown aesthetic, suara AI CH, gambar makanan/senaman sebenar."""
import json, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-3-formula-kurus.mp4"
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

GREEN, RED = (46, 125, 70), (186, 52, 46)
WT = {i: w["s"] for i, w in enumerate(words)}
F1_AT, F2_AT, F3_AT, END_AT, CTA_AT = WT[14], WT[63], WT[106], WT[125], WT[132]

def box(lines, fg=CREAM, bg=ESP, w=820):
    fs = [F(BLK, 66), F(XB, 40)]; h = 150 if len(lines) > 1 else 112
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 28, w + 20, h + 28], 36, fill=(60, 35, 20, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, w + 20, h + 20], 36, fill=bg)
    if len(lines) == 1: d.text((20 + w / 2, 20 + h / 2), lines[0], font=fit(lines[0], BLK, 66, w - 60), fill=fg, anchor="mm")
    else:
        d.text((20 + w / 2, 20 + 58), lines[0], font=fit(lines[0], BLK, 66, w - 60), fill=fg, anchor="mm")
        d.text((20 + w / 2, 20 + 118), lines[1], font=fs[1], fill=(240, 205, 160) if bg == ESP else ESP, anchor="mm")
    return im
def labeled(path, d, label, col):
    c = circ(path, d); f = F(BLK, 40); dd = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = dd.textlength(label, font=f)
    im = Image.new("RGBA", (max(c.width, int(tw) + 60), c.height + 80), (0, 0, 0, 0)); im.alpha_composite(c, ((im.width - c.width) // 2, 0))
    d2 = ImageDraw.Draw(im); x0 = (im.width - tw) / 2 - 24; d2.rounded_rectangle([x0, c.height + 6, x0 + tw + 48, c.height + 70], 32, fill=col)
    d2.text((im.width / 2, c.height + 38), label, font=f, fill=CREAM, anchor="mm"); return im

# (mula, header, tajuk, [(masa, elemen, y)])
LT = stext("<", F(BLK, 150), ESP)
SECS = [
 (F1_AT, "FORMULA 1", "Defisit Kalori", [
   (WT[18], ("pair", labeled("img/Nasi Lemak.png", 210, "Kalori IN", RED), labeled("img/Senaman.png", 210, "Kalori OUT", GREEN)), 680),
   (WT[29], box(["Berat badan × 30", "= anggaran kalori harian anda"]), 950),
   (WT[39], box(["60 kg × 30 = 1,800 kcal"], ESP, (255, 250, 242)), 1110),
   (WT[51], box(["1,800 − 500 = 1,300 kcal", "sehari untuk turun berat"], CREAM, CARAMEL), 1250)]),
 (F2_AT, "FORMULA 2", "Protein", [
   (WT[66] - 0.6, ("row", [circ(f"img/{n}.png", 190) for n in ("Telur Rebus", "Ikan Bakar", "Ayam Tandoori")]), 680),
   (WT[66], box(["Perempuan: BB × 0.8 – 1 g", "= protein sehari"]), 950),
   (WT[76], box(["Lelaki: BB × 1.5 g", "= protein sehari"], CREAM, CARAMEL), 1110),
   (WT[85], box(["Perempuan 60 kg = 48–60 g", "Lelaki 60 kg = 90 g protein sehari"], ESP, (255, 250, 242)), 1270)]),
 (F3_AT, "FORMULA 3", "Air Kosong", [
   (WT[109] - 0.6, ("row", [circ("img/Air Kosong.png", 250)]), 690),
   (WT[109], box(["Berat badan × 33 ml", "= air sehari"]), 950),
   (WT[116], box(["60 kg × 33 ml ≈ 2 liter"], ESP, (255, 250, 242)), 1110)])]
HDR = {s[1]: pill(s[1], F(BLK, 40), CREAM, ESP) for s in SECS}
TTL = {s[1]: stext(s[2], F(PF, 100), ESP) for s in SECS}
NUM = {s[1]: stext(s[1][-1], F(BLK, 170), (232, 214, 190), shadow=0) for s in SECS}

HK = [(stext("3 FORMULA", fit("3 FORMULA", BLK, 170, 800), ESP), 560, 0.0), (stext("kurus", F(GV, 210), CARAMEL), 750, 0.45),
      (stext("semua orang kena ingat", F(PF, 66), MOCHA), 905, 0.9)]
def save_pill(t1, t2):
    im = Image.new("RGBA", (760, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 20, 750, 140], 60, fill=CARAMEL)
    # ikon bookmark & share (dilukis)
    d.polygon([(70, 50), (110, 50), (110, 112), (90, 96), (70, 112)], fill=CREAM)
    d.ellipse([650, 50, 674, 74], fill=CREAM); d.ellipse([690, 88, 714, 112], fill=CREAM); d.ellipse([650, 98, 674, 122], fill=CREAM)
    d.line([(662, 62), (702, 100)], fill=CREAM, width=6); d.line([(662, 110), (702, 100)], fill=CREAM, width=6)
    d.text((380, 80), t1, font=F(BLK, 56), fill=CREAM, anchor="mm"); return im
SAVE = save_pill("SAVE & SHARE", "")
RECAP_T = stext("Simpan formula ni!", F(PF, 72), ESP)
def recap(items):
    hh = 30 + 100 * len(items); im = Image.new("RGBA", (880, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, 870, hh - 10], 40, fill=(255, 250, 242), outline=CARAMEL, width=5)
    for k, (a, b, col) in enumerate(items):
        y = 62 + k * 100
        if a: d.rounded_rectangle([40, y - 34, 250, y + 34], 34, fill=col); d.text((145, y), a, font=F(BLK, 36), fill=CREAM, anchor="mm")
        d.text((285, y), b, font=fit(b, XB, 46, 560), fill=ESP, anchor="lm")
    return im
RECAP = recap([("KALORI", "BB × 30, tolak 500", RED), ("PROTEIN", "Perempuan BB × 0.8–1 g", ESP), ("", "Lelaki BB × 1.5 g", ESP), ("AIR", "BB × 33 ml sehari", (60, 120, 160))])
BBN = stext("BB = berat badan (kg)", F(XB, 34), MOCHA, shadow=0)
def cta():
    im = Image.new("RGBA", (W, 480), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 30, W - 170, 460], 48, fill=(60, 35, 20, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 14, W - 170, 444], 48, fill=ESP)
    d.text((CX, 90), "Nak saya bantu", font=F(PF, 64), fill=CREAM, anchor="mm")
    d.text((CX, 180), "kira untuk anda?", font=F(GV, 92), fill=(240, 196, 120), anchor="mm")
    d.text((CX, 265), "Join program, makan 5 kali sehari", font=fit("Join program, makan 5 kali sehari", XB, 40, 720), fill=LATTE, anchor="mm")
    d.rounded_rectangle([CX - 240, 320, CX + 240, 406], 43, fill=CREAM); d.text((CX, 363), "DM “CANTIK”", font=F(BLK, 52), fill=ESP, anchor="mm")
    return im
CTA = cta()
NOTE = multiline(["*Anggaran umum untuk dewasa sihat. Keperluan setiap", "orang berbeza. Ada masalah kesihatan? Rujuk doktor."], F(XB, 26), MOCHA)

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "n3.wav", "-stream_loop", "-1", "-i", "music_soft.wav", "-filter_complex",
    "[1:a]highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad,asplit[v][sc];"
    "[2:a][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]",
    "-map", "0:v", "-map", "[a]", "-t", str(TOTAL), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy()
    if t < F1_AT:
        o = ease((F1_AT - t) / 0.3)
        for im, y, dl in HK:
            p = back((t - dl) / 0.45); paste(img, im, CX, y, min(1, ease((t - dl) / 0.2)) * o, 0.6 + 0.4 * min(p, 1.06))
        q = back((t - WT[8]) / 0.4); paste(img, SAVE, CX, 1110, min(1, ease((t - WT[8]) / 0.2)) * o, 0.5 + 0.5 * min(q, 1.08))
    for k, (a, hdr, ttl, els) in enumerate(SECS):
        b = SECS[k + 1][0] if k + 1 < len(SECS) else END_AT
        if not (a <= t < b): continue
        lt = t - a; o = ease((b - t) / 0.3)
        paste(img, HDR[hdr], CX, 335, ease(lt / 0.25) * o)
        p = back((lt - 0.15) / 0.45); paste(img, TTL[hdr], CX, 455, min(1, ease((lt - 0.15) / 0.2)) * o, 0.7 + 0.3 * min(p, 1.05))
        for (et, el, y) in els:
            le = t - et
            if le < 0: continue
            p = back(le / 0.45); al = min(1, ease(le / 0.2)) * o; sc = 0.8 + 0.2 * min(p, 1.04)
            if isinstance(el, tuple) and el[0] == "pair":
                paste(img, el[1], CX - 230, y + 30 * (1 - min(p, 1)), al, sc); paste(img, el[2], CX + 230, y + 30 * (1 - min(p, 1)), al, sc)
                paste(img, LT, CX, y - 40, ease((le - 0.3) / 0.3) * o)
            elif isinstance(el, tuple) and el[0] == "row":
                ims = el[1]; gap = 30; tw = sum(i.width for i in ims) + gap * (len(ims) - 1); x = CX - tw / 2
                for j, i in enumerate(ims):
                    pj = back((le - j * 0.15) / 0.4); paste(img, i, x + i.width / 2, y, min(1, ease((le - j * 0.15) / 0.2)) * o, 0.5 + 0.5 * min(pj, 1.06)); x += i.width + gap
            else:
                paste(img, el, CX, y + 30 * (1 - min(p, 1)), al, sc)
    if END_AT <= t:
        lt = t - END_AT; o = 1
        paste(img, RECAP_T, CX, 400, ease(lt / 0.3))
        p = back((lt - 0.2) / 0.45); paste(img, RECAP, CX, 670, min(1, ease((lt - 0.2) / 0.2)), 0.85 + 0.15 * min(p, 1.03))
        paste(img, BBN, CX, 915, ease((lt - 0.5) / 0.3))
        if t < CTA_AT: q = back((lt - 0.3) / 0.4); paste(img, SAVE, CX, 1080, min(1, ease((lt - 0.3) / 0.2)), 0.5 + 0.5 * min(q, 1.08))
        else:
            p = ease((t - CTA_AT) / 0.5); paste(img, CTA, W / 2, 1180 + 30 * (1 - p), p, 0.95 + 0.05 * p)
    if F1_AT <= t: paste(img, NOTE, CX, 1535, 0.9)
    for ph in PHR:
        if ph[0]["s"] - 0.05 <= t < ph[-1]["e"] + 0.25 and t < CTA_AT and t >= F1_AT:
            k = max(j for j, w in enumerate(ph) if w["s"] - 0.05 <= t) if t >= ph[0]["s"] - 0.05 else 0
            paste(img, cap_img(ph, k), CX, 1430); break
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s")
