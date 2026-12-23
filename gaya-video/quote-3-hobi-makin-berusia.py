"""Quote atas video senyap (mirror selfie): "Makin berusia, kena ada 3 HOBI" — tajuk penuh frame 0 di dinding atas kepala,
3 kad hobi (krim + nombor emas + emoji) pop satu-satu di atas skirt bawah dagu, slow motion 0.8x, gred cerah, muzik lembut, tiada CTA."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN, OUT = "src.mp4", "reel-3-hobi-makin-berusia.mp4"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"; PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
GOLD, ESP, CREAM, CARA = (240, 196, 120), (58, 36, 26), (250, 243, 232), (176, 104, 52)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.7; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)
def stext(t, font, col):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font); pad = 34
    im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, 235), stroke_width=7); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(11)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col); return im
def card(n, pre, key, post, emo):
    f1, f2 = F(XB, 46), F(BLK, 50); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    parts = [(pre, f1, ESP), (key, f2, CARA), (post, f1, ESP)]; tw = sum(d.textlength(t, font=f) for t, f, _ in parts if t)
    w = int(tw) + 110 + 90 + 40; h = 100; im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, w + 20, h + 26], 50, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle([20, 18, w + 20, h + 18], 50, fill=CREAM)
    dr.ellipse([30, 28, 110, 108], fill=GOLD); dr.text((70, 68), str(n), font=F(BLK, 46), fill=ESP, anchor="mm")
    x = 132
    for t, f, c in parts:
        if t: dr.text((x, 70), t, font=f, fill=c, anchor="lm"); x += d.textlength(t, font=f)
    e = emoji(emo, 56); im.alpha_composite(e, (int(x + 18), 68 - e.height // 2)); return im
GV = "/root/.fonts/Great_Vibes_.woff2"; PFR = "/root/.fonts/Playfair_Display_wght_800_.woff2"
WHITE = (255, 255, 255); SOFT = (236, 228, 218)
def spaced(t, font, col, sp):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = sum(d.textlength(c, font=font) for c in t) + sp * (len(t) - 1)
    l, tp, r, bb = d.textbbox((0, 0), "HG", font=font); pad = 30
    im = Image.new("RGBA", (int(w) + pad * 2, bb - tp + pad * 2), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for L, fill, off in ((sh, (0, 0, 0, 190), 4), (im, None, 0)):
        x = pad; dd = ImageDraw.Draw(L)
        for c in t:
            dd.text((x, pad - tp + off), c, font=font, fill=fill or col); x += d.textlength(c, font=font) + sp
        if L is sh: im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    return im
T1 = stext("Makin berusia,", F(GV, 132), WHITE)
T2 = spaced("KENA ADA", F(PF, 40), SOFT, 14)
T3 = stext("3 Hobi", F(PFI, 120), WHITE)
def line(w): 
    im = Image.new("RGBA", (w + 20, 12), (0, 0, 0, 0)); ImageDraw.Draw(im).line([10, 6, w + 10, 6], fill=(255, 255, 255, 230), width=2); return im
LN = line(90)
def item(n, pre, key):
    num = stext(n, F(GV, 110), WHITE); a = spaced(pre, F(PF, 28), SOFT, 9); k = stext(key, F(PFI, 66), WHITE)
    w = num.width - 40 + max(a.width, k.width); h = max(num.height, a.height + k.height - 40)
    im = Image.new("RGBA", (w + 10, h), (0, 0, 0, 0)); im.alpha_composite(num, (0, (h - num.height) // 2 + 4))
    x = num.width - 40; im.alpha_composite(a, (x + 6, h // 2 - a.height + 22)); im.alpha_composite(k, (x, min(h // 2 - 26, h - k.height))); return im
CARDS = [(2.4, item("1", "UNTUK", "sihatkan kita"), 1195),
         (5.6, item("2", "UNTUK", "tenangkan jiwa"), 1318),
         (8.8, item("3", "UNTUK", "persediaan persaraan"), 1441)]
END = stext("anda dah ada ketiga-tiga?", F(GV, 62), WHITE)
END_T = 11.8
yy = np.arange(H, dtype=np.float32)
al = np.clip(1 - np.abs(yy - 430) / 260, 0, 1) * 0.42 + np.clip((yy - 1150) / 200, 0, 1) * np.clip((1800 - yy) / 120, 0, 1) * 0.35
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat((al * 255).astype(np.uint8)[:, None], W, 1)]), "RGBA")
SLOW = 1.25; HOLD = 1.5
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", IN], capture_output=True, text=True).stdout) * SLOW
TOTAL = DUR + HOLD; NT = int(TOTAL * FPS)
VF = (f"setpts={SLOW}*PTS,fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,"
      "bilateral=sigmaS=5:sigmaR=0.06,eq=contrast=1.04:saturation=1.2:brightness=0.04:gamma=1.08,colorbalance=rs=0.03:rm=0.03:bm=-0.02,unsharp=5:5:0.4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "music.wav", "-af", f"aecho=0.8:0.6:60:0.2,lowpass=f=6000,atrim=0:{TOTAL},loudnorm=I=-18:TP=-1.5,afade=t=in:d=0.5,afade=t=out:st={TOTAL - 1.5}:d=1.5", "-ar", "48000", "mix.wav"], check=True)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", IN, "-vf", VF, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "mix.wav",
    "-map", "0:v", "-map", "1:a", "-shortest", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
last = None
for fi in range(NT):
    t = fi / FPS; b = dec.stdout.read(W * H * 3)
    if len(b) == W * H * 3: last = b
    img = Image.frombytes("RGB", (W, H), last).convert("RGBA"); img.alpha_composite(SCRIM)
    pul = 1 + 0.015 * np.sin(t * 3)
    paste(img, T1, CX, 330); paste(img, T2, CX, 440); paste(img, LN, CX - 190, 442); paste(img, LN, CX + 190, 442); paste(img, T3, CX, 525, 1, pul)
    for t0, im, y in CARDS:
        if t >= t0: q = (t - t0) / 0.45; paste(img, im, CX, y + 30 * (1 - ease(q)), ease(q))
    if t >= END_T: q = (t - END_T) / 0.5; paste(img, END, CX, 1548, ease(q))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print("done", TOTAL)
