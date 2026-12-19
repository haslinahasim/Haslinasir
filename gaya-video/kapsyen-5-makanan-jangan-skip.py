"""Talking head 5 makanan JANGAN SKIP bila mula diet (protein putih, sayur batang hijau, lemak baik, kafein, meal replacement) — gambar sebenar (library Herbalife untuk Omega 3, Tea Mix, F1), hook cover besar bawah dagu frame 0 + 5 gambar bulat atas kepala, kapsyen BM (transkrip dibetulkan + BI diterjemah) bawah dagu, kad makanan #1–#5 ikut sebutan, pil SAVE & SHARE / DM CANTIK, kad CTA akhir, bunyi asal."""
import json, math, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("in.mp4", "reel-5-makanan-jangan-skip-diet.mp4")
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"; PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
GOLD, ESP, CREAM, RED, GREEN = (240, 196, 120), (58, 36, 26), (247, 238, 225), (200, 40, 50), (46, 140, 80)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.7; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def stext(t, font, col, shadow=170, stroke=0, sc=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font, stroke_width=stroke); pad = 30
    im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, shadow), stroke_width=stroke + 4)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col, stroke_width=stroke, stroke_fill=sc); return im
def fit(t, path, size, maxw):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); f = F(path, size)
    while d.textlength(t, font=f) > maxw: f = F(path, f.size - 2)
    return f
def pill(t, font, fg, bg, padx=40):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=font); h = int(font.size * 1.8)
    im = Image.new("RGBA", (int(tw) + padx * 2 + 20, h + 24), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 16, tw + padx * 2 + 10, h + 16], h // 2, fill=(0, 0, 0, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, tw + padx * 2 + 10, h + 10], h // 2, fill=bg)
    d.text((10 + padx + tw / 2, 10 + h / 2), t, font=font, fill=fg, anchor="mm"); return im
def circ(path, d, ring=CREAM, rw=7):
    p = Image.open(path).convert("RGB").resize((d, d), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
    m = Image.new("L", (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255)
    im = Image.new("RGBA", (d + 40, d + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([20 - rw, 26 - rw, d + 20 + rw, d + 26 + rw], fill=(0, 0, 0, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).ellipse([20 - rw, 20 - rw, d + 19 + rw, d + 19 + rw], fill=ring); im.paste(p, (20, 20), m); return im
def stamp(t, col, size=64):
    f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f)
    im = Image.new("RGBA", (int(tw) + 100, int(size * 1.9)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, im.width - 8, im.height - 8], 20, fill=(255, 250, 242, 245), outline=col, width=8)
    d.text((im.width / 2, im.height / 2), t, font=f, fill=col, anchor="mm"); return im.rotate(-6, resample=Image.BICUBIC, expand=True)

# ---------- kapsyen (transkrip dibetulkan; masa ikut perkataan whisper) ----------
WD = json.load(open("words.json")); CAPS = []
for line in open("cap.txt", encoding="utf-8"):
    if not line.strip(): continue
    s, e, txt = line.strip().split("|"); s, e = float(s), float(e); ch = [c.strip() for c in txt.split("/")]
    ws = [w for w in WD if s - 0.15 <= w["s"] < e]; tot = sum(len(c) for c in ch); acc = 0
    for k, c in enumerate(ch):
        fr = acc / tot; acc += len(c)
        if ws: i = min(len(ws) - 1, int(round(fr * len(ws)))); st = ws[i]["s"] if k else s
        else: st = s + fr * (e - s)
        CAPS.append([st, c])
for k in range(len(CAPS)): CAPS[k].append(CAPS[k + 1][0] if k + 1 < len(CAPS) else 188.6)
KEY = {"kalori", "kalori.", "kalori,", "kalori", "serat", "craving.", "Herbalife.", "Tea", "Mix.", "nasi.", "nasi", "bertenaga.", "defisit"}
def cap_img(t):
    words = t.split(" "); f = fit(t, XB, 54, 860); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = d.textlength(t, font=f); im = Image.new("RGBA", (int(tw) + 100, 130), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 18, tw + 90, 118], 34, fill=(0, 0, 0, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 12, tw + 90, 112], 34, fill=(20, 14, 10, 225)); x = 50
    for w in words:
        hl = w in KEY or w.isupper() and len(w) > 2 or any(ch.isdigit() for ch in w)
        d.text((x, 62), w, font=f, fill=GOLD if hl else (255, 255, 255), anchor="lm"); x += d.textlength(w + " ", font=f)
    return im
CAPI = {}

# ---------- hook / kad ----------
NAMES = ["PROTEIN PUTIH", "SAYUR BATANG HIJAU", "LEMAK BAIK", "KAFEIN", "MEAL REPLACEMENT"]
CIR_S = [circ(f"img/{i + 1}.png", 120) for i in range(5)]; CIR_M = [circ(f"img/{i + 1}.png", 150, ring=GOLD) for i in range(5)]
H1 = stext("Mula diet esok?", F(PF, 96), (255, 255, 255)); H2 = stext("JANGAN SKIP", F(BLK, 124), GOLD)
H3 = stext("5 MAKANAN NI!", F(BLK, 112), (255, 255, 255)); H4 = pill("masukkan dalam senarai groceries", F(PFI, 42), ESP, CREAM, padx=34)
def food_card(k):
    nm = NAMES[k]; f = fit(nm, BLK, 60, 560); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(nm, font=f)
    w = int(tw) + 300; im = Image.new("RGBA", (w + 40, 230), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([110, 64, w + 20, 184], 60, fill=(0, 0, 0, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([110, 56, w + 20, 176], 60, fill=CREAM)
    d.rounded_rectangle([200, 70, 290, 162], 30, fill=GREEN); d.text((245, 116), f"#{k + 1}", font=F(BLK, 48), fill=(255, 255, 255), anchor="mm")
    d.text((310, 116), nm, font=f, fill=ESP, anchor="lm")
    im.alpha_composite(CIR_M[k], (0, 20)); return im
CARDS = [food_card(k) for k in range(5)]
T_F = [27.0, 50.96, 78.9, 118.76, 151.54, 174.8]
SAVE = pill("SAVE & SHARE video ni!", F(BLK, 46), ESP, GOLD, padx=40)
DMC = pill("Nak saya bantu? Komen “CANTIK”", F(BLK, 44), (255, 255, 255), RED, padx=40)
PEROSAK = stamp("PEROSAK DIET!", RED, 70)
def cta():
    im = Image.new("RGBA", (880, 330), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 30, 860, 316], 44, fill=(0, 0, 0, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 14, 860, 300], 44, fill=(255, 255, 255))
    d.text((440, 84), "Nak saya bantu kurus,", font=F(PF, 58), fill=ESP, anchor="mm"); d.text((440, 152), "cantik & sihat?", font=F(PF, 58), fill=ESP, anchor="mm")
    d.rounded_rectangle([200, 200, 680, 276], 38, fill=RED); d.text((440, 238), "Komen “CANTIK”", font=F(BLK, 42), fill=(255, 255, 255), anchor="mm"); return im
CTA = cta()
def info():   # info berat CH (klien) — fon kecil di atas kepala
    l1, l2 = "Saya pernah naik 9 kg", "Sekarang: 54 kg · 158 cm · 47 tahun"
    f1, f2 = F(BLK, 44), F(XB, 36); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = int(max(d.textlength(l1, font=f1), d.textlength(l2, font=f2))) + 80
    im = Image.new("RGBA", (w + 30, 160), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 20, w + 15, 150], 34, fill=(0, 0, 0, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([15, 12, w + 15, 142], 34, fill=(20, 14, 10, 225), outline=GOLD, width=3)
    d.text((15 + w / 2, 52), l1, font=f1, fill=GOLD, anchor="mm"); d.text((15 + w / 2, 106), l2, font=f2, fill=(255, 255, 255), anchor="mm"); return im
INFO = info(); T_IN, T_OUT = 10.96, 15.9 + 3.0
# scrim bawah supaya teks jelas
yy = np.arange(H, dtype=np.float32); al = np.clip((yy - 1050) / 250, 0, 1) * 0.55 * np.clip((1750 - yy) / 200, 0, 1) ** 0.3
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat((al * 255).astype(np.uint8)[:, None], W, 1)]), "RGBA")
HOLD = 2.5
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", IN, "-vf", "scale=1080:1920:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.12:brightness=0.02", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
N = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", IN], capture_output=True, text=True).stdout.strip())
NT = N + int(HOLD * FPS); TOTAL = NT / FPS; last = None
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", IN,
    "-filter_complex", f"[1:a]aresample=48000,apad,atrim=0:{TOTAL:.3f},afade=t=out:st={TOTAL - 1:.2f}:d=1[a]", "-map", "0:v", "-map", "[a]",
    "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for fi in range(NT):
    t = fi / FPS
    b = dec.stdout.read(W * H * 3) if fi < N else b""
    if len(b) == W * H * 3: last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    img = Image.fromarray(last).convert("RGBA"); img.alpha_composite(SCRIM)
    TH = 6.9
    if t < TH + 0.35:   # HOOK — penuh pada frame 0 (thumbnail)
        o = 1 - ease((t - TH) / 0.35)
        for k in range(5): paste(img, CIR_S[k], CX + (k - 2) * 160, 300 + 8 * math.sin(t * 2.5 + k), o)
        paste(img, H1, CX, 1175, o); paste(img, H2, CX, 1300, o, 1 + 0.02 * math.sin(t * 4)); paste(img, H3, CX, 1415, o); paste(img, H4, CX, 1520, o)
    else:
        for k in range(5):   # kad makanan aktif
            if T_F[k] <= t < T_F[k + 1] + 0.3:
                q = (t - T_F[k]) / 0.45; a = ease(q) * (1 - ease((t - T_F[k + 1]) / 0.3)); paste(img, CARDS[k], CX, 1175, a, back(q))
        if T_IN <= t < T_OUT + 0.3: q = (t - T_IN) / 0.4; paste(img, INFO, CX, 300, ease(q) * (1 - ease((t - T_OUT) / 0.3)), back(q))
        if 21.2 <= t < 26.6: q = (t - 21.2) / 0.4; paste(img, SAVE, CX, 1180, ease(q) * (1 - ease((t - 26.3) / 0.3)), back(q))
        if 9.2 <= t < 10.9: q = (t - 9.2) / 0.4; paste(img, DMC, CX, 1180, ease(q) * (1 - ease((t - 10.6) / 0.3)), back(q))
        if t < 188.6:
            for st, c, en in CAPS:
                if st <= t < en:
                    CAPI.setdefault(c, cap_img(c)); paste(img, CAPI[c], CX, 1330, ease((t - st) / 0.12)); break
        else:
            q = (t - 188.6) / 0.45; paste(img, CTA, CX, 1300, ease(q), back(q))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", OUT, TOTAL)
