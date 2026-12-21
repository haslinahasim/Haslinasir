"""Part 1 Osaka (Herbalife Paid Vacation) — vlog: 12 klip + 4 gambar, tajuk penuh frame 0, label pil emas ikut babak (emoji), kapsyen BM untuk klip bercakap
(suara asal husband CH dalam van), muzik lembut di-duck bila ada suara, kad penutup kabur + hashtag."""
import json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS, SRC, OUT = 1080, 1920, 30, "base.mov", "reel-part1-osaka.mp4"
PF = "/root/.fonts/Playfair_Display_wght_800_.woff2"; PFI = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"; GV = "/root/.fonts/Great_Vibes_.woff2"
XB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F = lambda p, s: ImageFont.truetype(p, s)
WHITE, GOLD, PINK = (255, 255, 255), (255, 214, 120), (255, 170, 200)
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
CX = (W - 60) / 2
DUR = 59.766; HOLD = 3.2; TOTAL = DUR + HOLD

def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)
def txt(t, font, col, glow=False):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font)
    pad = 40; im = Image.new("RGBA", (r - l + pad * 2, b - tp + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l, pad - tp + 5), t, font=font, fill=(0, 0, 0, 235), stroke_width=3, stroke_fill=(0, 0, 0, 235))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    if glow:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((pad - l, pad - tp), t, font=font, fill=col + (200,))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=col); return im
def label(t, emo=None):
    f = F(PFI, 56); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=f)
    e = emoji(emo, 56) if emo else None; w = int(tw + (e.width + 16 if e else 0)) + 120; h = 100
    im = Image.new("RGBA", (w + 40, h + 44), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, w + 20, h + 26], 50, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([20, 18, w + 20, h + 18], 50, fill=(25, 15, 22, 225), outline=GOLD + (210,), width=3)
    d.ellipse([48, 60, 64, 76], fill=GOLD); d.text((84, 68), t, font=f, fill=WHITE, anchor="lm")
    if e: im.alpha_composite(e, (int(84 + tw + 16), 68 - e.height // 2))
    return im
def cap(t, hl=()):
    f = F(XB, 54); d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); words = t.split(); x = 0; segs = []
    for w in words: segs.append((x, w, GOLD if w.strip(",.!?") in hl else WHITE)); x += d.textlength(w + " ", font=f)
    pad = 36; im = Image.new("RGBA", (int(x) + pad * 2, 140), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for px, w, c in segs: sd.text((pad + px, 75), w, font=f, fill=(0, 0, 0, 240), anchor="ls", stroke_width=6, stroke_fill=(0, 0, 0, 240))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7))); dr = ImageDraw.Draw(im)
    for px, w, c in segs: dr.text((pad + px, 70), w, font=f, fill=c, anchor="ls")
    return im.resize((880, int(im.height * 880 / im.width))) if im.width > 880 else im
def tag():
    im = Image.new("RGBA", (460, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 8, 450, 72], 32, fill=(25, 15, 22, 200), outline=GOLD + (170,), width=2)
    d.text((230, 40), "PART 1  •  OSAKA", font=F(XB, 32), fill=GOLD, anchor="mm"); return im

TITLE = [(txt("Part 1", F(GV, 200), GOLD, True), 600), (txt("OSAKA", F(PF, 170), WHITE), 790), (txt("J A P A N", F(XB, 50), GOLD), 915),
         (txt("Herbalife Paid Vacation", F(PFI, 58), (255, 240, 230)), 1015)]
LABELS = [(3.6, 7.2, label("Tiba di Kobe Airport", "✈️"), 1400), (7.2, 14.6, label("Driver dah tunggu kami", "🙌"), 1400),
          (14.6, 29.3, label("Private car transfer", "🚐"), 1290), (29.3, 33.7, label("Sampai di bandar Osaka", "🌆"), 1400),
          (33.7, 37.5, label("Welcome gift dari Herbalife", "🎁"), 470), (37.5, 43.1, label("Check-in hotel", "🛏️"), 470),
          (43.1, 51.867, label("Sarapan buffet", "😋"), 1450), (51.867, DUR, label("Jom mulakan tour!", "🚌"), 1480)]
CAPS = [(14.68, 17.4, cap("Driver datang ambil kat Kobe Airport", {"Kobe", "Airport"})), (17.6, 19.56, cap("Tapi dekat terminal 2 ni,", {"2"})),
        (19.56, 22.1, cap("kena qualify level 3", {"level", "3"})), (22.1, 23.9, cap("baru dapat special treatment!", {"special", "treatment!"})),
        (23.9, 26.9, cap("Kita ada driver. Satu driver, satu van.", {"driver.", "van."})), (27.0, 28.1, cap("Wah, wah, wah!")),
        (28.1, 29.3, cap("Ini bukan van, ini lori!", {"lori!"}))]
END = [(txt("Kenangan indah", F(PFI, 64), WHITE), 600, 0.0), (txt("Osaka", F(GV, 180), PINK, True), 745, 0.35),
       (txt("#haslinasirtakesosaka2026", F(XB, 44), GOLD), 900, 0.8)]
TAG = tag()
yy = np.linspace(0, 1, H)[:, None]
GRAD = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - np.abs(yy - 0.42) / 0.3, 0, 1) ** 1.2 * 150).astype(np.uint8).repeat(W, 1)[..., None]]), "RGBA")
def paste(base, im, cx, cy, a=1.0, sc=1.0):
    if a <= 0.004: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); l, t = max(0, -x), max(0, -y); r, b = min(im.width, W - x), min(im.height, H - y)
    if r > l and b > t: base.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))

# audio: suara asal (klip van) + muzik lembut di-duck
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-i", "music_travel.wav", "-filter_complex",
    f"[0:a]apad=whole_dur={TOTAL},asplit[v][vs];[1:a]atrim=0:{TOTAL},loudnorm=I=-19:TP=-2,afade=t=out:st={TOTAL-2}:d=2[m];[m][vs]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=450[md];[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9,atrim=0:{TOTAL}",
    "-ar", "48000", "mix.wav"], check=True)
dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf", f"tpad=stop_mode=clone:stop_duration={HOLD}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "mix.wav",
    "-map", "0:v", "-map", "1:a", "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0; END_AT = DUR
while n < TOTAL * FPS:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    t = n / FPS; img = Image.frombytes("RGB", (W, H), raw).convert("RGBA")
    if t >= END_AT:
        e = ease((t - END_AT) / 0.7); bl = img.filter(ImageFilter.GaussianBlur(16)); bl = Image.blend(bl, Image.new("RGBA", (W, H), (15, 8, 14, 255)), 0.45)
        img = Image.blend(img, bl, e)
    if t < 3.6:   # tajuk penuh pada frame 0
        out = ease((3.6 - t) / 0.35); g = GRAD.copy(); g.putalpha(GRAD.getchannel("A").point(lambda v: int(v * out))); img.alpha_composite(g)
        for im, y in TITLE: paste(img, im, CX, y, out)
    elif t < END_AT:
        paste(img, TAG, CX, 320, ease((t - 3.7) / 0.5) * ease((END_AT - t) / 0.4))
    for a, b, im, y in LABELS:
        if a <= t < b: p = ease((t - a) / 0.45); paste(img, im, CX + 40 * (1 - p), y, p * ease((b - t) / 0.3))
    for a, b, im in CAPS:
        if a <= t < b: paste(img, im, CX, 1425, ease((t - a) / 0.15))
    if t >= END_AT:
        for im, y, dl in END:
            p = ease((t - END_AT - dl) / 0.7); paste(img, im, CX, y + 30 * (1 - p), p, 0.94 + 0.06 * p)
    enc.stdin.write(img.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("done", n / FPS)
