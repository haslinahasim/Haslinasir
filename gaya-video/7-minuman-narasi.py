"""7 minuman orang Malaysia suka, tanpa sedar punca naik berat badan.
Coach Haslina's cloned-voice narration (ElevenLabs) drives the timing; real drink photos, captions from word timings, CTA."""
import json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-7-minuman-naik-berat.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK, RED, CREAM = (255, 255, 255), (255, 214, 120), (255, 160, 190), (225, 30, 40), (250, 244, 236)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.6; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
CX = (W - 60) / 2

words = json.load(open("words.json"))
NARR_END = words[-1]["e"]; TOTAL = NARR_END + 2.0
starts = [w["s"] for w in words if w["w"].startswith("Nombor")]
KALAU = next(w["s"] for w in words if w["w"].startswith("Kalau"))
NAK = [w["s"] for w in words if w["w"].startswith("Nak")][-1]
DRINKS = [("Teh Tarik", "manis gila!"), ("Milo Ais", "ingat sihat?"), ("Kopi 3 Dalam 1", "gula + krimer"),
          ("Jus Buah", "nama je buah"), ("Air Sirap Bandung", "bom gula la!"), ("Bubble Tea", "mutiara pun ada kalori"),
          ("Air Bergas", "kenyang tak!")]
LABEL = {"Jus Buah": "Jus Kotak", "Air Sirap Bandung": "Sirap Bandung"}
SEG = [(starts[i], starts[i + 1] if i + 1 < 7 else KALAU) for i in range(7)]

# ---------- background ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
g = np.exp(-(((xx - W / 2) / 760) ** 2 + ((yy - 760) / 900) ** 2))[..., None]
BG = Image.fromarray(np.clip(np.array([30, 16, 26]) + g * np.array([70, 34, 52]), 0, 255).astype(np.uint8)).convert("RGBA")

def shadow_text(t, font, col, stroke=0):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font, stroke_width=stroke)
    pad = 36; im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, 230), stroke_width=stroke + 3, stroke_fill=(0, 0, 0, 230))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0)); return im

def photo_card(name, size):
    p = Image.open(f"img/{name}.png").convert("RGB")
    p = ImageEnhance.Sharpness(p.resize((size - 40, size - 40), Image.LANCZOS)).enhance(1.6)
    im = Image.new("RGBA", (size + 50, size + 50), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([25, 36, size + 25, size + 36], 48, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([25, 25, size + 25, size + 25], 48, fill=WHITE, outline=GOLD, width=5)
    m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, p.width - 1, p.height - 1], 34, fill=255)
    im.paste(p, (45, 45), m); return im

def badge(n):
    im = Image.new("RGBA", (190, 190), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([20, 28, 170, 178], fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.ellipse([20, 20, 170, 170], fill=RED, outline=WHITE, width=6)
    d.text((95, 92), str(n), font=F(BLK, 96), fill=WHITE, anchor="mm"); return im

def tag(text):
    f = F(XB, 40); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = int(d.textlength(text, font=f)) + 80
    im = Image.new("RGBA", (w + 20, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, w + 10, 86], 38, fill=(255, 214, 120)); d.text((w / 2 + 10, 48), text, font=f, fill=(40, 20, 30), anchor="mm"); return im

CARDS = [photo_card(n, 470) for n, _ in DRINKS]
THUMBS = [photo_card(n, 230) for n, _ in DRINKS]
TITLES = [shadow_text(LABEL.get(n, n), F(BLK, 92 if len(LABEL.get(n, n)) < 14 else 76), WHITE) for n, _ in DRINKS]
TAGS = [tag("⚠ " + r if False else r) for _, r in DRINKS]
BADGES = [badge(i + 1) for i in range(7)]

HOOK = [(shadow_text("Korang tak perasan…", F(GV, 110), PINK), 360, 0.1), (shadow_text("7 AIR NI LA", F(BLK, 140), GOLD), 520, 0.4),
        (shadow_text("yang buat berat", F(PF, 74), WHITE), 650, 0.8), (shadow_text("NAIK MENCANAK!", F(BLK, 104), WHITE), 775, 1.2)]

# ---------- captions from word timings (phrases split on punctuation) ----------
def phrases(ws):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if w["w"][-1] in ",.!?" or len(cur) >= 6: out.append(cur); cur = []
    if cur: out.append(cur)
    return out
PHR = phrases(words)
def fix(t): return t.replace("PRODAK", "PRODUK")
def cap_img(ws, k):
    f = F(XB, 54); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    txt = " ".join(fix(w["w"]) for w in ws)
    while d.textlength(txt, font=f) > 860: f = F(XB, f.size - 2)
    tw = d.textlength(txt, font=f); im = Image.new("RGBA", (int(tw) + 90, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 10, tw + 90, 110], 40, fill=(10, 6, 10, 190))
    x = 45
    for i, w in enumerate(ws):
        t = fix(w["w"]); d.text((x, 60), t, font=f, fill=GOLD if i == k else WHITE, anchor="lm"); x += d.textlength(t + " ", font=f)
    return im

def cta():
    im = Image.new("RGBA", (W, 430), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 8, W - 170, 420], 44, fill=(30, 14, 22, 240), outline=GOLD + (170,), width=3)
    d.text((CX, 80), "Nak saya tolong korang", font=F(PF, 56), fill=WHITE, anchor="mm")
    g2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g2).text((CX, 175), "kurus, cantik & sihat?", font=F(GV, 90), fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g2.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 175), "kurus, cantik & sihat?", font=F(GV, 90), fill=PINK, anchor="mm")
    d.rounded_rectangle([CX - 230, 280, CX + 230, 360], 40, fill=RED); d.text((CX, 320), "DM “CANTIK”", font=F(BLK, 50), fill=WHITE, anchor="mm")
    return im
CTA = cta()
KAL = [shadow_text("Kalau hari-hari minum…", F(PFI, 66), WHITE), shadow_text("PAYAH LA NAK TURUN!", F(BLK, 80), GOLD)]

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

GRID = [(CX - 270 + (i % 4) * 180 + (90 if i >= 4 else 0), 640 + (i // 4) * 270) for i in range(7)]

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi.mp3", "-map", "0:v", "-map", "1:a", "-af", "highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad", "-t", str(TOTAL),
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy()
    if t < starts[0]:                                   # hook
        o = ease((starts[0] - t) / 0.3)
        for im, y, dl in HOOK:
            p = ease((t - dl) / 0.45)
            if p > 0: paste(img, im, CX, y + 25 * (1 - p), p * o, 0.94 + 0.06 * p)
        for i, th in enumerate(THUMBS):
            q = back((t - 1.5 - i * 0.12) / 0.4)
            if t > 1.5 + i * 0.12: paste(img, th, CX - 330 + (i % 4) * 220 + (110 if i >= 4 else 0), 920 + (i // 4) * 200, o, 0.55 * min(q, 1.08))
    for i, (a, b) in enumerate(SEG):                    # one drink per narration segment
        if a <= t < b:
            lt = t - a; o = ease((b - t) / 0.25)
            p = back(lt / 0.5); paste(img, CARDS[i], CX, 700 + 60 * (1 - min(p, 1)), min(1, ease(lt / 0.2)) * o, 0.7 + 0.3 * min(p, 1.06))
            q = back((lt - 0.15) / 0.45); paste(img, BADGES[i], CX - 250, 470, min(1, ease((lt - 0.15) / 0.2)) * o, 0.5 + 0.5 * min(q, 1.1))
            r = ease((lt - 0.25) / 0.4); paste(img, TITLES[i], CX, 1030 + 20 * (1 - r), r * o)
            s = back((lt - 0.9) / 0.4); paste(img, TAGS[i], CX, 1140, min(1, ease((lt - 0.9) / 0.2)) * o, 0.6 + 0.4 * min(s, 1.08))
            prog = shadow_text(f"{i + 1} / 7", F(XB, 40), (230, 220, 225)); paste(img, prog, CX, 300, o)
    if KALAU <= t < NAK:                                # recap grid
        lt = t - KALAU; o = ease((NAK - t) / 0.3)
        paste(img, KAL[0], CX, 360, ease(lt / 0.4) * o); paste(img, KAL[1], CX, 460, ease((lt - 0.4) / 0.4) * o)
        for i, th in enumerate(THUMBS):
            q = back((lt - 0.2 - i * 0.08) / 0.35)
            if lt > 0.2 + i * 0.08: paste(img, th, GRID[i][0], GRID[i][1] + 120, o, 0.75 * min(q, 1.08))
    if t >= NAK:
        p = ease((t - NAK) / 0.5); paste(img, CTA, W / 2, 860 + 30 * (1 - p), p, 0.95 + 0.05 * p)
    for ph in PHR:                                      # captions
        if ph[0]["s"] - 0.05 <= t < ph[-1]["e"] + 0.25 and t < NAK:
            k = max(j for j, w in enumerate(ph) if w["s"] - 0.05 <= t) if t >= ph[0]["s"] - 0.05 else 0
            paste(img, cap_img(ph, k), CX, 1330); break
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s")
