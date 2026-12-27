"""Ladies Private Workout — promo 9.4s (5 bar 128 BPM): CH masuk kelab (IMG_9012), kelas (muka semua klien dikaburkan YuNet), squat (IMG_7276),
boxing (IMG_7281), penutup "Berminat? DM saya!" + KLTS Gombak. Warna saturation tinggi (klien). Muzik rancak bebas lesen, bunyi asal dibuang."""
import subprocess, json, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
HOT, WHITE, DARK, YEL, MINT = (255, 70, 150), (255, 255, 255), (30, 12, 24), (255, 214, 10), (90, 230, 190)
FACES = json.load(open("faces.json"))[0]  # YuNet IMG_9012 dari 0.3s
ease = lambda v: 1 - (1 - min(max(v, 0), 1)) ** 3
def back(v):
    v = min(max(v, 0), 1); c = 1.8; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2
def paste(base, im, cx, cy, a=1.0, sc=1.0, rot=0):
    if a <= 0.01 or sc <= 0.01: return
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def emoji(e, size):
    im = Image.new("RGBA", (180, 180), (0, 0, 0, 0)); ImageDraw.Draw(im).text((90, 90), e, font=F(EMO, 109), embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); return im.resize((int(size * im.width / im.height), size), Image.LANCZOS)
def stext(t, font, col, st=5):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, tp, r, b = d.textbbox((0, 0), t, font=font, stroke_width=st); p = 30
    im = Image.new("RGBA", (r - l + 2 * p, b - tp + 2 * p), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((p - l, p - tp + 6), t, font=font, fill=(0, 0, 0, 200), stroke_width=st + 4); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).text((p - l, p - tp), t, font=font, fill=col, stroke_width=st, stroke_fill=DARK); return im
def pill(t, font, fg, bg, padx=40, icon=None):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = d.textlength(t, font=font); h = int(font.size * 1.8); ic = emoji(icon, int(font.size * 1.15)) if icon else None
    iw = ic.width + 14 if ic else 0; w = int(tw) + iw + padx * 2
    im = Image.new("RGBA", (w + 20, h + 24), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([10, 16, w + 10, h + 16], h // 2, fill=(0, 0, 0, 130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, w + 10, h + 10], h // 2, fill=bg)
    if ic: im.alpha_composite(ic, (10 + padx, int(10 + h / 2 - ic.height / 2)))
    d.text((10 + padx + iw + tw / 2, 10 + h / 2), t, font=font, fill=fg, anchor="mm"); return im
def row(parts):  # gabung [(img),..] mendatar
    w = sum(p.width for p in parts) - 30 * (len(parts) - 1); h = max(p.height for p in parts); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); x = 0
    for p in parts: im.alpha_composite(p, (x, (h - p.height) // 2)); x += p.width - 30
    return im

B = 60 / 128; BAR = 4 * B
VF = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.08:saturation=1.42:brightness=0.04:gamma=1.05,colorbalance=rs=0.04:rm=0.03:bm=-0.02"
# (fail, mula, bar, mod kabur: None / "kiri" = hanya muka x<250 / "semua")
SEGS = [("src.mp4", 0.3, 1, "kiri"), ("src.mp4", 5.0, 1, "semua"), ("b1", 0.8, 1, None), ("b2", 7.4, 1, None), ("b1", 5.9, 1, None)]
LOC = pill("KLTS Gombak", F(BLK, 46), DARK, WHITE, icon="📍")
TX = [[stext("PRIVATE", F(BLK, 150), HOT, 6), stext("LADIES WORKOUT", F(BLK, 92), WHITE, 5), LOC],
      [stext("KHAS WANITA", F(BLK, 100), WHITE), row([stext("SAHAJA", F(BLK, 116), HOT), emoji("🧕", 104)])],
      [stext("Workout", F(BLK, 80), YEL), row([stext("SERONOK!", F(BLK, 116), WHITE), emoji("🔥", 104)])],
      [row([stext("Pemalu? Introvert?", F(BLK, 76), WHITE), emoji("🙈", 76)]), stext("Suka senam tapi TAK PANDAI?", F(BLK, 58), YEL), pill("Kelas ni untuk anda!", F(BLK, 50), WHITE, HOT, icon="💕")],
      [stext("Berminat?", F(BLK, 96), WHITE), pill("DM saya!", F(BLK, 64), WHITE, HOT, 60), LOC]]
YS = [[1250, 1370, 1480], [1300, 1430], [1300, 1430], [1250, 1360, 1470], [1250, 1380, 1490]]
def blur_faces(out, k, mode):
    out = out.copy()
    for x, y, w, h, sc in [b for j in range(max(0, k - 6), min(len(FACES), k + 7)) for b in FACES[j]]:
        cx, cy = x + w / 2, y + h / 2
        if mode == "kiri" and cx >= 250: continue  # CH masuk pintu: hanya orang di belakang cermin
        s = max(w, h) * 1.9; x0, y0, x1, y1 = int(max(0, cx - s / 2)), int(max(0, cy - s * 0.55)), int(min(W, cx + s / 2)), int(min(H, cy + s / 2))
        if x1 - x0 < 4 or y1 - y0 < 4: continue
        reg = out[y0:y1, x0:x1]; bl = cv2.GaussianBlur(cv2.resize(cv2.resize(reg, (6, 6), interpolation=cv2.INTER_AREA), (x1 - x0, y1 - y0)), (0, 0), s / 10)
        mk = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.ellipse(mk, ((x1 - x0) // 2, (y1 - y0) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 1, -1)
        mk = cv2.GaussianBlur(mk, (0, 0), s / 12)[..., None]; out[y0:y1, x0:x1] = (reg * (1 - mk) + bl * mk).astype(np.uint8)
    return out
def frames(f, ss, dur):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", f, "-t", f"{dur:.3f}", "-vf", VF, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
def zoom(im, z):
    if z <= 1.001: return im
    cw, ch = W / z, H / z; x0 = (W - cw) / 2; y0 = (H - ch) / 2
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)
TOT = sum(s[2] for s in SEGS) * BAR
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "music_rancak.wav",
    "-filter_complex", f"[1:a]atrim=0:{TOT:.3f},afade=t=out:st={TOT - 0.8:.3f}:d=0.8[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "reel-ladies-private-workout-10s.mp4"], stdin=subprocess.PIPE)
n = 0; t0 = 0.0
for si, (f, ss, bars, mode) in enumerate(SEGS):
    dur = bars * BAR; nf = int(round((t0 + dur) * FPS)) - n; k0 = int(round((ss - 0.3) * 30))
    for k, fr in enumerate(frames(f, ss, dur + 0.2)):
        if k >= nf: break
        t = n / FPS; lt = t - t0
        if mode: fr = blur_faces(fr, k0 + k, mode)
        img = Image.fromarray(fr).convert("RGBA")
        bt = (t % B) / B; z = 1 + 0.022 * math.exp(-bt * 5)
        if si > 0: z += 0.18 * (1 - ease(lt / 0.3))
        img = zoom(img, z)
        if si > 0 and lt < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - lt / 0.12)))))
        for j, (it, y) in enumerate(zip(TX[si], YS[si])):
            if si == 0: paste(img, it, CX, y, 1, 1 + (0.03 * math.exp(-bt * 5) if j == 0 else 0))  # tajuk penuh frame 0
            else:
                ta = 0.1 + j * 0.2; paste(img, it, CX, y, ease((lt - ta) / 0.15), back((lt - ta) / 0.3) * (1 + 0.025 * math.exp(-bt * 5)))
        enc.stdin.write(img.convert("RGB").tobytes()); n += 1
    t0 += dur
enc.stdin.close(); enc.wait(); print("done", TOT)
