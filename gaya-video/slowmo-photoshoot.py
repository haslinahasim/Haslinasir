"""Slow motion ala photoshoot: video 0.5x (minterpolate) + gred sinematik (base.mp4), HUD kamera (bucu viewfinder, titik fokus,
1/250 f/1.8 ISO 100), 4 'snap': flash putih + bunyi shutter + freeze jadi cetakan foto berbingkai putih senget atas latar kabur,
muzik lembut + shutter, tiada CTA/teks ayat."""
import subprocess, numpy as np, math, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN, OUT = "base.mp4", "reel-slowmo-photoshoot.mp4"
INTER = "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
F = lambda s: ImageFont.truetype(INTER, s)
SNAPS = [(3.0, -3.0), (5.2, 2.5), (8.2, -2.0), (13.6, 2.0)]  # masa base, sudut
HOLDT = 1.3
BD = 17.4
# garis masa: output -> masa base (berhenti semasa snap)
def base_t(t):
    off = 0
    for s, _ in SNAPS:
        if t - off < s: return t - off, None
        if t - off < s + HOLDT: return s, (t - off - s, s)
        off += HOLDT
    return min(t - off, BD - 1 / FPS), None
TOTAL = BD + HOLDT * len(SNAPS); NT = int(TOTAL * FPS)
frames = {}
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", IN, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
def get_frame(i, cache=[None, -1]):
    while cache[1] < i:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        cache[0] = b; cache[1] += 1
    return Image.frombytes("RGB", (W, H), cache[0])
# HUD
HUD = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(HUD)
x0, y0, x1, y1, L = 90, 250, 930, 1560, 70
for (cx, cy, sx, sy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
    d.line([cx, cy, cx + sx * L, cy], fill=(255, 255, 255, 220), width=4); d.line([cx, cy, cx, cy + sy * L], fill=(255, 255, 255, 220), width=4)
d.text((x0 + 10, y1 - 60), "1/250   f/1.8   ISO 100", font=F(30), fill=(255, 255, 255, 230))
d.text((x1 - 10, y1 - 60), "4K · 60", font=F(30), fill=(255, 255, 255, 230), anchor="ra")
HUDS = Image.new("RGBA", (W, H)); sh = HUD.copy(); sh.putalpha(sh.getchannel("A").point(lambda v: v * 0.6))
HUDS.paste((0, 0, 0, 0), (0, 0, W, H)); blk = Image.new("RGBA", (W, H), (0, 0, 0, 255)); blk.putalpha(sh.getchannel("A"))
HUDS.alpha_composite(blk.filter(ImageFilter.GaussianBlur(4))); HUDS.alpha_composite(HUD)
def rec(t):
    im = Image.new("RGBA", (240, 50), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    if int(t * 2) % 2 == 0: dd.ellipse([6, 12, 32, 38], fill=(230, 40, 40, 255))
    dd.text((44, 6), "%02d:%02d" % (0, int(t)), font=F(32), fill=(255, 255, 255, 235)); return im
def focus(a):
    im = Image.new("RGBA", (190, 190), (0, 0, 0, 0)); dd = ImageDraw.Draw(im); c = (255, 220, 120, int(255 * a)); l = 40
    for (cx, cy, sx, sy) in [(5, 5, 1, 1), (185, 5, -1, 1), (5, 185, 1, -1), (185, 185, -1, -1)]:
        dd.line([cx, cy, cx + sx * l, cy], fill=c, width=4); dd.line([cx, cy, cx, cy + sy * l], fill=c, width=4)
    return im
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
# kedudukan muka kasar untuk titik fokus (haar pada base)
import cv2
cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
photos = {}
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "mix.wav",
    "-map", "0:v", "-map", "1:a", "-shortest", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
rng = np.random.default_rng(1)
for fi in range(NT):
    t = fi / FPS; bt, snap = base_t(t)
    fr = get_frame(int(round(bt * FPS))).convert("RGBA")
    if snap is None:
        img = fr
        img.alpha_composite(HUDS); img.alpha_composite(rec(t), (x0 + 10, y0 + 18))
        # titik fokus berkelip sebelum snap
        for s, _ in SNAPS:
            if 0 < s - bt < 0.6:
                g = cv2.cvtColor(np.array(fr.convert("RGB").resize((540, 960))), cv2.COLOR_RGB2GRAY)
                fs = cas.detectMultiScale(g, 1.1, 4, minSize=(20, 20))
                if len(fs):
                    x, y, w, h = max(fs, key=lambda r: r[2] * r[3]); cxp, cyp = (x + w / 2) * 2, (y + h / 2) * 2
                    sc = 1.3 - 0.3 * ease((0.6 - (s - bt)) / 0.3)
                    f = focus(1.0); f = f.resize((int(190 * sc), int(190 * sc)))
                    img.alpha_composite(f, (int(cxp - f.width / 2), int(cyp - f.height / 2)))
    else:
        u, s = snap; ang = dict(SNAPS)[s]
        if s not in photos:
            p = fr.convert("RGB"); sc = 0.80; pw, ph = int(W * sc), int(H * sc)
            card = Image.new("RGBA", (pw + 40, ph + 130), (252, 250, 246, 255)); card.paste(p.resize((pw, ph), Image.LANCZOS), (20, 20))
            ImageDraw.Draw(card).text(((pw + 40) // 2, ph + 75), "· snap ·", font=F(34), fill=(120, 110, 100), anchor="mm")
            cr = card.rotate(ang, Image.BICUBIC, expand=True)
            shd = Image.new("RGBA", cr.size, (0, 0, 0, 0)); shd.putalpha(cr.getchannel("A").point(lambda v: v * 0.55)); shd = shd.filter(ImageFilter.GaussianBlur(18))
            bg = p.filter(ImageFilter.GaussianBlur(22)).convert("RGBA"); bg.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
            photos[s] = (cr, shd, bg)
        cr, shd, bg = photos[s]
        q = ease(u / 0.35); out = 1 - ease((u - (HOLDT - 0.25)) / 0.25)
        img = Image.blend(fr, bg, q * out)
        sc = 1.18 - 0.18 * q
        c2 = cr.resize((int(cr.width * sc / 1.0 * 0.98), int(cr.height * sc * 0.98))); s2 = shd.resize(c2.size)
        if out < 1:
            a = out; c2 = c2.copy(); c2.putalpha(c2.getchannel("A").point(lambda v: int(v * a))); s2 = s2.copy(); s2.putalpha(s2.getchannel("A").point(lambda v: int(v * a)))
        img.alpha_composite(s2, (int(W / 2 - c2.width / 2 + 10), int(H / 2 - c2.height / 2 + 24)))
        img.alpha_composite(c2, (int(W / 2 - c2.width / 2), int(H / 2 - c2.height / 2)))
        if u < 0.16:  # flash
            img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.9 * (1 - u / 0.16))
    arr = np.asarray(img.convert("RGB")).astype(np.int16)
    arr += rng.integers(-6, 7, (H // 2, W // 2, 1), dtype=np.int16).repeat(2, 0).repeat(2, 1)  # grain filem
    enc.stdin.write(np.clip(arr, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print("done", TOTAL)
