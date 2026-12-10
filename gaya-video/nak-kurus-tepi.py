"""Skit 'duit' -> NAK KURUS: vertical side texts pop on each 'duit', slide off at 'letak tepi', slide back at the punchline.
Original audio kept, punch zoom on beats, CTA end card."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SRC, OUT = 1080, 1920, 30, "in.mov", "reel-nak-kurus-duit.mp4"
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

def side(rot):
    f = F(BLK, 132); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); t = "NAK KURUS"
    l, tp, r, b = d.textbbox((0, 0), t, font=f, stroke_width=10); im = Image.new("RGBA", (r - l + 80, b - tp + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((40 - l, 48 - tp), t, font=f, fill=(0, 0, 0, 200), stroke_width=12, stroke_fill=(0, 0, 0, 200))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    dd = ImageDraw.Draw(im); dd.text((40 - l, 40 - tp), "NAK ", font=f, fill=WHITE, stroke_width=8, stroke_fill=(0, 0, 0))
    dd.text((40 - l + d.textlength("NAK ", font=f), 40 - tp), "KURUS", font=f, fill=YEL, stroke_width=8, stroke_fill=(0, 0, 0))
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)
LEFT, RIGHT = side(90), side(-90)
LX, RX, SY = 115, 915, 720          # centres of the vertical strips
# appearance schedule
L_IN, R_IN, BOTH = 1.76, 3.40, 4.34
OUT_T, BACK_T = 5.44, 7.56          # "duit letak tepi" -> slide out ; "duit yang awak letak tepi tadi" -> slide back
BEATS = [1.76, 3.40, 4.34, 7.56]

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
        pul = 1 + 0.18 * max(0, 1 - abs(t - BOTH - 0.12) / 0.25)
        a, dx, sc = state(t, min(L_IN, BOTH)); paste(img, LEFT, LX - dx, SY, a, sc * pul) if a > 0 else None
        a, dx, sc = state(t, R_IN); paste(img, RIGHT, RX + dx, SY, a, sc * pul) if a > 0 else None
    else:
        e = ease((t - DUR) / 0.6); bl = Image.blend(img.filter(ImageFilter.GaussianBlur(16)), Image.new("RGBA", (W, H), (14, 8, 12, 255)), 0.45)
        img = Image.blend(img, bl, e); paste(img, CTA, W / 2, 1000 + 30 * (1 - e), e, 0.95 + 0.05 * e)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("frames", n, "->", OUT)
