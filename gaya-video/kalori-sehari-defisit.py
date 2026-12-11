"""'Saya dah defisit kalori' — betul ke? A day of eating from morning to night with a running calorie meter.
Coach Haslina's cloned voice (ElevenLabs v3) drives timing; real food photos; captions from word timings; CTA."""
import json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, OUT = 1080, 1920, 30, "reel-defisit-kalori-sehari.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
BD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK, RED, GREEN, ORANGE = (255, 255, 255), (255, 214, 120), (255, 160, 190), (230, 40, 50), (70, 190, 100), (245, 150, 40)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.6; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
CX = (W - 60) / 2
TARGET = 1500

words = json.load(open("words.json"))
NARR_END = words[-1]["e"]; TOTAL = NARR_END + 2.0
# (start, add-time, photo, label, quote, clock, emoji, kcal)
ITEMS = [(6.76, 10.68, "Roti Bakar Kaya", "Roti Bakar Kaya", "“tak makan nasi…”", "8:00 PAGI", "☀️", 300),
         (11.8, 14.12, "Kopi 3 Dalam 1", "Kopi 3 Dalam 1", "", "10:00 PAGI", "☀️", 120),
         (15.16, 18.04, "Biskut Kering", "Biskut (4 keping)", "“lapar sikit…”", "11:00 PAGI", "☀️", 160),
         (19.12, 22.45, "Bihun Goreng", "Bihun Goreng (1 pinggan)", "“tak nak nasi kan…”", "1:00 TENGAH HARI", "🌞", 500),
         (23.53, 24.68, "Teh Tarik", "Teh Tarik", "", "4:00 PETANG", "🌤️", 200),
         (25.48, 26.42, "Kerepek", "Kerepek", "", "4:00 PETANG", "🌤️", 250),
         (27.8, 29.7, "Karipap", "Karipap (2 biji)", "", "6:00 PETANG", "🌇", 260),
         (30.94, 33.17, "Maggi Goreng", "Maggi Goreng", "“makan sikit je…”", "9:00 MALAM", "🌙", 450),
         (34.48, 37.4, "Biskut Kering", "Biskut lagi", "“sambil tengok drama…”", "11:00 MALAM", "🌙", 160)]
TOTAL_AT, CTA_AT = 38.52, 43.26
SEG = [(it[0], ITEMS[i + 1][0] if i + 1 < len(ITEMS) else TOTAL_AT) for i, it in enumerate(ITEMS)]
GRAND = sum(it[7] for it in ITEMS)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
g = np.exp(-(((xx - W / 2) / 760) ** 2 + ((yy - 820) / 900) ** 2))[..., None]
BG = Image.fromarray(np.clip(np.array([30, 16, 26]) + g * np.array([70, 34, 52]), 0, 255).astype(np.uint8)).convert("RGBA")

def stext(t, font, col, stroke=0):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font, stroke_width=stroke)
    pad = 36; im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, 230), stroke_width=stroke + 3, stroke_fill=(0, 0, 0, 230))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0)); return im

def emoji(ch, size):
    im = Image.new("RGBA", (180, 180), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 10), ch, font=EMO, embedded_color=True)
    bb = im.getbbox(); im = im.crop(bb) if bb else im; return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)

def photo_card(name, size):
    p = Image.open(f"img/{name}.png").convert("RGB")
    p = ImageEnhance.Sharpness(p.resize((size - 40, size - 40), Image.LANCZOS)).enhance(1.6)
    im = Image.new("RGBA", (size + 50, size + 50), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([25, 36, size + 25, size + 36], 48, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([25, 25, size + 25, size + 25], 48, fill=WHITE, outline=GOLD, width=5)
    m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, p.width - 1, p.height - 1], 34, fill=255)
    im.paste(p, (45, 45), m); return im

def pill(text, fill, col, font, emo=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(text, font=font); ew = 64 if emo else 0
    w = int(tw + ew + 70); im = Image.new("RGBA", (w + 20, 110), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 18, w + 10, 100], 41, fill=(0, 0, 0, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, w + 10, 92], 41, fill=fill)
    x = 45
    if emo: im.alpha_composite(emoji(emo, 52), (x - 5, 25)); x += ew
    d.text((x, 51), text, font=font, fill=col, anchor="lm"); return im

def bump(k):
    im = Image.new("RGBA", (300, 130), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([12, 20, 288, 120], 50, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([12, 12, 288, 112], 50, fill=RED, outline=WHITE, width=5)
    d.text((150, 62), f"+{k} kcal", font=F(BLK, 52), fill=WHITE, anchor="mm"); return im.rotate(-6, resample=Image.BICUBIC, expand=True)

CARDS = {it[2]: photo_card(it[2], 470) for it in ITEMS}
NAMES = [stext(it[3], F(BLK, 80 if len(it[3]) < 17 else 66), WHITE) for it in ITEMS]
QUOTES = [stext(it[4], F(PFI, 54), GOLD) if it[4] else None for it in ITEMS]
CLOCKS = [pill(it[5], (255, 255, 255), (40, 20, 30), F(XB, 42), it[6]) for it in ITEMS]
BUMPS = [bump(it[7]) for it in ITEMS]

def meter(val, flash):
    """Running calorie meter: big number, bar with target line."""
    im = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, 10, W - 150, 280], 40, fill=(20, 10, 16, 230), outline=GOLD + (150,), width=3)
    col = GREEN if val < TARGET * 0.8 else ORANGE if val <= TARGET else RED
    d.text((CX, 62), "JUMLAH KALORI HARI NI", font=F(XB, 34), fill=(230, 220, 225), anchor="mm")
    f = F(BLK, int(104 * (1 + 0.15 * flash)))
    d.text((CX, 140), f"{int(val):,}", font=f, fill=col, anchor="mm")
    x0, x1, y = 150, W - 210, 225; full = 2800
    d.rounded_rectangle([x0, y - 14, x1, y + 14], 14, fill=(70, 55, 65))
    d.rounded_rectangle([x0, y - 14, x0 + (x1 - x0) * min(val / full, 1), y + 14], 14, fill=col)
    tx = x0 + (x1 - x0) * TARGET / full; d.line([(tx, y - 28), (tx, y + 28)], fill=WHITE, width=5)
    d.text((tx, y + 44), "sasaran defisit ±1,500", font=F(BD, 24), fill=(230, 230, 235), anchor="mm")
    return im

HOOK = [(stext("“Saya dah defisit", F(PF, 82), WHITE), 520, 0.2), (stext("kalori…”", F(PF, 82), WHITE), 625, 0.5),
        (stext("tapi berat tak turun-turun?", F(PFI, 56), PINK), 750, 1.4), (stext("BETUL KE?", F(BLK, 130), GOLD), 900, 4.3),
        (stext("Jom tengok dari pagi sampai malam", F(XB, 50), WHITE), 1050, 5.0)]

def phrases(ws):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if w["w"][-1] in ",.!?" or len(cur) >= 6: out.append(cur); cur = []
    if cur: out.append(cur)
    return out
PHR = phrases(words)
def cap_img(ws, k):
    f = F(XB, 52); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); txt = " ".join(w["w"] for w in ws)
    while d.textlength(txt, font=f) > 860: f = F(XB, f.size - 2)
    tw = d.textlength(txt, font=f); im = Image.new("RGBA", (int(tw) + 90, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 10, tw + 90, 110], 40, fill=(10, 6, 10, 190)); x = 45
    for i, w in enumerate(ws):
        d.text((x, 60), w["w"], font=f, fill=GOLD if i == k else WHITE, anchor="lm"); x += d.textlength(w["w"] + " ", font=f)
    return im

def cta():
    im = Image.new("RGBA", (W, 430), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 8, W - 170, 420], 44, fill=(30, 14, 22, 240), outline=GOLD + (170,), width=3)
    d.text((CX, 70), "Nak saya bantu?", font=F(PF, 62), fill=WHITE, anchor="mm")
    d.text((CX, 145), "Join program, lebih mudah", font=F(XB, 50), fill=GOLD, anchor="mm")
    fg = F(GV, 84)
    while d.textlength("makan 5 kali tanpa berlapar", font=fg) > 760: fg = F(GV, fg.size - 2)
    g2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g2).text((CX, 222), "makan 5 kali tanpa berlapar", font=fg, fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g2.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 222), "makan 5 kali tanpa berlapar", font=fg, fill=PINK, anchor="mm")
    d.rounded_rectangle([CX - 230, 305, CX + 230, 385], 40, fill=RED); d.text((CX, 345), "DM “CANTIK”", font=F(BLK, 50), fill=WHITE, anchor="mm")
    return im
CTA = cta()
NOTE = stext("*Anggaran kalori. Keperluan setiap orang berbeza.", F(BD, 28), (215, 210, 215))

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

def cal_at(t):
    v, flash = 0.0, 0.0
    for it in ITEMS:
        if t >= it[1]:
            p = ease((t - it[1]) / 0.6); v += it[7] * p
            if t - it[1] < 0.5: flash = max(flash, 1 - (t - it[1]) / 0.5)
    return v, flash

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi.mp3", "-map", "0:v", "-map", "1:a",
    "-af", "highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,loudnorm=I=-15:TP=-1.5,apad",
    "-t", str(TOTAL), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy()
    if t < ITEMS[0][0]:                                   # hook
        o = ease((ITEMS[0][0] - t) / 0.3)
        for im, y, dl in HOOK:
            p = ease((t - dl) / 0.45)
            if p > 0: paste(img, im, CX, y + 25 * (1 - p), p * o, 0.94 + 0.06 * p)
    elif t < TOTAL_AT:                                    # the day, item by item
        v, fl = cal_at(t); paste(img, meter(v, fl), W / 2, 450, ease((t - ITEMS[0][0]) / 0.4))
        for i, (a, b) in enumerate(SEG):
            if a <= t < b:
                lt = t - a; o = ease((b - t) / 0.25); it = ITEMS[i]
                paste(img, CLOCKS[i], CX, 645, min(1, ease(lt / 0.25)) * o)
                p = back(lt / 0.5); paste(img, CARDS[it[2]], CX, 935 + 50 * (1 - min(p, 1)), min(1, ease(lt / 0.2)) * o, 0.7 + 0.3 * min(p, 1.06))
                r = ease((lt - 0.25) / 0.4); paste(img, NAMES[i], CX, 1255, r * o)
                if QUOTES[i] is not None: paste(img, QUOTES[i], CX, 1335, ease((lt - 0.5) / 0.4) * o)
                if t >= it[1]:
                    q = back((t - it[1]) / 0.35); paste(img, BUMPS[i], CX + 260, 745, min(1, ease((t - it[1]) / 0.15)) * o, 0.5 + 0.5 * min(q, 1.12))
    elif t < CTA_AT:                                      # grand total vs target
        lt = t - TOTAL_AT; o = ease((CTA_AT - t) / 0.3)
        paste(img, stext("JUMLAH SEHARI", F(XB, 52), (230, 220, 225)), CX, 470, ease(lt / 0.4) * o)
        cnt = GRAND * ease((lt - 0.3) / 1.6)
        paste(img, stext(f"{int(cnt):,}", F(BLK, 220), RED, 4), CX, 650, ease((lt - 0.2) / 0.3) * o, 1 + 0.08 * max(0, 1 - abs(lt - 1.9) / 0.3))
        paste(img, stext("KALORI!", F(BLK, 96), WHITE), CX, 820, ease((lt - 0.4) / 0.4) * o)
        p = ease((lt - 2.2) / 0.5)
        if p > 0:
            bar = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(bar); x0, x1 = 150, W - 210
            for j, (lab, val, col) in enumerate([("Anda makan", GRAND, RED), ("Sasaran defisit*", TARGET, GREEN)]):
                y = 60 + j * 130; d.text((x0, y - 34), lab, font=F(XB, 36), fill=WHITE, anchor="lm")
                d.rounded_rectangle([x0, y, x0 + (x1 - x0) * val / 2800 * p, y + 50], 25, fill=col)
                d.text((x0 + (x1 - x0) * val / 2800 * p + 16, y + 25), f"{val:,}", font=F(BLK, 40), fill=col, anchor="lm")
            paste(img, bar, W / 2, 1060, o)
        paste(img, stext("Ni bukan defisit, ni dah LEBIH!", F(XB, 56), GOLD), CX, 1290, ease((lt - 3.0) / 0.4) * o)
    else:
        p = ease((t - CTA_AT) / 0.5); paste(img, CTA, W / 2, 860 + 30 * (1 - p), p, 0.95 + 0.05 * p)
    if t >= ITEMS[0][0]: paste(img, NOTE, CX, 1525, 0.9)
    for ph in PHR:
        if ph[0]["s"] - 0.05 <= t < ph[-1]["e"] + 0.25 and t < CTA_AT:
            k = max(j for j, w in enumerate(ph) if w["s"] - 0.05 <= t) if t >= ph[0]["s"] - 0.05 else 0
            paste(img, cap_img(ph, k), CX, 1420, 1); break
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s", "total", GRAND)
