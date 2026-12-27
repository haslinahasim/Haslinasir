"""Tutorial (suara AI CH): cara lihat Volume Point dalam apps Herbalife (rakaman skrin klien) — brown aesthetic, bingkai telefon, LANGKAH 1–4, bulatan tekan, kad zoom, nama & ID ahli dikaburkan, muzik lembut, tiada suara."""
import json, math, subprocess, sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
IN, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("in.mp4", "reel-cara-lihat-volume-point.mp4")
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


# ---------- sumber: rakaman skrin 288x640 ----------
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", IN, "-t", "21.3", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
SRC = np.frombuffer(raw, np.uint8).reshape(-1, 640, 288, 3).copy(); NS = len(SRC)
# kaburkan maklumat peribadi: nama ahli (menu) & ID ahli (bawah "My Volume Summary")
gray = lambda a: cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
TPL = gray(SRC[int(15.5 * 30)][158:182, 40:250])
def blur(a, x0, y0, x1, y1):
    y0, y1 = max(0, y0), min(640, y1)
    if y1 > y0: a[y0:y1, x0:x1] = cv2.GaussianBlur(a[y0:y1, x0:x1], (0, 0), 6)
for i in range(NS):
    s = i / 30
    if 1.85 <= s <= 2.35: blur(SRC[i], 0, 104, 240, 140)
    elif 2.35 < s <= 6.15: blur(SRC[i], 36, 108, 165, 136)
    if s >= 6.0:
        r = cv2.matchTemplate(gray(SRC[i]), TPL, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
        if mv > 0.6: blur(SRC[i], 140, ml[1] + 40, 222, ml[1] + 60)

# ---------- masa ikut suara AI CH (narasi.mp3 + words.json) ----------
VO = 0.3; WD = json.load(open("words.json")); wt = lambda i: WD[i]["s"] + VO
A, B, C, P, D, E, U, M, Q = wt(16), wt(29), wt(34), wt(43), wt(51), wt(58), wt(66), wt(79), wt(87)
END_T = WD[-1]["e"] + VO + 1.6
# peta masa output -> masa sumber (o0, o1, s0, s1)
SEG = [(0, A, 0.3, 0.3), (A, A + 2.4, 1.85, 1.85), (A + 2.4, A + 3.4, 1.85, 2.7), (A + 3.4, B, 2.7, 2.7),
       (B, C - 0.6, 4.5, 4.5), (C - 0.6, C + 0.6, 5.3, 6.8),
       (C + 0.6, C + 2.4, 6.8, 9.5), (C + 2.4, E, 9.5, 9.5),
       (E, E + 1.8, 9.5, 15.5), (E + 1.8, M, 15.5, 15.5), (M, END_T, 15.5, 15.5)]
TOTAL = END_T
def src_t(t):
    for o0, o1, s0, s1 in SEG:
        if o0 <= t < o1: return s0 + (s1 - s0) * (t - o0) / (o1 - o0)
    return SEG[-1][3]

# ---------- telefon ----------
PW, PH, PCX, PCY = 432, 960, CX, 1068
def cam(t):   # (zoom, pusat x, pusat y) dalam koordinat sumber
    k = [(0, 1, 144, 320), (B + 0.05, 1, 144, 320), (B + 0.7, 1.45, 100, 250), (C - 0.9, 1.45, 100, 250), (C - 0.4, 1, 144, 320)]
    for a, b in zip(k, k[1:]):
        if a[0] <= t < b[0]:
            u = ease((t - a[0]) / (b[0] - a[0])); return tuple(a[i] + (b[i] - a[i]) * u for i in (1, 2, 3))
    return k[-1][1:]
MASK = Image.new("L", (PW, PH), 0); ImageDraw.Draw(MASK).rounded_rectangle([0, 0, PW - 1, PH - 1], 38, fill=255)
BEZ = Image.new("RGBA", (PW + 120, PH + 120), (0, 0, 0, 0)); sh = Image.new("RGBA", BEZ.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle([44, 58, PW + 76, PH + 86], 58, fill=(60, 35, 20, 130)); BEZ.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
ImageDraw.Draw(BEZ).rounded_rectangle([44, 44, PW + 76, PH + 76], 56, fill=(40, 28, 22))
ImageDraw.Draw(BEZ).rounded_rectangle([47, 47, PW + 73, PH + 73], 54, outline=(110, 85, 70), width=2)
def to_scr(x, y, z, cx, cy):   # koordinat sumber -> skrin output
    vw, vh = 288 / z, 640 / z; x0 = min(max(cx - vw / 2, 0), 288 - vw); y0 = min(max(cy - vh / 2, 0), 640 - vh)
    return PCX - PW / 2 + (x - x0) * PW / vw, PCY - PH / 2 + (y - y0) * PH / vh
def phone(img, t, dim=0):
    a = SRC[min(int(src_t(t) * 30), NS - 1)]; z, cx, cy = cam(t)
    vw, vh = 288 / z, 640 / z; x0 = min(max(cx - vw / 2, 0), 288 - vw); y0 = min(max(cy - vh / 2, 0), 640 - vh)
    scr = Image.fromarray(a).crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((PW, PH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
    if dim: scr = Image.blend(scr, Image.new("RGB", scr.size, ESP), dim)
    img.alpha_composite(BEZ, (int(PCX - BEZ.width / 2), int(PCY - BEZ.height / 2)))
    img.paste(scr, (int(PCX - PW / 2), int(PCY - PH / 2)), MASK)
    return z, cx, cy

def tap(img, t, t0, t1, sx, sy, camv):
    if not (t0 <= t < t1): return
    x, y = to_scr(sx, sy, *camv); u = (t - t0) % 1.0; ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    r = 30 + 40 * u; d.ellipse([x - r, y - r, x + r, y + r], outline=GOLD + (int(255 * (1 - u)),), width=8)
    d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=(240, 196, 120, 150), outline=ESP + (230,), width=5)
    img.alpha_composite(ov)
    # jari penunjuk
    paste(img, HAND, x + 58, y + 70, a=ease((t - t0) / 0.3))
HAND = stext("👆", ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109), (0, 0, 0), shadow=80).resize((110, 110))

# ---------- teks atas ----------
def hook():
    im = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
    paste(im, stext("CARA LIHAT", F(BLK, 82), ESP), CX, 48)
    paste(im, stext("Volume Point", F(GV, 140), CARAMEL, shadow=50), CX, 142)
    paste(im, pill("DALAM APPS HERBALIFE", F(BLK, 40), CREAM, GREEN, padx=40), CX, 238)
    return im
HOOK = hook()
def step_top(n, l1, l2=None):
    im = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
    paste(im, pill(f"LANGKAH {n}", F(BLK, 40), CREAM, ESP, padx=40), CX, 50)
    paste(im, stext(l1, fit(l1, XB, 54, 860), ESP, shadow=40), CX, 140)
    if l2: paste(im, stext(l2, fit(l2, XB, 54, 860), ESP, shadow=40), CX, 212)
    return im
STEPS = [(A, B, step_top(1, "Buka apps Herbalife,", "tekan ikon menu (3 garis)")),
         (B, C, step_top(2, "Tekan “My Volume”")),
         (C, E, step_top(3, "Scroll ke bawah, cari", "“Your Unaudited Volume”")),
         (E, M, step_top(4, "Scroll lagi, tengok", "“My Volume Summary”"))]

# ---------- kad zoom (petikan skrin dibesarkan) ----------
def zcard(src_s, box, hl=None, w=860, hx=54):
    a = Image.fromarray(SRC[int(src_s * 30)]).crop(box); sc = w / a.width
    a = a.resize((w, int(a.height * sc)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2)).convert("RGBA")
    if hl:
        ov = Image.new("RGBA", a.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for y0, y1 in hl: d.rounded_rectangle([int((hx - box[0]) * sc), int((y0 - box[1]) * sc), w - 10, int((y1 - box[1]) * sc)], 12, fill=(255, 214, 90, 95), outline=(214, 150, 40, 255), width=5)
        a = Image.alpha_composite(a, ov)
    im = Image.new("RGBA", (w + 80, a.height + 80), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 44, w + 50, a.height + 54], 30, fill=(60, 35, 20, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([28, 28, w + 52, a.height + 52], 30, fill=CARAMEL)
    m = Image.new("L", a.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, a.height - 1], 22, fill=255); im.paste(a, (40, 40), m)
    return im
Z3 = zcard(9.5, (36, 180, 262, 346), hl=[(287, 318)], w=820)
Z4A = zcard(15.5, (36, 152, 262, 222), w=820)
Z4B = zcard(15.5, (36, 458, 262, 506), hl=[(463, 480)], w=820, hx=40)
LENS = pill("ZOOM", F(BLK, 34), ESP, GOLD, padx=30)
def note(lines, col=ESP):
    f = F(XB, 40); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = int(max(d.textlength(l, font=f) for l in lines)) + 90; h = 58 * len(lines) + 46
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 30, w + 20, h + 30], 28, fill=(60, 35, 20, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, w + 20, h + 20], 28, fill=(255, 250, 242), outline=col, width=4)
    for i, l in enumerate(lines): d.text((20 + w / 2, 20 + 23 + 29 + 58 * i), l, font=f, fill=ESP if i else col, anchor="mm")
    return im
N3 = note(["Personally Purchased Volume", "= VP pembelian anda sendiri"], GREEN)
N3B = note(["Downline Volume", "= VP dari downline anda"], CARAMEL)
N4 = note(["Unaudited Volume", "= volume dibeli oleh anda", "& downline (bulan semasa)"], BLUE)
def endcard():
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 40, W - 170, 390], 48, fill=(30, 18, 12, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 20, W - 170, 370], 48, fill=ESP); d.rounded_rectangle([128, 38, W - 188, 352], 36, outline=GOLD + (150,), width=2)
    d.text((CX, 130), "Mudah je kan?", font=F(GV, 116), fill=GOLD, anchor="mm")
    paste(im, pill("SIMPAN & SHARE video ni!", F(BLK, 44), ESP, CREAM, padx=40), CX, 275); return im
END = endcard()
def askcard():
    im = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([130, 36, W - 190, 270], 40, fill=(30, 18, 12, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([130, 20, W - 190, 254], 40, fill=(255, 250, 242), outline=CARAMEL, width=5)
    t1 = "Nak lagi jelas nak cari di mana?"; d.text((CX, 85), t1, font=fit(t1, XB, 46, 680), fill=ESP, anchor="mm")
    paste(im, pill("TANYA COACH ANDA!", F(BLK, 48), CREAM, ESP, padx=44), CX, 180); return im
ASK = askcard()
STAMP4 = stamp("4 LANGKAH JE!", RED, 62)

def pop(t, t0, d=0.35): return back((t - t0) / d) if t >= t0 else 0

# ---------- render ----------
music = "music_soft.wav"
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", music, "-i", "narasi.wav", "-filter_complex",
    f"[2:a]adelay={int(VO*1000)}:all=1,highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-15:TP=-1.5,apad,asplit[v][sc];"
    f"[1:a]volume=1.6,atrim=0:{TOTAL},afade=t=in:d=0.5[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];"
    f"[v][md]amix=inputs=2:duration=first:normalize=0,atrim=0:{TOTAL},afade=t=out:st={TOTAL-1.5}:d=1.5,alimiter=limit=0.95[a]", "-map", "0:v", "-map", "[a]",
    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
for fi in range(int(TOTAL * FPS)):
    t = fi / FPS; img = BG.copy()
    for (x, y, ph, sp, col) in LEAF[:10]:
        yy2 = (y - t * 30 * sp) % 1500 + 250; ImageDraw.Draw(img).ellipse([x - 7, yy2 - 4, x + 7, yy2 + 4], fill=col + (90,))
    dim = 0.55 * ease((t - M) / 0.5) if t > M else 0
    camv = phone(img, t, dim)
    # teks atas
    if t < A: paste(img, HOOK, W / 2, 425, a=1 - ease((t - A + 0.3) / 0.3) if t > A - 0.3 else 1)
    for a0, a1, im_ in STEPS:
        if a0 <= t < a1:
            u = ease((t - a0) / 0.35); paste(img, im_, W / 2 - 40 * (1 - u) + 0, 425, a=u * (1 - ease((t - a1 + 0.2) / 0.2)))
    if 2.4 < t < A - 0.1: paste(img, STAMP4, CX + 40, 1340, sc=pop(t, 2.4), a=1 - ease((t - A + 0.4) / 0.3))
    # bulatan tekan
    tap(img, t, A + 0.4, A + 2.4, 21, 53, camv)
    tap(img, t, B + 0.7, C - 0.6, 66, 258, camv)
    # langkah 3: kad zoom + nota
    Z3T = C + 2.5
    if Z3T <= t < E:
        a = 1 - ease((t - E + 0.3) / 0.3); paste(img, Z3, CX, 900, sc=pop(t, Z3T, 0.45), a=a); paste(img, LENS, CX - 300, 560, a=a * ease((t - Z3T - 0.2) / 0.3))
        if t > P: paste(img, N3, CX, 1370, sc=pop(t, P), a=a * (1 - ease((t - D + 0.15) / 0.25)))
        if t > D: paste(img, N3B, CX, 1370, sc=pop(t, D), a=a)
    # langkah 4
    Z4T = E + 1.9
    if Z4T <= t < M:
        a = 1 - ease((t - M + 0.3) / 0.3); paste(img, LENS, CX - 300, 560, a=a * ease((t - Z4T - 0.2) / 0.3))
        paste(img, Z4A, CX, 720, sc=pop(t, Z4T, 0.45), a=a)
        if t > U - 0.4: paste(img, Z4B, CX, 960, sc=pop(t, U - 0.4, 0.45), a=a)
        if t > U + 0.3: paste(img, N4, CX, 1260, sc=pop(t, U + 0.3), a=a)
    # penutup
    if t >= M + 0.1:
        paste(img, END, W / 2, 960, sc=pop(t, M + 0.1, 0.5))
        if t >= Q - 0.1: paste(img, ASK, W / 2, 1320, sc=pop(t, Q - 0.1, 0.45))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", OUT, TOTAL)
