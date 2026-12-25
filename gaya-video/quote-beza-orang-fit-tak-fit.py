"""Quote 'Beza orang FIT & TAK FIT' atas video slow motion berjalan (video klien sendiri, 20.5s, senyap).
Tajuk tetap atas langit (frame 0), 2 babak bawah muka: ORANG FIT -> ORANG TAK FIT, baris muncul satu-satu,
Playfair Italic + Great Vibes + Inter, kata kunci emas; tahan frame akhir (lambai) dengan 'Anda yang mana?'."""
import subprocess, numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
FT = "/root/.fonts/"; ID = "/usr/share/fonts/opentype/inter/"
PF, PFI, GV = FT + "Playfair_Display_wght_800_.woff2", FT + "Playfair_Display_ital_wght_1_700_.woff2", FT + "Great_Vibes_.woff2"
BLK, XB, BD, MED = ID + "InterDisplay-Black.otf", ID + "InterDisplay-ExtraBold.otf", ID + "InterDisplay-Bold.otf", ID + "InterDisplay-Medium.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
WHITE, GOLD, ROSE = (255, 255, 255), (250, 210, 120), (255, 150, 150)
SRC_D = 19.5; HOLD = 2.5; TOT = SRC_D + HOLD; NT = int(TOT * FPS)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.6; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2
def paste(base, im, x, y, a=1.0, sc=1.0):
    if a <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)
def line(parts, gap=16, bg=True):
    """parts: [(teks, font, warna)] atau emoji ('E', ch, size) -> satu baris berbayang"""
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); items = []; tw = 0; th = 0
    for p in parts:
        if p[0] == "E": im = emoji(p[1], p[2]); items.append(("i", im)); tw += im.width; th = max(th, im.height)
        else:
            t, f, c = p; l, tp, r, b = d0.textbbox((0, 0), t, font=f); a, dsc = f.getmetrics()
            items.append(("t", t, f, c, r - l, l)); tw += r - l; th = max(th, a + dsc)
    tw += gap * (len(items) - 1); pad = 34
    im = Image.new("RGBA", (tw + pad * 2, th + pad * 2), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ds, dt = ImageDraw.Draw(sh), ImageDraw.Draw(im); x = pad; base = pad + max(p[2].getmetrics()[0] for p in items if p[0] == "t")
    for it in items:
        if it[0] == "i":
            ic = it[1]; im.alpha_composite(ic, (int(x), int(base - ic.height * 0.82))); x += ic.width + gap; continue
        _, t, f, c, w, l = it; y = base - f.getmetrics()[0]
        ds.text((x - l, y + 4), t, font=f, fill=(0, 0, 0, 235), stroke_width=7); dt.text((x - l, y), t, font=f, fill=c); x += w + gap
    sh = sh.filter(ImageFilter.GaussianBlur(9)); sh.alpha_composite(im)
    if not bg: return sh
    bgi = Image.new("RGBA", sh.size, (0, 0, 0, 0)); ImageDraw.Draw(bgi).rounded_rectangle([pad - 26, pad - 6, sh.width - pad + 26, sh.height - pad + 8], 30, fill=(20, 14, 12, 120))
    bgi = bgi.filter(ImageFilter.GaussianBlur(10)); bgi.alpha_composite(sh); return bgi
TITLE = [(line([("Beza orang", F(PFI, 74), WHITE), ("FIT", F(BLK, 92), GOLD)], bg=False), 360),
         (line([("&", F(GV, 90), WHITE), ("orang", F(PFI, 74), WHITE), ("TAK FIT", F(BLK, 92), ROSE)], bg=False), 480)]
Y0 = 1190
SC = [  # (mula, tamat, [(masa, gambar, y)])
    (0.4, 9.9, [(0.4, line([("ORANG", F(BD, 44), GOLD), ("FIT", F(BLK, 60), GOLD), ("E", "💪", 58)]), Y0),
                (1.6, line([("makan", F(PFI, 62), WHITE), ("SIHAT", F(BLK, 70), GOLD)]), Y0 + 95),
                (3.0, line([("bila bersendirian", F(PFI, 58), WHITE)]), Y0 + 180),
                (5.0, line([("tapi", F(PFI, 58), WHITE), ("BEBAS", F(BLK, 70), GOLD), ("nikmati apa saja", F(PFI, 58), WHITE)]), Y0 + 275),
                (6.6, line([("bersama kawan & keluarga", F(PFI, 58), WHITE), ("E", "😋", 56)]), Y0 + 360)]),
    (10.2, SRC_D + HOLD - 2.1, [(10.2, line([("ORANG", F(BD, 44), ROSE), ("TAK FIT", F(BLK, 60), ROSE), ("E", "🙈", 58)]), Y0),
                (11.4, line([("makan", F(PFI, 62), WHITE), ("APA SAJA", F(BLK, 70), ROSE)]), Y0 + 95),
                (12.8, line([("bila bersendirian", F(PFI, 58), WHITE)]), Y0 + 180),
                (14.6, line([("tapi order", F(PFI, 58), WHITE), ("SALAD", F(BLK, 70), ROSE), ("E", "🥗", 60)]), Y0 + 275),
                (16.2, line([("bila semua orang perhatikan", F(PFI, 56), WHITE), ("E", "👀", 56)]), Y0 + 360)]),
]
END = [line([("Anda", F(GV, 120), WHITE), ("yang mana?", F(PFI, 76), GOLD), ("E", "😏", 72)]), line([("komen", F(PFI, 54), WHITE), ("FIT", F(BLK, 62), GOLD), ("atau", F(PFI, 54), WHITE), ("TAK FIT", F(BLK, 62), ROSE)])]
T_END = SRC_D + HOLD - 2.1
# scrim lembut bawah untuk bacaan
scr = np.zeros((H, W), np.float32); yy = np.arange(H)
prof = np.clip((yy - 1080) / 160, 0, 1) * np.clip((1700 - yy) / 160, 0, 1) * 0.42
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.repeat(prof[:, None], W, 1) * 255).astype(np.uint8)]), "RGBA")
VF = "eq=saturation=1.35:contrast=1.07:brightness=0.03:gamma=1.04,colorbalance=rs=0.04:gs=0.01:bs=-0.03:rm=0.03:bm=-0.02,unsharp=5:5:0.4"
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "src.mov", "-vf", VF, "-r", "30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a", "-t", str(TOT), "-c:v", "libx264", "-crf", "18", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "-movflags", "+faststart", "reel-beza-orang-fit-tak-fit.mp4"], stdin=subprocess.PIPE)
last = None
for fi in range(NT):
    t = fi / FPS; b = dec.stdout.read(W * H * 3)
    if len(b) == W * H * 3 and t < SRC_D: last = b
    img = Image.frombytes("RGB", (W, H), last).convert("RGBA")
    img.alpha_composite(SCRIM)
    for im, y in TITLE: paste(img, im, CX, y)
    for s0, s1, rows in SC:
        if s0 - 0.01 <= t < s1:
            o = min(1, (s1 - t) / 0.3)
            for tt, im, y in rows:
                q = (t - tt) / 0.45
                if q > 0: paste(img, im, CX, y + 24 * (1 - ease(q)), ease(q) * o)
    if t >= T_END:
        q = (t - T_END) / 0.5; paste(img, END[0], CX, 1250, ease(q), back(q)); paste(img, END[1], CX, 1390, ease(q - 0.6))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print("done", TOT)
