"""Kapsyen lirik lagu + zoom fokus pada senyuman + goyang ikut beat (bunyi asal) + latar dicantikkan (MODNet: kabur potret, tona pastel, bokeh & hati).
Guna: python3 lagu-senyum-zoom-goyang.py in.mp4 face.json out.mp4"""
import json, sys, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, FACE, OUT = sys.argv[1:4]
W, H, FPS = 1080, 1920, 30
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, YEL, PINK, MINT, INK = (255, 255, 255), (255, 214, 10), (255, 70, 150), (60, 230, 180), (25, 15, 20)
CX = (W - 60) / 2
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.9; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)

# --- mulut (titik senyum) dari haar muka, dilicinkan
fc = [r for r in json.load(open(FACE)) if r[1]]
ft = np.array([r[0] for r in fc]); k = np.ones(7) / 7
sm = lambda a: np.convolve(np.pad(np.array(a, float), 3, "edge"), k, "valid")
mx = sm([r[1] for r in fc]); my = sm([r[2] + 0.74 * (r[3] - r[2]) for r in fc])
mouth = lambda t: (float(np.interp(t, ft, mx)), float(np.interp(t, ft, my)))

# --- lirik (masa dari faster-whisper): (masa, kata kunci, warna)
LY = [(1.74, "PASSION", WHITE), (2.72, "PASSION", WHITE), (3.62, "PASSION", WHITE), (4.56, "ENERGY", YEL), (5.50, "ENERGY", YEL),
      (6.38, "FOOTWORK", MINT), (7.30, "FOOTWORK", MINT), (8.12, "FOOTWORK", MINT), (9.10, "PASSION", WHITE), (10.00, "ENERGY", YEL), (11.74, "ENERGY", YEL)]
BEATS = [t for t, _, _ in LY]

def word_img(txt, font, col, stroke=0):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, t, r, b = d.textbbox((0, 0), txt, font=font, stroke_width=stroke); pad = 40
    im = Image.new("RGBA", (r - l + pad * 2, b - t + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - t + 7), txt, font=font, fill=(0, 0, 0, 230), stroke_width=stroke, stroke_fill=(0, 0, 0, 230))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=font, fill=col, stroke_width=stroke, stroke_fill=INK)
    return im
def fitf(t, path, size, maxw):
    f = F(path, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while d.textlength(t, font=f) > maxw: f = F(path, f.size - 4)
    return f
MORE = word_img("more", F(GV, 175), YEL)
KW = {w: word_img(w, fitf(w, BLK, 190, 780), c, 6) for _, w, c in LY}
COUNT = {}
for i, (_, w, _) in enumerate(LY): COUNT[i] = sum(1 for j in range(i + 1) if LY[j][1] == w and (j == i or LY[j + 1][1] == w or True))

def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0.0):
    if a <= 0: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def hit(t):
    """impuls beat terakhir: (q = masa sejak beat, indeks)"""
    last = None
    for i, b in enumerate(BEATS):
        if b <= t: last = i
    return (t - BEATS[last], last) if last is not None else (99, None)

def cam(t):
    """-> zoom, rotasi (darjah), anjakan x, y"""
    if t < 1.74: z = 1.06 + 0.22 * ease(t / 1.74)                     # masuk perlahan ke senyuman
    elif t < 6.38: z = 1.28                                           # passion & energy: dekat
    elif t < 9.10: z = 1.28 - 0.16 * ease((t - 6.38) / 0.6)           # footwork: zoom out nampak kaki
    else: z = 1.12 + 0.28 * ease((t - 9.10) / 2.5)                    # akhir: zoom in rapat senyum
    q, i = hit(t)
    punch = 0.13 * math.exp(-q * 7) if q < 1 else 0                   # punch zoom pada setiap "more ..."
    z += punch
    sway = 1.4 * math.sin(2 * math.pi * t / 0.88)                     # goyang lembut ikut tempo
    kick = (3.2 * math.sin(2 * math.pi * 7 * q) * math.exp(-q * 5)) if q < 1 else 0
    side = -1 if (i or 0) % 2 else 1
    rot = sway + kick * side
    dx = 14 * math.sin(2 * math.pi * t / 0.88 + 1) + (22 * math.sin(2 * math.pi * 6 * q) * math.exp(-q * 6) if q < 1 else 0)
    dy = 8 * math.sin(2 * math.pi * t / 0.44)
    return z, rot, dx, dy

def frame_xform(arr, t):
    z, rot, dx, dy = cam(t)
    mx_, my_ = mouth(t)
    k = min(max((z - 1) / 0.35, 0), 1)
    sx = mx_ + (CX - mx_) * k + dx; sy = my_ + (760 - my_) * k + dy      # senyum ditarik ke tengah atas
    M = cv2.getRotationMatrix2D((mx_, my_), rot, z); M[0, 2] += sx - mx_; M[1, 2] += sy - my_
    return cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


# --- latar cantik: asingkan bayi (MODNet), latar kabur gaya potret + tona pastel + bokeh & hati terapung
import onnxruntime as ort
SESS = ort.InferenceSession("/root/easy-edit/models/modnet.onnx")
gy = np.linspace(0, 1, H)[:, None, None]
GRAD = (np.array([255, 222, 232]) * (1 - gy) + np.array([232, 218, 255]) * gy) * np.ones((1, W, 1))
rng = np.random.default_rng(7)
PART = [dict(x=rng.uniform(40, W - 40), y=rng.uniform(0, H), r=rng.uniform(14, 46), v=rng.uniform(25, 70), ph=rng.uniform(0, 6.28),
             heart=rng.random() < 0.35, col=[(255, 255, 255), (255, 190, 215), (255, 236, 170)][rng.integers(0, 3)]) for _ in range(26)]
def soft_dot(r, col):
    s = int(r * 4); im = Image.new("RGBA", (s, s), col + (0,)); ImageDraw.Draw(im).ellipse([r, r, 3 * r, 3 * r], fill=col + (235,))
    return im.filter(ImageFilter.GaussianBlur(r * 0.45))
def heart(r, col):
    s = int(r * 4); im = Image.new("RGBA", (s, s), col + (0,)); d = ImageDraw.Draw(im); c = s / 2
    d.ellipse([c - r, c - r * 0.8, c, c + r * 0.2], fill=col + (230,)); d.ellipse([c, c - r * 0.8, c + r, c + r * 0.2], fill=col + (230,))
    d.polygon([(c - r * 0.97, c - r * 0.15), (c + r * 0.97, c - r * 0.15), (c, c + r * 1.05)], fill=col + (230,))
    return im.filter(ImageFilter.GaussianBlur(1.2))
for p_ in PART: p_["im"] = heart(p_["r"] * 0.8, (255, 120, 170)) if p_["heart"] else soft_dot(p_["r"], p_["col"])
_prev = [None]
def beautify(arr, t):
    small = cv2.resize(arr, (288, 512), interpolation=cv2.INTER_AREA).astype(np.float32)
    m = SESS.run(None, {"input": ((small - 127.5) / 127.5).transpose(2, 0, 1)[None]})[0][0, 0]
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
    if _prev[0] is not None: m = 0.55 * m + 0.45 * _prev[0]
    _prev[0] = m; m = cv2.GaussianBlur(np.clip(m * 1.15, 0, 1), (0, 0), 2.5)[..., None]
    bg = cv2.GaussianBlur(arr, (0, 0), 16).astype(np.float32)
    bg = np.clip(bg * 0.62 + GRAD * 0.38 + 14, 0, 255)
    bgi = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")
    for p_ in PART:
        y = (p_["y"] - p_["v"] * t) % (H + 200) - 100; x = p_["x"] + 18 * math.sin(t * 1.3 + p_["ph"])
        a = 0.55 + 0.45 * math.sin(t * 2.2 + p_["ph"])
        im = p_["im"] if a > 0.98 else p_["im"].copy()
        if a <= 0.98: im.putalpha(im.getchannel("A").point(lambda v, a=a: int(v * a)))
        bgi.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    bg = np.asarray(bgi.convert("RGB")).astype(np.float32)
    return (arr * m + bg * (1 - m)).astype(np.uint8)

# scrim bawah lembut
yy = np.arange(H)[:, None].astype(np.float32)
sa = (np.clip((yy - 1080) / 300, 0, 1) * 120 * np.clip((1700 - yy) / 250 + 0.4, 0.4, 1)) * np.ones((1, W), np.float32)
SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), sa.astype(np.uint8)]), "RGBA")

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf",
    f"fps={FPS},scale={W}:{H}:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7,eq=contrast=1.05:saturation=1.12:brightness=0.02",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", SRC, "-map", "0:v", "-map", "1:a", "-t", f"{DUR:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

n = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; n += 1
    arr = frame_xform(beautify(np.frombuffer(raw, np.uint8).reshape(H, W, 3), t), t)
    img = Image.fromarray(arr).convert("RGBA"); img.alpha_composite(SCRIM)
    q, i = hit(t)
    if i is not None:
        _, w, c = LY[i]; nxt = BEATS[i + 1] if i + 1 < len(BEATS) else DUR
        o = 1 if i + 1 < len(BEATS) else ease((DUR - t) / 0.4)
        tilt = (-6 if i % 2 else 6) * (1 - ease(q / 0.5)) + (-2 if i % 2 else 2)
        p = back(q / 0.32)
        paste(img, MORE, CX - 150, 1175, min(1, ease(q / 0.12)) * o, 0.6 + 0.4 * min(p, 1.1), -6)
        paste(img, KW[w], CX, 1330, min(1, ease(q / 0.1)) * o, 0.45 + 0.55 * min(p, 1.12), tilt)
        # titik kiraan (1-2-3) untuk ulangan
        run = 1; j = i
        while j > 0 and LY[j - 1][1] == w: run += 1; j -= 1
        d = ImageDraw.Draw(img)
        for r in range(run):
            x = CX - (run - 1) * 28 + r * 56; d.ellipse([x - 14, 1462 - 14, x + 14, 1462 + 14], fill=c + (255,), outline=INK, width=3)
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("->", OUT, round(DUR, 1), "s")
