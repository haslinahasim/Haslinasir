"""Lip-sync lagu "jangan tambah-tambah" — fun: ayat klien besar warna-warni (pink/kuning/mint + emoji) bawah dagu ikut babak lagu, kapsyen lirik kecil, cop TAK ADA!, zoom ikut lenggok (push perlahan, punch-zoom pada 'tambah-tambah' & 'terperanjat', goyang pada 'benda tak ada jadi ada', zoom out penutup), tajuk "POV: bila orang FITNAH" atas kepala sepanjang video (klien), bunyi asal, CTA kecil atas "Sape nak kurus dengan coaching + Herbalife? DM CH laju-laju!" sepanjang video (klien)."""
import json, math, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("in.mov", "reel-jangan-fitnah-tambah-tambah.mp4")
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
PINK, YEL, MINT, WHITE, RED, DARK = (255, 72, 150), (255, 214, 10), (70, 225, 170), (255, 255, 255), (230, 40, 60), (25, 15, 30)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.9; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def emoji(e, size):
    im = Image.new("RGBA", (180, 180), (0, 0, 0, 0)); ImageDraw.Draw(im).text((90, 90), e, font=F(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)
def line(parts, size, maxw=900):
    """parts: [(teks, warna)] atau ('@', emoji) — teks pejal + garis gelap tebal + bayang"""
    while True:
        f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); sp = d.textlength(" ", font=f)
        ws = [(emoji(p[1], int(size * 1.05)) if p[0] == "@" else d.textlength(p[0], font=f)) for p in parts]
        tw = sum((w.width if isinstance(w, Image.Image) else w) for w in ws) + sp * (len(parts) - 1)
        if tw <= maxw or size < 30: break
        size -= 4
    hh = int(size * 1.45); im = Image.new("RGBA", (int(tw) + 60, hh + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ds, d = ImageDraw.Draw(sh), ImageDraw.Draw(im); x = 30; cy = 20 + hh / 2; st = max(4, size // 11)
    for p, w in zip(parts, ws):
        if p[0] == "@": x += w.width + sp; continue
        ds.text((x, cy + 7), p[0], font=f, fill=(0, 0, 0, 190), anchor="lm", stroke_width=st + 3); x += w + sp
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7))); x = 30
    for p, w in zip(parts, ws):
        if p[0] == "@": im.alpha_composite(w, (int(x), int(cy - w.height / 2))); x += w.width + sp; continue
        d.text((x, cy), p[0], font=f, fill=p[1], anchor="lm", stroke_width=st, stroke_fill=DARK); x += w + sp
    return im
def stamp(t, col, size=96):
    f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f)
    im = Image.new("RGBA", (int(tw) + 110, int(size * 1.9)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, im.width - 8, im.height - 8], 24, fill=(255, 255, 255, 245), outline=col, width=10)
    d.text((im.width / 2, im.height / 2), t, font=f, fill=col, anchor="mm"); return im.rotate(-8, resample=Image.BICUBIC, expand=True)

# ---------- babak (masa ikut lirik) ----------
A1 = line([("JANGAN", YEL), ("FITNAH!", YEL), ("@", "😤")], 118)
A2 = line([("Saya", WHITE), ("TAK", PINK), ("cucuk", WHITE), ("ubat", WHITE), ("kurus", WHITE)], 64)
B1 = line([("Cucuk", WHITE), ("ubat", WHITE), ("kurus?", PINK), ("@", "💉")], 84)
B2 = stamp("TAK ADA!", RED, 100)
C1 = line([("Saya", WHITE), ("makan", WHITE)], 70); C2 = line([("HERBALIFE", MINT)], 116); C3 = line([("20", YEL), ("TAHUN!", YEL), ("@", "😬")], 96)
D1 = line([("JANGAN", PINK)], 104); D2 = line([("TAMBAH-TAMBAH", YEL)], 104); D3 = line([("ya!", WHITE), ("@", "😬"), ("@", "✌️")], 80)
def topcta():   # CTA kecil atas (klien)
    l1 = "Sape nak kurus dengan coaching + Herbalife?"; f1 = F(XB, 36); f2 = F(BLK, 40)
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = int(max(d.textlength(l1, font=f1), d.textlength("DM CH laju-laju!", font=f2))) + 70
    im = Image.new("RGBA", (w + 30, 150), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 18, w + 15, 140], 32, fill=(0, 0, 0, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([15, 10, w + 15, 132], 32, fill=(20, 12, 24, 225), outline=PINK, width=3)
    d.text((15 + w / 2, 48), l1, font=f1, fill=WHITE, anchor="mm"); d.text((15 + w / 2, 96), "DM CH laju-laju!", font=f2, fill=YEL, anchor="mm"); return im
TOPC = topcta()
POV = line([("POV:", YEL), ("bila", WHITE), ("orang", WHITE), ("FITNAH", PINK), ("@", "🙄")], 76)   # hook klien, sepanjang video
WL = "Kalau@0.00 nak@0.52 burukkan@0.72 aku,@1.14 | nak@1.40 cerita@1.52 buruk@1.84 pasal@2.06 aku@2.32 | dekat@2.52 belakang,@2.78 | pastikan@3.16 tak@3.74 ada@3.90 tambah-tambah@4.06 | Ni@4.78 aku@5.14 dengar@5.36 cerita,@5.62 | aku@6.24 pun@6.32 terperanjat@6.50 ya@7.38 | Benda@7.84 tak@8.28 ada,@8.46 jadi@8.62 ada@8.94 | Nak@9.36 cerita@9.68 buruk@10.04 | tak@10.28 ada@10.40 masalah,@10.54 | ceritakan,@11.16 pastikan@11.48 | tak@12.08 ada@12.26 tambah-tambah@12.42"
PHR = [[(w.split("@")[0], float(w.split("@")[1])) for w in g.split()] for g in WL.split("|")]
ENDS = [PHR[i + 1][0][1] if i + 1 < len(PHR) else 13.6 for i in range(len(PHR))]
def kara(words, k):
    f = F(BLK, 50); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); full = " ".join(w for w, _ in words)
    while d.textlength(full, font=f) > 860: f = F(BLK, f.size - 2)
    tw = d.textlength(full, font=f); im = Image.new("RGBA", (int(tw) + 80, 104), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im); dd.rounded_rectangle([0, 8, tw + 80, 96], 44, fill=(20, 12, 24, 220)); x = 40
    for i, (w, _) in enumerate(words):
        col = YEL if i == k else (WHITE if i < k else (255, 255, 255, 0))
        if i <= k: dd.text((x, 52), w, font=f, fill=col, anchor="lm")
        x += d.textlength(w + " ", font=f)
    return im
KC = {}

# ---------- zoom ikut lenggok ----------
def zoom(t):
    def punch(t0, peak, hold, rel=0.35):
        if t < t0: return 0
        if t < t0 + 0.12: return peak * ease((t - t0) / 0.12)
        if t < t0 + 0.12 + hold: return peak
        return peak * (1 - ease((t - t0 - 0.12 - hold) / rel))
    base = 1.0 + 0.08 * min(t / 3.9, 1) if t < 4.6 else (1.03 if t < 9.36 else 1.0 + 0.13 * min((t - 9.36) / 3.0, 1))
    if t >= 13.1: base = 1.13 - 0.13 * ease((t - 13.1) / 0.8)
    z = base + punch(4.06, 0.20, 0.45) + punch(6.6, 0.26, 0.8) + punch(12.42, 0.18, 0.4)
    rot = 0
    if 7.84 <= t < 9.36: rot = 2.6 * math.sin((t - 7.84) * 13) * (1 - ease((t - 8.9) / 0.46)); z += 0.06 * abs(math.sin((t - 7.84) * 6.5))
    if 12.42 <= t < 13.1: rot += 1.8 * math.sin((t - 12.42) * 16)
    return z, rot
fd = json.load(open("face.json")); NF = fd["n"]; pts = {int(k): v for k, v in fd["f"].items() if v[1] < 700 and v[2] > 400}
ks = sorted(pts); cxs = np.interp(range(NF), ks, [pts[k][0] + pts[k][2] / 2 for k in ks]); cys = np.interp(range(NF), ks, [pts[k][1] + pts[k][3] / 2 for k in ks])
kern = np.ones(31) / 31; cxs = np.convolve(np.pad(cxs, 15, mode="edge"), kern, "valid"); cys = np.convolve(np.pad(cys, 15, mode="edge"), kern, "valid")
cxs = np.clip(cxs, 480, 720); cys = np.clip(cys, 600, 760)
def camera(fr, n, t):
    z, rot = zoom(t); im = Image.fromarray(fr)
    if z <= 1.001 and abs(rot) < 0.01: return im.convert("RGBA")
    cw, ch = W / z, H / z; fx, fy = cxs[min(n, NF - 1)], cys[min(n, NF - 1)] - 60
    x0 = min(max(fx - cw / 2, 0), W - cw); y0 = min(max(fy - ch * 0.38, 0), H - ch)
    im = im.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)
    if abs(rot) > 0.01: im = im.rotate(rot, resample=Image.BILINEAR, center=(W / 2, 700)).crop((0, 0, W, H)); im = im.resize((W, H))
    if abs(rot) > 0.01:   # elak bucu hitam selepas putar
        im = im.resize((int(W * 1.05), int(H * 1.05)), Image.BILINEAR).crop((int(W * 0.025), int(H * 0.025), int(W * 0.025) + W, int(H * 0.025) + H))
    return im.convert("RGBA")
yy = np.arange(H, dtype=np.float32); al = np.clip((yy - 1040) / 220, 0, 1) * 0.5
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat((al * 255).astype(np.uint8)[:, None], W, 1)]), "RGBA")

dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", IN, "-vf", "hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", IN,
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    t = n / FPS; img = camera(np.frombuffer(b, np.uint8).reshape(H, W, 3), n, t); img.alpha_composite(SCRIM)
    wob = 1 + 0.025 * math.sin(t * 5)
    if t < 4.78:   # tajuk penuh frame 0
        o = 1 - ease((t - 4.5) / 0.28); paste(img, A1, CX, 1255, o, wob * (back((t - 4.06) / 0.3) if t >= 4.06 else 1)); paste(img, A2, CX, 1385, o)
    elif t < 9.36:
        q = (t - 4.78) / 0.35; o = 1 - ease((t - 9.1) / 0.26); paste(img, B1, CX, 1255, o * ease(q), back(q))
        if t >= 8.28: q2 = (t - 8.28) / 0.25; paste(img, B2, CX + 10, 1395, o * ease(q2), back(q2) * (1 + 0.04 * math.sin(t * 9)))
    elif t < 12.08:
        o = 1 - ease((t - 11.9) / 0.18)
        for k, (im, y, ts) in enumerate([(C1, 1215, 9.36), (C2, 1318, 9.9), (C3, 1428, 10.8)]):
            q = (t - ts) / 0.35; paste(img, im, CX, y, o * ease(q), back(q) * (wob if k == 1 else 1))
    else:
        for im, y, ts in [(D1, 1230, 12.08), (D2, 1335, 12.42), (D3, 1440, 13.1)]:
            q = (t - ts) / 0.2; paste(img, im, CX, y, ease(q), back(q) * wob)
    paste(img, TOPC, CX, 245, 1, 1 + 0.015 * math.sin(t * 4))
    paste(img, POV, CX, 405, 1, 1 + 0.02 * math.sin(t * 3))
    for gi, g in enumerate(PHR):   # lirik karaoke ikut gerak mulut
        if g[0][1] - 0.04 <= t < ENDS[gi]:
            k = max(i for i, (_, ws) in enumerate(g) if ws - 0.04 <= t or i == 0)
            KC.setdefault((gi, k), kara(g, k)); paste(img, KC[(gi, k)], CX, 1528); break
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("done", OUT, n / FPS)
