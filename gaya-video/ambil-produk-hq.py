"""USJ Osaka travel vlog: merged clips + photos, elegant titles, location labels, hashtag end card."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SRC, OUT = 1080, 1920, 30, "base.mp4", "reel-ambil-produk-hq.mp4"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK = (255, 255, 255), (255, 214, 120), (255, 170, 200)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
CX = (W - 60) / 2
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)

def txt(t, font, col, glow=False):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font)
    pad = 40; im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, 235))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    if glow:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((pad - l, pad - tp), t, font=font, fill=col + (200,))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col); return im

def label(t, sub=None):
    f = F(PFI, 54); fs = F(XB, 34); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    w = int(max(d.textlength(t, font=f), d.textlength(sub, font=fs) if sub else 0)) + 110; h = 96 + (52 if sub else 0)
    im = Image.new("RGBA", (w + 40, h + 44), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, w + 20, h + 26], 48, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 18, w + 20, h + 18], 48, fill=(25, 15, 22, 225), outline=GOLD + (200,), width=3)
    d.ellipse([46, 58, 62, 74], fill=GOLD); d.text((w / 2 + 30, 66), t, font=f, fill=WHITE, anchor="mm")
    if sub: d.text((w / 2 + 30, 122), sub, font=fs, fill=GOLD, anchor="mm")
    return im

def tag():
    im = Image.new("RGBA", (400, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 8, 390, 72], 32, fill=(25, 15, 22, 200), outline=GOLD + (170,), width=2)
    d.text((200, 40), "HERBALIFE HQ  •  KL", font=F(XB, 32), fill=GOLD, anchor="mm"); return im

TITLE = [(txt("Jom pergi ambil", F(PF, 92), WHITE), 330, 0.15), (txt("PRODUK", F(BLK, 170), WHITE), 490, 0.45),
         (txt("HERBALIFE", F(BLK, 150), (140, 220, 90)), 660, 0.75), (txt("di HQ Kuala Lumpur", F(GV, 96), GOLD, True), 820, 1.1)]
TITLE_END = 5.5
def pill(t, w):
    im = Image.new("RGBA", (W, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([CX - w / 2 + 30, 10, CX + w / 2 + 30, 100], 45, fill=(225, 30, 40))
    d.text((CX + 30, 56), t, font=F(XB, 50), fill=WHITE, anchor="mm"); return im
def badge():
    im = Image.new("RGBA", (W, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([CX - 300 + 30, 15, CX + 300 + 30, 155], 70, fill=(30, 120, 60), outline=GOLD, width=5)
    d.text((CX + 30, 70), "100% ORIGINAL", font=F(XB, 64), fill=WHITE, anchor="mm")
    d.text((CX + 30, 125), "terus dari HQ", font=F(PFI, 40), fill=GOLD, anchor="mm"); return im
LABELS = [(6.0, 11.0, label("Herbalife HQ Kuala Lumpur"), 1400), (11.5, 16.9, label("Stok produk dah sampai!"), 1400), (17.6, 19.9, label("Siap untuk pelanggan!"), 1400), (20.7, 23.4, label("Angkut balik, jom hantar!"), 380)]
GAG_END = 16.9
GAG = [(12.3, badge(), 420)]
END_AT = 23.6
DISC = Image.new("RGBA", (W, 90), (0, 0, 0, 0)); _d = ImageDraw.Draw(DISC)
_d.rounded_rectangle([90, 4, W - 150, 86], 18, fill=(0, 0, 0, 170))
_d.text((CX + 30 - 30, 26), "Produk ini tidak bertujuan untuk mendiagnosis, merawat,", font=F(XB, 24), fill=(235, 235, 240), anchor="mm")
_d.text((CX + 30 - 30, 60), "menyembuh atau mencegah sebarang penyakit.", font=F(XB, 24), fill=(235, 235, 240), anchor="mm")
END = [(txt("Nak dapatkan produk", F(PF, 76), WHITE), 520, 0.0), (txt("Herbalife ORIGINAL?", F(BLK, 96), GOLD), 650, 0.3),
       (txt("Boleh hubungi saya", F(GV, 130), PINK, True), 800, 0.6), (pill("DM “PRODUK”", 480), 950, 0.9), (DISC, 1500, 1.0)]
TAG = tag()

yy = np.linspace(0, 1, H)[:, None]
GRAD = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - yy / 0.62, 0, 1) ** 1.4 * 170).astype(np.uint8).repeat(W, 1)[..., None]]), "RGBA")

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a", "-shortest",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; img = Image.frombytes("RGB", (W, H), raw).convert("RGBA")
    if t >= END_AT:
        e = ease((t - END_AT) / 0.7); bl = img.filter(ImageFilter.GaussianBlur(14))
        bl = Image.blend(bl, Image.new("RGBA", (W, H), (15, 8, 14, 255)), 0.45); img = Image.blend(img, bl, e)
    ga = max(ease((TITLE_END - t) / 0.5) if t < TITLE_END else 0, ease((t - END_AT) / 0.6) if t >= END_AT else 0)
    if ga > 0:
        g = GRAD if ga >= 1 else GRAD.copy(); 
        if ga < 1: g.putalpha(GRAD.getchannel("A").point(lambda v: int(v * ga)))
        img.alpha_composite(g)
    if t < TITLE_END:
        out = ease((TITLE_END - 0.1 - t) / 0.4)
        for im, y, dl in TITLE:
            p = ease((t - dl) / 0.7)
            if p > 0: paste(img, im, CX, y + 30 * (1 - p), p * out, 0.94 + 0.06 * p)
    elif t < END_AT:
        paste(img, TAG, CX, 200, ease((t - TITLE_END - 0.2) / 0.5) * ease((END_AT - t) / 0.4))
    for a, b, im, y in LABELS:
        if a <= t < b:
            p = ease((t - a) / 0.45); paste(img, im, CX + 40 * (1 - p), y, p * ease((b - t) / 0.3))
    if 12.0 <= t < GAG_END:
        o = ease((GAG_END - t) / 0.3)
        for st0, im, y in GAG:
            p = ease((t - st0) / 0.35)
            if p > 0: paste(img, im, CX, y + 20 * (1 - p), p * o, 1.15 - 0.15 * p)
    if t >= END_AT:
        for im, y, dl in END:
            p = ease((t - END_AT - dl) / 0.7)
            if p > 0: paste(img, im, CX, y + 30 * (1 - p), p, 0.94 + 0.06 * p)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("frames", n, "->", OUT)
