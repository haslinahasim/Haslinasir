"""Gaya video doktor/edukasi (rujukan klien): talking head CH + kad info putih di atas kepala (ikon/gambar + kata kunci)
+ kapsyen perkataan ikut suara (kata kunci emas) + babak infografik penuh skrin latar krim (polaroid gambar sebenar, nombor besar,
jam, peratus, pek produk) yang selang-seli dengan muka; bunyi asal. Topik: Azam 2027 nak tukar saiz baju — betulkan mindset dulu.
Video 540x960 diskala 2x & diturunkan SHIFT px (atas diisi jalur atas video kabur) supaya ada ruang kad atas kepala."""
import subprocess, numpy as np, math, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
G = "/home/user/Haslinasir/gaya-video/"
FT = "/root/.fonts/"; ID = "/usr/share/fonts/opentype/inter/"
PFI, PF = FT + "Playfair_Display_ital_wght_1_700_.woff2", FT + "Playfair_Display_wght_800_.woff2"
BLK, XB, BD, MED = ID + "InterDisplay-Black.otf", ID + "InterDisplay-ExtraBold.otf", ID + "InterDisplay-Bold.otf", ID + "InterDisplay-Medium.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
GOLD, YEL, ESP, TEAL, RED, CREAM = (240, 190, 70), (255, 214, 90), (58, 36, 26), (24, 120, 120), (214, 64, 64), (250, 246, 238)
SHIFT = 160
DUR = 175.77; HOLD = 2.5; TOT = DUR + HOLD; NT = int(TOT * FPS)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.7; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2
def paste(base, im, x, y, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
def tsize(t, f):
    l, tp, r, b = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((0, 0), t, font=f); return r - l, b - tp, l, tp
def stext(t, font, col, sh=True, sw=5, blur=8):
    w, h, l, tp = tsize(t, font); pad = 30
    im = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    if sh:
        s = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(s).text((pad - l, pad - tp + 4), t, font=font, fill=(0, 0, 0, 210), stroke_width=sw)
        im.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col); return im
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)
def load(p, size=None, cover=True):
    im = Image.open(p).convert("RGBA")
    if im.mode == "RGBA" and im.getchannel("A").getextrema()[0] < 250: im = im.crop(im.getbbox())
    if size:
        if cover:
            s = max(size[0] / im.width, size[1] / im.height); im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
            x, y = (im.width - size[0]) // 2, (im.height - size[1]) // 2; im = im.crop((x, y, x + size[0], y + size[1]))
        else:
            s = min(size[0] / im.width, size[1] / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return im
def shadowed(im, r=16, a=110, off=10):
    pad = r * 2; out = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    s = Image.new("RGBA", out.size, (0, 0, 0, 0)); m = im.getchannel("A").point(lambda v: v * a // 255)
    s.paste((0, 0, 0, 255), (pad, pad + off), m); out.alpha_composite(s.filter(ImageFilter.GaussianBlur(r))); out.alpha_composite(im, (pad, pad)); return out
def polaroid(path, label, sz=300, lab_col=ESP, chip=None):
    ph = load(path, (sz, sz)); card = Image.new("RGBA", (sz + 28, sz + 92), (255, 255, 255, 255)); card.paste(ph, (14, 14))
    d = ImageDraw.Draw(card); f = F(BD, 34); w, h, l, tp = tsize(label, f)
    while w > sz and f.size > 20: f = F(BD, f.size - 2); w, h, l, tp = tsize(label, f)
    d.text(((sz + 28 - w) // 2 - l, sz + 14 + (78 - h) // 2 - tp), label, font=f, fill=lab_col)
    return shadowed(card)
def pack(path, h=360):
    im = load(path); im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS); return shadowed(im, 14, 90, 8)
def chip(t, bg=RED, fg=(255, 255, 255), size=42):
    f = F(BLK, size); w, h, l, tp = tsize(t, f); im = Image.new("RGBA", (w + 56, h + 34), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w + 55, h + 33], 16, fill=bg); ImageDraw.Draw(im).text((28 - l, 17 - tp), t, font=f, fill=fg)
    return shadowed(im, 8, 90, 5)
# ---------- kad atas (putih, ikon/gambar + teks)
def topcard(lines, icon=None, num=None):
    """lines: [(teks, font, warna)]"""
    rows = [tsize(t, f) for t, f, c in lines]; tw = max(r[0] for r in rows); th = sum(r[1] for r in rows) + 12 * (len(rows) - 1)
    ic = 0
    if icon is not None: ic = icon.width + 26
    if num is not None: ic = 110
    w = tw + ic + 70; h = max(th + 56, 130)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(255, 255, 255, 250), outline=(TEAL[0], TEAL[1], TEAL[2], 255), width=4)
    x = 34
    if num is not None:
        d.ellipse([x, h / 2 - 42, x + 84, h / 2 + 42], fill=GOLD); fn = F(BLK, 56); nw, nh, nl, nt = tsize(str(num), fn)
        d.text((x + 42 - nw / 2 - nl, h / 2 - nh / 2 - nt), str(num), font=fn, fill=ESP); x += 110
    elif icon is not None:
        im.alpha_composite(icon, (x, int(h / 2 - icon.height / 2))); x += ic
    y = (h - th) / 2
    for (t, f, c), (rw, rh, l, tp) in zip(lines, rows):
        d.text((x - l, y - tp), t, font=f, fill=c); y += rh + 12
    return shadowed(im, 12, 90, 6)
def round_thumb(path, s=96):
    ph = load(path, (s, s)); m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255); ph.putalpha(m); return ph
J, S_, K, SN = G + "gambar-jangan-skip/", G + "gambar-sayur/", G + "gambar-kuih/", G + "gambar-senaman/"
HOOK = topcard([("AZAM 2027", F(BLK, 92), RED), ("NAK TUKAR", F(BLK, 70), ESP), ("SAIZ BAJU?", F(BLK, 92), ESP),
                ("👂 dengar video sampai habis", F(BD, 36), TEAL)])
# emoji dalam teks Inter tak keluar -> ganti baris akhir dengan emoji berasingan
HOOK = topcard([("AZAM 2027", F(BLK, 92), RED), ("NAK TUKAR", F(BLK, 70), ESP), ("SAIZ BAJU?", F(BLK, 92), ESP),
                ("dengar video sampai habis!", F(BD, 36), TEAL)], emoji("👗", 90))
TOPS = [  # (mula, tamat, kad, y)
    (0.0, 9.0, HOOK, 470),
    (15.5, 23.8, topcard([("sebelum mula diet", F(MED, 34), TEAL), ("TUKAR MINDSET", F(BLK, 60), ESP)], emoji("🧠", 80)), 440),
    (35.0, 44.2, topcard([("hari ni", F(MED, 34), TEAL), ("ALL ABOUT MINDSET", F(BLK, 56), ESP)], emoji("🧠", 80)), 440),
    (44.3, 53.6, topcard([("yakin & nekad", F(MED, 34), TEAL), ("KITA BOLEH!", F(BLK, 60), ESP)], emoji("💪", 80)), 440),
    (64.9, 80.6, topcard([("yakinkan", F(MED, 34), TEAL), ("MINDA BAWAH SEDAR", F(BLK, 54), ESP)], emoji("🧠", 80)), 440),
    (96.2, 107.1, topcard([("kalau stress", F(MED, 34), TEAL), ("BADAN REJECT", F(BLK, 60), RED)], emoji("🙅", 80)), 440),
    (129.1, 132.4, topcard([("badan terima", F(MED, 34), TEAL), ("RUTIN BARU", F(BLK, 60), ESP)], emoji("✅", 80)), 440),
    (132.5, 133.9, topcard([("sama juga dengan", F(MED, 34), TEAL), ("SENAMAN", F(BLK, 60), ESP)], emoji("🏃", 80)), 440),
    (31.0, 35.0, topcard([("sekarang", F(MED, 34), TEAL), ("47 TAHUN", F(BLK, 60), ESP)], emoji("😊", 80)), 440),
    (80.9, 84.6, topcard([("diet tak best", F(MED, 34), TEAL), ("RASA STRESS", F(BLK, 60), RED)], emoji("😫", 80)), 440),
    (88.6, 91.4, topcard([("badan keluarkan", F(MED, 34), TEAL), ("HORMON STRESS", F(BLK, 58), RED)], emoji("📈", 80)), 440),
    (111.2, 114.7, topcard([("menang", F(MED, 34), TEAL), ("1 PERKARA PUN OK!", F(BLK, 54), ESP)], emoji("🏆", 80)), 440),
    (119.2, 123.6, topcard([("berjaya minum", F(MED, 34), TEAL), ("AIR 3 LITER", F(BLK, 60), ESP)], emoji("💧", 80)), 440),
    (137.8, 144.4, topcard([("senaman tak best", F(MED, 34), TEAL), ("RASA STRESS", F(BLK, 60), RED)], emoji("😩", 80)), 440),
    (151.8, 155.4, topcard([("walaupun penat", F(MED, 34), TEAL), ("SERONOK!", F(BLK, 60), ESP)], emoji("😄", 80)), 440),
    (156.8, 162.5, topcard([("badan kata", F(MED, 34), TEAL), ("\"TUAN AKU SUKA!\"", F(BLK, 56), ESP)], emoji("😄", 80)), 440),
]
def circles5(t0, t): return Image.new("RGBA", (W, 10), (0, 0, 0, 0))
# ---------- babak infografik penuh skrin
BG = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(BG)
for y in range(H):
    k = y / H; d.line([(0, y), (W, y)], fill=(int(250 - 8 * k), int(246 - 12 * k), int(238 - 18 * k), 255))
for (x, y, r, c) in [(930, 260, 150, (255, 214, 150, 90)), (120, 1650, 220, (170, 220, 210, 80)), (980, 1500, 120, (255, 200, 180, 70))]:
    b = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(b).ellipse([x - r, y - r, x + r, y + r], fill=c); BG.alpha_composite(b.filter(ImageFilter.GaussianBlur(40)))
def dtext(t, size, col=ESP, font=BLK): return stext(t, F(font, size), col, sh=False)
P = {k: polaroid(v, k) for k, v in {
    "Air kosong": S_ + "Air Kosong.png", "Kerepek": G + "gambar-makanan-almari/Kerepek.png", "Kuih": K + "Karipap.png",
    "Pisang goreng": K + "Pisang Goreng.png", "Squat": SN + "1.png", "Lunge": SN + "6.png", "Brisk walk": SN + "7.png"}.items()}
def calendar(top="JANUARI", big="1", sz=360):
    im = Image.new("RGBA", (sz, int(sz * 1.05)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 20, sz - 1, im.height - 1], 34, fill=(255, 255, 255), outline=ESP, width=10)
    d.rounded_rectangle([0, 20, sz - 1, 130], 34, fill=RED); d.rectangle([5, 90, sz - 6, 130], fill=RED)
    for x in (sz * 0.28, sz * 0.72): d.rounded_rectangle([x - 12, 0, x + 12, 60], 10, fill=ESP)
    f = F(BLK, 54); w, h, l, tp = tsize(top, f); d.text((sz / 2 - w / 2 - l, 75 - h / 2 - tp), top, font=f, fill=(255, 255, 255))
    f = F(BLK, 220); w, h, l, tp = tsize(big, f); d.text((sz / 2 - w / 2 - l, 130 + (im.height - 130) / 2 - h / 2 - tp), big, font=f, fill=ESP)
    return shadowed(im)
def lay(items, t, t0):  # items: (im, x, y, delay, rot)
    out = BG.copy()
    for im, x, y, dl, rot in items:
        q = (t - t0 - dl) / 0.4
        if q > 0: paste(out, im, x, y + 40 * (1 - ease(q)), ease(q), back(q) if rot is not None else 1, rot or 0)
    return out
def C_jan(t, t0):
    return lay([(dtext("AZAM", 70, TEAL, BD), CX, 380, 0, None), (dtext("2027", 170, RED), CX, 520, 0.1, 0),
                (calendar(), CX, 900, 0.3, -4), (chip("tarikh keramat untuk MULA!", TEAL, size=50), CX, 1220, 0.9, 0)], t, t0)
def C_naik(t, t0):
    return lay([(dtext("Pernah", 60, TEAL, MED), CX, 400, 0, None), (dtext("NAIK", 150, RED), CX, 560, 0.2, 0),
                (dtext("9 KG", 230, ESP), CX, 800, 0.5, 0), (chip("usia 41 tahun", TEAL, size=50), CX, 1040, 2.0, 0),
                (dtext("sekarang 47 tahun", 64, ESP, BD), CX, 1210, 4.6, None), (chip("makin berusia = makin STRUGGLE", RED, size=44), CX, 1350, 11.5, -2)], t, t0)
def C_hari(t, t0):
    u = t - t0; out = BG.copy()
    paste(out, dtext("satu hari diet...", 66, TEAL, BD), CX, 330, ease(u / 0.4))
    rows = [(0.0, "☀️", "PAGI", "semangat!", TEAL), (3.6, "🌙", "PETANG / MALAM", "tersadai...", ESP)]
    for i, (dl, em, a, b, col) in enumerate(rows):
        q = (u - dl) / 0.4
        if q <= 0: continue
        y = 560 + 300 * i
        paste(out, emoji(em, 130), 230, y, ease(q), back(q)); paste(out, dtext(a, 70, col), 620, y - 45, ease(q)); paste(out, dtext(b, 56, ESP, MED), 620, y + 40, ease(q))
    if u > 7.3:
        q = (u - 7.3) / 0.4
        paste(out, P["Kerepek"], 300, 1170, ease(q), back(q), -6); paste(out, P["Pisang goreng"], 740, 1170, ease(q - 0.3), back(q - 0.3), 5)
        paste(out, chip("TERMAKAN!", RED, size=70), CX, 1400, ease(q - 0.7), back(q - 0.7), -4)
    return out
def C_stress(t, t0):
    u = t - t0; out = BG.copy()
    steps = [(0.0, "😫", "diet tak best", ESP), (5.4, "📈", "HORMON STRESS", RED), (10.5, "🙅", "badan TAK BAGI", RED)]
    for i, (dl, em, txt, col) in enumerate(steps):
        q = (u - dl) / 0.4
        if q <= 0: continue
        y = 470 + 330 * i
        paste(out, emoji(em, 140), 250, y, ease(q), back(q)); paste(out, dtext(txt, 64, col), 640, y, ease(q))
        if i: paste(out, dtext("↓", 80, TEAL), 250, y - 170, ease(q))
    return out
def C_enjoy(t, t0):
    u = t - t0; out = lay([(dtext("ENJOY", 150, TEAL), CX, 420, 0, 0), (dtext("diet anda", 70, ESP, BD), CX, 560, 0.2, None),
                           (chip("menang 1 perkara pun dah OK!", RED, size=50), CX, 720, 3.6, -2)], t, t0)
    if u > 7.6:
        q = (u - 7.6) / 0.4; paste(out, P["Air kosong"], 330, 1080, ease(q), back(q), -4)
        paste(out, dtext("3 LITER", 110, ESP), 760, 1030, ease(q - 0.3)); paste(out, dtext("berjaya hari ni!", 50, TEAL, BD), 760, 1140, ease(q - 0.5))
    if u > 16.4:
        q = (u - 16.4) / 0.4; paste(out, emoji("😊", 120), 330, 1340, ease(q), back(q)); paste(out, dtext("\"esok buat lagi!\"", 64, RED), 700, 1340, ease(q))
    return out
def C_senam(t, t0):
    u = t - t0; out = BG.copy()
    paste(out, dtext("SENAMAN", 110, ESP), CX, 360, ease(u / 0.4))
    q = (u - 0.3) / 0.4; paste(out, P["Squat"], 290, 760, ease(q), back(q), -4)
    paste(out, chip("tak best 😩", RED, size=52) if False else chip("TAK BEST", RED, size=56), 290, 1040, ease(q - 0.4), back(q - 0.4), -3)
    if u > 10.5: paste(out, dtext("\"tak payah", 50, ESP, BD), 290, 1150, ease((u - 10.5) / 0.4)); paste(out, dtext("buat lah\"", 50, ESP, BD), 290, 1210, ease((u - 10.5) / 0.4))
    if u > 14.1:
        q = (u - 14.1) / 0.4; paste(out, P["Brisk walk"], 760, 760, ease(q), back(q), 4)
        paste(out, chip("SERONOK!", TEAL, size=56), 760, 1040, ease(q - 0.4), back(q - 0.4), 3)
    if u > 21.5:
        q = (u - 21.5) / 0.4; paste(out, dtext("10 MINIT", 120, ESP), CX, 1290, ease(q), back(q)); paste(out, dtext("pun seronok!", 60, TEAL, BD), CX, 1400, ease(q - 0.2))
    return out
def C_fasa(t, t0):
    u = t - t0; out = BG.copy()
    for i, (dl, a, b, col) in enumerate([(0.0, "FASA 1", "MINDSET", TEAL), (3.5, "FASA 2", "TINDAKAN", RED)]):
        q = (u - dl) / 0.4
        if q <= 0: continue
        y = 560 + 480 * i
        c = Image.new("RGBA", (700, 330), (0, 0, 0, 0)); dd = ImageDraw.Draw(c)
        dd.rounded_rectangle([0, 0, 699, 329], 40, fill=(255, 255, 255), outline=col, width=8)
        for txt, f, yy, cc in [(a, F(BD, 56), 90, col), (b, F(BLK, 100), 210, ESP)]:
            w, h, l, tp = tsize(txt, f); dd.text((350 - w / 2 - l, yy - h / 2 - tp), txt, font=f, fill=cc)
        paste(out, shadowed(c), CX, y, ease(q), back(q))
        if i == 0 and u > 1.0: paste(out, emoji("✅", 90), CX + 300, y - 130, ease((u - 1.0) / 0.3), back((u - 1.0) / 0.3))
    return out
CUTS = [(9.0, 15.4, C_jan, 9.0), (24.5, 31.0, C_naik, 24.5), (53.8, 64.8, C_hari, 53.8),
        (84.6, 88.6, C_stress, 80.9), (91.4, 96.2, C_stress, 80.9), (107.1, 111.2, C_enjoy, 107.1), (114.7, 119.2, C_enjoy, 107.1),
        (123.6, 126.8, C_enjoy, 107.1), (133.9, 137.8, C_senam, 133.9), (144.4, 151.8, C_senam, 133.9), (155.4, 157.4, C_senam, 133.9),
        (162.6, 169.8, C_fasa, 162.6)]

# ---------- kapsyen
CAP = []
for ln in open("cap.txt", encoding="utf-8"):
    if not ln.strip(): continue
    s, e, txt = ln.strip().split("|", 2); s, e = float(s), float(e); toks = txt.split()
    L = [len(w.strip("*")) + 1 for w in toks]; tot = sum(L); acc = 0; words = []
    for w, l in zip(toks, L):
        ws = s + (e - s) * acc / tot; acc += l; words.append((w, ws, s + (e - s) * acc / tot))
    chunk = []
    for i, w in enumerate(words):
        chunk.append(w)
        if len(" ".join(x[0].strip("*") for x in chunk)) > 18 or i == len(words) - 1:
            CAP.append((chunk[0][1], words[i + 1][1] if i + 1 < len(words) else e, chunk)); chunk = []
def caprender(chunk, dark=False):
    f = F(XB, 58); parts = []; x = 0
    for w, _, _ in chunk:
        key = w.startswith("*") or w.endswith("*") or "*" in w
        parts.append((w.replace("*", ""), key))
    txt = " ".join(p[0] for p in parts); w, h, l, tp = tsize(txt, f); pad = 30
    im = Image.new("RGBA", (w + pad * 2, h + pad * 2 + 10), (0, 0, 0, 0))
    if not dark:
        s = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(s).text((pad - l, pad - tp + 4), txt, font=f, fill=(0, 0, 0, 220), stroke_width=6)
        im.alpha_composite(s.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(im); x = pad - l
    for wd, key in parts:
        d.text((x, pad - tp), wd, font=f, fill=(GOLD if dark else YEL) if key else (ESP if dark else (255, 255, 255))); x += d.textlength(wd + " ", font=f)
    return im
CAPIM = {}
# ---------- penutup
END_T = 170.4
NAME = topcard([("Coach Haslina", F(BLK, 54), ESP), ("Team PowerFit Malaysia", F(MED, 34), TEAL)], emoji("🌸", 80))
CTA = [chip("Nak saya bantu?", TEAL, size=58), chip("DM \"CANTIK\"", RED, size=70)]
# ---------- isian atas video
def fill_top(fr):
    strip = fr.crop((0, 0, W, SHIFT)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14)); return strip
VF = "scale=1080:1920:flags=lanczos,hqdn3d=1.5:1.5:4:4,unsharp=5:5:0.8,eq=contrast=1.06:saturation=1.3:brightness=0.03:gamma=1.04,colorbalance=rs=0.03:rm=0.03:bm=-0.02"
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "src.mp4", "-vf", VF, "-r", "30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "src.mp4",
    "-map", "0:v", "-map", "1:a", "-af", f"highpass=f=80,loudnorm=I=-15:TP=-1.5,apad=whole_dur={TOT}", "-t", str(TOT), "-c:v", "libx264", "-crf", "21", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "reel-azam-2027-mindset-gaya-info.mp4"], stdin=subprocess.PIPE)
last = None; prevcut = None
import os
TEST = [float(x) for x in os.environ.get('TEST','').split(',') if x]
for fi in (range(NT) if not TEST else []):
    t = fi / FPS; b = dec.stdout.read(W * H * 3)
    if len(b) == W * H * 3: last = b
    src = Image.frombytes("RGB", (W, H), last)
    # zoom kecil pada setiap kad bernombor
    z = 1.0
    for s0, *_ in TOPS:
        u = t - s0
        if 0 <= u < 1.2 and s0 > 40: z = max(z, 1 + 0.06 * math.sin(math.pi * min(u / 1.2, 1)))
    fr = Image.new("RGBA", (W, H)); base = src.crop((0, 0, W, H - SHIFT))
    if z != 1:
        bw, bh = int(W / z), int((H - SHIFT) / z); x0 = (W - bw) // 2; y0 = int(300 - 300 / z)
        base = base.crop((x0, y0, x0 + bw, y0 + bh)).resize((W, H - SHIFT), Image.BILINEAR)
    fr.paste(base, (0, SHIFT)); fr.paste(fill_top(base), (0, 0))
    img = fr
    cut = None
    for c0, c1, fn, ct0 in CUTS:
        if c0 <= t < c1: cut = (c0, c1, fn, ct0)
    if cut:
        c0, c1, fn, ct0 = cut; scn = fn(t, ct0); a = min(ease((t - c0) / 0.18), ease((c1 - t) / 0.18))
        sc = 0.94 + 0.06 * a; tmp = img.copy(); paste(tmp, scn, W / 2, H / 2, a, sc); img = tmp
    else:
        for s0, s1, card, y in TOPS:
            if s0 <= t < s1:
                if card is None: img.alpha_composite(circles5(s0, t), (0, 300)); continue
                q = (t - s0) / 0.35 if s0 > 0 else 1; o = min(1, (s1 - t) / 0.25)
                paste(img, card, CX, y, ease(q) * o, back(q) if s0 > 0 else 1)
        if t >= END_T:
            q = (t - END_T) / 0.4; paste(img, NAME, CX, 430, ease(q), back(q))
            paste(img, CTA[0], CX, 1270, ease(q - 0.5), back(q - 0.5)); paste(img, CTA[1], CX, 1390, ease(q - 0.9), back(q - 0.9))
    if t < END_T:
        for k, (cs, ce, ch) in enumerate(CAP):
            if cs <= t < ce:
                key = (k, bool(cut))
                if key not in CAPIM: CAPIM.clear(); CAPIM[key] = caprender(ch, dark=bool(cut))
                q = (t - cs) / 0.12; paste(img, CAPIM[key], CX, 1420 if not cut else 1530, 1, 0.9 + 0.1 * ease(q))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print("done", TOT)
