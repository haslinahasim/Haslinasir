"""Pengenalan kepada Program (Team PowerFit Malaysia / TPFM) — brown aesthetic, suara AI CH, logo TPFM, kad ahli baru/lama, senarai 7 step dengan gambar bulat sebenar, penutup tanya grup/coach (tiada DM CTA)."""
import json, math, subprocess, sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
OUT = "reel-pengenalan-program.mp4"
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


VO = 0.3; WD = json.load(open("words.json")); wt = lambda i: WD[i]["s"] + VO
TOTAL = WD[-1]["e"] + VO + 2.0
pop = lambda t, t0, d=0.35: back((t - t0) / d) if t >= t0 else 0
G = "/home/user/Haslinasir/gaya-video/"
WP = sys.argv[1] if len(sys.argv) > 1 else "wp.mov"   # rakaman skrin Wellness Profile klien

def circ(path, d, bg=(255, 250, 242), ring=CARAMEL, zoom=1.0):
    im = Image.open(path).convert("RGBA")
    s = int(min(im.size) / zoom); l, tp = (im.width - s) // 2, (im.height - s) // 2; im = im.crop((l, tp, l + s, tp + s)).resize((d, d), Image.LANCZOS)
    base = Image.new("RGBA", (d, d), bg + (255,)); base.alpha_composite(im)
    m = Image.new("L", (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255)
    out = Image.new("RGBA", (d + 16, d + 16), (0, 0, 0, 0)); ImageDraw.Draw(out).ellipse([0, 0, d + 15, d + 15], fill=ring)
    out.paste(base, (8, 8), m); return out
def telegram(d):
    out = Image.new("RGBA", (d + 16, d + 16), (0, 0, 0, 0)); dr = ImageDraw.Draw(out)
    dr.ellipse([0, 0, d + 15, d + 15], fill=CARAMEL); dr.ellipse([8, 8, d + 7, d + 7], fill=(42, 157, 216))
    c = d / 2 + 8; k = d / 112
    pts = [(c - 30 * k, c + 2 * k), (c + 30 * k, c - 24 * k), (c + 18 * k, c + 28 * k), (c + 2 * k, c + 14 * k), (c - 8 * k, c + 26 * k), (c - 8 * k, c + 10 * k)]
    dr.polygon(pts, fill=(255, 255, 255)); dr.line([(c - 8 * k, c + 10 * k), (c + 22 * k, c - 16 * k)], fill=(200, 225, 240), width=max(2, int(3 * k)))
    return out
import os
def img_or(path, d, zoom=1.0):
    return circ(path, d, zoom=zoom) if os.path.exists(path) else telegram(d)
ITEMS = [("Timbangan", G + "gambar-pengenalan/timbangan.png", 1.0), ("Telegram", None, 1), ("Cara Bancuhan", G + "gambar-pengenalan/pp-f1-summer-berries.png", 1.15),
         ("Meal Plan", G + "gambar-pengenalan/mealplan.png", 1.0), ("Meal Prep", G + "gambar-pengenalan/mealprep.png", 1.0), ("Senaman dalam Apps", G + "gambar-senaman/1.png", 1.0),
         ("Wellness Profile", G + "gambar-pengenalan/wellness.png", 1.0)]
SUBS = {6: "kalau belum buat"}
ITT = [wt(i) for i in (35, 36, 37, 39, 41, 43, 47)]
ROW_Y0, ROW_DY, RW, RH = 470, 140, 790, 122
def row(i, active):
    name, p, z = ITEMS[i]; im = Image.new("RGBA", (RW + 40, RH + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 30, RW + 20, RH + 30], 34, fill=(60, 35, 20, 100)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, RW + 20, RH + 20], 34, fill=ESP if active else (255, 250, 242), outline=GOLD if active else CARAMEL, width=5 if active else 3)
    ic = telegram(100) if p is None else img_or(p, 100, z); im.alpha_composite(ic, (34, 20 + (RH - ic.height) // 2))
    d.ellipse([150, 20 + RH / 2 - 26, 202, 20 + RH / 2 + 26], fill=GOLD if active else ESP); d.text((176, 20 + RH / 2), str(i + 1), font=F(BLK, 32), fill=ESP if active else CREAM, anchor="mm")
    col = CREAM if active else ESP; f = fit(name, XB, 50, 500)
    if i in SUBS:
        d.text((224, 20 + RH / 2 - 18), name, font=f, fill=col, anchor="lm"); d.text((226, 20 + RH / 2 + 28), SUBS[i], font=F(XB, 30), fill=GOLD if active else MOCHA, anchor="lm")
    else: d.text((224, 20 + RH / 2), name, font=f, fill=col, anchor="lm")
    return im
ROWS = [(row(i, False), row(i, True)) for i in range(7)]
TICK = Image.new("RGBA", (64, 64), (0, 0, 0, 0)); td = ImageDraw.Draw(TICK); td.ellipse([2, 2, 61, 61], fill=GREEN)
td.line([(17, 33), (28, 44), (47, 22)], fill=CREAM, width=7, joint="curve")

LOGO = circ(G + "gambar-treat-meal/im-003.png", 330, bg=(255, 255, 255), ring=CARAMEL, zoom=1.0)
def hook():
    im = Image.new("RGBA", (W, 820), (0, 0, 0, 0))
    paste(im, LOGO, CX, 185)
    paste(im, stext("PENGENALAN", fit("PENGENALAN", BLK, 150, 820), ESP), CX, 445)
    paste(im, stext("kepada Program", F(GV, 136), CARAMEL, shadow=50), CX, 580)
    paste(im, pill("TEAM POWERFIT MALAYSIA", F(BLK, 46), CREAM, RED, padx=44), CX, 715)
    return im
HOOK = hook()
WELC = stamp("SELAMAT DATANG!", CARAMEL, 60)
def mcard(tag, t1, t2, col):
    w, h = 390, 270; im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 32, w + 20, h + 32], 36, fill=(60, 35, 20, 110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 20, w + 20, h + 20], 36, fill=(255, 250, 242), outline=col, width=5)
    paste(im, pill(tag, F(BLK, 36), CREAM, col, padx=30), 20 + w / 2, 85)
    d.text((20 + w / 2, 180), t1, font=fit(t1, XB, 50, w - 40), fill=ESP, anchor="mm"); d.text((20 + w / 2, 240), t2, font=fit(t2, PFI, 54, w - 40), fill=CARAMEL, anchor="mm")
    return im
NEW = mcard("AHLI BARU", "Mula sesi", "baru", GREEN); OLD = mcard("AHLI LAMA", "Sesi", "revision", BLUE)
HDR = pill("STEP-STEP YANG DIPERLUKAN", F(BLK, 44), CREAM, ESP, padx=44)
MORE = stamp("+ BANYAK LAGI!", RED, 58)
def endc(lines, h):
    im = Image.new("RGBA", (W, h + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 40, W - 170, h + 30], 46, fill=(30, 18, 12, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 20, W - 170, h + 10], 46, fill=ESP); d.rounded_rectangle([128, 38, W - 188, h - 8], 34, outline=GOLD + (150,), width=2)
    for y, t, f, c in lines:
        if c == "pill": paste(im, pill(t, f, ESP, CREAM, padx=40), CX, y)
        else: d.text((CX, y), t, font=f, fill=c, anchor="mm")
    return im
LISTEN = endc([(105, "Dengar sampai", F(XB, 54), CREAM), (205, "HABIS ya!", F(BLK, 86), GOLD)], 290)
ASK = endc([(100, "Ada soalan?", F(GV, 110), GOLD), (225, "Tanya di GRUP", F(BLK, 54), CREAM), (305, "atau COACH anda", F(BLK, 54), CREAM)], 370)

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", "music_soft.wav", "-i", "narasi.wav", "-filter_complex",
    f"[2:a]adelay={int(VO*1000)}:all=1,highpass=f=110,lowpass=f=11000,afftdn=nr=14:nf=-32:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-15:TP=-1.5,apad,asplit[v][sc];"
    f"[1:a]volume=1.6,atrim=0:{TOTAL},afade=t=in:d=0.5[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];"
    f"[v][md]amix=inputs=2:duration=first:normalize=0,atrim=0:{TOTAL},afade=t=out:st={TOTAL-1.5}:d=1.5,alimiter=limit=0.95,aresample=48000[a]", "-map", "0:v", "-map", "[a]",
    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
T_OK, T_MORE, T_SO, T_ASK = wt(27), wt(54), wt(65), wt(71)
# ---------- contoh rakaman Wellness Profile (dipercepatkan) ----------
CW, CH_ = 420, 933; SP = 12.0; CL0 = wt(47) + 0.6; CLD = 56.5 / SP + 0.9
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "4", "-t", "56.5", "-i", WP, "-vf", f"setpts=PTS/{SP},fps=30,scale={CW}:{CH_}:flags=lanczos,tpad=stop_mode=clone:stop_duration=1.0",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-an", "-"], capture_output=True).stdout
CLIP = np.frombuffer(raw, np.uint8).reshape(-1, CH_, CW, 3).copy()
for k in range(len(CLIP)):   # kaburkan notifikasi atas (ada nama ahli) bila keluar ~saat 59+
    if 4 + k / 30 * SP >= 58.6 or k / 30 >= 56.5 / SP: CLIP[k, 40:165] = cv2.GaussianBlur(CLIP[k, 40:165], (0, 0), 9)
CMASK = Image.new("L", (CW, CH_), 0); ImageDraw.Draw(CMASK).rounded_rectangle([0, 0, CW - 1, CH_ - 1], 34, fill=255)
CBEZ = Image.new("RGBA", (CW + 110, CH_ + 110), (0, 0, 0, 0)); sh = Image.new("RGBA", CBEZ.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle([40, 54, CW + 70, CH_ + 80], 52, fill=(20, 12, 8, 150)); CBEZ.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
ImageDraw.Draw(CBEZ).rounded_rectangle([40, 40, CW + 70, CH_ + 70], 50, fill=(40, 28, 22), outline=GOLD, width=3)
CLBL = pill("CONTOH: WELLNESS PROFILE", F(BLK, 42), ESP, GOLD, padx=40)
CSUB = pill("dalam apps  |  dipercepatkan", F(XB, 30), CREAM, ESP, padx=30)
def clip_layer(img, t):
    u = ease((t - CL0) / 0.35) * (1 - ease((t - CL0 - CLD + 0.3) / 0.3))
    ov = Image.new("RGBA", (W, H), ESP + (int(170 * u),)); img.alpha_composite(ov)
    if u < 0.02: return
    k = min(int((t - CL0) * 30), len(CLIP) - 1); fr = Image.fromarray(CLIP[max(k, 0)]).filter(ImageFilter.UnsharpMask(2, 60, 2))
    lay = Image.new("RGBA", CBEZ.size, (0, 0, 0, 0)); lay.alpha_composite(CBEZ); lay.paste(fr, (55, 55), CMASK)
    paste(img, lay, CX, 1010, sc=0.85 + 0.15 * u, a=u)
    paste(img, CLBL, CX, 455, a=u); paste(img, CSUB, CX, 1555, a=u)
for fi in range(int(TOTAL * FPS)):
    t = fi / FPS; img = BG.copy(); dl = ImageDraw.Draw(img)
    for (x, y, ph, sp, col) in LEAF[:12]:
        yy2 = (y - t * 30 * sp) % 1500 + 250; dl.ellipse([x - 7 + 6 * math.sin(t + ph), yy2 - 4, x + 7 + 6 * math.sin(t + ph), yy2 + 4], fill=col + (90,))
    if t < T_OK:
        a = 1 - ease((t - T_OK + 0.35) / 0.3) if t > T_OK - 0.35 else 1
        lift = 0 if t < wt(8) else -60 * ease((t - wt(8)) / 0.5)
        paste(img, HOOK, W / 2, 300 + 410 + lift, a=a)
        if t > 0.15: paste(img, WELC, CX, 1230 + lift, sc=pop(t, 0.15, 0.45), a=a * (1 - ease((t - wt(8) + 0.1) / 0.3)))
        if t > wt(8): paste(img, NEW, CX - 210, 1300, sc=pop(t, wt(8), 0.45), a=a)
        if t > wt(17): paste(img, OLD, CX + 210, 1300, sc=pop(t, wt(17), 0.45), a=a)
    elif t < T_SO + 0.3:
        a = 1 - ease((t - T_SO) / 0.3)
        paste(img, HDR, CX, 380, sc=pop(t, T_OK, 0.4), a=a)
        cur = max([k for k in range(7) if t >= ITT[k]], default=-1)
        if t >= T_MORE - 0.2: cur = -1
        for k in range(7):
            if t < ITT[k]: continue
            u = ease((t - ITT[k]) / 0.35); y = ROW_Y0 + k * ROW_DY
            im = ROWS[k][1 if k == cur else 0]
            paste(img, im, CX - 60 * (1 - u), y, a=a * u, sc=1.04 if k == cur else 1)
            if k < cur or (cur == -1 and t >= T_MORE - 0.2): paste(img, TICK, CX + RW / 2 - 40, y, sc=pop(t, ITT[k + 1] if k + 1 < 7 and k < cur else T_MORE - 0.2), a=a)
        if t > T_MORE: paste(img, MORE, CX + 150, 1465, sc=pop(t, T_MORE, 0.45), a=a)
    else:
        paste(img, LOGO, CX, 470, sc=0.85 * pop(t, T_SO + 0.3, 0.45))
        paste(img, LISTEN, W / 2, 790, sc=pop(t, T_SO + 0.3, 0.45))
        if t > T_ASK: paste(img, ASK, W / 2, 1180, sc=pop(t, T_ASK, 0.45))
    if CL0 <= t < CL0 + CLD: clip_layer(img, t)
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", OUT, TOTAL)
