"""3 benda untuk wanita yang struggle turun berat — 2 gambar travel CH (Arashiyama) Ken Burns + crossfade, narasi suara AI CH (skrip klien),
kad poin di langit atas kepala (#1 MAKAN CUKUP, #2 BRISK WALK, #3 CARI KOMUNITI), cip muncul ikut perkataan, kapsyen karaoke bawah dagu,
pek F1 + penafian produk semasa sebut meal replacement, kad CTA kabur akhir "DM / komen CANTIK", muzik lembut di-duck."""
import json, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, OUT = 1080, 1920, 30, "reel-3-benda-struggle-turun-berat.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK, RED, GREEN, DARK = (255, 255, 255), (255, 210, 110), (255, 170, 195), (225, 40, 50), (60, 165, 85), (28, 16, 20)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.7; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2
CX = (W - 60) / 2
WORDS = json.load(open("words.json"))
NARR = 48.6; T_CTA = 45.8; TOTAL = 51.5

def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)

def rich(segs, shadow=True, gap=0):
    """segs: [(text, font, colour)] atau [("@", emoji, size)] — satu baris, baseline sama."""
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); parts = []; x = 0; asc = 0; desc = 0
    for s in segs:
        if s[0] == "@":
            e = emoji(s[1], s[2]); parts.append(("e", e, x)); x += e.width + 14; asc = max(asc, int(s[2] * 0.8)); desc = max(desc, int(s[2] * 0.2))
        else:
            t, f, c = s; a, de = f.getmetrics(); parts.append(("t", (t, f, c), x)); x += d.textlength(t, font=f) + gap; asc = max(asc, a); desc = max(desc, de)
    pad = 36; w = int(x) + pad * 2; h = asc + desc + pad * 2; base = pad + asc
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        for k, p, px in parts:
            if k == "t": sd.text((pad + px, base + 5), p[0], font=p[1], fill=(0, 0, 0, 230), anchor="ls", stroke_width=5, stroke_fill=(0, 0, 0, 230))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    dr = ImageDraw.Draw(im)
    for k, p, px in parts:
        if k == "t": dr.text((pad + px, base), p[0], font=p[1], fill=p[2], anchor="ls")
        else: im.alpha_composite(p, (int(pad + px), int(base - p.height * 0.8)))
    return im

def chip(segs, bg=(255, 255, 255, 240)):
    inner = rich(segs, shadow=False); w, h = inner.width - 20, inner.height - 30
    im = Image.new("RGBA", (w + 40, h + 46), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, w + 20, h + 26], h // 2, fill=(0, 0, 0, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).rounded_rectangle([20, 18, w + 20, h + 18], h // 2, fill=bg)
    im.alpha_composite(inner, (10, 18 - 15)); return im

def pill(segs):   # pil gelap bingkai emas
    inner = rich(segs, shadow=False); w, h = inner.width - 10, inner.height - 34
    im = Image.new("RGBA", (w + 40, h + 46), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 18, w + 20, h + 18], h // 2, fill=DARK + (225,), outline=GOLD + (220,), width=3)
    im.alpha_composite(inner, (15, 18 - 17)); return im

def numbadge(n, title):
    t = rich([(title, F(BLK, 104), WHITE)]); b = 120
    im = Image.new("RGBA", (t.width + b + 10, max(t.height, b + 40)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cy = im.height // 2; d.ellipse([10, cy - b // 2, 10 + b, cy + b // 2], fill=RED, outline=WHITE, width=5)
    d.text((10 + b // 2, cy + 2), n, font=F(BLK, 74), fill=WHITE, anchor="mm"); im.alpha_composite(t, (b, cy - t.height // 2 + 4)); return im

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if a <= 0.004: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

def fit(im, maxw=880):
    return im if im.width <= maxw else im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)

# ---------- gambar (cover 1080x1920, muka ~x500) ----------
def load(p, facex):
    im = Image.open(p).convert("RGB"); s = 1920 / im.height; im = im.resize((int(im.width * s), 1920), Image.LANCZOS)
    x0 = int(min(max(facex * s - 500, 0), im.width - W)); im = im.crop((x0, 0, x0 + W, H))
    from PIL import ImageEnhance
    im = ImageEnhance.Color(im).enhance(1.12); im = ImageEnhance.Contrast(im).enhance(1.04); im = ImageEnhance.Brightness(im).enhance(1.04)
    return im
P1 = load("p1.jpg", 690); P2 = load("p2.jpg", 630)
# (mula, tamat, gambar, zoom0, zoom1, anchor y)
SCENES = [(0, 13.6, P1, 1.0, 1.07, 1000), (13.6, 29.25, P2, 1.07, 1.0, 1090), (29.25, 36.4, P1, 1.02, 1.09, 1000), (36.4, T_CTA, P2, 1.0, 1.07, 1090)]
def kb(img, z, ay):
    cw, ch = W / z, H / z; x0 = (W - cw) * 0.5; y0 = ay - ay / z
    return img.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC)
def bg(t):
    def at(sc, t):
        s, e, im, z0, z1, ay = sc; q = (t - s) / (e - s); return kb(im, z0 + (z1 - z0) * q, ay)
    for i, sc in enumerate(SCENES):
        if sc[0] <= t < sc[1]:
            img = at(sc, t)
            if i > 0 and t < sc[0] + 0.4: img = Image.blend(at(SCENES[i - 1], t), img, ease((t - sc[0]) / 0.4))
            return img
    return at(SCENES[-1], min(t, SCENES[-1][1]))
# gradien atas supaya tulisan di langit jelas
yy = np.linspace(0, 1, H)[:, None]
GRAD = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - yy / 0.52, 0, 1) ** 1.2 * 120).astype(np.uint8).repeat(W, 1)[..., None]]), "RGBA")
GRADB = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip((yy - 0.66) / 0.2, 0, 1) * 110).astype(np.uint8).repeat(W, 1)[..., None]]), "RGBA")

# ---------- elemen ----------
HOOK = [(rich([("Struggle nak", F(PF, 110), WHITE)]), 460), (fit(rich([("TURUN BERAT?", F(BLK, 150), GOLD), ("@", "😩", 120)]), 900), 630),
        (pill([("3 benda anda kena buat ", F(XB, 44), WHITE), ("@", "👇", 46)]), 790)]
INTRO = [(4.45, chip([("@", "⬆️", 46), (" NAIK BERAT: ", F(BLK, 42), RED), ("makan macam-macam", F(XB, 42), DARK)]), 480),
         (8.60, chip([("@", "⬇️", 46), (" TURUN BERAT: ", F(BLK, 42), GREEN), ("tak boleh makan semua", F(XB, 42), DARK)]), 590),
         (11.71, fit(rich([("Boleh ", F(PF, 84), WHITE), ("BERTAHAN", F(BLK, 100), GOLD), (" ke?", F(PF, 84), WHITE), ("@", "🤔", 86)]), 880), 740)]
THREE = [(13.6, rich([("3 BENDA", F(BLK, 160), GOLD)]), 520), (14.2, rich([("anda kena buat!", F(PFI, 86), WHITE)]), 665),
         (16.29, pill([("Terutama yang ", F(XB, 40), WHITE), ("berusia", F(BLK, 40), GOLD), (" & berat ", F(XB, 40), WHITE), ("lebih 70 KG", F(BLK, 40), GOLD)]), 790)]
P = [  # (mula, tamat, tajuk, sub, [(t, cip, y)])
    (20.26, 29.25, numbadge("1", "MAKAN CUKUP"), rich([("bagi signal ", F(PFI, 64), WHITE), ("kenyang", F(PFI, 64), GOLD), ("@", "😊", 58)]),
     [(24.44, chip([("@", "❌", 40), (" Jangan makan berkali-kali", F(XB, 42), DARK)])),
      (25.80, chip([("@", "✅", 40), (" Ganti ", F(XB, 40), DARK), ("1–2 meal", F(BLK, 40), RED), (" dengan meal replacement", F(XB, 40), DARK)]))]),
    (29.25, 36.4, numbadge("2", "BRISK WALK"), rich([("30 MINIT", F(BLK, 70), GOLD), (" sehari", F(PFI, 66), WHITE), ("@", "👟", 60)]),
     [(31.02, chip([("atau apa-apa ", F(XB, 42), DARK), ("exercise", F(BLK, 42), GREEN), ("@", "💪", 44)])),
      (33.16, chip([("@", "😌", 44), (" Tenang-tenang je, ", F(BLK, 42), GREEN), ("tak perlu stres", F(XB, 42), DARK)]))]),
    (36.44, T_CTA, numbadge("3", "CARI KOMUNITI"), rich([("sama-sama nak ", F(PFI, 62), WHITE), ("kurus sihat", F(PFI, 62), GOLD), ("@", "🤝", 56)]),
     [(41.84, chip([("Kawan nak besar: ", F(XB, 42), DARK), ("BANYAK", F(BLK, 42), RED), ("@", "😅", 44)])),
      (44.04, chip([("Kawan nak kurus sihat: ", F(XB, 42), DARK), ("KURANG", F(BLK, 42), GREEN), ("@", "🥲", 44)]))]),
]
P = [(s, e, fit(t, 900), fit(sb, 880), [(ct, fit(c, 900)) for ct, c in cs]) for s, e, t, sb, cs in P]
TERSASAR = (40.28, 41.84, fit(chip([("Supaya ", F(XB, 42), DARK), ("tak tersasar", F(BLK, 42), RED), ("@", "🎯", 44)]), 900))
PACK = Image.open("f1full.png").convert("RGBA"); PACK = PACK.crop(PACK.getbbox()); PACK = PACK.resize((int(PACK.width * 250 / PACK.height), 250), Image.LANCZOS)
DISC = Image.new("RGBA", (W, 80), (0, 0, 0, 0)); _d = ImageDraw.Draw(DISC)
_d.rounded_rectangle([110, 4, W - 170, 76], 16, fill=(0, 0, 0, 165))
_d.text((CX, 24), "Produk ini tidak bertujuan untuk mendiagnosis, merawat,", font=F(XB, 22), fill=(235, 235, 240), anchor="mm")
_d.text((CX, 55), "menyembuh atau mencegah sebarang penyakit.", font=F(XB, 22), fill=(235, 235, 240), anchor="mm")

# ---------- kapsyen karaoke ----------
CF = F(XB, 54); KEY = {"turun", "berat", "berat.", "berat,", "bertahan", "tiga", "besar,", "tujuh", "puluh", "kilo.", "makan.", "kenyang", "berkali-kali.", "satu", "dua",
     "meal", "replacement.", "brisk", "walk,", "walk", "minit", "sehari.", "tenang-tenang", "stres", "program", "komuniti", "kurus", "sihat,", "sihat", "tersasar.", "banyak,", "kurang."}
dd = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
lines = []; cur = []
for w in WORDS:
    if w[1] >= T_CTA: break
    trial = " ".join(x[0] for x in cur + [w])
    if cur and (dd.textlength(trial, font=CF) > 820 or len(cur) >= 5 or w[1] - cur[-1][2] > 0.45): lines.append(cur); cur = []
    cur.append(w)
    if w[0][-1] in ".?!": lines.append(cur); cur = []
if cur: lines.append(cur)
def cap_img(line, t):
    segs = []
    for i, w in enumerate(line):
        if w[1] > t: break
        col = GOLD if w[0].lower().strip(",.?!") in {k.strip(",.?!") for k in KEY} else WHITE
        if w[1] <= t < (line[i + 1][1] if i + 1 < len(line) else w[2] + 0.3): col = col if col == GOLD else (255, 240, 200)
        segs.append((w[0] + " ", CF, col))
    return rich(segs) if segs else None
CAPS = [(l[0][1], l[-1][2] + 0.35 if j == len(lines) - 1 else min(lines[j + 1][0][1], l[-1][2] + 0.6), l) for j, l in enumerate(lines)]

def cta():
    im = Image.new("RGBA", (W, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([100, 10, W - 160, 550], 46, fill=(30, 14, 22, 230), outline=GOLD + (190,), width=3)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((CX, 110), "Nak saya bantu?", font=F(GV, 104), fill=PINK + (180,), anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 110), "Nak saya bantu?", font=F(GV, 104), fill=PINK, anchor="mm")
    d.text((CX, 235), "kurus, cantik & sihat", font=F(PF, 64), fill=WHITE, anchor="mm")
    d.rounded_rectangle([CX - 330, 310, CX + 330, 400], 45, fill=RED)
    d.text((CX, 356), "DM / komen “CANTIK”", font=F(BLK, 52), fill=WHITE, anchor="mm")
    d.text((CX, 470), "Jom kurus sihat sama-sama!", font=F(PFI, 44), fill=GOLD, anchor="mm"); return im
CTA = cta()
CBG = kb(P2, 1.07, 1090).filter(ImageFilter.GaussianBlur(16)).convert("RGBA"); CBG.alpha_composite(Image.new("RGBA", (W, H), (25, 15, 18, 90)))

# ---------- audio: narasi + muzik di-duck ----------
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "narasi.wav", "-i", "music_soft.wav", "-filter_complex",
    f"[0]adelay=0|0,apad=whole_dur={TOTAL},asplit[v][vs];[1]atrim=0:{TOTAL},volume=2.2,afade=t=out:st={TOTAL-1.5}:d=1.5[m];[m][vs]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0,atrim=0:{TOTAL}",
    "-ar", "48000", "mix.wav"], check=True)

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "mix.wav",
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    t = n / FPS
    if t >= T_CTA:
        img = CBG.copy(); q = (t - T_CTA) / 0.45
        clean = bg(T_CTA - 0.01).convert("RGBA"); img = Image.blend(clean, img, ease((t - T_CTA) / 0.35)) if t < T_CTA + 0.35 else img
        paste(img, CTA, CX, 960, ease(q), back(q)); enc.stdin.write(img.convert("RGB").tobytes()); continue
    img = bg(t).convert("RGBA"); img.alpha_composite(GRAD); img.alpha_composite(GRADB)
    if t < 3.6:   # HOOK penuh pada frame 0
        o = 1 - ease((t - 3.3) / 0.3)
        for im, y in HOOK: paste(img, im, CX, y, o)
    elif t < 13.6:
        o = 1 - ease((t - 13.3) / 0.3)
        for st, im, y in INTRO:
            q = (t - st) / 0.35; paste(img, im, CX, y, o * ease(q), back(q))
    elif t < 20.26:
        o = 1 - ease((t - 19.96) / 0.3)
        for st, im, y in THREE:
            q = (t - st) / 0.35; paste(img, im, CX, y, o * ease(q), back(q))
    else:
        for s, e, title, sub, cs in P:
            if not (s <= t < e): continue
            o = 1 - ease((t - e + 0.3) / 0.3); q = (t - s) / 0.35
            paste(img, title, CX, 470, o * ease(q), back(q)); q = (t - s - 0.25) / 0.35; paste(img, sub, CX, 585, o * ease(q), back(q))
            ys = [690, 790]
            if s == 36.44 and TERSASAR[0] <= t < TERSASAR[1]:
                q = (t - TERSASAR[0]) / 0.3; paste(img, TERSASAR[2], CX, 690, o * ease(q) * (1 - ease((t - TERSASAR[1] + 0.2) / 0.2)), back(q))
            for (ct, c), y in zip(cs, ys):
                q = (t - ct) / 0.3; paste(img, c, CX, y, o * ease(q), back(q))
        if 28.22 <= t < 29.25:   # pek F1 semasa sebut meal replacement
            q = (t - 28.22) / 0.35; o = 1 - ease((t - 28.95) / 0.3); paste(img, PACK, 190, 1150, o * ease(q), back(q))
        if 25.8 <= t < 29.25: paste(img, DISC, W / 2, 330, (1 - ease((t - 28.95) / 0.3)) * ease((t - 25.8) / 0.3))
    for s, e, l in CAPS:
        if s <= t < e:
            c = cap_img(l, t)
            if c: paste(img, fit(c, 880), CX, 1440)
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", OUT)
