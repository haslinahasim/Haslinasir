"""Malay translated captions for an English trending sound + CTA."""
import subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SRC, OUT = 1080, 1920, 30, "in.mov", "reel-nampak-30-atau-40-dramatik.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK = (255, 255, 255), (255, 214, 120), (255, 160, 190)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
CX = (W - 60) / 2

# (start, end, malay text with *accent*)
CAPS = [(0.0, 2.35, "Saya nampak macam *30*?"),
        (2.4, 4.1, "Atau lebih macam *40*?"),
        (4.15, 5.8, "*Jangan jawab!*"),
        (5.9, 8.6, "Orang kata pakai *sunscreen* dalam rumah,"),
        (8.65, 10.95, "jangan tidur *mengiring*,"),
        (11.0, 13.3, "senyum tapi *jangan lebar sangat*,"),
        (13.34, 14.45, "minum *banyak air*,"),
        (14.48, 16.35, "tak nak gula, roti, *pasta*…"),
        (16.38, 17.15, "*Apa?!*"),
        (17.18, 19.55, "Hidup sampai 150 tanpa pasta, *buat apa?*"),
        (19.64, 21.2, "Semua orang *Botox* umur 28,"),
        (21.24, 24.3, "patut mula sekarang atau *dah terlambat?*"),
        (24.36, 26.8, "Saya nampak macam *30*?"),
        (26.84, 28.8, "Atau lebih macam *40*?"),
        (28.86, 31.0, "Makin tua, makin *cantik* kan?")]

def cap_img(s):
    parts = [(w.strip("*"), w.startswith("*") or w.endswith("*") or "*" in w) for w in re.findall(r"\*[^*]+\*|\S+", s)]
    # split accent groups into words but keep their flag
    words = []
    for t, a in parts:
        for w in t.split():
            if words and all(ch in ".,!?&" for ch in w) and w != "&": words[-1] = (words[-1][0] + w, words[-1][1])
            else: words.append((w, a))
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); fw, fa = F(BLK, 58), F(PFI, 64); sp = 15; maxw = 800
    lines, cur, cw = [], [], 0
    for w, a in words:
        ww = d.textlength(w, font=fa if a else fw)
        if cur and cw + sp + ww > maxw: lines.append((cur, cw)); cur, cw = [], 0
        cur.append((w, a, ww)); cw += (sp if cw else 0) + ww
    lines.append((cur, cw))
    lh = 80; h = lh * len(lines) + 50; bw = max(c for _, c in lines) + 70
    im = Image.new("RGBA", (W, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([(W - bw) / 2, 10, (W + bw) / 2, h + 10], 30, fill=(15, 10, 14, 175))
    for i, (ln, w_) in enumerate(lines):
        x = (W - w_) / 2; y = 10 + 25 + i * lh + 58
        for w, a, ww in ln:
            d.text((x, y), w, font=fa if a else fw, fill=GOLD if a else WHITE, anchor="ls"); x += ww + sp
    return im
CIMG = [(a, b, cap_img(s)) for a, b, s in CAPS]
DRAMA = {2: ("JANGAN JAWAB!", (255, 255, 255)), 8: ("APA?!", (255, 214, 120)), 11: ("DAH TERLAMBAT?", (255, 214, 120)), 14: ("MAKIN CANTIK!", (255, 160, 190))}
def big(t, col):
    f = F(BLK, 150); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while d.textlength(t, font=f) > 860: f = F(BLK, f.size - 4)
    l, tp, r, b = d.textbbox((0, 0), t, font=f, stroke_width=10); im = Image.new("RGBA", (r - l + 80, b - tp + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((40 - l, 48 - tp), t, font=f, fill=(0, 0, 0, 220), stroke_width=12, stroke_fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).text((40 - l, 40 - tp), t, font=f, fill=col, stroke_width=8, stroke_fill=(0, 0, 0)); return im
BIG = {k: big(*v) for k, v in DRAMA.items()}
DRAMA_AT = {2: 4.15, 8: 16.38, 11: 23.4, 14: 29.6}
import math, random
random.seed(3)
AX, AY = 540, 650        # zoom anchor on the face
def scat(word, ang):
    f = F(BLK, 92); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), word, font=f, stroke_width=8)
    w, h = r - l + 80, b - tp + 110; im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((40 - l, 76 - tp), word, font=f, fill=(0, 0, 0, 220), stroke_width=10, stroke_fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); dd = ImageDraw.Draw(im)
    dd.text((w / 2, 30), "tak nak", font=F(PFI, 46), fill=GOLD, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    dd.text((40 - l, 70 - tp), word, font=f, fill=WHITE, stroke_width=7, stroke_fill=(0, 0, 0))
    y0 = 70 + (b - tp) / 2 + 4; dd.line([(28, y0 + 14), (w - 28, y0 - 14)], fill=(0, 0, 0), width=20); dd.line([(28, y0 + 14), (w - 28, y0 - 14)], fill=(230, 30, 40), width=12)
    return im.rotate(ang, resample=Image.BICUBIC, expand=True)
SCAT_A, SCAT_B = 14.48, 16.35
SCAT = [(14.48, scat("GULA", 8), 780, 520), (15.02, scat("ROTI", -7), 215, 800), (15.66, scat("PASTA", 6), 770, 1060)]
def zoom_at(t):
    k = next((i for i, (a, b, _) in enumerate(CIMG) if a <= t < b), None)
    if k is None: return 1.0 + 0.03 * min(max(t - 31.0, 0) / 4, 1), 0, 0
    a, b, _ = CIMG[k]; lt = t - a
    if k in DRAMA and t >= DRAMA_AT[k]:
        lt = t - DRAMA_AT[k]
        z = 1.0 + 0.30 * ease(lt / 0.18); sh = 9 * max(0, 1 - lt / 0.6)
        return z, sh * math.sin(lt * 70), sh * math.cos(lt * 55)
    z = 1.0 + 0.05 * min(lt / max(b - a, 0.1), 1) + 0.10 * max(0, 1 - lt / 0.3) ** 2   # punch-in on the beat + slow push
    return z, 0, 0
def apply_zoom(fr, z, dx, dy):
    if z <= 1.001 and not dx: return fr
    cw, ch = W / z, H / z; x0 = min(max(AX - cw * AX / W + dx, 0), W - cw); y0 = min(max(AY - ch * AY / H + dy, 0), H - ch)
    return fr.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)

def cta():
    im = Image.new("RGBA", (W, 310), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 8, W - 170, 300], 40, fill=(30, 14, 22, 215), outline=GOLD + (170,), width=3)
    d.text((CX, 62), "Nak nampak muda & sihat?", font=F(PF, 52), fill=WHITE, anchor="mm")
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((CX, 145), "kurus, cantik & sihat", font=F(GV, 80), fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 145), "kurus, cantik & sihat", font=F(GV, 80), fill=PINK, anchor="mm")
    d.rounded_rectangle([CX - 210, 210, CX + 210, 278], 34, fill=(225, 30, 40))
    d.text((CX, 245), "DM “CANTIK”", font=F(BLK, 42), fill=WHITE, anchor="mm")
    return im
CTA, CTA_AT = cta(), 31.0

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"fps={FPS},scale={W}:{H}:flags=lanczos,hqdn3d=1.5:1.5:4:4,unsharp=5:5:0.8,eq=contrast=1.05:saturation=1.06:brightness=0.02",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", SRC, "-map", "0:v", "-map", "1:a?", "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; fr = Image.frombytes("RGB", (W, H), raw)
    z, dx, dy = zoom_at(t); img = apply_zoom(fr, z, dx, dy).convert("RGBA")
    for k, (a, b, im) in enumerate(CIMG):
        if a <= t < b:
            lt = t - a
            if k in DRAMA and t >= DRAMA_AT[k]:
                lt = t - DRAMA_AT[k]
                if lt < 0.08: img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.55 * (1 - lt / 0.08))
                q = ease(lt / 0.2); paste(img, BIG[k], CX, 1230, q, 1.4 - 0.4 * q)
            elif SCAT_A <= t < SCAT_B:
                for st, si, sx, sy in SCAT:
                    if t >= st:
                        q = ease((t - st) / 0.18); paste(img, si, sx, sy, min(1, q * 1.5), 1.5 - 0.5 * q)
            else:
                p = ease(lt / 0.15); paste(img, im, CX, 1250, p, 0.96 + 0.04 * p)
            break
    if t >= CTA_AT:
        p = ease((t - CTA_AT) / 0.6); paste(img, CTA, W / 2, 1200 + 30 * (1 - p), p, 0.95 + 0.05 * p)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("frames", n, "->", OUT)
