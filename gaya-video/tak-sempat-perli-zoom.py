"""Semua tak sempat — teks ayat klien atas video senyap, warna terang, zoom in / snap-zoom perli + zoom out.
Guna: python3 tak-sempat-perli-zoom.py in.mov face.json music_soft.wav out.mp4"""
import json, sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, FACE, MUS, OUT = sys.argv[1:5]
W, H, FPS = 1080, 1920, 30
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, YEL, PINK, MINT, RED, INK = (255, 255, 255), (255, 214, 10), (255, 92, 150), (70, 235, 180), (240, 50, 60), (20, 16, 14)
CX = (W - 60) / 2
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.7; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2

DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)
TOTAL = DUR

# muka (haar, 5 fps) -> pusat zoom licin
fc = [r for r in json.load(open(FACE)) if r[1]]
ft = np.array([r[0] for r in fc]); fx = np.array([r[1] for r in fc]); fy = np.array([(r[2] + r[3]) / 2 for r in fc])
k = np.ones(9) / 9; fx = np.convolve(np.pad(fx, 4, "edge"), k, "valid"); fy = np.convolve(np.pad(fy, 4, "edge"), k, "valid")
fw = np.convolve(np.pad(np.array([r[3] - r[2] for r in fc], float), 4, "edge"), k, "valid")
face_at = lambda t: (float(np.interp(t, ft, fx)), float(np.interp(t, ft, fy)))
face_w = lambda t: float(np.interp(t, ft, fw))

# ---- skrip (ayat CH). Baris: senarai (teks, gaya). gaya: s=kecil putih, k=kata kunci warna, g=Great Vibes, i=Playfair Italic
# segmen: (mula, tamat, baris, zoom, [(masa, stiker)])
SEG = [
 (0.0, 3.2, [[("Semua kata nak", "s")], [("kurus,", "g", PINK), ("nak", "s"), ("sihat", "g", MINT)]], "in", []),
 (3.2, 6.0, [[("tapi semua", "s")], [("TAK ADA MASA", "k", YEL)]], "in", []),
 (6.0, 9.0, [[("Semua benda susah", "s")], [("kerana", "s"), ("tak sempat", "i", YEL)]], "none", []),
 (9.0, 12.2, [[("Pergi kedai, kafe,", "s")], [("hunting food?", "k", PINK)]], "none", [(10.9, "SEMPAT!")]),
 (12.2, 14.8, [[("Scroll", "s")], [("TikTok?", "k", MINT)]], "none", [(13.4, "SEMPAT!")]),
 (14.8, 18.2, [[("Tengok hal orang,", "s")], [("gosip", "k", PINK), ("tentang orang?", "s")]], "none", [(16.8, "SEMPAT!")]),
 (18.2, 22.4, [[("Tengok Threads, komen tentang", "s")], [("hidup orang", "k", YEL)], [("yang kita tak pernah kenal?", "s")]], "none", [(20.9, "SEMPAT!")]),
 (22.4, 25.6, [[("Tapi untuk", "s")], [("diri sendiri…", "g", PINK)]], "in", [(24.4, "TAK SEMPAT")]),
 (25.6, 28.2, [[("Jaga makan?", "k", MINT)]], "none", [(26.7, "TAK SEMPAT")]),
 (28.2, 30.6, [[("Bersenam?", "k", MINT)]], "none", [(29.2, "TAK SEMPAT")]),
 (30.6, 33.0, [[("Tapi untuk", "s")], [("hal orang lain…", "i", YEL)]], "none", [(31.8, "SEMPAT!")]),
 (33.0, 35.8, [[("Oh,", "s")], [("you ke orang dia?", "k", PINK)]], "out", [(34.0, "😏")]),
 (35.8, 39.4, [[("So, it's", "s")], [("TIME TO", "k", WHITE)], [("CHANGE.", "k", YEL)]], "in", []),
]
CTA_AT = 39.4

def font_for(st, sz=None):
    return {"s": F(XB, 68), "k": F(BLK, 132), "g": F(GV, 185), "i": F(PFI, 128)}[st]

def word_img(txt, font, col):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, t, r, b = d.textbbox((0, 0), txt, font=font); pad = 34
    im = Image.new("RGBA", (r - l + pad * 2, b - t + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - t + 5), txt, font=font, fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=font, fill=col, stroke_width=2 if font.size > 90 else 0, stroke_fill=INK)
    return im, pad, t

def build(lines):
    """-> senarai (img, x_tengah, y_tengah, indeks) untuk setiap token, blok berpusat di CX, bawah blok y<=1480."""
    rows, idx = [], 0
    for ln in lines:
        toks = []
        for tok in ln:
            txt, st = tok[0], tok[1]; col = tok[2] if len(tok) > 2 else WHITE
            f = font_for(st)
            toks.append([txt, f, col, idx]); idx += 1
        # kecilkan baris jika lebar
        while True:
            d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
            ws = [d.textlength(t[0], font=t[1]) for t in toks]; sp = 22; tw = sum(ws) + sp * (len(ws) - 1)
            if tw <= 840: break
            for t in toks: t[1] = F(t[1].path, int(t[1].size * 0.94))
        asc = max(t[1].getmetrics()[0] for t in toks); dsc = max(t[1].getmetrics()[1] for t in toks)
        rows.append((toks, ws, tw, asc, dsc))
    gap = 6; total = sum(a + dd for *_, a, dd in rows) + gap * (len(rows) - 1)
    y = min(1470 - total, 1330 - total / 2); y = max(y, 1170); out = []
    for toks, ws, tw, asc, dsc in rows:
        x = CX - tw / 2; base = y + asc
        for (txt, f, col, i), w in zip(toks, ws):
            im, pad, t = word_img(txt, f, col)
            out.append((im, x - pad + im.width / 2, base - f.getmetrics()[0] + t - pad + im.height / 2, i)); x += w + 22
        y += asc + dsc + gap
    return out, idx

def sticker(txt):
    if txt == "😏":
        e = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(e).text((10, 10), txt, font=F(EMO, 109), embedded_color=True)
        return e.resize((200, 200), Image.LANCZOS).rotate(-10, resample=Image.BICUBIC, expand=True)
    bg, fg = (YEL, INK) if txt == "SEMPAT!" else (RED, WHITE)
    f = F(BLK, 92); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); ls = ["TAK", "SEMPAT"] if txt == "TAK SEMPAT" else [txt]
    tw = max(d.textlength(l, font=f) for l in ls); hh = 140 + 96 * (len(ls) - 1)
    im = Image.new("RGBA", (int(tw) + 140, hh + 70), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 44, tw + 110, hh + 44], 34, fill=(0, 0, 0, 170)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    dd = ImageDraw.Draw(im); dd.rounded_rectangle([30, 30, tw + 110, hh + 30], 34, fill=bg, outline=INK, width=6)
    for j, l in enumerate(ls): dd.text((70 + tw / 2, 100 + 96 * j), l, font=f, fill=fg, anchor="mm")
    return im.rotate(6 if txt == "SEMPAT!" else -5, resample=Image.BICUBIC, expand=True)

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if a <= 0: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

BUILT = [build(s[2]) for s in SEG]
STK = {}
for s in SEG:
    for _, tx in s[4]: STK.setdefault(tx, sticker(tx))

def cta():
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([120, 30, W - 180, 400], 46, fill=(0, 0, 0, 170)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([120, 14, W - 180, 384], 46, fill=(28, 20, 18), outline=YEL, width=5)
    d.text((CX, 85), "Nak saya bantu", font=F(XB, 56), fill=WHITE, anchor="mm")
    d.text((CX, 175), "kurus, cantik & sihat?", font=F(PFI, 70), fill=PINK, anchor="mm")
    d.rounded_rectangle([CX - 250, 250, CX + 250, 340], 45, fill=YEL); d.text((CX, 295), "DM “CANTIK”", font=F(BLK, 56), fill=INK, anchor="mm")
    return im
CTA = cta()

# scrim gelap bawah (bawah dagu) supaya teks jelas
sa = np.zeros((H, W), np.float32); yy = np.arange(H)[:, None]
sa[:] = np.clip((yy - 1120) / 260, 0, 1) * 165 * np.clip((1780 - yy) / 200 + 0.6, 0.6, 1)
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), sa.astype(np.uint8)]), "RGBA")

def zoom_at(t):
    z = 1.0
    for a, b, _, mode, st in SEG:
        if a <= t < b:
            p = (t - a) / (b - a)
            if mode == "in": z = 1.0 + 0.13 * ease(p)                    # tolak masuk perlahan
            elif mode == "out": z = 1.38 - 0.38 * ease((t - a) / 1.4)     # perli: mula dekat muka, zoom out
            for ts, tx in st:                                            # snap zoom "perli" pada stiker
                if tx != "😏" and ts <= t < ts + 0.9:
                    q = (t - ts); z = max(z, 1.0 + 0.3 * (1 - ease(q / 0.9)) if q > 0.12 else 1.0 + 0.3 * q / 0.12)
    if t >= CTA_AT: z = 1.0
    return z

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"fps={FPS},scale={W}:{H},hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.12:brightness=0.02",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-stream_loop", "-1", "-i", MUS, "-filter_complex", f"[1:a]loudnorm=I=-20,afade=t=in:d=1,afade=t=out:st={TOTAL - 2:.2f}:d=2[a]",
    "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; n += 1
    fr = Image.frombytes("RGB", (W, H), raw)
    z = zoom_at(t)
    if z > 1.001:
        fx_, fy_ = face_at(t); cw, ch = W / z, H / z
        x0 = fx_ * (1 - 1 / z); y0 = fy_ * (1 - 1 / z)
        fr = fr.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    img = fr.convert("RGBA"); img.alpha_composite(SCRIM)
    for (a, b, lines, mode, st), (toks, cnt) in zip(SEG, BUILT):
        if not (a <= t < b): continue
        o = ease((b - t) / 0.18) if b < CTA_AT or t < b else 1
        step = min(0.32, (b - a) * 0.45 / max(cnt, 1))
        for im, x, y, i in toks:
            le = t - (a + 0.05 + i * step)
            if le < 0: continue
            p = back(le / 0.35); paste(img, im, x, y + 18 * (1 - min(p, 1)), min(1, ease(le / 0.15)) * o, 0.55 + 0.45 * min(p, 1.08))
        top = min(y - im.height / 2 for im, x, y, i in toks)
        for ts, tx in st:
            le = t - ts
            if le < 0: continue
            s = STK[tx]; p = back(le / 0.3)
            if tx == "😏": paste(img, s, min(face_at(t)[0] + face_w(t) * z / 2 + 110, 860), face_at(t)[1] - 60, min(1, ease(le / 0.15)) * o, 0.4 + 0.6 * min(p, 1.1))
            else:
                fx_, fy_ = face_at(t); sc = 0.72; sw = s.width * sc
                sx = min(fx_ + face_w(t) * z / 2 + sw / 2 + 10, 950 - sw / 2); sy = fy_ - face_w(t) * z * 0.25
                paste(img, s, sx, sy, min(1, ease(le / 0.1)) * o, sc * (1.8 - 0.8 * min(p, 1)))
    if t >= CTA_AT:
        p = ease((t - CTA_AT) / 0.5); paste(img, CTA, W / 2, 1320 + 40 * (1 - p), p, 0.9 + 0.1 * back((t - CTA_AT) / 0.5))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s")
