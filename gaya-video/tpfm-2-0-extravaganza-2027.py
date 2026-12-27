"""Promo pelancaran TPFM 2.0 (2027) — gaya 'extravaganza blast': latar merah gelap TPFM + sinar cahaya berputar + bokeh emas,
letupan konfeti pada setiap babak, logo TPFM, 7 ciri BARU (kad gambar/ikon + lencana BARU!) setiap 1.5 bar muzik rancak 128 BPM,
rumusan ✓, babak REJOIN, CTA DM CANTIK. Tajuk penuh frame 0. Muzik rancak bebas lesen."""
import subprocess, numpy as np, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
G = "/home/user/Haslinasir/gaya-video/"
FT = "/root/.fonts/"; ID = "/usr/share/fonts/opentype/inter/"
PFI, GV = FT + "Playfair_Display_ital_wght_1_700_.woff2", FT + "Great_Vibes_.woff2"
BLK, XB, BD, MED = ID + "InterDisplay-Black.otf", ID + "InterDisplay-ExtraBold.otf", ID + "InterDisplay-Bold.otf", ID + "InterDisplay-Medium.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
GOLD, GOLD2, WHITE, RED, DRED, CREAM = (246, 196, 80), (255, 226, 140), (255, 255, 255), (214, 30, 46), (90, 8, 18), (255, 248, 236)
BAR = 60 / 128 * 4; FB = BAR * 1.5
T_INTRO, T_BLAST = 0.0, BAR * 3
T_F0 = T_BLAST + BAR * 1.5
FEAT_T = [T_F0 + i * FB for i in range(7)]
T_RECAP = T_F0 + 7 * FB; T_REJ = T_RECAP + BAR * 2; T_CTA = T_REJ + BAR * 2; TOT = T_CTA + BAR * 2.5
NT = int(TOT * FPS)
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
def stext(t, font, col, sw=6, blur=10, glow=None):
    w, h, l, tp = tsize(t, font); pad = 40
    im = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(s).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, 220), stroke_width=sw)
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))
    if glow:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((pad - l, pad - tp), t, font=font, fill=glow + (200,), stroke_width=8)
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col); return im
def gradtext(t, font, c1=GOLD2, c2=(220, 150, 40)):
    w, h, l, tp = tsize(t, font); pad = 40; im = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(s).text((pad - l, pad - tp + 8), t, font=font, fill=(0, 0, 0, 230), stroke_width=8)
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).text((pad - l, pad - tp), t, font=font, fill=255)
    g = np.zeros((im.height, im.width, 4), np.uint8); k = np.linspace(0, 1, im.height)[:, None]
    for i in range(3): g[..., i] = (c1[i] * (1 - k) + c2[i] * k).astype(np.uint8)
    g[..., 3] = np.array(m); im.alpha_composite(Image.fromarray(g)); return im
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)
def shadowed(im, r=18, a=150, off=12):
    pad = r * 2; out = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    s = Image.new("RGBA", out.size, (0, 0, 0, 0)); m = im.getchannel("A").point(lambda v: v * a // 255)
    s.paste((0, 0, 0, 255), (pad, pad + off), m); out.alpha_composite(s.filter(ImageFilter.GaussianBlur(r))); out.alpha_composite(im, (pad, pad)); return out
def pill(t, f, bg=GOLD, fg=DRED, padx=40, pady=22):
    w, h, l, tp = tsize(t, f); im = Image.new("RGBA", (w + padx * 2, h + pady * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, im.width - 1, im.height - 1], im.height // 2, fill=bg)
    ImageDraw.Draw(im).text((padx - l, pady - tp), t, font=f, fill=fg); return shadowed(im, 10, 130, 6)
def load(p, size):
    im = Image.open(p).convert("RGBA"); s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x, y = (im.width - size[0]) // 2, (im.height - size[1]) // 2; return im.crop((x, y, x + size[0], y + size[1]))
def rounded(im, r=36):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255); im = im.copy(); im.putalpha(m); return im
def photo_card(im, border=GOLD):
    c = Image.new("RGBA", (im.width + 24, im.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(c).rounded_rectangle([0, 0, c.width - 1, c.height - 1], 46, fill=border); c.alpha_composite(rounded(im, 36), (12, 12)); return shadowed(c)
# ---------- latar
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rr = np.sqrt((xx - W / 2) ** 2 + (yy - H * 0.45) ** 2) / 1100
BASE = np.zeros((H, W, 3), np.float32)
for i, (a, b) in enumerate(zip((150, 18, 30), (40, 2, 8))): BASE[..., i] = a * (1 - np.clip(rr, 0, 1)) + b * np.clip(rr, 0, 1)
ang = np.arctan2(yy - H * 0.45, xx - W / 2)
random.seed(4)
BOKEH = [(random.uniform(0, W), random.uniform(0, H), random.uniform(6, 26), random.uniform(0.2, 1), random.uniform(10, 40)) for _ in range(45)]
def background(t, boost=0.0):
    rays = (np.cos(ang * 12 + t * 0.6) * 0.5 + 0.5) ** 6 * np.clip(1 - rr, 0, 1) * (0.22 + boost)
    fr = BASE * (1 + rays[..., None] * 1.2) + rays[..., None] * np.array([80, 40, 10], np.float32)
    img = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, r, a, sp in BOKEH:
        yv = (y - t * sp) % H; tw = 0.5 + 0.5 * math.sin(t * 2 + x)
        d.ellipse([x - r, yv - r, x + r, yv + r], fill=(255, 210, 120, int(90 * a * tw)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4))); return img
# ---------- konfeti
CONF_COL = [GOLD, GOLD2, WHITE, (255, 90, 110), (255, 160, 60)]
def make_burst(t0, x, y, n=90, seed=0):
    rnd = random.Random(seed); P = []
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi); v = rnd.uniform(500, 1500)
        P.append((t0, x, y, math.cos(a) * v, math.sin(a) * v - 600, rnd.choice(CONF_COL), rnd.uniform(10, 22), rnd.uniform(0, 6), rnd.uniform(-8, 8)))
    return P
BURSTS = []
for k, tb in enumerate([T_BLAST, T_RECAP, T_CTA]):
    BURSTS += make_burst(tb, 200, 1100, seed=k * 3) + make_burst(tb, 840, 1100, seed=k * 3 + 1) + make_burst(tb + 0.15, CX, 700, 70, seed=k * 3 + 2)
for k, tf in enumerate(FEAT_T): BURSTS += make_burst(tf, CX, 900, 35, seed=50 + k)
def confetti(img, t):
    d = ImageDraw.Draw(img)
    for t0, x, y, vx, vy, col, s, ph, spin in BURSTS:
        u = t - t0
        if u < 0 or u > 2.6: continue
        px = x + vx * u * math.exp(-u * 0.9); py = y + vy * u * math.exp(-u * 0.9) + 520 * u * u
        if py > H + 40: continue
        a = int(255 * min(1, (2.6 - u) / 0.8)); w = s * abs(math.cos(ph + spin * u))
        d.rectangle([px - w / 2, py - s / 3, px + w / 2, py + s / 3], fill=col + (a,))
def sparkle(img, x, y, s, a):
    lay = Image.new("RGBA", (int(s * 2.2), int(s * 2.2)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = s * 1.1
    d.polygon([(c, c - s), (c + s * 0.18, c - s * 0.18), (c + s, c), (c + s * 0.18, c + s * 0.18), (c, c + s), (c - s * 0.18, c + s * 0.18), (c - s, c), (c - s * 0.18, c - s * 0.18)], fill=(255, 240, 200, 255))
    paste(img, lay, x, y, a)
# ---------- aset
logo = Image.open(G + "gambar-treat-meal/im-003.png").convert("RGBA").resize((380, 380), Image.LANCZOS)
m = Image.new("L", logo.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 379, 379], fill=255); logo.putalpha(m)
ring = Image.new("RGBA", (410, 410), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse([0, 0, 409, 409], fill=GOLD); ring.alpha_composite(logo, (15, 15)); LOGO = shadowed(ring)
T_2027 = gradtext("2027", F(BLK, 300))
T_TPFM = stext("TPFM 2.0", F(BLK, 120), WHITE, glow=RED)
Q1 = stext("Dah bersedia nak", F(BD, 56), WHITE); Q2 = stext("KURUS, CANTIK & SIHAT?", F(BLK, 66), GOLD2)
BL1 = stext("MELANCARKAN...", F(BD, 60), WHITE)
BL2 = gradtext("EXTRAVAGANZA", F(BLK, 112)); BL3 = stext("BLAST!", F(BLK, 190), WHITE, glow=RED)
BL4 = pill("7 BENDA BARU untuk anda!", F(BLK, 50))
BARU = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(BARU)
pts = [(110 + (100 if k % 2 == 0 else 80) * math.cos(k * math.pi / 12), 110 + (100 if k % 2 == 0 else 80) * math.sin(k * math.pi / 12)) for k in range(24)]
d.polygon(pts, fill=RED); fb = F(BLK, 54); w, h, l, tp = tsize("BARU!", fb); d.text((110 - w / 2 - l, 110 - h / 2 - tp), "BARU!", font=fb, fill=WHITE); BARU = shadowed(BARU, 8, 120, 5)
def phone(inner):
    pw = 380; sw = pw - 36; _i = Image.open(inner); ph = int(sw * _i.height / _i.width) + 60; im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], 56, fill=(20, 20, 24)); scr = load(inner, (pw - 36, ph - 60)); im.alpha_composite(rounded(scr, 36), (18, 30))
    d.rounded_rectangle([pw / 2 - 50, 14, pw / 2 + 50, 26], 6, fill=(40, 40, 46)); return shadowed(im)
def podium():
    im = Image.new("RGBA", (620, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, hgt, n, col in [(10, 200, "2", (200, 200, 210)), (215, 300, "1", GOLD), (420, 150, "3", (205, 130, 70))]:
        d.rounded_rectangle([x, 520 - hgt, x + 190, 520], 18, fill=col); f = F(BLK, 110); w, h, l, tp = tsize(n, f)
        d.text((x + 95 - w / 2 - l, 520 - hgt + 30 - tp), n, font=f, fill=DRED)
    im.alpha_composite(emoji("🏆", 150), (235, 40)); return shadowed(im)
def play_card(p):
    c = load(p, (580, 580)); d = ImageDraw.Draw(c); d.ellipse([230, 230, 350, 350], fill=(0, 0, 0, 150)); d.polygon([(272, 255), (272, 325), (330, 290)], fill=WHITE)
    return photo_card(c)
def medal():
    im = Image.new("RGBA", (560, 520), (0, 0, 0, 0)); im.alpha_composite(emoji("🏅", 300), (130, 60))
    for (x, y, s) in [(70, 120, 60), (480, 90, 50), (460, 400, 70), (90, 420, 45)]: im.alpha_composite(emoji("⭐", s), (x - s // 2, y - s // 2))
    return im
def transform():
    im = Image.new("RGBA", (640, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, txt, col in [(20, "SEBELUM", (200, 190, 190)), (360, "SELEPAS", GOLD)]:
        d.rounded_rectangle([x, 60, x + 260, 460], 30, fill=(255, 255, 255, 235), outline=col, width=8)
        f = F(BLK, 40); w, h, l, tp = tsize(txt, f); d.text((x + 130 - w / 2 - l, 400 - tp), txt, font=f, fill=DRED)
    im.alpha_composite(emoji("👗", 200 if True else 0), (40, 140)); e2 = emoji("👗", 200); e2 = e2.resize((int(e2.width * 0.7), int(e2.height * 0.95))); im.alpha_composite(e2, (420, 150))
    im.alpha_composite(emoji("✨", 90), (540, 40)); f = F(BLK, 90); d.text((288, 210), "›", font=f, fill=GOLD); return shadowed(im)
CHP = Image.open("ch172.jpg").convert("RGBA"); CHP = CHP.crop((170, 80, 570, 620)).resize((440, 594), Image.LANCZOS)
FEATS = [
    ("MEAL PLAN", "baru", "menu ikut target anda", photo_card(load(G + "gambar-pengenalan/mealplan.png", (580, 580)))),
    ("SISTEM COACHING", "baru", "coach bimbing anda step by step", photo_card(CHP)),
    ("LEADERBOARD", "skor baru", "siapa paling banyak turun berat?", podium()),
    ("RECOGNITION", "untuk anda", "usaha anda diraikan!", medal()),
    ("APPS", "baru", "pantau progress dalam telefon", phone("apps.png")),
    ("WORKOUT", "dengan video", "senaman ikut video, mudah!", play_card(G + "gambar-jenis-diet/senam.png")),
    ("TRANSFORMASI", "anda bermula!", "jom tukar saiz baju 2027", transform()),
]
FEAT_IM = []
for i, (a, b, c, pic) in enumerate(FEATS):
    FEAT_IM.append((pill(f"BARU #{i + 1}", F(BLK, 40), RED, WHITE, 34, 16), stext(a, F(BLK, 104 if len(a) < 12 else 86), WHITE, glow=RED),
                    stext(b, F(PFI, 72), GOLD2), stext(c, F(BD, 52), CREAM), pic))
RC_T = stext("SEMUA BARU di TPFM 2.0", F(BLK, 62), GOLD2)
RC = [stext("✓", F(BLK, 56), GOLD) for _ in range(7)]
RC_L = [stext(t, F(XB, 52), WHITE) for t in ["Meal Plan baru", "Sistem Coaching baru", "Leaderboard skor", "Recognition", "Apps", "Workout dengan video", "Transformasi"]]
RJ = [stext("Dah lama STOP?", F(BLK, 92), WHITE), gradtext("JOM REJOIN!", F(BLK, 130)), stext("Ahli baru?", F(BD, 64), CREAM), stext("DAFTAR SEKARANG!", F(BLK, 80), WHITE, glow=RED)]
CT = [stext("Daftar / Rejoin", F(BD, 64), WHITE), stext("sekarang!", F(PFI, 90), GOLD2), stext("DM", F(BLK, 80), WHITE), pill("\"CANTIK\"", F(BLK, 110), GOLD, DRED, 60, 26),
      stext("Team PowerFit Malaysia · 2027", F(MED, 38), CREAM)]
# ---------- render
def pop(t, t0, d=0.35): return back((t - t0) / d)
def fade(t, t0, d=0.3): return ease((t - t0) / d)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "music_rancak.wav",
    "-map", "0:v", "-map", "1:a", "-af", f"afade=t=out:st={TOT - 1.5}:d=1.5,loudnorm=I=-15:TP=-1.5", "-t", str(TOT), "-c:v", "libx264", "-crf", "19", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "reel-tpfm-2-0-extravaganza-2027.mp4"], stdin=subprocess.PIPE)
for fi in range(NT):
    t = fi / FPS
    beat = (t % (60 / 128)) / (60 / 128); pulse = math.exp(-beat * 6)
    boost = 0.25 * math.exp(-max(0, t - T_BLAST) * 2) if t >= T_BLAST else 0
    img = background(t, boost + 0.06 * pulse)
    if t < T_BLAST:  # intro: penuh frame 0
        fz = 1 + 0.015 * pulse
        paste(img, LOGO, CX, 460, 1, fz); paste(img, T_2027, CX, 830, 1, fz * (1 + 0.02 * math.sin(t * 3)))
        paste(img, T_TPFM, CX, 1040, 1); paste(img, Q1, CX, 1230, 1); paste(img, Q2, CX, 1310, 1)
        for k, (sx, sy) in enumerate([(250, 720), (820, 760), (300, 960), (790, 640)]):
            sparkle(img, sx, sy, 30 + 12 * math.sin(t * 5 + k), 0.6 + 0.4 * math.sin(t * 4 + k * 2))
        if t > T_BLAST - BAR * 0.9: paste(img, BL1, CX, 1470, fade(t, T_BLAST - BAR * 0.9))
    elif t < T_F0:
        u = t - T_BLAST
        paste(img, LOGO, CX, 420, 1, 0.75 * pop(t, T_BLAST, 0.4))
        paste(img, BL2, CX, 760, 1, pop(t, T_BLAST + 0.05) * (1 + 0.03 * pulse))
        paste(img, BL3, CX, 960, 1, pop(t, T_BLAST + 0.25) * (1 + 0.04 * pulse), -3)
        paste(img, BL4, CX, 1200, fade(t, T_BLAST + 0.8), pop(t, T_BLAST + 0.8))
        if u < 0.25:
            fl = Image.new("RGBA", (W, H), (255, 255, 255, int(255 * (1 - u / 0.25)))); img.alpha_composite(fl)
    elif t < T_RECAP:
        i = min(int((t - T_F0) / FB), 6); t0 = FEAT_T[i]; u = t - t0
        lab, a, b, c, pic = FEAT_IM[i]
        out = min(1, (t0 + FB - t) / 0.18) if i < 6 else min(1, (T_RECAP - t) / 0.18)
        paste(img, lab, CX, 360, out, pop(t, t0))
        paste(img, a, CX, 470, out, pop(t, t0 + 0.05))
        paste(img, b, CX, 575, out, pop(t, t0 + 0.15))
        paste(img, pic, CX, 980, out, pop(t, t0 + 0.1, 0.45) * (1 + 0.012 * pulse), 2 * math.sin(t * 2))
        paste(img, BARU, CX + 300, 760, out, pop(t, t0 + 0.4), -12)
        paste(img, c, CX, 1400, out * fade(t, t0 + 0.4))
    elif t < T_REJ:
        paste(img, LOGO, CX, 380, 1, 0.55 * pop(t, T_RECAP))
        paste(img, RC_T, CX, 560, 1, pop(t, T_RECAP + 0.05))
        for k in range(7):
            q = (t - T_RECAP - 0.2 - k * 0.12)
            y = 690 + k * 112
            paste(img, RC[k], 210, y, fade(q, 0), pop(q, 0)); paste(img, RC_L[k], 250 + RC_L[k].width / 2, y, fade(q, 0))
    elif t < T_CTA:
        u = t - T_REJ
        paste(img, RJ[0], CX, 560, 1, pop(t, T_REJ)); paste(img, RJ[1], CX, 730, 1, pop(t, T_REJ + 0.2) * (1 + 0.03 * pulse), -2)
        paste(img, emoji("🔥", 130), CX, 920, fade(t, T_REJ + 0.4), pop(t, T_REJ + 0.4))
        paste(img, RJ[2], CX, 1110, fade(t, T_REJ + 1.0)); paste(img, RJ[3], CX, 1220, 1, pop(t, T_REJ + 1.2) * (1 + 0.02 * pulse))
    else:
        u = t - T_CTA
        paste(img, LOGO, CX, 480, 1, 0.9 * pop(t, T_CTA, 0.45))
        paste(img, CT[0], CX, 790, fade(t, T_CTA + 0.2)); paste(img, CT[1], CX, 890, 1, pop(t, T_CTA + 0.35))
        paste(img, CT[2], CX, 1050, fade(t, T_CTA + 0.6)); paste(img, CT[3], CX, 1180, 1, pop(t, T_CTA + 0.75) * (1 + 0.04 * pulse))
        paste(img, CT[4], CX, 1400, fade(t, T_CTA + 1.1))
        if u < 0.2: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - u / 0.2)))))
    confetti(img, t)
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", TOT)
