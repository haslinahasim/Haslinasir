"""Video makan CH (senyap) + teks ayat CH muncul perkataan demi perkataan di bahagian bawah (elak muka), muzik lembut.
Perkataan dalam *...* = kata kunci (Playfair Italic emas, lebih besar)."""
import subprocess, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC = sys.argv[1]; OUT = "reel-semua-orang-nak-kurus.mp4"
W, H, FPS, DUR = 1080, 1920, 30, 79.3
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"; BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
CREAM, GOLD, ESP, CARAMEL = (255, 248, 238), (240, 196, 120), (58, 36, 26), (184, 124, 74)
CX = (W - 60) / 2
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
SEG = [(0.0, 3.6, "Semua orang nak *kurus,*", 1.5),
       (3.6, 6.8, "semua orang nak *sihat.*", 1.5),
       (6.8, 10.4, "Semua orang tahu cara nak *kurus,*", 1),
       (10.4, 14.0, "semua orang tahu cara nak *bersenam.*", 1),
       (14.0, 19.0, "Semua orang tahu ini semua adalah fakta-fakta untuk *kurus, cantik, sihat.*", 1),
       (19.0, 22.0, "Tapi *kenapa* tak menjadi?", 1.25),
       (22.0, 25.0, "Kenapa tak boleh *kurus?*", 1.25),
       (25.0, 29.0, "Sebab you cuba jadi *orang lain.*", 1.1),
       (29.0, 33.4, "You cuba untuk tukar gaya hidup secara *ekstrem,*", 1),
       (33.4, 37.6, "menyebabkan you tak mampu nak *bertahan.*", 1),
       (37.6, 43.0, "Kita ni orang *Malaysia,* tahu makanan apa yang kita selalu makan.", 1),
       (43.0, 46.2, "It's not about *food,*", 1.25),
       (46.2, 50.8, "it's about how many *calories in, calories out.*", 1),
       (50.8, 55.6, "Learn to accept the fact, Malaysia makanan *sedap.*", 1),
       (55.6, 58.8, "Jadi kita kena buat *apa?*", 1.25),
       (58.8, 63.4, "Kena dapatkan *bantuan,* kena dapatkan *community.*", 1),
       (63.4, 69.2, "Sebab tu adanya macam-macam *community* untuk bantu *support our journey.*", 1)]
CTA_AT = 69.2

def tokens(s):
    out, hl = [], False
    for w in s.split():
        st = w.startswith("*"); w2 = w.strip("*")
        if st: hl = True
        out.append((w2, hl))
        if w.endswith("*") or w.endswith("*,") : hl = False
    return out

def layout(text, sc):
    toks = tokens(text); fb, fh = F(XB, int(62 * sc)), F(PFI, int(76 * sc))
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); sp = d.textlength(" ", font=fb)
    lines, cur, cw = [], [], 0
    for w, hl in toks:
        f = fh if hl else fb; ww = d.textlength(w, font=f)
        if cur and cw + sp + ww > 860: lines.append((cur, cw)); cur, cw = [], 0
        cur.append((w, hl, f, ww)); cw += (sp if len(cur) > 1 else 0) + ww
    lines.append((cur, cw))
    lh = int(92 * sc); items = []
    for li, (ws, lw) in enumerate(lines):
        x = CX - lw / 2
        for w, hl, f, ww in ws: items.append((w, hl, f, x, li * lh)); x += ww + sp
    return items, len(lines) * lh, lh

def word_img(w, hl, f):
    asc, desc = f.getmetrics(); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(w, font=f); pad = 26
    im = Image.new("RGBA", (int(tw) + pad * 2 + 20, asc + desc + pad * 2), (0, 0, 0, 0)); org = (pad, pad + asc)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((org[0], org[1] + 4), w, font=f, fill=(0, 0, 0, 230), anchor="ls"); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((org[0], org[1] + 2), w, font=f, fill=(0, 0, 0, 255), anchor="ls"); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)))
    ImageDraw.Draw(im).text(org, w, font=f, fill=GOLD if hl else CREAM, anchor="ls"); return im, pad, pad + asc   # (img, x-offset, baseline offset)

PRE = []
for a, b, text, sc in SEG:
    items, h, lh = layout(text, sc)
    PRE.append([(word_img(w, hl, f), x, y, lh, hl) for w, hl, f, x, y in items] + [h])

# scrim bawah supaya teks jelas (gradient, bukan panel)
yy = np.arange(H)[:, None]; al = np.clip((yy - 1050) / 380, 0, 1) * 150
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat(al, W, 1).astype(np.uint8)]), "RGBA")

def cta_card():
    im = Image.new("RGBA", (W, 470), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([100, 30, W - 160, 450], 48, fill=(0, 0, 0, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([100, 14, W - 160, 434], 48, fill=(255, 250, 242), outline=CARAMEL, width=5)
    d.text((CX, 85), "So if you're really interested", font=F(XB, 50), fill=ESP, anchor="mm")
    d.text((CX, 150), "to be part of our", font=F(XB, 50), fill=ESP, anchor="mm")
    d.text((CX, 235), "coaching system,", font=F(PFI, 82), fill=CARAMEL, anchor="mm")
    d.rounded_rectangle([CX - 190, 310, CX + 190, 400], 45, fill=ESP); d.text((CX, 355), "DM me", font=F(BLK, 58), fill=CREAM, anchor="mm")
    return im
CTA = cta_card()

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if a <= 0: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"scale={W}:{H}:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.12:brightness=0.02,fps={FPS}",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-stream_loop", "-1", "-i", "music_soft.wav", "-map", "0:v", "-map", "1:a",
    "-af", f"loudnorm=I=-20:TP=-2,afade=t=in:d=1,afade=t=out:st={DUR - 2.5}:d=2.5", "-t", str(DUR),
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3 or n >= DUR * FPS: break
    t = n / FPS; img = Image.frombytes("RGB", (W, H), raw).convert("RGBA")
    img.alpha_composite(SCRIM)
    for (a, b, text, sc), pre in zip(SEG, PRE):
        if not (a <= t < b): continue
        h = pre[-1]; y0 = 1300 - h / 2; nw = len(pre) - 1; step = min(0.16, 1.4 / max(nw, 1)); o = ease((b - t) / 0.25)
        for k, ((wim, ox, oy), x, y, lh, hl) in enumerate(pre[:-1]):
            lt = t - a - k * step; e = ease(lt / 0.22)
            if e <= 0: continue
            base = y0 + y + lh * 0.72 + 18 * (1 - e)
            paste(img, wim, x - ox + wim.width / 2, base - oy + wim.height / 2, e * o)
    if t >= CTA_AT:
        p = ease((t - CTA_AT) / 0.5); paste(img, CTA, W / 2, 1335 + 40 * (1 - p), p, 0.86 + 0.04 * p)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("->", OUT, n / FPS)
