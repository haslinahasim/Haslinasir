"""3 basic step nak kurus: header panel above the head that changes per step, step pop cards, save & share pill, CTA end card."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SRC, OUT = 1080, 1920, 30, "in.mp4", "reel-3-step-nak-kurus.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK, GREEN, RED = (255, 255, 255), (255, 214, 120), (255, 160, 190), (60, 170, 80), (225, 30, 40)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.7; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
CX = (W - 60) / 2
END = 4.0
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)

# header line 2 per section: (start, kind, text)
SECT = [(0.0, None, "Wanita peha, lengan & perut besar"), (47.6, "1", "Betulkan sarapan dulu"),
        (99.6, "2", "Brisk walk 45 minit sehari"), (153.8, "3", "Kurangkan karbohidrat"), (173.4, None, "Simple. Boleh mula hari ini!")]

def header(kind, text):
    im = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([60, 22, 960, 312], 40, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([60, 12, 960, 302], 40, fill=(32, 14, 24, 255), outline=GOLD + (210,), width=4)
    f = F(BLK, 66)
    while d.textlength("3 BASIC STEP NAK KURUS", font=f) > 820: f = F(BLK, f.size - 2)
    d.text((CX, 95), "3 BASIC STEP NAK KURUS", font=f, fill=GOLD, anchor="mm")
    d.line([(160, 158), (860, 158)], fill=(255, 214, 120, 120), width=2)
    if kind:
        f2 = F(XB, 50); tw = d.textlength(text, font=f2); x0 = CX - (tw + 90) / 2
        d.ellipse([x0, 195, x0 + 70, 265], fill=GREEN); d.text((x0 + 35, 230), kind, font=F(BLK, 46), fill=WHITE, anchor="mm")
        d.text((x0 + 90, 230), text, font=f2, fill=WHITE, anchor="lm")
    else:
        f2 = F(PFI, 54)
        while d.textlength(text, font=f2) > 840: f2 = F(PFI, f2.size - 2)
        d.text((CX, 228), text, font=f2, fill=WHITE, anchor="mm")
    return im
HEADS = [(a, header(k, t)) for a, k, t in SECT]

def step_pop(num, title):
    im = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 12, 960, 302], 40, fill=(32, 14, 24, 255), outline=GOLD + (210,), width=4)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((CX, 120), f"STEP {num}", font=F(BLK, 150), fill=GOLD + (200,), anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
    s2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(s2).text((CX, 126), f"STEP {num}", font=F(BLK, 150), fill=(0, 0, 0, 230), stroke_width=6, stroke_fill=(0, 0, 0, 230), anchor="mm")
    im.alpha_composite(s2.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    d.text((CX, 120), f"STEP {num}", font=F(BLK, 150), fill=GOLD, anchor="mm")
    s3 = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(s3).text((CX, 246), title, font=F(GV, 92), fill=(0, 0, 0, 230), stroke_width=4, stroke_fill=(0, 0, 0, 230), anchor="mm")
    im.alpha_composite(s3.filter(ImageFilter.GaussianBlur(6))); ImageDraw.Draw(im).text((CX, 240), title, font=F(GV, 92), fill=WHITE, anchor="mm")
    return im
POPS = [(47.6, step_pop(1, "betulkan sarapan")), (99.6, step_pop(2, "brisk walk 45 minit")), (153.8, step_pop(3, "kurang karbohidrat"))]

def pill(text, w):
    im = Image.new("RGBA", (W, 120), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([CX - w / 2, 20, CX + w / 2, 108], 44, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([CX - w / 2, 12, CX + w / 2, 100], 44, fill=RED)
    d.text((CX, 56), text, font=F(BLK, 44), fill=WHITE, anchor="mm"); return im
SAVE = pill("SAVE & SHARE video ni!", 600)
SAVE_TIMES = [(5.8, 9.2), (173.4, DUR)]

def cta():
    im = Image.new("RGBA", (W, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 8, W - 170, 430], 44, fill=(30, 14, 22, 235), outline=GOLD + (170,), width=3)
    d.text((CX, 75), "Nak saya bantu", font=F(PF, 62), fill=WHITE, anchor="mm")
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((CX, 165), "kurus, cantik & sihat?", font=F(GV, 86), fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 165), "kurus, cantik & sihat?", font=F(GV, 86), fill=PINK, anchor="mm")
    d.rounded_rectangle([CX - 260, 245, CX + 260, 325], 40, fill=RED); d.text((CX, 285), "DM / komen “CANTIK”", font=F(BLK, 44), fill=WHITE, anchor="mm")
    d.text((CX, 380), "Save & share video ni ya!", font=F(PFI, 44), fill=GOLD, anchor="mm"); return im
CTA = cta()

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5,eq=contrast=1.04:saturation=1.05,tpad=stop_mode=clone:stop_duration={END}",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", SRC, "-map", "0:v", "-map", "1:a", "-af", "loudnorm=I=-15:TP=-1.5,apad", "-t", str(DUR + END),
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; img = Image.frombytes("RGB", (W, H), raw).convert("RGBA")
    if t >= DUR - 0.2:
        e = ease((t - DUR + 0.2) / 0.6); bl = Image.blend(img.filter(ImageFilter.GaussianBlur(16)), Image.new("RGBA", (W, H), (14, 8, 12, 255)), 0.45)
        img = Image.blend(img, bl, e)
    # header (cross-fade between sections, intro drop-in)
    k = max(i for i, (a, _) in enumerate(HEADS) if a <= t)
    a0 = HEADS[k][0]; p = ease((t - a0) / 0.5) if k > 0 else ease(t / 0.6)
    ho = ease((DUR - 0.2 - t) / 0.4)
    pv = max([ease((t - at) / 0.2) * ease((at + 2.6 - t) / 0.4) for at, _ in POPS if at <= t < at + 2.6] or [0])
    ho *= (1 - pv)
    if k > 0 and p < 1: paste(img, HEADS[k - 1][1], W / 2, 290, (1 - p) * ho)
    paste(img, HEADS[k][1], W / 2, 290 + (0 if k else -40 * (1 - p)), p * ho)
    for at, im in POPS:
        if at <= t < at + 2.6:
            q = back((t - at) / 0.5); paste(img, im, W / 2, 290, min(1, ease((t - at) / 0.2)) * ease((at + 2.6 - t) / 0.4), 0.7 + 0.3 * min(q, 1.1))
    for a, b in SAVE_TIMES:
        if a <= t < b and t < DUR - 0.2:
            q = back((t - a) / 0.5); paste(img, SAVE, W / 2, 1480, min(1, ease((t - a) / 0.2)) * ease((b - t) / 0.3), 0.8 + 0.2 * min(q, 1.05))
    if t >= DUR - 0.2:
        q = ease((t - DUR) / 0.6); paste(img, CTA, W / 2, 900 + 30 * (1 - q), q, 0.95 + 0.05 * q)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("frames", n, "->", OUT)
