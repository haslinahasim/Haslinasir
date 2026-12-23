"""Gaya video doktor/edukasi (rujukan klien): talking head CH + kad info putih di atas kepala (ikon/gambar + kata kunci)
+ kapsyen perkataan ikut suara (kata kunci emas) + babak infografik penuh skrin latar krim (polaroid gambar sebenar, nombor besar,
jam, peratus, pek produk) yang selang-seli dengan muka; bunyi asal. Topik: Jangan skip 5 makanan masa turun berat.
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
DUR = 227.65; HOLD = 2.5; TOT = DUR + HOLD; NT = int(TOT * FPS)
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
J, S_ = G + "gambar-jangan-skip/", G + "gambar-sayur/"
TOPS = [  # (mula, tamat, kad, y)
    (0.0, 6.2, topcard([("Jangan SKIP", F(BLK, 72), ESP), ("5 MAKANAN NI!", F(BLK, 80), RED), ("masa nak turun berat badan", F(MED, 36), TEAL)]), 420),
    (11.8, 16.2, topcard([("Sekarang", F(MED, 34), TEAL), ("47 thn · 54 kg · 158 cm", F(BLK, 50), ESP)], emoji("😊", 80)), 440),
    (17.5, 26.8, None, 0),  # diganti kad 1-5 bulatan (lukis khas)
    (26.8, 32.8, topcard([("turun berat", F(MED, 34), TEAL), ("TANPA STRUGGLE", F(BLK, 56), ESP)], emoji("💪", 80)), 440),
    (36.4, 38.7, topcard([("Tolong", F(MED, 34), TEAL), ("SHARE & SAVE", F(BLK, 60), ESP)], emoji("🔖", 80)), 440),
    (38.7, 44.4, topcard([("yang CH buat", F(MED, 34), TEAL), ("NOMBOR 4", F(BLK, 60), ESP)], emoji("⭐", 80)), 440),
    (46.2, 74.3, topcard([("jangan lupa", F(MED, 34), TEAL), ("PROTEIN", F(BLK, 64), ESP)], num=1), 440),
    (74.3, 122.3, topcard([("makanan tinggi", F(MED, 34), TEAL), ("SERAT", F(BLK, 64), ESP)], num=2), 440),
    (122.3, 159.4, topcard([("ambil", F(MED, 34), TEAL), ("LEMAK BAIK", F(BLK, 64), ESP)], num=3), 440),
    (159.4, 204.4, topcard([("penting ikut usia", F(MED, 34), TEAL), ("SUPPLEMENT", F(BLK, 64), ESP)], num=4), 440),
    (204.4, 225.9, topcard([("yang saya amalkan", F(MED, 34), TEAL), ("MEAL REPLACEMENT", F(BLK, 58), ESP)], num=5), 440),
]
def circles5(t0, t):
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); x0 = CX - 2 * 150
    for i in range(5):
        q = (t - t0 - 0.15 * i) / 0.35
        if q <= 0: continue
        c = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.ellipse([4, 4, 116, 116], fill=(255, 255, 255, 250), outline=RED if i == 3 else TEAL, width=6)
        fn = F(BLK, 60); w, h, l, tp = tsize(str(i + 1), fn); d.text((60 - w / 2 - l, 60 - h / 2 - tp), str(i + 1), font=fn, fill=RED if i == 3 else ESP)
        paste(im, shadowed(c, 8, 90, 5), x0 + 150 * i, 130, ease(q), back(q))
    return im
# ---------- babak infografik penuh skrin
BG = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(BG)
for y in range(H):
    k = y / H; d.line([(0, y), (W, y)], fill=(int(250 - 8 * k), int(246 - 12 * k), int(238 - 18 * k), 255))
for (x, y, r, c) in [(930, 260, 150, (255, 214, 150, 90)), (120, 1650, 220, (170, 220, 210, 80)), (980, 1500, 120, (255, 200, 180, 70))]:
    b = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(b).ellipse([x - r, y - r, x + r, y + r], fill=c); BG.alpha_composite(b.filter(ImageFilter.GaussianBlur(40)))
def dtext(t, size, col=ESP, font=BLK): return stext(t, F(font, size), col, sh=False)
def clock(sz=260):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = sz / 2
    d.ellipse([6, 6, sz - 6, sz - 6], fill=(255, 255, 255, 255), outline=ESP, width=10)
    for k in range(12):
        a = k * math.pi / 6; d.line([c + math.sin(a) * (c - 30), c - math.cos(a) * (c - 30), c + math.sin(a) * (c - 18), c - math.cos(a) * (c - 18)], fill=ESP, width=6)
    return im
def pie(frac, sz=380, col=GOLD):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, sz - 1, sz - 1], fill=(255, 255, 255, 255), outline=(220, 210, 195), width=4)
    d.pieslice([0, 0, sz - 1, sz - 1], -90, -90 + 360 * frac, fill=col); return shadowed(im, 12, 80, 6)
P = {k: polaroid(v, k) for k, v in {
    "Ayam": J + "Ayam.png", "Ikan": J + "Ikan.png", "Telur": S_ + "Telur Rebus.png", "Tauhu": J + "Tauhu.png",
    "Chia seed": J + "Chia.png", "Sawi": J + "Sawi.png", "Brokoli": J + "Brokoli.png", "Oat": S_ + "Oat.png", "Salad": S_ + "Timun.png",
    "Avokado": S_ + "Avokado.png", "Kekacang": G + "gambar-makanan-almari/Kekacang.png", "Ikan bakar": S_ + "Ikan Bakar.png",
    "Kerepek": G + "gambar-makanan-almari/Kerepek.png", "Nasi + sambal": S_ + "Nasi Putih.png", "Nasi": S_ + "Nasi Putih.png"}.items()}
IMG = "img/"
PK = {"Calcium Plus": pack(IMG + "pc-0020.png", 300), "Omega 3": pack(IMG + "pc-0065.png", 300), "Multivitamin": pack(IMG + "pc-3115.png", 300),
      "Collagen": pack(IMG + "pc-0056.png", 420), "F1": pack(IMG + "f1.png", 420)}
DISC = stext("Produk ini tidak bertujuan untuk mendiagnosis, merawat, menyembuh atau mencegah sebarang penyakit.", F(MED, 23), (120, 100, 90), sh=False)
def lay(items, t, t0):  # items: (im, x, y, delay, rot)
    out = BG.copy()
    for im, x, y, dl, rot in items:
        q = (t - t0 - dl) / 0.4
        if q > 0: paste(out, im, x, y + 40 * (1 - ease(q)), ease(q), back(q) if rot is not None else 1, rot or 0)
    return out
def C_naik(t, t0):
    return lay([(dtext("Pernah", 60, TEAL, MED), CX, 430, 0, None), (dtext("NAIK", 150, RED), CX, 590, 0.2, 0),
                (dtext("9 KG", 230, ESP), CX, 830, 0.5, 0), (chip("pada usia 41 tahun", TEAL, size=50), CX, 1100, 1.2, 0)], t, t0)
def C_protein(t, t0):
    return lay([(dtext("PROTEIN", 110, ESP), CX, 380, 0, None), (P["Ayam"], 290, 690, 0.1, -5), (P["Ikan"], 740, 690, 0.3, 4),
                (P["Telur"], 290, 1110, 0.5, 3), (P["Tauhu"], 740, 1110, 0.7, -4)], t, t0)
def C_lapar(t, t0):
    items = [(P["Nasi + sambal"], CX, 560, 0, -3), (dtext("tanpa protein", 64, TEAL, BD), CX, 820, 0.6, None)]
    out = lay(items, t, t0)
    if t - t0 > 1.6:
        q = (t - t0 - 1.6) / 0.4; ck = clock().copy(); d = ImageDraw.Draw(ck); c = 130
        a = (t - t0) * 2.5; d.line([c, c, c + math.sin(a) * 90, c - math.cos(a) * 90], fill=RED, width=10); d.line([c, c, c + math.sin(a / 12) * 60, c - math.cos(a / 12) * 60], fill=ESP, width=12)
        paste(out, shadowed(ck), CX - 170, 1090, ease(q), back(q)); paste(out, dtext("1–2 jam", 80, ESP), CX + 200, 1060, ease(q))
    if t - t0 > 3.2:
        q = (t - t0 - 3.2) / 0.35; paste(out, chip("TERUS LAPAR!", RED, size=70), CX, 1340, ease(q), back(q), -4)
    return out
def C_serat(t, t0):
    return lay([(dtext("sumber", 54, TEAL, MED), CX, 340, 0, None), (dtext("SERAT", 120, ESP), CX, 440, 0, None),
                (P["Chia seed"], 290, 760, 0.1, -4), (P["Sawi"], 740, 760, 0.3, 5), (P["Brokoli"], 290, 1180, 0.5, 3), (P["Oat"], 740, 1180, 0.7, -3)], t, t0)
def C_kenyang(t, t0):
    return lay([(P["Sawi"], 300, 700, 0, -5), (P["Salad"], 760, 700, 0.2, 5), (chip("KENYANG & PUAS", TEAL, size=72), CX, 1100, 0.7, 0)], t, t0)
def C_kerepek(t, t0):
    out = lay([(P["Kerepek"], CX, 640, 0, -3), (chip("TAK KENYANG", RED, size=64), CX, 1000, 0.5, 4), (dtext("makan lagi... & lagi", 64, ESP, BD), CX, 1200, 1.0, None)], t, t0)
    return out
def C_25g(t, t0):
    return lay([(dtext("serat sehari", 70, TEAL, BD), CX, 470, 0, None), (dtext("25–30", 230, ESP), CX, 720, 0.2, 0),
                (dtext("gram", 110, GOLD), CX, 930, 0.4, None), (chip("rasa KENYANG lama", TEAL, size=58), CX, 1170, 0.8, 0)], t, t0)
def C_lemak(t, t0):
    return lay([(dtext("LEMAK BAIK", 110, ESP), CX, 380, 0, None), (P["Avokado"], 290, 720, 0.1, -4), (P["Kekacang"], 740, 720, 0.3, 4),
                (P["Ikan bakar"], CX, 1150, 0.5, -2)], t, t0)
def C_craving(t, t0):
    out = lay([(dtext("sumber tenaga", 70, TEAL, BD), CX, 520, 0, None), (dtext("KEDUA", 150, ESP), CX, 680, 0.2, 0)], t, t0)
    if t - t0 > 1.2:
        q = ease((t - t0 - 1.2) / 0.4); paste(out, chip("CRAVING", RED, size=80), CX, 1000, q)
        if t - t0 > 2.2:
            q2 = ease((t - t0 - 2.2) / 0.3); ln = Image.new("RGBA", (460, 20), (0, 0, 0, 0)); ImageDraw.Draw(ln).rectangle([0, 6, int(460 * q2), 14], fill=ESP)
            paste(out, ln, CX, 1000); paste(out, dtext("switch OFF!", 80, TEAL), CX, 1190, q2, back(q2))
    return out
def C_pct(t, t0):
    q = ease((t - t0 - 0.3) / 1.2)
    out = lay([(dtext("lemak baik sehari", 70, TEAL, BD), CX, 420, 0, None), (dtext("cukup", 60, ESP, MED), CX, 1260, 0.8, None),
               (dtext("10–20%", 150, ESP), CX, 1400, 0.9, 0)], t, t0)
    paste(out, pie(0.2 * q), CX, 820, ease((t - t0) / 0.4))
    return out
def C_supp(t, t0):
    out = lay([(dtext("SUPPLEMENT", 100, ESP), CX, 360, 0, None), (dtext("magnesium · kalsium · fish oil", 46, TEAL, BD), CX, 470, 0.1, None),
               (dtext("multivitamin · vitamin B12", 46, TEAL, BD), CX, 535, 0.2, None),
               (PK["Calcium Plus"], 250, 870, 0.4, None), (PK["Omega 3"], 790, 870, 0.6, None), (PK["Multivitamin"], CX, 1210, 0.8, None)], t, t0)
    paste(out, DISC, CX, 1440); return out
def C_collagen(t, t0):
    out = lay([(dtext("COLLAGEN", 120, ESP), CX, 420, 0, None), (PK["Collagen"], CX, 820, 0.2, None), (chip("penting untuk wanita seusia kita", TEAL, size=46), CX, 1150, 0.6, 0)], t, t0)
    paste(out, DISC, CX, 1440); return out
def C_mr(t, t0):
    out = lay([(dtext("GANTI", 110, ESP), CX, 360, 0, None), (dtext("2 MEAL", 170, RED), CX, 520, 0.1, 0), (PK["F1"], CX, 860, 0.3, None),
               (chip("masih boleh makan NASI ✓", TEAL, size=50), CX, 1180, 0.7, 0)], t, t0)
    paste(out, DISC, CX, 1440); return out
CUTS = [(6.3, 11.8, C_naik), (46.9, 50.3, C_protein), (54.4, 66.8, C_lapar), (80.4, 84.8, C_serat), (89.8, 94.9, C_kenyang),
        (107.8, 111.9, C_kerepek), (111.9, 121.4, C_25g), (124.2, 129.0, C_lemak), (133.4, 140.4, C_craving), (153.7, 159.4, C_pct),
        (163.9, 170.8, C_supp), (193.3, 197.6, C_collagen), (210.1, 216.9, C_mr)]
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
END_T = 225.9
NAME = topcard([("Coach Haslina", F(BLK, 54), ESP), ("Team PowerFit Malaysia", F(MED, 34), TEAL)], emoji("🌸", 80))
CTA = [chip("Nak saya bantu?", TEAL, size=58), chip("KOMEN / DM \"CANTIK\"", RED, size=66)]
# ---------- isian atas video
def fill_top(fr):
    strip = fr.crop((0, 0, W, SHIFT)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14)); return strip
VF = "scale=1080:1920:flags=lanczos,hqdn3d=1.5:1.5:4:4,unsharp=5:5:0.8,eq=contrast=1.06:saturation=1.3:brightness=0.03:gamma=1.04,colorbalance=rs=0.03:rm=0.03:bm=-0.02"
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "src.mp4", "-vf", VF, "-r", "30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "src.mp4",
    "-map", "0:v", "-map", "1:a", "-af", f"highpass=f=80,loudnorm=I=-15:TP=-1.5,apad=whole_dur={TOT}", "-t", str(TOT), "-c:v", "libx264", "-crf", "21", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "reel-jangan-skip-5-makanan-gaya-info.mp4"], stdin=subprocess.PIPE)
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
    for c0, c1, fn in CUTS:
        if c0 <= t < c1: cut = (c0, c1, fn)
    if cut:
        c0, c1, fn = cut; scn = fn(t, c0); a = min(ease((t - c0) / 0.18), ease((c1 - t) / 0.18))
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
