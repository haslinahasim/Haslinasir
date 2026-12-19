"""5 kebaikan senaman selain kurus (klien: "content lain", tiada ayat Ladies Private Workout) — slow motion 0.6x (klip 60fps terus; klip 30fps minterpolate dulu), hook "5 KEBAIKAN SENAMAN selain kurus" frame 0, KEBAIKAN #1–#5 satu babak 2 bar 128 BPM, ayat klien "Sebab kurus ni kena jaga PEMAKANAN / Senaman adalah BONUS!", CTA DM CANTIK, kad penutup kabur, transition punch-zoom + flash, muzik rancak dijana sendiri, gred cerah & saturasi."""
import math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS, OUT = 1080, 1920, 30, "reel-5-kebaikan-senaman.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
PINK, HOT, WHITE, DARK, YEL = (236, 120, 170), (255, 70, 150), (255, 255, 255), (30, 12, 24), (255, 214, 10)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.8; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def emoji(e, size):
    im = Image.new("RGBA", (180, 180), (0, 0, 0, 0)); ImageDraw.Draw(im).text((90, 90), e, font=F(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)
def stext(t, font, col, st=0):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font, stroke_width=st); p = 30
    im = Image.new("RGBA", (r - l + 2 * p, b - tp + 2 * p), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((p - l, p - tp + 6), t, font=font, fill=(0, 0, 0, 200), stroke_width=st + 4); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).text((p - l, p - tp), t, font=font, fill=col, stroke_width=st, stroke_fill=DARK); return im
def pill(t, font, fg, bg, padx=40, icon=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=font); h = int(font.size * 1.8); ic = emoji(icon, int(font.size * 1.1)) if icon else None
    iw = ic.width + 14 if ic else 0; w = int(tw) + iw + padx * 2
    im = Image.new("RGBA", (w + 20, h + 24), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 16, w + 10, h + 16], h // 2, fill=(0, 0, 0, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, w + 10, h + 10], h // 2, fill=bg)
    if ic: im.alpha_composite(ic, (10 + padx, int(10 + h / 2 - ic.height / 2)))
    d.text((10 + padx + iw + tw / 2, 10 + h / 2), t, font=font, fill=fg, anchor="mm"); return im
T1 = stext("LADIES", F(BLK, 170), HOT, 6); T2 = stext("PRIVATE WORKOUT", F(BLK, 96), WHITE, 5)
LOC = pill("Area Gombak", F(BLK, 50), DARK, WHITE, icon="📍")
def cta2():
    f1, f2 = F(XB, 40), F(BLK, 58); l1 = "Nak saya bantu kurus, cantik & sihat?"; l2 = "DM \u201cCANTIK\u201d"
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = int(max(d.textlength(l1, font=f1), d.textlength(l2, font=f2))) + 80
    im = Image.new("RGBA", (w + 30, 190), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 22, w + 15, 178], 40, fill=(0, 0, 0, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([15, 12, w + 15, 168], 40, fill=HOT)
    d.text((15 + w / 2, 58), l1, font=f1, fill=WHITE, anchor="mm"); d.text((15 + w / 2, 122), l2, font=f2, fill=YEL, anchor="mm", stroke_width=2, stroke_fill=DARK); return im
CTA = cta2()
def etext(t, font, col, st, e=None):
    im = stext(t, font, col, st)
    if not e: return im
    ic = emoji(e, int(font.size * 0.95)); out = Image.new("RGBA", (im.width + ic.width - 10, max(im.height, ic.height)), (0, 0, 0, 0))
    out.alpha_composite(im, (0, (out.height - im.height) // 2)); out.alpha_composite(ic, (im.width - 20, (out.height - ic.height) // 2)); return out
H1 = stext("5 KEBAIKAN", F(BLK, 128), HOT, 6); H2 = stext("SENAMAN", F(BLK, 112), WHITE, 6); H3 = etext("selain kurus", F(PFI, 84), YEL, 3, "😉")
TAG = pill("Ladies Private Workout · Gombak", F(BLK, 38), DARK, WHITE, icon="📍")
HDR = pill("5 KEBAIKAN SENAMAN", F(BLK, 40), WHITE, HOT)
BEN = [("Badan lebih", "BERTENAGA", "⚡", YEL), ("Tidur", "LEBIH LENA", "😴", (130, 200, 255)), ("Mood lebih baik,", "KURANG STRES", "😊", (90, 230, 170)),
       ("Badan lebih", "KUAT & TEGAP", "💪", HOT), ("Lebih", "YAKIN DIRI", "✨", YEL)]
BIM = [(pill(f"KEBAIKAN #{i + 1}", F(BLK, 44), DARK, YEL), stext(a, F(BLK, 74), WHITE, 4), etext(b, F(BLK, 112), c, 6, e)) for i, (a, b, e, c) in enumerate(BEN)]
BIM = [(p, a, b if b.width < 900 else b.resize((900, int(b.height * 900 / b.width)), Image.LANCZOS)) for p, a, b in BIM]
S1 = stext("Sebab kurus ni", F(BLK, 74), WHITE, 4); S2 = etext("kena jaga PEMAKANAN", F(BLK, 80), YEL, 5, "🥗"); S3 = etext("Senaman adalah BONUS!", F(BLK, 80), HOT, 5, "🎁")
S2, S3 = [x if x.width < 920 else x.resize((920, int(x.height * 920 / x.width)), Image.LANCZOS) for x in (S2, S3)]
END1 = stext("LADIES", F(BLK, 150), HOT, 6); END2 = stext("PRIVATE WORKOUT", F(BLK, 90), WHITE, 5)

B = 60 / 128; SEG = 8 * B   # 2 bar setiap klip
CLIPS = [("c1.mov", 0.2), ("c3.mov", 0.2), ("c2.mov", 0.2), ("c3.mov", 4.4), ("c2.mov", 4.4), ("c3.mov", 8.6), ("c3.mov", 12.8)]
NC = len(CLIPS); T_END = NC * SEG; TOTAL = T_END + 2.75
SLOW = 0.6
VF = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,bilateral=sigmaS=5:sigmaR=0.06,eq=contrast=1.04:saturation=1.3:brightness=0.05:gamma=1.1,colorbalance=rs=0.03:rm=0.04:bm=-0.02,unsharp=5:5:0.4"
def frames(path, ss, dur):
    pre = ("minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:vsbmc=1," if path == "c3.mov" else "") + f"setpts=PTS/{SLOW},"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", f"{dur * SLOW + 0.1:.3f}", "-i", path, "-t", f"{dur:.3f}", "-vf", pre + VF, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    last = None
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        last = np.frombuffer(b, np.uint8).reshape(H, W, 3); yield last
def zoom(im, z, dx=0):
    if z <= 1.001 and not dx: return im
    cw, ch = W / z, H / z; x0 = (W - cw) / 2 + dx; y0 = (H - ch) / 2
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "music_rancak.wav",
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0; lastimg = None
def emit(img):
    global n; enc.stdin.write(img.convert("RGB").tobytes()); n += 1
for ci, (path, ss) in enumerate(CLIPS):
    for k, fr in enumerate(frames(path, ss, SEG + 0.1)):
        t = n / FPS
        if t >= (ci + 1) * SEG - 1e-6: break
        lt = t - ci * SEG; img = Image.fromarray(fr)
        # beat zoom halus + transition masuk (punch-zoom, kabur, flash)
        beat = (t % B) / B; z = 1.04 + 0.025 * (1 - ease(beat / 0.35))
        if ci > 0 and lt < 0.35:
            q = lt / 0.35; z += 0.22 * (1 - ease(q)); img = zoom(img, z, dx=(1 - ease(q)) * 60 * (1 if ci % 2 else -1))
            img = img.filter(ImageFilter.GaussianBlur(8 * (1 - ease(q))))
        else: img = zoom(img, z)
        if ci < NC - 1 and lt > SEG - 0.2:   # zoom keluar sebelum potong
            q = (lt - (SEG - 0.2)) / 0.2; img = zoom(img, 1 + 0.12 * q).filter(ImageFilter.GaussianBlur(6 * q))
        img = img.convert("RGBA")
        if ci > 0 and lt < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - lt / 0.12)))))
        lastimg = img.copy()
        # tulisan
        pulse = 1 + 0.03 * (1 - ease(beat / 0.4))
        if ci == 0:   # hook penuh frame 0
            o = 1 - ease((lt - SEG + 0.25) / 0.25); paste(img, H1, CX, 390, o, pulse); paste(img, H2, CX, 530, o); paste(img, H3, CX, 650, o)
        elif ci <= 5:
            p, a, b = BIM[ci - 1]; o = 1 - ease((lt - SEG + 0.2) / 0.2); paste(img, HDR, CX, 330, 1)
            q = (lt - 0.1) / 0.35; paste(img, p, CX, 450, o * ease(q), back(q)); q = (lt - 0.25) / 0.35; paste(img, a, CX, 560, o * ease(q), back(q))
            q = (lt - 0.45) / 0.35; paste(img, b, CX, 680, o * ease(q), back(q) * pulse)
        else:
            for k, (im, y) in enumerate([(S1, 420), (S2, 545), (S3, 680)]):
                q = (lt - 0.1 - 0.5 * k) / 0.35; paste(img, im, CX, y, ease(q), back(q) * (pulse if k == 2 else 1))
            q2 = (lt - 1.8) / 0.35; paste(img, CTA, CX, 1430, ease(q2), back(q2) * pulse)
        emit(img)
# kad penutup — kaburkan frame terakhir
base = lastimg.filter(ImageFilter.GaussianBlur(18)); base.alpha_composite(Image.new("RGBA", (W, H), (20, 8, 16, 110)))
while n < TOTAL * FPS:
    t = n / FPS; lt = t - T_END; img = base.copy(); beat = (t % B) / B; pulse = 1 + 0.03 * (1 - ease(beat / 0.4))
    for im, y, d in [(S1, 640, 0), (S2, 765, 0.1), (S3, 900, 0.2), (CTA, 1110, 0.35)]:
        q = (lt - d) / 0.35; paste(img, im, CX, y, ease(q), back(q) * (pulse if im is CTA else 1))
    emit(img)
enc.stdin.close(); enc.wait(); print("done", OUT, n / FPS)
