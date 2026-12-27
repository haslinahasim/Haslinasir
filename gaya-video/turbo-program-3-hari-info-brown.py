"""Infografik TURBO PROGRAM 3 hari (liquid diet TPFM) — brown aesthetic, suara AI CH, babak ikut masa suara (alignment):
hook frame 0 (lepas travel/cheat meal berat naik?), situasi, apa itu Turbo, rantai kenapa cepat back on track, 3 HARI + 1–3 kg*,
berat air + hasil, apa kata kajian (KKM CPG Obesiti 2023, AHA/ACC/TOS), pelancaran PERCUMA, CTA DM CANTIK + penafian."""
import subprocess, numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
G = "/home/user/Haslinasir/gaya-video/"
FT = "/root/.fonts/"; ID = "/usr/share/fonts/opentype/inter/"
PF, PFI, GV = FT + "Playfair_Display_wght_800_.woff2", FT + "Playfair_Display_ital_wght_1_700_.woff2", FT + "Great_Vibes_.woff2"
BLK, XB, BD, MED = ID + "InterDisplay-Black.otf", ID + "InterDisplay-ExtraBold.otf", ID + "InterDisplay-Bold.otf", ID + "InterDisplay-Medium.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
ESP, CAR, GOLD, CREAM, RED, TEAL, WHITE = (58, 36, 26), (170, 110, 60), (214, 160, 70), (252, 246, 236), (196, 58, 48), (40, 120, 110), (255, 255, 255)
NAR_END = 93.03; TOT = NAR_END + 3.0; NT = int(TOT * FPS)
S = dict(hook=0.0, bubble=6.6, risau=9.8, turbo=16.42, chips=18.16, chain=25.72, chain2=30.3, cop=34.72, hari3=37.08, kg=39.22,
         air=45.24, hasil=51.72, kajian=57.08, lancar=66.84, percuma=71.74, cukup=73.5, pakej=75.8, basic=77.42, adv=79.82, pro=83.58, cta=88.29, tag=91.16)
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
def txt(t, f, col=ESP):
    w, h, l, tp = tsize(t, f); im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10 - l, 10 - tp), t, font=f, fill=col); return im
def shadowed(im, r=16, a=90, off=10):
    pad = r * 2; out = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    s = Image.new("RGBA", out.size, (0, 0, 0, 0)); m = im.getchannel("A").point(lambda v: v * a // 255)
    s.paste((60, 35, 20, 255), (pad, pad + off), m); out.alpha_composite(s.filter(ImageFilter.GaussianBlur(r))); out.alpha_composite(im, (pad, pad)); return out
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)
def pill(t, f, bg=ESP, fg=CREAM, padx=36, pady=18, em=None):
    w, h, l, tp = tsize(t, f); ew = 0
    if em: e = emoji(em, int(h * 1.3)); ew = e.width + 14
    im = Image.new("RGBA", (w + ew + padx * 2, h + pady * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], im.height // 2, fill=bg)
    if em: im.alpha_composite(e, (padx, int(im.height / 2 - e.height / 2)))
    d.text((padx + ew - l, pady - tp), t, font=f, fill=fg); return shadowed(im, 8, 70, 5)
def card(lines, w=820, bg=(255, 255, 255), border=CAR, em=None, pad=34):
    rows = [tsize(t, f) for t, f, c in lines]; ew = 0
    if em: e = emoji(em, 96); ew = e.width + 28
    h = sum(r[1] for r in rows) + 18 * (len(rows) - 1) + pad * 2; h = max(h, 150); w = max(w, max(r[0] for r in rows) + ew + pad * 2 + 10)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=bg, outline=border, width=5)
    if em: im.alpha_composite(e, (pad, int(h / 2 - e.height / 2)))
    y = (h - (sum(r[1] for r in rows) + 18 * (len(rows) - 1))) / 2
    for (t, f, c), (rw, rh, l, tp) in zip(lines, rows):
        d.text((pad + ew - l, y - tp), t, font=f, fill=c); y += rh + 18
    return shadowed(im)
def wrap(t, f, maxw):
    out, cur = [], ""
    for w_ in t.split():
        test = (cur + " " + w_).strip()
        if tsize(test, f)[0] > maxw and cur: out.append(cur); cur = w_
        else: cur = test
    out.append(cur); return out
def circ(path, s=230, ring=CAR, em=None):
    im = Image.new("RGBA", (s + 16, s + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse([0, 0, s + 15, s + 15], fill=ring)
    if em:
        d.ellipse([8, 8, s + 7, s + 7], fill=(255, 250, 240)); e = emoji(em, int(s * 0.55)); im.alpha_composite(e, (int(s / 2 + 8 - e.width / 2), int(s / 2 + 8 - e.height / 2)))
    else:
        ph = Image.open(path).convert("RGBA"); sc = max(s / ph.width, s / ph.height); ph = ph.resize((int(ph.width * sc + 1), int(ph.height * sc + 1)), Image.LANCZOS)
        ph = ph.crop(((ph.width - s) // 2, (ph.height - s) // 2, (ph.width - s) // 2 + s, (ph.height - s) // 2 + s))
        m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255); ph.putalpha(m); im.alpha_composite(ph, (8, 8))
    return shadowed(im)
def stamp(t, col=RED, size=70, rot=-8):
    f = F(BLK, size); w, h, l, tp = tsize(t, f); im = Image.new("RGBA", (w + 70, h + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, im.width - 5, im.height - 5], 18, outline=col, width=8); d.text((35 - l, 25 - tp), t, font=f, fill=col)
    return im.rotate(rot, Image.BICUBIC, expand=True)
# ---------- latar
yy = np.linspace(0, 1, H)[:, None]
BG = np.zeros((H, W, 3), np.uint8)
for i, (a, b) in enumerate(zip((252, 246, 236), (230, 208, 180))): BG[..., i] = (a * (1 - yy) + b * yy).astype(np.uint8)
BG = Image.fromarray(BG).convert("RGBA")
for (x, y, r, c) in [(950, 250, 180, (230, 190, 140, 90)), (100, 1700, 240, (200, 160, 120, 70)), (1000, 1450, 130, (240, 200, 160, 70))]:
    b = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(b).ellipse([x - r, y - r, x + r, y + r], fill=c); BG.alpha_composite(b.filter(ImageFilter.GaussianBlur(50)))
logo = Image.open(G + "gambar-treat-meal/im-003.png").convert("RGBA").resize((150, 150), Image.LANCZOS)
m = Image.new("L", logo.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 149, 149], fill=255); logo.putalpha(m); LOGO = shadowed(logo, 8, 80, 4)
LOGO_B = logo.resize((300, 300), Image.LANCZOS); LOGO_B = shadowed(LOGO_B)
f1 = Image.open(G + "gambar-shake-herbalife/pc-4470-my.png").convert("RGBA"); f1 = f1.crop(f1.getbbox()); f1 = f1.resize((int(f1.width * 380 / f1.height), 380), Image.LANCZOS); F1 = shadowed(f1)
DISC = txt("Produk ini tidak bertujuan untuk mendiagnosis, merawat, menyembuh atau mencegah sebarang penyakit.", F(MED, 22), (110, 85, 65))
# ---------- aset babak
H1 = [pill("TOPIK", F(BLK, 44), ESP, CREAM, 44, 16), txt("LIQUID DIET", F(BLK, 124), RED), txt("OPTIONAL PROGRAM", F(BLK, 66), ESP), pill("DAFTAR SEGERA!", F(BLK, 52), RED, WHITE, 48, 20, em="⚡")]
SIT = [(circ(None, em="✈️"), "Travel"), (circ(G + "gambar-makanan/Nasi Kandar.png"), "Buffet & kenduri"), (circ(G + "gambar-makanan-almari/Dessert.png"), "Birthday")]
SIT = [(c, txt(l, F(BD, 38), ESP)) for c, l in SIT]
def bubble(t, f):
    w, h, l, tp = tsize(t, f); im = Image.new("RGBA", (w + 80, h + 100), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w + 79, h + 60], 40, fill=WHITE, outline=ESP, width=5); d.polygon([(90, h + 56), (150, h + 56), (100, h + 98)], fill=WHITE, outline=ESP)
    d.line([(92, h + 58), (148, h + 58)], fill=WHITE, width=6); d.text((40 - l, 30 - tp), t, font=f, fill=ESP); return shadowed(im)
BUB = bubble("\"Habislah... berat mesti naik!\" 😱".replace(" 😱", ""), F(PFI, 54)); BUBE = emoji("😱", 90)
RS = [txt("Jangan risau!", F(GV, 130), CAR), card([("Strategi yang CH selalu guna", F(BD, 46), ESP), ("& ajar kepada peserta program", F(MED, 40), CAR)], 840, em="💡")]
TB = [txt("apa itu", F(PFI, 64), CAR), txt("TURBO", F(BLK, 170), RED), txt("PROGRAM", F(BLK, 96), ESP), pill("reset semula badan", F(BD, 46), ESP, CREAM, em="🔄")]
CHIPS = [card([("Baru balik travel", F(BD, 46), ESP)], 760, em="✈️"), card([("Overeat masa hujung minggu", F(BD, 46), ESP)], 760, em="🍽️"),
         card([("Open house, kenduri & celebration", F(BD, 42), ESP)], 760, em="🎉")]
CH = [card([("Lambat kembali ke rutin", F(BD, 46), ESP)], 780, em="🐢"), card([("Kalori & berat air terkumpul", F(BD, 46), ESP)], 780, em="📦"),
      card([("Lemak badan bertambah", F(BD, 46), RED)], 780, em="📈"), card([("Susah kembali ke berat asal", F(BD, 46), RED)], 780, em="😩")]
ARW = txt("↓", F(BLK, 70), CAR); COP = stamp("CEPAT BACK ON TRACK!", TEAL, 58, -5)
def calendar(n, sz=230, col=RED):
    im = Image.new("RGBA", (sz, int(sz * 1.08)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 18, sz - 1, im.height - 1], 28, fill=WHITE, outline=ESP, width=6); d.rounded_rectangle([0, 18, sz - 1, 92], 28, fill=col); d.rectangle([3, 60, sz - 4, 92], fill=col)
    for x in (sz * 0.3, sz * 0.7): d.rounded_rectangle([x - 9, 0, x + 9, 42], 8, fill=ESP)
    f = F(BLK, 40); w, h, l, tp = tsize("HARI", f); d.text((sz / 2 - w / 2 - l, 55 - h / 2 - tp), "HARI", font=f, fill=WHITE)
    f = F(BLK, 130); w, h, l, tp = tsize(str(n), f); d.text((sz / 2 - w / 2 - l, 92 + (im.height - 92) / 2 - h / 2 - tp), str(n), font=f, fill=ESP); return shadowed(im)
HR = [txt("ambil masa", F(PFI, 60), CAR), txt("3 HARI SAHAJA", F(BLK, 100), ESP)] + [calendar(i) for i in (1, 2, 3)]
KG = [txt("ramai peserta nampak", F(PFI, 56), CAR), txt("1–3 KG*", F(BLK, 170), RED), txt("dalam 3 hari", F(BD, 54), ESP), txt("*bergantung pada badan masing-masing", F(MED, 34), CAR)]
AIR = [txt("penurunan awal ni kebanyakannya", F(PFI, 52), CAR), txt("BERAT AIR", F(BLK, 130), TEAL), emoji("💧", 150),
       pill("makanan tinggi garam", F(BD, 40), ESP, CREAM, em="🧂"), pill("karbohidrat berlebihan", F(BD, 40), ESP, CREAM, em="🍚")]
HS = [card([("Badan rasa lebih ringan", F(BD, 46), ESP)], 780, em="✅"), card([("Kurang bloated", F(BD, 46), ESP)], 780, em="✅"),
      card([("Lebih senang nak konsisten", F(BD, 46), ESP)], 780, em="✅")]
def kaj_card(head, sub, body, w=860):
    fb = F(MED, 34); ls = [(head, F(BLK, 44), RED), (sub, F(BD, 30), CAR)] + [(l, fb, ESP) for l in wrap(body, fb, w - 90)]
    return card(ls, w, border=CAR)
KJ = [txt("APA KATA KAJIAN?", F(BLK, 84), ESP),
      kaj_card("KKM · CPG Obesiti 2023", "Clinical Practice Guidelines Management of Obesity", "Meal replacement boleh digunakan sebagai kaedah alternatif sekatan kalori, paling berkesan dalam program berstruktur bersama kaunseling pemakanan & perubahan gaya hidup."),
      kaj_card("Garis panduan AHA/ACC/TOS", "Pengurusan obesiti", "Shake/bar sebagai meal replacement memberi penurunan berat lebih baik di peringkat awal (±6 bulan) berbanding diet biasa, dalam program kawalan kalori.")]
LC = [txt("TPFM MELANCARKAN", F(BLK, 64), CAR), txt("3 HARI", F(BLK, 150), RED), txt("Liquid Diet", F(PFI, 104), ESP), pill("untuk SEMUA!", F(BLK, 50), ESP, CREAM, em="🎉"),
      stamp("PERCUMA!", RED, 96, -10), card([("Tak perlu bayar.", F(BLK, 44), ESP), ("Cuma cukupkan groceries", F(BD, 40), CAR), ("& nutrition je", F(BD, 40), CAR)], 560, em="🛒")]
CT = [txt("Pilih yang sesuai dengan", F(PFI, 58), CAR), txt("MATLAMAT ANDA", F(BLK, 96), ESP), txt("DAFTAR NAMA", F(BLK, 100), RED), txt("sekarang!", F(GV, 120), CAR),
      pill("TURBO HARI INI, TRANSFORMASI ESOK!", F(BLK, 40), RED, WHITE, 40, 22, em="⚡")]
GP = G + "gambar-"
def pack(p, bw, bh):
    im = Image.open(p).convert("RGBA"); im = im.crop(im.getbbox()); sc = min(bw / im.width, bh / im.height); return im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
PR = {"Shake F1": GP + "shake-herbalife/pc-4468-my.png", "Tea Mix": GP + "tea-mix/pc-0106-my.png", "Herbal Aloe": GP + "herbal-aloe/pc-0006-my.png",
      "Formula 3": GP + "turbo/pc-0242-my.png", "Omega 3": GP + "supplement/pc-0065.png", "Collagen Plus": GP + "supplement/pc-0056.png",
      "Whey Protein": GP + "turbo/pc-0242-my.png", "Fibre Inulin": GP + "turbo/pc-2865-my.png", "Niteworks": GP + "turbo/pc-3150-my.png"}
REL = {"Herbal Aloe": 1.0, "Shake F1": 1.0, "Tea Mix": 0.62, "Formula 3": 0.5, "Whey Protein": 0.5, "Fibre Inulin": 0.5, "Collagen Plus": 0.5, "Niteworks": 0.5, "Omega 3": 0.45}
def pkg(name, tag, items, hb, hf):
    w, h, lw = 850, 320, 250; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=WHITE, outline=hb, width=5); d.rounded_rectangle([0, 0, lw, h - 1], 30, fill=hb); d.rectangle([lw - 40, 0, lw, h - 1], fill=hb)
    for tt, f, c, y in [("TURBO", F(BD, 34), WHITE, 92), (name, F(BLK, 60 if len(name) < 6 else 44), hf, 150), (tag, F(BD, 16), (235, 225, 215), 215)]:
        tw, th, l, tp = tsize(tt, f); d.text((lw / 2 - tw / 2 - l, y - th / 2 - tp), tt, font=f, fill=c)
    n = len(items); cols = min(4, n); rows = (n + 3) // 4; cw, chh = 145, 145; chh = chh if rows > 1 else 240; gx = lw + (w - lw - cols * cw) / 2; gy = (h - rows * chh) / 2
    for k, it in enumerate(items):
        cx = gx + (k % 4) * cw + cw / 2; cy = gy + (k // 4) * chh
        p = pack(PR[it], 132, (112 if rows > 1 else 190) * REL[it]); im.alpha_composite(p, (int(cx - p.width / 2), int(cy + (114 if rows > 1 else 200) - p.height)))
        f = F(BD, 20); tw, th, l, tp = tsize(it, f); d.text((cx - tw / 2 - l, cy + (118 if rows > 1 else 208) - tp), it, font=f, fill=ESP)
    if rows == 1: pass
    return shadowed(im, 14, 80, 8)
PK = [pkg("BASIC", "SIMPLE • FOKUS • EFEKTIF", ["Shake F1", "Tea Mix"], (30, 26, 24), WHITE),
      pkg("ADVANCE", "SEIMBANG • TENAGA", ["Shake F1", "Tea Mix", "Herbal Aloe", "Formula 3", "Omega 3"], RED, WHITE),
      pkg("PRO", "KOMPREHENSIF • LENGKAP", ["Shake F1", "Tea Mix", "Herbal Aloe", "Collagen Plus", "Whey Protein", "Fibre Inulin", "Niteworks", "Omega 3"], (30, 26, 24), GOLD)]
PKH = [txt("PILIHAN PAKEJ GROCERIES", F(BLK, 60), ESP), txt("Turbo Transformasi", F(PFI, 54), RED)]
# ---------- render
def pop(t, t0, d=0.4): return back((t - t0) / d)
def fi(t, t0, d=0.35): return ease((t - t0) / d)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "narasi2.wav", "-i", "music_soft.wav", "-filter_complex",
    f"[1:a]apad=whole_dur={TOT},asplit[v][vs];[2:a]atrim=0:{TOT},volume=1.0[m];[m][vs]sidechaincompress=threshold=0.03:ratio=6:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
    "-map", "0:v", "-map", "[a]", "-t", str(TOT), "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
    "-movflags", "+faststart", "reel-turbo-program-3-hari.mp4"], stdin=subprocess.PIPE)
def scene_out(t, end): return min(1, (end - t) / 0.25)
for fidx in range(NT):
    t = fidx / FPS; img = BG.copy()
    if t < S["cta"]: paste(img, LOGO, 900, 300)
    if t < S["risau"]:
        o = scene_out(t, S["risau"])
        paste(img, H1[0], CX, 400, o); paste(img, H1[1], CX, 520, o, 1 + 0.02 * math.sin(t * 3)); paste(img, H1[2], CX, 640, o); paste(img, H1[3], CX, 765, o, 1 + 0.03 * math.sin(t * 5))
        for k, (c, l) in enumerate(SIT):
            x = CX - 300 + 300 * k; q = 1 if t < 0.05 else 1  # penuh frame 0
            paste(img, c, x, 1010, o, 1 + 0.03 * math.sin(t * 2 + k)); paste(img, l, x, 1165, o)
        if t > S["bubble"]: q = pop(t, S["bubble"]); paste(img, BUB, CX - 30, 1365, o * fi(t, S["bubble"]), q); paste(img, BUBE, CX + 380, 1305, o * fi(t, S["bubble"] + 0.3), pop(t, S["bubble"] + 0.3))
    elif t < S["turbo"]:
        o = scene_out(t, S["turbo"]); paste(img, RS[0], CX, 720, o * fi(t, S["risau"]), pop(t, S["risau"])); paste(img, RS[1], CX, 960, o * fi(t, S["risau"] + 0.8), pop(t, S["risau"] + 0.8))
        paste(img, emoji("😊", 140), CX, 1180, o * fi(t, S["risau"] + 1.4), pop(t, S["risau"] + 1.4))
    elif t < S["chain"]:
        o = scene_out(t, S["chain"]); t0 = S["turbo"]
        paste(img, TB[0], CX, 400, o * fi(t, t0)); paste(img, TB[1], CX, 530, o, pop(t, t0 + 0.1) * (1 + 0.02 * math.sin(t * 4)))
        paste(img, TB[2], CX, 680, o * fi(t, t0 + 0.3), pop(t, t0 + 0.3)); paste(img, TB[3], CX, 800, o * fi(t, t0 + 0.8))
        for k, c in enumerate(CHIPS):
            tt = S["chips"] + [0.4, 2.0, 4.3][k]; paste(img, c, CX, 990 + 180 * k + 30 * (1 - fi(t, tt)), o * fi(t, tt))
    elif t < S["hari3"]:
        o = scene_out(t, S["hari3"]); paste(img, txt("Kenapa kena cepat?", F(BLK, 70), ESP), CX, 400, o * fi(t, S["chain"]))
        times = [S["chain"] + 0.2, S["chain"] + 2.4, S["chain2"], S["chain2"] + 2.0]
        for k, c in enumerate(CH):
            y = 580 + 230 * k; paste(img, c, CX, y + 30 * (1 - fi(t, times[k])), o * fi(t, times[k]))
            if k: paste(img, ARW, CX, y - 118, o * fi(t, times[k]))
        if t > S["cop"]: paste(img, COP, CX, 1530, o * fi(t, S["cop"], 0.2), pop(t, S["cop"], 0.3))
    elif t < S["air"]:
        o = scene_out(t, S["air"])
        if t < S["kg"]:
            o2 = min(o, scene_out(t, S["kg"]))
            paste(img, HR[0], CX, 520, o2 * fi(t, S["hari3"])); paste(img, HR[1], CX, 640, o2, pop(t, S["hari3"] + 0.1))
            for k in range(3): paste(img, HR[2 + k], CX - 290 + 290 * k, 980, o2 * fi(t, S["hari3"] + 0.4 + 0.3 * k), pop(t, S["hari3"] + 0.4 + 0.3 * k))
        else:
            paste(img, HR[1], CX, 420, o * 1, 0.7)
            paste(img, KG[0], CX, 600, o * fi(t, S["kg"])); paste(img, KG[1], CX, 780, o, pop(t, S["kg"] + 0.6) * (1 + 0.02 * math.sin(t * 4)))
            paste(img, KG[2], CX, 950, o * fi(t, S["kg"] + 1.0)); paste(img, KG[3], CX, 1060, o * fi(t, S["kg"] + 2.6))
            paste(img, emoji("⚖️", 150), CX, 1270, o * fi(t, S["kg"] + 1.2), pop(t, S["kg"] + 1.2))
            paste(img, txt("Hasil berbeza mengikut individu.", F(MED, 30), CAR), CX, 1440, o * fi(t, S["kg"] + 2.6))
    elif t < S["kajian"]:
        o = scene_out(t, S["kajian"])
        if t < S["hasil"]:
            o2 = min(o, scene_out(t, S["hasil"]))
            paste(img, AIR[0], CX, 450, o2 * fi(t, S["air"])); paste(img, AIR[1], CX, 590, o2, pop(t, S["air"] + 0.8)); paste(img, AIR[2], CX, 790, o2 * fi(t, S["air"] + 1.0), pop(t, S["air"] + 1.0))
            paste(img, AIR[3], CX, 1000, o2 * fi(t, S["air"] + 3.0)); paste(img, AIR[4], CX, 1120, o2 * fi(t, S["air"] + 4.0))
        else:
            paste(img, txt("Bila berat air turun...", F(PFI, 66), CAR), CX, 480, o * fi(t, S["hasil"]))
            for k, c in enumerate(HS):
                tt = S["hasil"] + [0.8, 2.3, 3.6][k]; paste(img, c, CX, 700 + 200 * k + 30 * (1 - fi(t, tt)), o * fi(t, tt))
    elif t < S["lancar"]:
        o = scene_out(t, S["lancar"]); t0 = S["kajian"]
        paste(img, KJ[0], CX, 410, o, pop(t, t0)); paste(img, KJ[1], CX, 690, o * fi(t, t0 + 0.5)); paste(img, KJ[2], CX, 1085, o * fi(t, t0 + 4.5))
    elif t < S["pakej"]:
        o = scene_out(t, S["pakej"]); t0 = S["lancar"]
        paste(img, LC[0], CX, 400, o * fi(t, t0)); paste(img, LC[1], CX, 540, o, pop(t, t0 + 1.0)); paste(img, LC[2], CX, 690, o * fi(t, t0 + 1.6), pop(t, t0 + 1.6))
        paste(img, LC[3], CX, 830, o * fi(t, t0 + 2.6))
        if t > S["percuma"]: paste(img, LC[4], CX + 220, 1010, o * fi(t, S["percuma"], 0.2), pop(t, S["percuma"], 0.3))
        if t > S["cukup"]: paste(img, LC[5], CX - 140, 1260, o * fi(t, S["cukup"])); paste(img, F1, CX + 300, 1250, o * fi(t, S["cukup"] + 0.3), pop(t, S["cukup"] + 0.3))
        if t > S["cukup"]: paste(img, DISC, CX, 1500, o * fi(t, S["cukup"]))
    elif t < S["cta"]:
        o = scene_out(t, S["cta"]); t0 = S["pakej"]
        paste(img, PKH[0], CX, 385, o, pop(t, t0)); paste(img, PKH[1], CX, 458, o * fi(t, t0 + 0.4))
        for k, key in enumerate(["basic", "adv", "pro"]):
            tt = S[key] - 0.15; act = 1.035 if (S[key] <= t < (S[["adv", "pro", "cta"][k]])) else 1.0
            paste(img, PK[k], CX, 680 + 330 * k + 40 * (1 - fi(t, tt)), o * fi(t, tt), pop(t, tt) * act)
        paste(img, DISC, CX, 1548, o * fi(t, t0))
    else:
        t0 = S["cta"]
        paste(img, LOGO_B, CX, 540, fi(t, t0), pop(t, t0)); paste(img, CT[0], CX, 760, fi(t, t0 + 0.2)); paste(img, CT[1], CX, 870, 1, pop(t, t0 + 0.6))
        paste(img, CT[2], CX, 1040, fi(t, 90.0, 0.2), pop(t, 90.0)); paste(img, CT[3], CX, 1160, fi(t, 90.5))
        paste(img, CT[4], CX, 1320, fi(t, S["tag"], 0.2), pop(t, S["tag"]) * (1 + 0.015 * math.sin(t * 5)))
        paste(img, DISC, CX, 1548, fi(t, t0 + 0.5))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", TOT)
