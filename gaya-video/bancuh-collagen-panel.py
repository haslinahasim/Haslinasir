"""Cara bancuh Collagen Herbalife: hook, step captions synced to the clip, tip + CTA end card, product disclaimer."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SRC, OUT = 1080, 1920, 30, "in.mov", "reel-bancuh-collagen-v2.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK, GREEN = (255, 255, 255), (255, 214, 120), (255, 160, 190), (140, 220, 90)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
CX = (W - 60) / 2
HOLD = 6.8                                 # freeze-frame tail for tip + CTA
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)
TOTAL = DUR + HOLD

def txt(t, font, col, glow=False):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font)
    pad = 40; im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, 235), stroke_width=4, stroke_fill=(0, 0, 0, 235))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    if glow:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((pad - l, pad - tp), t, font=font, fill=col + (190,))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col); return im

def step(num, line1, line2=None, warn=False):
    f1, f2 = F(XB, 52), F(PFI, 44)
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    w = int(max(d.textlength(line1, font=f1), d.textlength(line2, font=f2) if line2 else 0)) + 170; h = 120 + (58 if line2 else 0)
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, w + 20, h + 26], 40, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 18, w + 20, h + 18], 40, fill=(25, 15, 22, 230), outline=GOLD + (210,), width=3)
    d.ellipse([42, 42, 118, 118], fill=(225, 30, 40) if warn else (40, 150, 70)); d.text((80, 80), num, font=F(BLK, 46), fill=WHITE, anchor="mm")
    d.text((145, 80), line1, font=f1, fill=WHITE, anchor="lm")
    if line2: d.text((145, 142), line2, font=f2, fill=GOLD if not warn else (255, 150, 150), anchor="lm")
    return im

TITLE = [(txt("Cara bancuh", F(PF, 96), WHITE), 330, 0.1), (txt("COLLAGEN", F(BLK, 170), GOLD), 500, 0.35),
         (txt("HERBALIFE", F(BLK, 140), GREEN), 665, 0.6)]
TITLE_END = 3.0
STEPS = [(3.3, 5.3, step("1", "Guna air biasa,", "BUKAN air sejuk, nanti berketul!", True), 1440),
         (5.4, 10.0, step("2", "Whisk sampai sebati"), 1440),
         (10.1, DUR + 0.2, step("3", "Lepas tu, letak ice cube"), 1440)]
TIP_AT = DUR + 0.3; CTA_AT = DUR + 2.9
TIP = [(txt("Tip:", F(GV, 120), PINK, True), 560, 0.0), (txt("Paling best minum", F(PF, 80), WHITE), 700, 0.3),
       (txt("waktu PAGI", F(BLK, 120), GOLD), 840, 0.6), (txt("masa perut kosong", F(PFI, 70), WHITE), 975, 0.9)]
def cta():
    im = Image.new("RGBA", (W, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 8, W - 170, 460], 44, fill=(30, 14, 22, 235), outline=GOLD + (170,), width=3)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((CX, 85), "Selamat mencuba!", font=F(GV, 96), fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 85), "Selamat mencuba!", font=F(GV, 96), fill=PINK, anchor="mm")
    d.text((CX, 190), "Nak dapatkan Herbalife?", font=F(PF, 58), fill=WHITE, anchor="mm")
    d.rounded_rectangle([CX - 290, 250, CX + 290, 330], 40, fill=(225, 30, 40))
    d.text((CX, 290), "DM / komen “PRODUK”", font=F(BLK, 44), fill=WHITE, anchor="mm")
    d.text((CX, 400), "Saya terangkan cara pembelian", font=F(PFI, 40), fill=GOLD, anchor="mm"); return im
CTA = cta()
DISC = Image.new("RGBA", (W, 90), (0, 0, 0, 0)); _d = ImageDraw.Draw(DISC)
_d.rounded_rectangle([90, 4, W - 150, 86], 18, fill=(0, 0, 0, 170))
_d.text((CX, 26), "Produk ini tidak bertujuan untuk mendiagnosis, merawat,", font=F(XB, 24), fill=(235, 235, 240), anchor="mm")
_d.text((CX, 60), "menyembuh atau mencegah sebarang penyakit.", font=F(XB, 24), fill=(235, 235, 240), anchor="mm")
yy = np.linspace(0, 1, H)[:, None]
GRAD = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - yy / 0.5, 0, 1) ** 1.3 * 170).astype(np.uint8).repeat(W, 1)[..., None]]), "RGBA")


def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))


# ---------- split layout: product panel on top, video scaled down below ----------
LAY_A, SC = 3.0, 0.66
VW, VH = int(W * SC), int(H * SC); VX, VY = (W - VW) // 2, H - VH - 40
INK = (25, 25, 30)
yy2 = np.linspace(0, 1, H)[:, None]
LBG = Image.fromarray(np.dstack([(250 - 14 * yy2).repeat(W, 1), (248 - 12 * yy2).repeat(W, 1), (243 - 16 * yy2).repeat(W, 1)]).astype(np.uint8)).convert("RGBA")
def panel():
    im = Image.new("RGBA", (W, VY), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(BLK, 74); a, b = "Cara Bancuh ", "Collagen"
    wa, wb = d.textlength(a, font=f), d.textlength(b, font=f); x0 = (W - wa - wb) / 2
    d.text((x0, 115), a, font=f, fill=INK, anchor="lm")
    d.rounded_rectangle([x0 + wa - 12, 68, x0 + wa + wb + 12, 162], 18, fill=(255, 214, 60)); d.text((x0 + wa, 115), b, font=f, fill=INK, anchor="lm")
    p = Image.open("produk.png").convert("RGBA"); ph = VY - 250; p = p.resize((int(p.width * ph / p.height), ph), Image.LANCZOS)
    m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, p.width - 1, p.height - 1], 28, fill=255); p.putalpha(m)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([110, 215, 110 + p.width, 215 + p.height], 28, fill=(0, 0, 0, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); im.alpha_composite(p, (100, 205))
    tx = 100 + p.width + 50
    d.text((tx, 260), "Collagen Plus", font=F(PF, 58), fill=INK, anchor="lm")
    d.text((tx, 330), "Herbalife Malaysia", font=F(XB, 40), fill=(40, 140, 60), anchor="lm")
    d.text((tx, 395), "perisa oren • 300g", font=F(PFI, 38), fill=(110, 105, 110), anchor="lm")
    d.rounded_rectangle([tx, 445, tx + 300, 505], 30, fill=(40, 140, 60)); d.text((tx + 150, 475), "Suplemen kesihatan", font=F(XB, 26), fill=WHITE, anchor="mm")
    return im
PANEL = panel()
VMASK = Image.new("L", (VW, VH), 0); ImageDraw.Draw(VMASK).rounded_rectangle([0, 0, VW - 1, VH - 1], 40, fill=255)
def layout(fr, t):
    img = LBG.copy(); p = ease((t - LAY_A) / 0.6)
    paste(img, PANEL, W / 2, VY / 2 - 30 * (1 - p), p)
    v = fr.resize((VW, VH), Image.BILINEAR).convert("RGBA"); v.putalpha(VMASK)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([VX + 8, VY + 14, VX + VW + 8, VY + VH + 14], 40, fill=(0, 0, 0, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16))); img.alpha_composite(v, (VX, VY)); return img

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"fps={FPS},scale={W}:{H}:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.12:brightness=0.03,tpad=stop_mode=clone:stop_duration={HOLD}",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a", "-shortest",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; fr = Image.frombytes("RGB", (W, H), raw)
    if t > DUR:                                   # slow push-in on the held frame, then blur for the end card
        z = 1 + 0.05 * min((t - DUR) / HOLD, 1); cw, ch = int(W / z), int(H / z)
        fr = fr.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.BILINEAR)
    img = fr.convert("RGBA")
    if LAY_A <= t < TIP_AT + 0.5:
        a = ease((t - LAY_A) / 0.6) * ease((TIP_AT + 0.5 - t) / 0.5)
        img = Image.blend(img, layout(fr, t), a)
    if t >= TIP_AT:
        e = ease((t - TIP_AT) / 0.6); bl = Image.blend(img.filter(ImageFilter.GaussianBlur(16)), Image.new("RGBA", (W, H), (14, 8, 12, 255)), 0.45)
        img = Image.blend(img, bl, e)
    if t < TITLE_END:
        img.alpha_composite(GRAD if t < TITLE_END - 0.4 else Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), GRAD, ease((TITLE_END - t) / 0.4)))
        for im, y, dl in TITLE:
            p = ease((t - dl) / 0.5)
            if p > 0: paste(img, im, CX, y + 25 * (1 - p), p * ease((TITLE_END - t) / 0.3), 0.94 + 0.06 * p)
    for a, b, im, y in STEPS:
        if a <= t < b:
            p = ease((t - a) / 0.4); paste(img, im, CX + 40 * (1 - p), y, p * ease((b - t) / 0.25), 0.96 + 0.04 * p)
    if TIP_AT <= t < CTA_AT:
        o = ease((CTA_AT - t) / 0.3)
        for im, y, dl in TIP:
            p = ease((t - TIP_AT - dl) / 0.5)
            if p > 0: paste(img, im, CX, y + 25 * (1 - p), p * o, 0.94 + 0.06 * p)
    if t >= CTA_AT:
        p = ease((t - CTA_AT) / 0.6); paste(img, CTA, W / 2, 800 + 30 * (1 - p), p, 0.95 + 0.05 * p)
    if t >= TIP_AT: paste(img, DISC, W / 2, 1490, ease((t - TIP_AT) / 0.5))
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("frames", n, "->", OUT)
