"""Pengambilan kalori -> keadaan anda: animated Malay table, rows filled one by one with a short explanation, then CTA."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, OUT = 1080, 1920, 30, "reel-kalori-keadaan.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
BD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK, INK = (255, 255, 255), (255, 214, 120), (255, 160, 190), (30, 30, 36)
RED, ORG, GRN, BLU = (215, 50, 50), (230, 130, 30), (40, 150, 70), (40, 110, 200)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
CX = (W - 60) / 2

ROWS = [("0 kalori", "Berpuasa", RED, "Itu puasa. Noktah."),
        ("500 kalori", "Kebuluran", RED, "Itu bukan makan bersih, itu kebuluran."),
        ("1,000 kalori", "Kurang zat", RED, "Jelas badan kekurangan zat."),
        ("1,200 kalori", "Mod bertahan", RED, "Badan masuk mod jimat tenaga."),
        ("1,500 kalori", "Sangat kurus", ORG, "Kurus & berdisiplin… tapi selalu lapar."),
        ("1,700 kalori", "Makan ringan", GRN, "Dengan sayur & buah, ini boleh jadi sihat."),
        ("1,800 – 2,000", "Purata wanita", GRN, "Purata harian normal untuk wanita."),
        ("2,000 – 2,200", "Purata lelaki", GRN, "Purata lelaki. Tenaga stabil setiap hari."),
        ("2,500 kalori", "Banyak bergerak", BLU, "Untuk yang aktif & banyak bergerak."),
        ("2,800 kalori", "Kerja fizikal berat", BLU, "Kerja berat atau gaya hidup sangat aktif."),
        ("3,000 kalori", "Fasa bulking", BLU, "Biasanya sedang dalam fasa bulking."),
        ("3,500 kalori", "Atlet profesional", BLU, "Biasa untuk atlet profesional."),
        ("5,000 kalori", "Latihan Ironman", BLU, "Hampir mustahil, kecuali latihan Ironman!")]
T0, STEP = 2.2, 2.9
Q_AT = T0 + len(ROWS) * STEP + 0.3; CTA_AT = Q_AT; TOTAL = CTA_AT + 4.5

# ---------- static parts ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
g = np.exp(-(((xx - W / 2) / 800) ** 2 + ((yy - 800) / 1000) ** 2))[..., None]
BG = Image.fromarray(np.clip(np.array([28, 24, 30]) + g * np.array([40, 30, 36]), 0, 255).astype(np.uint8)).convert("RGBA")
TX, TW, RY0, RH = 90, 840, 390, 70           # table x, width, first row y, row height
C1 = 330                                      # calories column width
def shadow(im, xy, t, f, fill, anchor="mm"):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0], xy[1] + 4), t, font=f, fill=(0, 0, 0, 220), anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7))); ImageDraw.Draw(im).text(xy, t, font=f, fill=fill, anchor=anchor)
TABLE = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(TABLE)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([TX - 10, 300, TX + TW + 10, RY0 + len(ROWS) * RH + 20], 30, fill=(0, 0, 0, 170))
TABLE.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
d.rounded_rectangle([TX, 300, TX + TW, RY0 + len(ROWS) * RH + 10], 26, fill=(250, 248, 242))
d.rounded_rectangle([TX, 300, TX + TW, RY0], 26, fill=(60, 55, 66)); d.rectangle([TX, RY0 - 26, TX + TW, RY0], fill=(60, 55, 66))
d.text((TX + C1 / 2, 345), "Kalori sehari", font=F(XB, 34), fill=WHITE, anchor="mm")
d.text((TX + C1 + (TW - C1) / 2, 345), "Maksudnya", font=F(XB, 34), fill=WHITE, anchor="mm")
for i, (cal, _, _, _) in enumerate(ROWS):
    y = RY0 + i * RH
    if i % 2: d.rectangle([TX, y, TX + TW, y + RH], fill=(240, 237, 230))
    d.line([(TX, y), (TX + TW, y)], fill=(215, 210, 200), width=2)
    d.text((TX + 30, y + RH / 2), cal, font=F(BD, 34), fill=INK, anchor="lm")
d.line([(TX + C1, 300), (TX + C1, RY0 + len(ROWS) * RH + 10)], fill=(200, 195, 185), width=2)
TITLE = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
shadow(TITLE, (W / 2, 110), "Kalori sehari anda", F(PF, 76), WHITE)
shadow(TITLE, (W / 2, 205), "apa maksudnya untuk badan anda?", F(PFI, 58), GOLD)
NOTE = Image.new("RGBA", (W, 50), (0, 0, 0, 0)); shadow(NOTE, (W / 2, 25), "Anggaran umum. Keperluan setiap orang berbeza.", F(BD, 26), (200, 200, 205))

def bubble(t, col):
    f = F(XB, 44); dd = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = min(900, int(dd.textlength(t, font=f)) + 80)
    while dd.textlength(t, font=f) > 820: f = F(XB, f.size - 2)
    im = Image.new("RGBA", (W, 150), (0, 0, 0, 0)); s2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(s2).rounded_rectangle([(W - w) / 2, 26, (W + w) / 2, 136], 50, fill=(0, 0, 0, 150)); im.alpha_composite(s2.filter(ImageFilter.GaussianBlur(10)))
    d2 = ImageDraw.Draw(im); d2.rounded_rectangle([(W - w) / 2, 18, (W + w) / 2, 128], 50, fill=WHITE, outline=col, width=5)
    d2.text((W / 2, 73), t, font=f, fill=INK, anchor="mm"); return im
BUB = [bubble(r[3], r[2]) for r in ROWS]
MEAN = []
for cal, m, col, _ in ROWS:
    im = Image.new("RGBA", (TW - C1, RH), (0, 0, 0, 0)); ImageDraw.Draw(im).text((30, RH / 2), m, font=F(XB, 34), fill=col, anchor="lm"); MEAN.append(im)
QUEST = Image.new("RGBA", (W, 330), (0, 0, 0, 0))
shadow(QUEST, (CX, 80), "Jujur…", F(GV, 120), PINK)
shadow(QUEST, (CX, 200), "Anda makan berapa", F(PF, 76), WHITE)
shadow(QUEST, (CX, 290), "kalori sehari?", F(BLK, 86), GOLD)
def cta():
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 8, W - 170, 410], 44, fill=(30, 14, 22, 235), outline=GOLD + (170,), width=3)
    d.text((CX, 70), "Berapa anda makan", font=F(PF, 60), fill=WHITE, anchor="mm")
    d.text((CX, 145), "kalori sehari?", font=F(PF, 64), fill=WHITE, anchor="mm")
    g2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g2).text((CX, 240), "Nak saya bantu?", font=F(GV, 96), fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g2.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 240), "Nak saya bantu?", font=F(GV, 96), fill=PINK, anchor="mm")
    d.rounded_rectangle([CX - 220, 320, CX + 220, 392], 36, fill=(225, 30, 40))
    d.text((CX, 357), "DM “CANTIK”", font=F(BLK, 46), fill=WHITE, anchor="mm"); return im
CTA = cta()

def paste(base, im, x, y, a=1.0, sc=1.0, center=False):
    if sc != 1: w0, h0 = im.size; im = im.resize((max(1, int(w0 * sc)), max(1, int(h0 * sc))), Image.LANCZOS); x += (w0 - im.width) / 2; y += (h0 - im.height) / 2
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(x), int(y); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a", "-shortest",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    t = n / FPS; img = BG.copy()
    tout = ease((CTA_AT - t) / 0.5)
    paste(img, TITLE, 0, 0 + 30 * (1 - ease(t / 0.6)), ease(t / 0.6) * tout)
    pt = ease((t - 0.5) / 0.7); paste(img, TABLE, 0, 60 * (1 - pt), pt * tout)
    cur = min(int((t - T0) // STEP), len(ROWS) - 1) if T0 <= t < Q_AT else None
    for i in range(len(ROWS)):
        at = T0 + i * STEP
        if t < at: break
        y = RY0 + i * RH + 60 * (1 - pt)
        if cur == i:   # highlight the current row
            hl = Image.new("RGBA", (TW + 16, RH + 8), (0, 0, 0, 0)); ImageDraw.Draw(hl).rounded_rectangle([0, 0, TW + 15, RH + 7], 14, outline=GOLD + (255,), width=6, fill=(255, 214, 120, 60))
            paste(img, hl, TX - 8, y - 4, ease((t - at) / 0.3) * tout)
        p = ease((t - at - 0.15) / 0.35); paste(img, MEAN[i], TX + C1 - 25 * (1 - p), y, p * tout)
    if cur is not None:
        lt = t - (T0 + cur * STEP); p = ease((lt - 0.2) / 0.35) * ease((STEP - lt) / 0.25)
        paste(img, BUB[cur], 0, 1330 + 20 * (1 - p), p)
    paste(img, NOTE, 0, 1480, ease((t - 1.5) / 0.5) * tout)
    if False:   # closing question over dimmed table
        p = ease((t - Q_AT) / 0.5); dim = Image.new("RGBA", (W, H), (10, 8, 12, int(228 * p))); img.alpha_composite(dim)
        paste(img, QUEST, 0, 640 + 30 * (1 - p), p * ease((CTA_AT + 0.3 - t) / 0.3))
    if t >= CTA_AT:
        p = ease((t - CTA_AT - 0.2) / 0.6); img.alpha_composite(Image.new("RGBA", (W, H), (10, 8, 12, int(150 * ease((t - CTA_AT) / 0.5))))); paste(img, CTA, 0, 840 + 40 * (1 - p), p)
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(TOTAL, 1), "s")
