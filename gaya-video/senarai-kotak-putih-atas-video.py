"""Senarai teks kotak putih gaya IG story atas video lip-sync CH (bunyi asal) — tajuk atas kepala, senarai bawah dagu, video diulang 2x supaya sempat baca, CTA DM CANTIK di hujung. Teks asal (Indonesia, creator lain) ditulis semula dalam BM."""
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("in.mov", "reel-jaga-badan-jangan-gemuk.mp4")
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"; BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.7; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
RED = (200, 30, 60)
def boxlines(lines, size, col=(15, 15, 15), hl=None, pad=22, gap=-6):
    """kotak putih per baris (gaya IG), baris bertindih sedikit"""
    f = F(PF, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    ws = [d.textlength(l, font=f) for l in lines]; lh = int(size * 1.22)
    w = int(max(ws)) + pad * 2 + 20; h = lh * len(lines) + pad + 20
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); di = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x0 = (w - ws[i]) / 2 - pad; y0 = 10 + i * (lh + gap)
        ds.rounded_rectangle([x0, y0 + 6, x0 + ws[i] + pad * 2, y0 + lh + 6], 18, fill=(0, 0, 0, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    for i, l in enumerate(lines):
        x0 = (w - ws[i]) / 2 - pad; y0 = 10 + i * (lh + gap)
        di.rounded_rectangle([x0, y0, x0 + ws[i] + pad * 2, y0 + lh], 18, fill=(255, 255, 255))
    for i, l in enumerate(lines):
        y0 = 10 + i * (lh + gap)
        di.text((w / 2, y0 + lh / 2 + 2), l, font=f, fill=hl if (hl and i in hl[1]) else col, anchor="mm") if not hl else None
        if hl: di.text((w / 2, y0 + lh / 2 + 2), l, font=f, fill=hl[0] if i in hl[1] else col, anchor="mm")
    return im
def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if a <= 0.01 or sc <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

TITLE = boxlines(["Tolong jaga badan!", "Jangan gemuk."], 82, hl=(RED, [1]))
INTRO = boxlines(["Mungkin ni macam body shaming,", "tapi kalau anda gemuk:"], 54)
ITEMS = ["1. Nafas sesak", "2. Kolesterol tinggi", "3. Pakai barang mahal pun nampak murah", "4. Senang berpeluh",
         "5. Susah cari saiz baju", "6. Nampak lebih tua dari usia", "7. Senang rasa insecure"]
f = F(PF, 46); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
LI = [boxlines([s], 46, pad=18) for s in ITEMS]
def cta():
    im = Image.new("RGBA", (860, 300), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, 840, 286], 40, fill=(0, 0, 0, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    dd = ImageDraw.Draw(im); dd.rounded_rectangle([20, 14, 840, 274], 40, fill=(255, 255, 255))
    dd.text((430, 80), "Nak saya bantu kurus,", font=F(PF, 54), fill=(15, 15, 15), anchor="mm")
    dd.text((430, 142), "cantik & sihat?", font=F(PF, 54), fill=(15, 15, 15), anchor="mm")
    dd.rounded_rectangle([230, 182, 630, 256], 37, fill=RED); dd.text((430, 219), "DM “CANTIK”", font=F(BLK, 44), fill=(255, 255, 255), anchor="mm")
    return im
CTA = cta()

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", IN], capture_output=True, text=True).stdout)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", IN, "-vf", "hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.08,scale=1080:1920", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
FR = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); N = len(FR); TOTAL = N * 2 / FPS
T2 = N / FPS   # mula ulangan kedua
IT = [T2 + 0.3 + k * 0.85 for k in range(7)]; TC = TOTAL - 2.6
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-stream_loop", "1", "-i", IN, "-map", "0:v", "-map", "1:a", "-af", f"atrim=0:{TOTAL},afade=t=out:st={TOTAL-0.4}:d=0.4", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
for fi in range(N * 2):
    t = fi / FPS; img = Image.fromarray(FR[fi % N]).convert("RGBA")
    # tajuk atas kepala (frame 0 penuh) -> CTA di hujung
    if t < TC: paste(img, TITLE, CX, 470, a=1 - ease((t - TC + 0.3) / 0.3) if t > TC - 0.3 else 1)
    else: paste(img, CTA, CX, 470, sc=back((t - TC) / 0.4))
    # bawah dagu: intro (ulangan 1) -> senarai (ulangan 2)
    if t < T2:
        paste(img, INTRO, CX, 1230, sc=back((t - 0.6) / 0.4) if t >= 0.6 else 0, a=1 - ease((t - T2 + 0.3) / 0.3) if t > T2 - 0.3 else 1)
    else:
        for k in range(7):
            if t >= IT[k]: paste(img, LI[k], CX, 1145 + k * 64, sc=back((t - IT[k]) / 0.3))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", OUT, TOTAL)
