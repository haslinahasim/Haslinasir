"""Shake Summer Berry cara CH. Reference style ("Most Valuable Skill"): at key moments the talking-head frame slides down, the top area turns
into a light panel with a bold outlined title (keywords highlighted yellow / cyan) and a line-art illustration.
Applied to the 3 Basic Step Nak Kurus video. CTA + save & share at the end."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SRC, OUT = 1080, 1920, 30, "in.mov", "reel-resepi-latte-herbalife.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
Wt, YEL, CYN, GOLD, PINK, RED = (255, 255, 255), (255, 230, 60), (40, 225, 235), (255, 214, 120), (255, 160, 190), (225, 30, 40)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
CX = (W - 60) / 2
END = 4.0
SHIFT, CUT = 600, 300          # frame slides down by SHIFT and loses CUT px of ceiling (hides the old "3")
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)

# panel stays on for the whole recipe; line 2 changes per step
INTRO = 4.2
PANEL_A, PANEL_B = 0.2, (19.3 + INTRO)
INTRO = 4.2   # ingredient card before the clip
STEPS = [(0.0, "1", [("Sediakan ", Wt), ("susu badam", YEL)]),
         (2.0, "2", [("Shake F1 ", Wt), ("Café Latte", YEL)]),
         (5.0, "3", [("Sedikit ", Wt), ("kopi segera", YEL)]),
         (7.0, "4", [("Tuang ", Wt), ("susu badam", YEL)]),
         (9.2, "5", [("Masukkan ", Wt), ("serbuk choc", YEL)]),
         (12.0, "6", [("Blend ", Wt), ("sampai sebati", YEL)]),
         (14.0, "7", [("Tuang ", Wt), ("ke dalam gelas", YEL)])]
STEPS = [(t0 + INTRO, n, p) for t0, n, p in STEPS]
def rich(parts, size, maxw=900):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while True:
        f = F(BLK, size); tw = sum(d.textlength(t, font=f) for t, _ in parts)
        if tw <= maxw or size < 40: break
        size -= 2
    asc, desc = f.getmetrics(); im = Image.new("RGBA", (int(tw) + 60, asc + desc + 50), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds, dd = ImageDraw.Draw(sh), ImageDraw.Draw(im); x = 30
    for t, c in parts:
        ds.text((x, 30), t, font=f, fill=(0, 0, 0, 160), stroke_width=9, stroke_fill=(0, 0, 0, 160))
        dd.text((x, 24), t, font=f, fill=c, stroke_width=7, stroke_fill=(0, 0, 0)); x += d.textlength(t, font=f)
    out = sh.filter(ImageFilter.GaussianBlur(6)); out.alpha_composite(im); return out

def illus(name, size=380):
    try: im = Image.open(f"ilus/{name}.png").convert("RGB")
    except FileNotFoundError: return None
    a = np.asarray(im).astype(np.int16); alpha = np.clip((255 - a.min(axis=2)) * 3, 0, 255).astype(np.uint8)
    im = im.convert("RGBA"); im.putalpha(Image.fromarray(alpha)); return im.resize((size, size), Image.LANCZOS)
TITLE = rich([("Shake ", Wt), ("Summer Berry", CYN), (" Cara CH", Wt)], 76)
SIMG = [(t0, n, rich([(n + ". ", Wt)] + parts, 76)) for t0, n, parts in STEPS]
def product():
    p = Image.open("f1.png").convert("RGBA"); h = 380; p = p.resize((int(p.width * h / p.height), h), Image.LANCZOS)
    m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, p.width - 1, p.height - 1], 26, fill=255); p.putalpha(m)
    out = Image.new("RGBA", (p.width + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, p.width + 20, h + 26], 26, fill=(0, 0, 0, 110)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    out.alpha_composite(p, (20, 20)); return out
PROD = product()
ING = ["Shake F1 Café Latte", "Serbuk choc", "Kopi segera", "Susu badam"]
def ing_card():
    im = Image.new("RGBA", (W, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([100, 230, W - 160, 860], 44, fill=(30, 14, 22, 230), outline=GOLD + (190,), width=4)
    d.text((CX, 320), "Bahan-bahan", font=F(GV, 110), fill=PINK, anchor="mm")
    return im
INGC = ing_card()
ITEMS = []
for i, it in enumerate(ING):
    r = Image.new("RGBA", (W, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
    d.ellipse([190, 22, 256, 88], fill=(60, 170, 80)); d.line([(205, 56), (220, 71), (243, 40)], fill=Wt, width=8)
    d.text((290, 55), it, font=F(XB, 56), fill=Wt, anchor="lm"); ITEMS.append(r)
HOOK1 = rich([("Resepi ", Wt), ("Latte", YEL), (" Herbalife", Wt)], 96)
HOOK2 = rich([("tutorial cara ", Wt), ("CH", CYN)], 66)
yy = np.linspace(0, 1, H)[:, None]
def tg(a, h):
    return Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - yy / h, 0, 1) ** 1.4 * a).astype(np.uint8).repeat(W, 1)[..., None]]), "RGBA")
TOPG, TOPG2 = tg(170, 0.38), tg(110, 0.22)
def pill(text, w):
    im = Image.new("RGBA", (W, 120), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([CX - w / 2, 20, CX + w / 2, 108], 44, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([CX - w / 2, 12, CX + w / 2, 100], 44, fill=RED)
    d.text((CX, 56), text, font=F(BLK, 44), fill=Wt, anchor="mm"); return im

def cta():
    im = Image.new("RGBA", (W, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 8, W - 170, 430], 44, fill=(30, 14, 22, 235), outline=GOLD + (170,), width=3)
    d.text((CX, 75), "Nak cuba shake ni?", font=F(PF, 62), fill=Wt, anchor="mm")
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((CX, 165), "Selamat mencuba!", font=F(GV, 86), fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 165), "Selamat mencuba!", font=F(GV, 86), fill=PINK, anchor="mm")
    d.rounded_rectangle([CX - 260, 245, CX + 260, 325], 40, fill=RED); d.text((CX, 285), "DM / komen “PRODUK”", font=F(BLK, 44), fill=Wt, anchor="mm")
    d.text((CX, 380), "Saya terangkan cara pembelian", font=F(PFI, 40), fill=GOLD, anchor="mm"); return im
CTA = cta()
DISC = Image.new("RGBA", (W, 90), (0, 0, 0, 0)); _d = ImageDraw.Draw(DISC)
_d.rounded_rectangle([90, 4, W - 150, 86], 18, fill=(0, 0, 0, 170))
_d.text((CX, 26), "Produk ini tidak bertujuan untuk mendiagnosis, merawat,", font=F(XB, 24), fill=(235, 235, 240), anchor="mm")
_d.text((CX, 60), "menyembuh atau mencegah sebarang penyakit.", font=F(XB, 24), fill=(235, 235, 240), anchor="mm")

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

def slid(fr, s):
    """Frame slid down by s*SHIFT with the top s*CUT px removed; the gap becomes a soft light wall panel."""
    if s <= 0.001: return fr.convert("RGBA")
    cut, sh = int(CUT * s), int(SHIFT * s)
    top = fr.crop((0, 0, W, 120)).resize((W, max(1, sh + 40)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
    top = Image.blend(top, Image.new("RGB", top.size, (238, 236, 232)), 0.55)
    out = Image.new("RGB", (W, H)); out.paste(top, (0, 0)); out.paste(fr.crop((0, cut, W, cut + H - sh)), (0, sh))
    mc = tuple(int(v) for v in np.asarray(top).reshape(-1, 3)[-W:].mean(axis=0))
    edge = Image.new("RGBA", (W, 90), (0, 0, 0, 0)); ImageDraw.Draw(edge).rectangle([0, 0, W, 90], fill=mc + (255,))
    m = Image.linear_gradient("L").resize((W, 90)).point(lambda v: 255 - v); edge.putalpha(m)
    o = out.convert("RGBA"); o.alpha_composite(edge, (0, sh)); return o

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"fps={FPS},scale={W}:{H}:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.12:brightness=0.02,tpad=start_mode=clone:start_duration={INTRO}:stop_mode=clone:stop_duration={END}",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", SRC, "-map", "0:v", "-map", "1:a", "-af", f"adelay={int(INTRO*1000)}:all=1,loudnorm=I=-16:TP=-1.5,apad,afade=t=out:st={DUR + INTRO - 0.5}:d={END}", "-t", str(DUR + INTRO + END),
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; fr = Image.frombytes("RGB", (W, H), raw)
    img = fr.convert("RGBA")
    if t < INTRO:   # ingredient card on a blurred first frame
        img = Image.blend(img, Image.blend(img.filter(ImageFilter.GaussianBlur(14)), Image.new("RGBA", (W, H), (14, 8, 12, 255)), 0.35), 1.0)
        o = ease((INTRO - t) / 0.35); p = ease((t - 0.1) / 0.4)
        paste(img, HOOK1, CX, 230 + 25 * (1 - p), p * o); paste(img, HOOK2, CX, 360, ease((t - 0.3) / 0.4) * o)
        paste(img, INGC, W / 2, 450 + 900 / 2 - 30 * (1 - p) + 120, p * o)
        for i, r in enumerate(ITEMS):
            q = ease((t - 0.9 - i * 0.45) / 0.35)
            if q > 0: paste(img, r, W / 2 + 40 * (1 - q), 1010 + i * 120, q * o)
    elif False:   # old opening title
        p = ease((t - 0.1) / 0.4); o = ease((2.6 - t) / 0.3)
        img.alpha_composite(TOPG if p * o >= 1 else Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), TOPG, p * o))
        paste(img, HOOK1, CX, 300 + 25 * (1 - p), p * o); paste(img, HOOK2, CX, 430, ease((t - 0.4) / 0.4) * o)
    else:
        img.alpha_composite(TOPG2)
        k = max(i for i, (t0, _, _) in enumerate(SIMG) if t0 <= t); t0 = max(SIMG[k][0], 2.6); p = ease((t - t0 - 0.05) / 0.35)
        if t < (19.3 + INTRO):
            paste(img, SIMG[k][2], CX, 260 + 15 * (1 - p), p * ease(((19.3 + INTRO) - t) / 0.3), 0.92 + 0.08 * p)
    if t >= DUR + INTRO - 0.2:
        e = ease((t - DUR - INTRO + 0.2) / 0.6); bl = Image.blend(img.filter(ImageFilter.GaussianBlur(16)), Image.new("RGBA", (W, H), (14, 8, 12, 255)), 0.45)
        img = Image.blend(img, bl, e); q = ease((t - DUR - INTRO) / 0.6); paste(img, CTA, W / 2, 900 + 30 * (1 - q), q, 0.95 + 0.05 * q)
    if t >= DUR + INTRO - 0.2:
        paste(img, DISC, W / 2, 1480, ease((t - DUR - INTRO) / 0.5))
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("frames", n, "->", OUT)
