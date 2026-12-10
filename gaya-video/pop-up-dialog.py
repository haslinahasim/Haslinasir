"""Skit 'duit' -> NAK KURUS: vertical side texts pop on each 'duit', slide off at 'letak tepi', slide back at the punchline.
Original audio kept, punch zoom on beats, CTA end card."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SRC, OUT = 1080, 1920, 30, "in.mov", "reel-nak-kurus-dialog.mp4"
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"
PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, YEL, GOLD, PINK, RED = (255, 255, 255), (255, 225, 50), (255, 214, 120), (255, 160, 190), (225, 30, 40)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c1 = 1.8; return 1 + (c1 + 1) * (v - 1) ** 3 + c1 * (v - 1) ** 2
CX = (W - 60) / 2
END = 3.6
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)

EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 10), ch, font=EMO, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)
def bubble(text, size, tail, emo=None):
    """White comic speech bubble; tail = 'bl' (bottom-left), 'br' (bottom-right) or 'b' (bottom centre) pointing at the speaker."""
    f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(text, font=f)
    ew = int(size * 1.0) if emo else 0
    bw, bh = int(d.textlength(text + ' ', font=f) + ew + 80), int(size * 1.75); pad = 40
    im = Image.new("RGBA", (bw + pad * 2, bh + pad * 2 + 70), (0, 0, 0, 0))
    x0, y0, x1, y1 = pad, pad, pad + bw, pad + bh
    tx = {"bl": x0 + bw * 0.25, "br": x0 + bw * 0.75, "b": x0 + bw * 0.5}[tail]; tip = {"bl": -45, "br": 45, "b": 0}[tail]
    tri = [(tx - 34, y1 - 6), (tx + 34, y1 - 6), (tx + tip, y1 + 62)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.rounded_rectangle([x0, y0 + 10, x1, y1 + 10], bh // 2, fill=(0, 0, 0, 120)); ds.polygon([(x, y + 10) for x, y in tri], fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.polygon(tri, fill=(25, 25, 30)); d.rounded_rectangle([x0, y0, x1, y1], bh // 2, fill=(25, 25, 30))
    inner = [(tx - 25, y1 - 12), (tx + 25, y1 - 12), (tx + tip * 0.78, y1 + 46)]
    d.polygon(inner, fill=WHITE); d.rounded_rectangle([x0 + 6, y0 + 6, x1 - 6, y1 - 6], bh // 2 - 6, fill=WHITE)
    words = text.split(" "); x = x0 + 45; cy = (y0 + y1) / 2
    for i, wd in enumerate(words):
        col = (230, 40, 90) if wd.upper().startswith("KURUS") else (25, 25, 30)
        d.text((x, cy), wd, font=f, fill=col, anchor="lm"); x += d.textlength(wd + " ", font=f)
    if emo: im.alpha_composite(emoji(emo, ew - 10), (int(x - 5), int(cy - (ew - 10) / 2)))
    return im
def bubble2(lines, size, emo=None, up=False):
    """Two-line speech bubble, tail at bottom centre; words starting with KURUS in pink."""
    f = F(BLK, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); ew = int(size * 1.0) if emo else 0
    lw = [d.textlength(l + (" " if (emo and i == len(lines) - 1) else ""), font=f) + (ew if (emo and i == len(lines) - 1) else 0) for i, l in enumerate(lines)]
    bw, lh = int(max(lw) + 110), int(size * 1.22); bh = lh * len(lines) + int(size * 0.7); pad = 40
    im = Image.new("RGBA", (bw + pad * 2, bh + pad * 2 + 70), (0, 0, 0, 0)); x0, y0, x1, y1 = pad, pad + (70 if up else 0), pad + bw, pad + bh + (70 if up else 0)
    tx = x0 + bw * 0.5; tri = [(tx - 34, y0 + 6), (tx + 34, y0 + 6), (tx, y0 - 62)] if up else [(tx - 34, y1 - 6), (tx + 34, y1 - 6), (tx, y1 + 62)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.rounded_rectangle([x0, y0 + 10, x1, y1 + 10], 60, fill=(0, 0, 0, 120)); ds.polygon([(x, y + 10) for x, y in tri], fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
    d.polygon(tri, fill=(25, 25, 30)); d.rounded_rectangle([x0, y0, x1, y1], 60, fill=(25, 25, 30))
    d.polygon([(tx - 25, y0 + 12), (tx + 25, y0 + 12), (tx, y0 - 46)] if up else [(tx - 25, y1 - 12), (tx + 25, y1 - 12), (tx, y1 + 46)], fill=WHITE); d.rounded_rectangle([x0 + 6, y0 + 6, x1 - 6, y1 - 6], 54, fill=WHITE)
    for i, l in enumerate(lines):
        cy = y0 + size * 0.35 + lh * (i + 0.5); x = (x0 + x1) / 2 - lw[i] / 2
        for wd in l.split(" "):
            col = (230, 40, 90) if wd.upper().startswith("KURUS") else (25, 25, 30)
            d.text((x, cy), wd, font=f, fill=col, anchor="lm"); x += d.textlength(wd + " ", font=f)
        if emo and i == len(lines) - 1: im.alpha_composite(emoji(emo, ew - 10), (int(x - 5), int(cy - (ew - 10) / 2)))
    return im
# (time, bubble, x, y, tilt)
BUBS = [(1.76, bubble("Nak kurus!", 64, "br", "🥺"), 310, 330, 4),
        (3.40, bubble("Nak KURUS!!", 64, "bl", "😤"), 700, 470, -4),
        (4.34, bubble("NAK KURUS!!!", 80, "b", "😭"), 500, 1060, 0)]
OUT_T, BACK_T = 5.44, 7.56
BEATS = [1.76, 3.40, 4.34, 7.56]
FINAL = (7.56, bubble2(["Kurus yang telah lama", "saya cuba dapatkan tu!"], 58, "😂", up=True), 500, 960, 0)
def cta():
    im = Image.new("RGBA", (W, 430), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 8, W - 170, 420], 44, fill=(30, 14, 22, 235), outline=GOLD + (170,), width=3)
    d.text((CX, 75), "Duit penting…", font=F(PF, 60), fill=WHITE, anchor="mm")
    d.text((CX, 150), "tapi nak kurus lagi penting!", font=F(PFI, 50), fill=GOLD, anchor="mm")
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((CX, 245), "Nak saya bantu?", font=F(GV, 92), fill=PINK + (190,), anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
    d.text((CX, 245), "Nak saya bantu?", font=F(GV, 92), fill=PINK, anchor="mm")
    d.rounded_rectangle([CX - 220, 320, CX + 220, 395], 37, fill=RED); d.text((CX, 357), "DM “CANTIK”", font=F(BLK, 46), fill=WHITE, anchor="mm")
    return im
CTA = cta()

def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

def state(t, t_in):
    """(alpha, x-offset) for a strip that pops in at t_in, slides out at OUT_T and back at BACK_T."""
    if t < t_in: return 0, 0, 1
    if t < OUT_T: q = back((t - t_in) / 0.35); return min(1, ease((t - t_in) / 0.15)), 0, 0.6 + 0.4 * min(q, 1.1)
    if t < BACK_T: o = ease((t - OUT_T) / 0.45); return 1 - o * 0.0, 520 * o, 1
    o = ease((t - BACK_T) / 0.4); return 1, 520 * (1 - o), 1

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.08:brightness=0.02,tpad=stop_mode=clone:stop_duration={END}",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", SRC, "-map", "0:v", "-map", "1:a", "-af", f"loudnorm=I=-15:TP=-1.5,apad,afade=t=out:st={DUR - 0.3}:d={END}", "-t", str(DUR + END),
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; fr = Image.frombytes("RGB", (W, H), raw)
    z = 1.0
    for bt in BEATS:
        if bt <= t < bt + 0.4: z = 1 + 0.08 * (1 - (t - bt) / 0.4) ** 2
    if z > 1.001:
        cw, ch = int(W / z), int(H / z); x0, y0 = (W - cw) // 2, int((H - ch) * 0.35)
        fr = fr.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
    img = fr.convert("RGBA")
    if t < DUR:
        for bt, im, bx, by, tilt in BUBS:
            if bt <= t < OUT_T + 0.3:
                if t < OUT_T: q = back((t - bt) / 0.4); a = min(1, ease((t - bt) / 0.12)); sc = 0.3 + 0.7 * min(q, 1.12)
                else: o = ease((t - OUT_T) / 0.3); a = 1 - o; sc = 1 - 0.6 * o
                r = im.rotate(tilt * (1 - min(1, (t - bt) / 0.4)) + tilt * 0.4, resample=Image.BICUBIC, expand=True)
                paste(img, r, bx, by, a, sc)
        bt, im, bx, by, tilt = FINAL
        if t >= bt:
            q = back((t - bt) / 0.4); paste(img, im, bx, by, min(1, ease((t - bt) / 0.12)), 0.3 + 0.7 * min(q, 1.12))
    else:
        e = ease((t - DUR) / 0.6); bl = Image.blend(img.filter(ImageFilter.GaussianBlur(16)), Image.new("RGBA", (W, H), (14, 8, 12, 255)), 0.45)
        img = Image.blend(img, bl, e); paste(img, CTA, W / 2, 1000 + 30 * (1 - e), e, 0.95 + 0.05 * e)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("frames", n, "->", OUT)
