"""Skit "jiran dah kurus" — ayat CH dalam belon fikiran (font tulisan tangan Caveat) di atas kepala, cip pilihan
Bariatric / Mounjaro / Herbalife, zoom in/out & snap-zoom, bunyi lagu asal. Tajuk nampak dari frame pertama.
Guna: python3 belon-fikiran-jiran-kurus.py in.mov face.json out.mp4"""
import json, sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, FACE, OUT = sys.argv[1:4]
W, H, FPS = 1080, 1920, 30
CAV = "/root/.fonts/Caveat_wght_700_.woff2"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s)
INK, PINK, RED, PURP, BLUE = (40, 30, 30), (236, 64, 122), (220, 40, 50), (126, 70, 200), (30, 110, 200)
YEL, MINT, ROSE = (255, 214, 10), (90, 225, 170), (255, 150, 190)
CX = (W - 60) / 2
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.7; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2

DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)
fc = [r for r in json.load(open(FACE)) if r[1] and r[2] < 1100]          # buang kesan palsu pada badan
ft = np.array([r[0] for r in fc]); k = np.ones(9) / 9
sm = lambda a: np.convolve(np.pad(np.array(a, float), 4, "edge"), k, "valid")
fx, ftop, fbot = sm([r[1] for r in fc]), sm([r[2] for r in fc]), sm([r[3] for r in fc])
face = lambda t: (float(np.interp(t, ft, fx)), float(np.interp(t, ft, ftop)), float(np.interp(t, ft, fbot)))

# ---- babak: (mula, tamat, baris belon [(teks, warna, besar?)], emoji, zoom)
SC = [
 (0.0, 2.6, [[("Tak sengaja nampak", INK, 0)], [("jiran", PINK, 1), ("depan rumah…", INK, 0)]], "👀", "none"),
 (2.6, 4.6, [[("Eh… dia dah", INK, 0)], [("KURUS?!", RED, 1)]], "😳", "snap"),
 (4.6, 7.0, [[("Biasanya dia ni", INK, 0), ("besar…", PURP, 1)], [("macam mana boleh", INK, 0), ("kurus?", PINK, 1)]], "🤔", "in"),
 (7.0, 10.3, [[("Mesti ni…", INK, 1)]], "🧐", "in"),
 (10.3, 11.9, [[("3 ni je la", INK, 0), ("yang boleh!", RED, 1)]], "☝️", "snap"),
 (11.9, 13.6, [[("Nak tanya… takut nampak", INK, 0)], [("sangat nak", INK, 0), ("menyibuk", PURP, 1)]], "🙈", "in"),
 (13.6, DUR, [[("Tapi teringin juga", INK, 0)], [("nak tahu!", PINK, 1)]], "😅", "out"),
]
CHIPS = [(7.55, "Bariatric?", YEL), (8.45, "Cucuk Mounjaro?", MINT), (9.35, "Makan Herbalife?", ROSE)]

def emoji(e, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 10), e, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)

def cloud(lines, emo):
    """awan fikiran putih + teks tulisan tangan"""
    fs = [F(CAV, 92), F(CAV, 118)]
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while True:
        rows = []
        for ln in lines:
            ws = [d.textlength(tx, font=fs[b]) for tx, _, b in ln]; rows.append((ln, ws, sum(ws) + 22 * (len(ws) - 1)))
        if max(r[2] for r in rows) <= 700: break
        fs = [F(CAV, fs[0].size - 4), F(CAV, fs[1].size - 4)]
    rh = [max(fs[b].size for _, _, b in ln) * 1.02 for ln in lines]
    tw = max(r[2] for r in rows); th = sum(rh); bw, bh = tw + 150, th + 110
    pad = 70; im = Image.new("RGBA", (int(bw + pad * 2), int(bh + pad * 2)), (0, 0, 0, 0))
    # bentuk awan: segi empat + bulatan sepanjang tepi
    def shape(dd, grow, col):
        x0, y0, x1, y1 = pad - grow, pad - grow, pad + bw + grow, pad + bh + grow
        dd.rounded_rectangle([x0 + 30, y0 + 30, x1 - 30, y1 - 30], 60, fill=col)
        n = max(5, int((x1 - x0) / 110)); r = 62 + grow
        for i in range(n + 1):
            cx = x0 + 40 + (x1 - x0 - 80) * i / n
            for cy in (y0 + 42, y1 - 42): dd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        m = max(2, int((y1 - y0) / 120))
        for j in range(m + 1):
            cy = y0 + 50 + (y1 - y0 - 100) * j / m
            for cx in (x0 + 42, x1 - 42): dd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); shape(ImageDraw.Draw(sh), 0, (0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), (0, 10))
    shape(ImageDraw.Draw(im), 5, (70, 60, 60, 255)); shape(ImageDraw.Draw(im), 0, (255, 255, 255, 255))
    dd = ImageDraw.Draw(im); y = pad + 55
    for (ln, ws, w), h in zip(rows, rh):
        x = pad + (bw - w) / 2
        for (tx, col, b), wd in zip(ln, ws):
            dd.text((x, y + h * 0.82), tx, font=fs[b], fill=col, anchor="ls"); x += wd + 22
        y += h
    if emo:
        e = emoji(emo, 120).rotate(-12, resample=Image.BICUBIC, expand=True)
        big = Image.new("RGBA", (im.width + 60, im.height + 40), (0, 0, 0, 0)); big.alpha_composite(im, (0, 40))
        big.alpha_composite(e, (big.width - e.width - 10, 0)); im = big
    return im

def chip(txt, col):
    f = F(BLK, 58); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(txt, font=f); w, h = int(tw) + 150, 104
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 30, w + 20, h + 30], 52, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    dd = ImageDraw.Draw(im); dd.rounded_rectangle([20, 20, w + 20, h + 20], 52, fill=col, outline=INK, width=5)
    dd.rounded_rectangle([46, 44, 100, 98], 10, fill=(255, 255, 255), outline=INK, width=4)   # kotak semak
    dd.text((120, 20 + h / 2), txt, font=f, fill=INK, anchor="lm"); return im

CLOUD = [cloud(s[2], s[3]) for s in SC]
CLOUD = [c.resize((int(c.width * 0.74), int(c.height * 0.74)), Image.LANCZOS) for c in CLOUD]   # klien: kecilkan sikit
CHIP = [chip(c[1], c[2]).resize((int(chip(c[1], c[2]).width * 0.8), int(chip(c[1], c[2]).height * 0.8)), Image.LANCZOS) for c in CHIPS]
def cta_small():
    f1, f2 = F(BLK, 38), F(BLK, 38); t1, t2 = "Nak kurus dengan Herbalife?", "DM saya yea"
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w1, w2 = d.textlength(t1, font=f1), d.textlength(t2, font=f2)
    w = int(w1 + w2 + 110); h = 84; im = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 22, w + 15, h + 22], 42, fill=(0, 0, 0, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    dd = ImageDraw.Draw(im); dd.rounded_rectangle([15, 15, w + 15, h + 15], 42, fill=(30, 22, 22, 235))
    dd.text((45, 15 + h / 2), t1, font=f1, fill=(255, 255, 255), anchor="lm")
    x2 = 45 + w1 + 20; dd.rounded_rectangle([x2 - 4, 27, x2 + w2 + 34, h + 3], 30, fill=YEL); dd.text((x2 + 15, 15 + h / 2), t2, font=f2, fill=INK, anchor="lm")
    return im
CTA = cta_small(); CTA = CTA.resize((min(CTA.width, 880), int(CTA.height * min(CTA.width, 880) / CTA.width)), Image.LANCZOS)

TICK = Image.new("RGBA", (80, 80), (0, 0, 0, 0)); ImageDraw.Draw(TICK).line([(10, 42), (32, 64), (72, 10)], fill=(30, 150, 70), width=12, joint="curve")

def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

def zoom_at(t):
    for i, (a, b, _, _, mode) in enumerate(SC):
        if a <= t < b:
            q = t - a
            if mode == "snap": z = 1.0 + 0.32 * (q / 0.15 if q < 0.15 else 1 - 0.55 * ease((q - 0.15) / 0.8))
            elif mode == "in": z = 1.05 + 0.15 * ease(q / (b - a))
            elif mode == "out": z = 1.35 - 0.35 * ease(q / 1.0)
            else: z = 1.0
            if i == 4: z = max(z, 1.0)
            return z
    return 1.0

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"fps={FPS},scale={W}:{H},hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.12:brightness=0.02",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", SRC, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; n += 1
    fr = Image.frombytes("RGB", (W, H), raw); z = zoom_at(t); fxx, ftp, fbt = face(t); fyy = (ftp + fbt) / 2
    if z > 1.001:
        x0 = fxx * (1 - 1 / z); y0 = fyy * (1 - 1 / z)
        fr = fr.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + W / z, y0 + H / z))
        sx, stp = (fxx - x0) * z, (ftp - y0) * z
    else: sx, stp = fxx, ftp
    stp -= 0.45 * (fbt - ftp) * z + 30                            # atas tudung, bukan dahi
    img = fr.convert("RGBA")
    for i, (a, b, _, _, _) in enumerate(SC):
        if not (a <= t < b): continue
        cl = CLOUD[i]; le = t - a; o = ease((b - t) / 0.15) if i < len(SC) - 1 else 1
        if i == 0 and t < 0.01: le = 1.0                          # frame 0: tajuk penuh (thumbnail WhatsApp)
        bob = 6 * math.sin(t * 3.2)
        cy = min(300 + cl.height / 2, stp - 150 - cl.height / 2 + 40) + bob
        cy = max(cy, 205 + cl.height / 2) if cl.height < 520 else 205 + cl.height / 2
        cx = CX
        bot = cy + cl.height / 2 - 40
        # bulatan kecil fikiran dari kepala ke awan
        for j, (rr, f) in enumerate([(11, 0.25), (17, 0.55), (23, 0.85)]):
            q = (le - j * 0.06) / 0.2 if i else 1
            if q <= 0: continue
            px = sx + 90 + (cx - sx - 90) * f * 0.5; py = stp + (bot - stp) * f
            if py > stp - 10: continue
            dot = Image.new("RGBA", (rr * 2 + 14, rr * 2 + 14), (0, 0, 0, 0)); ddd = ImageDraw.Draw(dot)
            ddd.ellipse([2, 2, rr * 2 + 10, rr * 2 + 10], fill=(70, 60, 60)); ddd.ellipse([6, 6, rr * 2 + 6, rr * 2 + 6], fill=(255, 255, 255))
            paste(img, dot, px, py + bob, min(1, q) * o, back(q))
        p = (le - 0.12) / 0.4 if i else 1
        if p > 0: paste(img, cl, cx, cy, min(1, ease(p * 2)) * o, back(p) * (0.97 + 0.03 * math.sin(t * 2)))
    # cip pilihan (bawah muka)
    if 7.0 <= t < 11.9:
        oc = ease((11.9 - t) / 0.2)
        for j, ((ts, _, _), c) in enumerate(zip(CHIPS, CHIP)):
            le = t - ts
            if le < 0: continue
            y = max(fbt_s := (fbt - (fyy * (1 - 1 / z))) * z if z > 1.001 else fbt, 0)
            base_y = 1185 + j * 98
            wig = 4 * math.sin(t * 14) if (j == 2 and t > 10.3) else (-3 + 3 * j)
            sc = back(le / 0.35) * (1.08 if (j == 2 and t > 10.3) else 1)
            paste(img, c, CX, base_y, min(1, ease(le / 0.12)) * oc, sc, rot=wig)
            if j == 2 and t > 10.5: paste(img, TICK, CX - c.width / 2 + 64, base_y - 10, oc, back((t - 10.5) / 0.3) * 1.1)   # tick Herbalife sahaja
    if t >= 2.0:                                                   # CTA kecil dari saat ke-2 hingga habis
        q = (t - 2.0) / 0.4; paste(img, CTA, CX, 1465, min(1, ease(q * 1.5)), back(q) * (1 + 0.02 * math.sin(t * 5)))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(DUR, 1), "s")
