"""Kopi paling teruk untuk perut buncit: hook on coach photo, tier rows drop in top to bottom, CTA back on photo."""
import os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, OUT = 1080, 1920, 30, "reel-kopi-perut-buncit.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
BD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK, INK = (255, 255, 255), (255, 214, 120), (255, 160, 190), (20, 20, 24)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.6; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2

TIERS = [("PALING TERUK", "", (225, 35, 40), WHITE, ["Frappé", "Mocha", "Mocha Coklat Putih", "Pumpkin Spice Latte"]),
         ("KALORI TERSEMBUNYI", "", (245, 125, 25), WHITE, ["Kopi Bulletproof", "Caramel Macchiato", "Kopi 3 Dalam 1", "Kopi Ais Botol"]),
         ("JAGA PORSI", "", (250, 210, 25), INK, ["Latte", "Oat Latte", "Cappuccino", "Kopi + Krimer"]),
         ("PILIHAN BAIK", "", (125, 210, 60), INK, ["Flat White", "Cortado", "Macchiato", "Kopi Protein"]),
         ("TERBAIK", "", (35, 165, 75), WHITE, ["Espresso", "Americano", "Cold Brew", "Pour Over"])]
PHOTO = Image.open("/root/.claude/uploads/3ae3b5b0-992e-568f-9118-f4bdb807456a/0b79e3d2-image.jpg").convert("RGB")
from PIL import ImageEnhance
PHOTO = ImageEnhance.Color(ImageEnhance.Brightness(PHOTO).enhance(1.08)).enhance(1.18)
PHOTO = PHOTO.resize((W, int(PHOTO.height * W / PHOTO.width)), Image.LANCZOS).crop((0, 0, W, H))
# plain background: soft charcoal gradient with a gentle glow
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
base = np.zeros((H, W, 3), np.float32); base[...] = (24, 22, 28)
g = np.exp(-(((xx - W / 2) / 700) ** 2 + ((yy - 700) / 900) ** 2))[..., None] * np.array([40, 30, 40])
BG = Image.blend(PHOTO.filter(ImageFilter.GaussianBlur(28)), Image.fromarray(np.clip(base + g, 0, 255).astype(np.uint8)), 0.78).convert("RGBA")

def shadow_text(im, xy, t, f, fill, anchor="mm", stroke=0):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0], xy[1] + 5), t, font=f, fill=(0, 0, 0, 220), anchor=anchor, stroke_width=stroke + 3, stroke_fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7))); ImageDraw.Draw(im).text(xy, t, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0))

def title():
    im = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); cx = (W - 60) / 2
    shadow_text(im, (cx, 70), "KOPI PALING TERUK", F(BLK, 86), (240, 50, 50))
    shadow_text(im, (cx, 175), "UNTUK PERUT BUNCIT", F(BLK, 86), WHITE)
    shadow_text(im, (cx, 262), "(dari paling teruk ke terbaik)", F(XB, 38), (220, 220, 225))
    return im

def fruit_pic(name, col, size=150):
    path = f"gambar-kopi/{name}.png"
    p = Image.open(path).convert("RGBA").resize((size, size), Image.LANCZOS) if os.path.exists(path) else Image.new("RGBA", (size, size), (235, 235, 235, 255))
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse([0, 0, size - 1, size - 1], fill=255); p.putalpha(m)
    out = Image.new("RGBA", (size + 30, size + 30), (0, 0, 0, 0)); sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([8, 14, size + 22, size + 28], fill=(0, 0, 0, 160)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(out).ellipse([6, 6, size + 23, size + 23], fill=col); out.alpha_composite(p, (15, 15)); return out

def row(label, grams, col, tcol, fruits):
    rh = 240; im = Image.new("RGBA", (W, rh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 30, 262, 200], 28, fill=col, outline=(0, 0, 0), width=4)
    parts = label.split(" ", 1) if " " in label else [label]
    fs = 40
    while max(d.textlength(p, font=F(BLK, fs)) for p in parts) > 200: fs -= 2
    for j, p in enumerate(parts): d.text((151, 115 + (j - (len(parts) - 1) / 2) * (fs + 6)), p, font=F(BLK, fs), fill=tcol, anchor="mm")
    pass
    for k, fr in enumerate(fruits):
        cx = 272 + k * 182 + 91
        pic = fruit_pic(fr, col); im.alpha_composite(pic, (int(cx - pic.width / 2), 0))
        f = F(BLK, 28)
        if ImageDraw.Draw(im).textlength(fr, font=f) > 170 and " " in fr:
            a, b = fr.split(" ", 1); shadow_text(im, (cx, 193), a, F(BLK, 26), WHITE); shadow_text(im, (cx, 222), b, F(BLK, 26), WHITE)
        else: shadow_text(im, (cx, 200), fr, f, WHITE)
    return im

def cta():
    im = Image.new("RGBA", (W, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = (W - 60) / 2
    d.rounded_rectangle([110, 10, W - 170, 550], 46, fill=(36, 20, 30, 235), outline=GOLD + (170,), width=3)
    d.text((cx, 95), "Nak saya bantu", font=F(PF, 64), fill=WHITE, anchor="mm")
    d.text((cx, 175), "hilangkan perut buncit?", font=F(PF, 58), fill=WHITE, anchor="mm")
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((cx, 285), "kurus, cantik & sihat", font=F(GV, 84), fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((cx, 285), "kurus, cantik & sihat", font=F(GV, 84), fill=PINK, anchor="mm")
    d.rounded_rectangle([cx - 230, 400, cx + 230, 484], 42, fill=(225, 30, 40))
    d.text((cx, 443), "DM “CANTIK”", font=F(BLK, 50), fill=WHITE, anchor="mm")
    return im

TITLE = title(); ROWS = [row(*t) for t in TIERS]; CTA = cta()
NOTE = Image.new("RGBA", (W, 60), (0, 0, 0, 0)); shadow_text(NOTE, ((W - 60) / 2, 30), "Tip: kurangkan gula, krimer, sirap & whipped cream.", F(BD, 26), (200, 200, 205))

def paste(base, im, x, y, a=1.0):
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(x), int(y); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

INTRO, T_ROW0, STEP = 2.8, 3.6, 1.5
LIST_END = T_ROW0 + 4 * STEP + 3.8; TOTAL = LIST_END + 4.2
PH = PHOTO.convert("RGBA")
yy2 = np.linspace(0, 1, H)[:, None]
TOPG = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - yy2 / 0.55, 0, 1) ** 1.2 * 175).astype(np.uint8).repeat(W, 1)[..., None]]), "RGBA")
HOOK = Image.new("RGBA", (W, 820), (0, 0, 0, 0))
CXH = (W - 60) / 2
shadow_text(HOOK, (CXH, 90), "Kopi kegemaran awak", F(PF, 92), WHITE)
shadow_text(HOOK, (CXH, 270), "BUAT PERUT", F(BLK, 150), WHITE, stroke=2)
shadow_text(HOOK, (CXH, 450), "BUNCIT?", F(BLK, 200), (255, 214, 120), stroke=2)
shadow_text(HOOK, (CXH, 660), "Jom semak!", F(GV, 160), (255, 160, 190))
def kb(t, z0, z1, dur):
    z = z0 + (z1 - z0) * min(t / dur, 1); cw, ch = int(W / z), int(H / z); x0 = (W - cw) // 2; y0 = int((H - ch) * 0.55)
    return PH.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a", "-shortest",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    t = n / FPS
    if t < INTRO + 0.5:                         # hook on the coach photo
        img = kb(t, 1.0, 1.06, INTRO); img.alpha_composite(TOPG)
        p = ease((t - 0.2) / 0.5); paste(img, HOOK, 0, 110 + 30 * (1 - p), p * ease((INTRO - t) / 0.35))
        if t > INTRO: img = Image.blend(img, BG, ease((t - INTRO) / 0.5))
    elif t < LIST_END + 0.5:
        img = BG.copy(); tt = t - INTRO
        out = ease((LIST_END - t) / 0.4)
        p = ease((t - INTRO - 0.1) / 0.5); paste(img, TITLE, 0, 130 - 40 * (1 - p), p * out)
        for i, r in enumerate(ROWS):
            at = T_ROW0 + i * STEP
            if t < at: break
            p = back((t - at) / 0.55)
            paste(img, r, 0, 455 + i * 234 - 160 * (1 - min(p, 1)), min(1, ease((t - at) / 0.3)) * out)
        paste(img, NOTE, 0, 1625, ease((t - T_ROW0 - 4 * STEP - 0.5) / 0.5) * out)
        if t > LIST_END: img = Image.blend(img, kb(0, 1.06, 1.06, 1), ease((t - LIST_END) / 0.5))
    else:                                       # CTA back on the photo, above her head
        img = kb(t - LIST_END, 1.06, 1.0, TOTAL - LIST_END); img.alpha_composite(TOPG)
        p = back((t - LIST_END - 0.5) / 0.6); paste(img, CTA, 0, 150 - 50 * (1 - min(p, 1)), ease((t - LIST_END - 0.5) / 0.4))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT)
