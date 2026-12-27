"""Kebaikan bersenam — gaya scrapbook (ikut gambar contoh klien): tulisan putih besar Inter Display Black, label pink "[ ... ]" senget, stiker bintang kertas koyak, polaroid, kad gaya post IG (titik merah/kuning/hijau, tajuk sorotan pink, ikon suka/komen/hantar) yang IKUT PINGGUL untuk tutup punggung (jejak MODNet, klien: "try cover punggung saya"). 2 klip (IMG_7281, IMG_7276), transition flash + punch-zoom, muzik rancak bebas lesen, gred cerah."""
import json, math, random, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS, OUT = 1080, 1920, 30, "reel-kebaikan-bersenam-scrapbook.mp4"
ID = "/usr/share/fonts/opentype/inter/"; F = lambda n, s: ImageFont.truetype(ID + n, s); CX = (W - 60) / 2
BLK, BOLD, SEMI, REG, LIGHT = "InterDisplay-Black.otf", "InterDisplay-Bold.otf", "Inter-SemiBold.otf", "Inter-Regular.otf", "InterDisplay-Light.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
PINK, PINKT, WINE, CREAM, INK = (247, 205, 220), (150, 45, 85), (140, 40, 75), (236, 228, 210), (25, 20, 20)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.7; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def shadowed(im, r=10, off=8, al=150):
    out = Image.new("RGBA", (im.width + 60, im.height + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    a = im.getchannel("A").point(lambda v: int(v * al / 255)); blk = Image.new("RGBA", im.size, (0, 0, 0, 255)); blk.putalpha(a)
    sh.alpha_composite(blk, (30, 30 + off)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(r))); out.alpha_composite(im, (30, 30)); return out
def big(t, size):   # tulisan putih besar, rapat
    f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=f)
    im = Image.new("RGBA", (r - l + 20, b - tp + 20), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10 - l, 10 - tp), t, font=f, fill=(255, 255, 255)); return shadowed(im, 14, 6, 140)
def tag(t, size=54, rot=5):   # label pink "[ ... ]"
    f = F(LIGHT, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f)
    im = Image.new("RGBA", (int(tw) + 40, int(size * 1.45)), PINK + (255,)); ImageDraw.Draw(im).text((20, im.height / 2), t, font=f, fill=PINKT, anchor="lm")
    return shadowed(im.rotate(rot, resample=Image.BICUBIC, expand=True), 6, 4, 90)
def star(sz, seed):   # stiker bintang kertas koyak, conteng hitam
    rnd = random.Random(seed); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = sz / 2
    pts = [(c + (0.47 + rnd.uniform(-0.07, 0.03)) * sz * math.cos(a), c + (0.47 + rnd.uniform(-0.07, 0.03)) * sz * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 23)[:-1]]
    d.polygon(pts, fill=CREAM)
    for k in range(3):
        sp = [(c + (0.36 if i % 2 == 0 else 0.15) * sz * math.cos(-math.pi / 2 + i * math.pi / 5) + rnd.uniform(-6, 6), c + (0.36 if i % 2 == 0 else 0.15) * sz * math.sin(-math.pi / 2 + i * math.pi / 5) + rnd.uniform(-6, 6)) for i in range(10)]
        d.line(sp + [sp[0]], fill=INK, width=max(5, sz // 22), joint="curve")
    return shadowed(im.rotate(rnd.uniform(-20, 20), resample=Image.BICUBIC, expand=True), 6, 5, 120)
def polaroid(img, w, rot):
    s = min(img.size); p = img.crop(((img.width - s) // 2, (img.height - s) // 4, (img.width + s) // 2, (img.height - s) // 4 + int(s * 1.25))).resize((w, int(w * 1.25)), Image.LANCZOS)
    im = Image.new("RGBA", (w + 16, p.height + 16), (255, 255, 255, 255)); im.paste(p, (8, 8)); return shadowed(im.rotate(rot, resample=Image.BICUBIC, expand=True), 10, 6, 130)
def icons(d, x, y, col=(60, 60, 60)):
    # hati
    d.ellipse([x, y, x + 22, y + 22], outline=col, width=3); d.ellipse([x + 18, y, x + 40, y + 22], outline=col, width=3)
    d.polygon([(x + 1, y + 14), (x + 20, y + 38), (x + 39, y + 14)], fill=(255, 255, 255)); d.line([(x + 2, y + 15), (x + 20, y + 37), (x + 38, y + 15)], fill=col, width=3)
    # komen
    d.ellipse([x + 62, y, x + 100, y + 36], outline=col, width=3); d.line([(x + 66, y + 30), (x + 62, y + 40)], fill=col, width=3)
    # hantar
    d.polygon([(x + 122, y + 2), (x + 160, y + 2), (x + 141, y + 40)], outline=col); d.line([(x + 122, y + 2), (x + 160, y + 2), (x + 141, y + 40), (x + 136, y + 16), (x + 122, y + 2)], fill=col, width=3)
def card(title, body, w=420):   # kad gaya post IG (penutup punggung)
    fT = F("Inter-Bold.otf", 40); fB = F(REG, 28); d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while d0.textlength(title, font=fT) > w - 80: fT = F("Inter-Bold.otf", fT.size - 2)
    lines, cur = [], ""
    for wd in body.split():
        if d0.textlength((cur + " " + wd).strip(), font=fB) > w - 70: lines.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    lines.append(cur); h = 150 + 38 * len(lines) + 80
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=(255, 255, 255))
    for i, c in enumerate([(240, 90, 80), (245, 190, 60), (90, 190, 90)]): d.ellipse([28 + i * 26, 24, 44 + i * 26, 40], fill=c)
    tw = d.textlength(title, font=fT); d.rectangle([34, 66, 46 + tw, 118], fill=(250, 228, 236))
    d.rectangle([30, 62, 34, 122], fill=WINE); d.ellipse([27, 58, 37, 68], fill=WINE); d.rectangle([48 + tw, 62, 52 + tw, 122], fill=WINE); d.ellipse([45 + tw, 116, 55 + tw, 126], fill=WINE)
    d.text((42, 92), title, font=fT, fill=(60, 50, 55), anchor="lm")
    for i, ln in enumerate(lines): d.text((36, 145 + 38 * i), ln, font=fB, fill=(80, 80, 80))
    yl = 150 + 38 * len(lines); d.line([(30, yl), (w - 30, yl)], fill=(225, 225, 225), width=2); icons(d, 34, yl + 20)
    return shadowed(im, 14, 8, 150)

# ---------- aset ----------
HANDLE = big("@haslina.nasir", 40)
STARS = [star(170, 1), star(140, 2), star(120, 3), star(110, 4), star(95, 5)]
T1, T2 = big("kebaikan", 160), big("bersenam!", 160)
TG1, TG2 = tag("[ selain kurus ]", 58, 6), tag("[ & sihat! ]", 58, 5)
BEN = [("bertenaga", "[ kebaikan #1 ]", "Badan bertenaga", "Senaman buat badan rasa lebih segar & aktif sepanjang hari."),
       ("tidur lena", "[ kebaikan #2 ]", "Tidur lebih lena", "Bila badan aktif, malam tidur pun lebih lena."),
       ("happy!", "[ kebaikan #3 ]", "Mood lebih baik", "Lepas bersenam rasa lebih tenang & happy. Stres pun kurang."),
       ("kuat & tegap", "[ kebaikan #4 ]", "Kuat & tegap", "Otot makin kuat, badan nampak lebih tegap."),
       ("yakin diri", "[ kebaikan #5 ]", "Lebih yakin", "Bila badan rasa sihat, keyakinan diri pun naik!")]
BIG = [big(b[0], 150) for b in BEN]; BIG = [b if b.width < 880 else b.resize((880, int(b.height * 880 / b.width)), Image.LANCZOS) for b in BIG]
BTAG = [tag(b[1], 52, 4 if i % 2 else -4) for i, b in enumerate(BEN)]
CARD0 = card("Hai, saya CH!", "Ni 5 kebaikan bersenam yang badan anda dapat, selain kurus.")
BCARD = [card(b[2], b[3]) for b in BEN]
S1, S2 = big("kurus?", 150), big("jaga makan.", 120); STAG = tag("[ senaman tu BONUS! ]", 56, -5)
CARDE = card("Nak saya bantu?", "Kurus, cantik & sihat? DM \u201cCANTIK\u201d sekarang!")

# ---------- klip + jejak pinggul ----------
TR = json.load(open("track.json"))
CLIPS = [("a.mov", 0.3, 15.0, 640, "a"), ("b.mov", 0.2, 8.0, 610, "b")]
def hips(key, off, lt):
    arr = TR[key]; n = len(arr)
    ys = np.array([a[0] + off if a else np.nan for a in arr]); xs = np.array([a[2] - 35 if a else np.nan for a in arr])
    for v in (ys, xs):
        ok = ~np.isnan(v); v[~ok] = np.interp(np.where(~ok)[0], np.where(ok)[0], v[ok])
    k = np.ones(7) / 7; ys = np.convolve(np.pad(ys, 3, mode="edge"), k, "valid"); xs = np.convolve(np.pad(xs, 3, mode="edge"), k, "valid")
    i = lt * 10; i0 = int(min(max(i, 0), n - 1)); i1 = min(i0 + 1, n - 1); f = i - i0
    return xs[i0] * (1 - f) + xs[i1] * f, ys[i0] * (1 - f) + ys[i1] * f
VF = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,bilateral=sigmaS=5:sigmaR=0.06,eq=contrast=1.04:saturation=1.25:brightness=0.05:gamma=1.08,colorbalance=rs=0.03:rm=0.04:bm=-0.02,unsharp=5:5:0.4"
def frames(path, ss, dur):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", path, "-t", f"{dur:.3f}", "-vf", VF, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
# polaroid dari klip b
pb = subprocess.run(["ffmpeg", "-v", "error", "-ss", "6.6", "-i", "b.mov", "-frames:v", "1", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,crop=520:650:190:700", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
POL = polaroid(Image.frombytes("RGB", (520, 650), pb), 220, -6)
def zoom(im, z, dx=0):
    if z <= 1.001 and not dx: return im
    cw, ch = W / z, H / z; x0 = (W - cw) / 2 + dx; y0 = (H - ch) / 2
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)
TOTAL = 15.0 + 8.0 + 3.0; T_BEN = 3.6; BL = 3.4   # babak kebaikan 3.6–20.6
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "music_rancak.wav",
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0; last = None; lastcard = None
CH_MAX = max(c.height for c in [CARD0, CARDE] + BCARD)
def overlay(img, t, hx, hy):
    global lastcard
    wob = math.sin(t * 2.2)
    paste(img, HANDLE, CX, 330, 1)
    if t < T_BEN:   # COVER — penuh frame 0
        o = 1 - ease((t - T_BEN + 0.3) / 0.3)
        paste(img, STARS[0], 250, 470, o, 1, 6 * wob); paste(img, STARS[1], 370, 400, o); paste(img, STARS[2], 840, 860, o)
        paste(img, POL, 790, 560, o); paste(img, T1, CX - 40, 690, o); paste(img, T2, CX, 860, o, 1 + 0.015 * wob)
        paste(img, TG1, 300, 560, o); paste(img, TG2, 640, 990, o)
        crd = CARD0
    elif t < T_BEN + 5 * BL:
        k = int((t - T_BEN) // BL); lt = t - T_BEN - k * BL; o = 1 - ease((lt - BL + 0.25) / 0.25)
        q = lt / 0.4; paste(img, BTAG[k], CX - 120 + 60 * (k % 2), 560, o * ease(q), back(q))
        q = (lt - 0.15) / 0.45; paste(img, BIG[k], CX, 700, o * ease(q), back(q) * (1 + 0.012 * wob))
        paste(img, STARS[3 + k % 2], 160 if k % 2 else 880, 450, o * ease(q), 1, 8 * wob)
        crd = BCARD[k]
    else:
        lt = t - T_BEN - 5 * BL
        q = lt / 0.4; paste(img, S1, CX - 60, 560, ease(q), back(q)); q = (lt - 0.4) / 0.4; paste(img, S2, CX, 720, ease(q), back(q))
        q = (lt - 0.9) / 0.4; paste(img, STAG, CX + 40, 860, ease(q), back(q) * (1 + 0.02 * wob)); paste(img, STARS[0], 870, 470, ease(q), 0.8, 6 * wob)
        crd = CARDE if lt > 2.2 else BCARD[4]
    paste(img, crd, hx, hy, 1, 1, 3 * math.sin(t * 1.3)); paste(img, STARS[4], hx + 200, hy + crd.height / 2 - 60, 1, 0.8, 10 * wob)
for ci, (path, ss, dur, off, key) in enumerate(CLIPS):
    for fr in frames(path, ss, dur + 0.1):
        t = n / FPS; lt = t - (0 if ci == 0 else 15.0)
        if lt >= dur - 1e-6: break
        img = Image.fromarray(fr); z = 1.03
        if ci == 1 and lt < 0.35: q = lt / 0.35; img = zoom(img, z + 0.2 * (1 - ease(q)), 50 * (1 - ease(q))).filter(ImageFilter.GaussianBlur(7 * (1 - ease(q))))
        elif ci == 0 and lt > dur - 0.2: q = (lt - dur + 0.2) / 0.2; img = zoom(img, z + 0.12 * q).filter(ImageFilter.GaussianBlur(6 * q))
        else: img = zoom(img, z)
        img = img.convert("RGBA")
        if ci == 1 and lt < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - lt / 0.12)))))
        hx, hy = hips(key, off, lt); 
        if key == "b": hy -= 120 * ease((lt - 4.9) / 0.6)   # klien: babak akhir naikkan sikit ke atas punggung
        hx = CX + (hx - W / 2) * 1.03; hy = H / 2 + (hy - H / 2) * 1.03
        hy = min(hy, 1555 - CH_MAX / 2)   # klien: babak zoom (klip dekat) naikkan, jangan tercover kapsyen TikTok bawah
        last = (img.copy(), hx, hy); overlay(img, t, hx, hy); enc.stdin.write(img.convert("RGB").tobytes()); n += 1
# penutup: kabur frame terakhir + kad CTA
base = last[0].filter(ImageFilter.GaussianBlur(18)); base.alpha_composite(Image.new("RGBA", (W, H), (30, 20, 25, 90)))
CTA_BIG = big("DM \u201cCANTIK\u201d", 130)
while n < TOTAL * FPS:
    t = n / FPS; lt = t - 23.0; img = base.copy(); wob = math.sin(t * 2.2); paste(img, HANDLE, CX, 330, 1)
    q = lt / 0.4; paste(img, tag("[ nak saya bantu kurus, cantik & sihat? ]", 44, -4), CX, 760, ease(q), back(q))
    q = (lt - 0.25) / 0.45; paste(img, CTA_BIG, CX, 900, ease(q), back(q) * (1 + 0.015 * wob))
    for s, x, y in [(STARS[0], 220, 600), (STARS[2], 860, 1040), (STARS[3], 190, 1080)]: paste(img, s, x, y, ease(q), 1, 8 * wob)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("done", OUT, n / FPS)
