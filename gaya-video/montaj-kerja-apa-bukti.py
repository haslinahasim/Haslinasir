"""Orang tanya saya kerja apa? — montaj bukti (gambar event Herbalife, speaker, coach workout, Tok Mama, travel) dipotong ikut bar 128 BPM,
punch-zoom + flash setiap potongan, label BUKTI #n, hook penuh frame 0, penutup kolaj kabur "SEMUA NI LA!". Tiada CTA. Muzik rancak bebas lesen."""
import subprocess, json, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
HOT, WHITE, DARK, YEL, MINT = (255, 70, 150), (255, 255, 255), (30, 12, 24), (255, 214, 10), (90, 230, 190)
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
GOLD, CREAM = (255, 200, 90), (255, 244, 230)
PF = "/root/.fonts/Playfair_Display_ital_wght_1_700_.woff2"
FACES = json.load(open("faces.json"))  # YuNet untuk IMG_9012 dari 0.3s
VF = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.06:saturation=1.25:brightness=0.03:gamma=1.05,colorbalance=rs=0.03:rm=0.03:bm=-0.02"
# (sumber, mula, bar, label besar, emoji, sub, y teks)
SEGS = [("a3.jpg", 0, 3, "BERKERJAYA", "💼", "Coach Herbalife", 1330),
        ("a5", 9.6, 2, "SPEAKER", "🎤", "kongsi ilmu atas pentas", 1330),
        ("a1", 0.3, 2, "COACH WORKOUT", "💪", "kelas khas wanita", 1330),
        ("a2", 3.0, 2, "TOK MAMA", "👵", "cucu kesayangan", 430),
        ("a4", 2.4, 2, "TRAVEL", "✈️", "bercuti ke Osaka", 430)]
HOOK = [stext("Orang tanya", F(PF, 86), WHITE, 3), row([stext("SAYA KERJA APA?", F(BLK, 88), YEL, 5), emoji("🤔", 84)]), None, pill("Ni buktinya", F(BLK, 50), WHITE, HOT, icon="👇")]
LAB = []
for i, (_, _, _, big, em, sub, _) in enumerate(SEGS):
    LAB.append([pill(f"BUKTI #{i + 1}", F(BLK, 40), DARK, GOLD), row([emoji(em, 104), stext(big, F(BLK, 112 if len(big) < 10 else 96), WHITE, 5)]), stext(sub, F(PF, 64), CREAM, 3)])
END = [stext("Jadi, kerja saya apa?", F(PF, 80), WHITE, 3), row([stext("SEMUA NI LA!", F(BLK, 120), YEL, 6), emoji("😎", 110)]),
       pill("Coach Haslina", F(BLK, 46), DARK, WHITE, icon="💛"),
       stext("Berminat jadi sebahagian TEAM saya?", F(BLK, 52), WHITE, 4), pill("DM saya! Jom bincang GROWTH 2027", F(BLK, 44), WHITE, HOT, icon="🚀")]
PHOTO = Image.open("a3.jpg").convert("RGB").resize((W, H), Image.LANCZOS)
def photo_frames(dur):
    for k in range(int(dur * FPS) + 8):
        z = 1 + 0.12 * k / (dur * FPS); cw, ch = W / z, H / z; fx, fy = 0.502 * W, 0.45 * H
        x0 = min(max(fx - cw / 2, 0), W - cw); y0 = min(max(fy - ch * 0.45, 0), H - ch)
        yield np.asarray(PHOTO.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC))
def frames(f, ss, dur):
    if f.endswith(".jpg"): yield from photo_frames(dur); return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", f, "-t", f"{dur:.3f}", "-vf", VF, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
def blur_faces(out, k):  # hanya orang di belakang cermin pintu (x < 250); CH tidak dikaburkan
    out = out.copy()
    for x, y, w, h, sc in [b for j in range(max(0, k - 6), min(len(FACES), k + 7)) for b in FACES[j]]:
        cx, cy = x + w / 2, y + h / 2
        if cx >= 250: continue
        s = max(w, h) * 1.9; x0, y0, x1, y1 = int(max(0, cx - s / 2)), int(max(0, cy - s * 0.55)), int(min(W, cx + s / 2)), int(min(H, cy + s / 2))
        reg = out[y0:y1, x0:x1]; out[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(cv2.resize(reg, (6, 6), interpolation=cv2.INTER_AREA), (x1 - x0, y1 - y0)), (0, 0), s / 10)
    return out
def zoom(im, z):
    if z <= 1.001: return im
    cw, ch = W / z, H / z; x0 = (W - cw) / 2; y0 = (H - ch) / 2
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)
END_D = 4 * BAR; TOT = sum(s[2] for s in SEGS) * BAR + END_D
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "music_rancak.wav",
    "-filter_complex", f"[1:a]atrim=0:{TOT:.3f},afade=t=out:st={TOT - 1.5:.3f}:d=1.5[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "reel-kerja-apa.mp4"], stdin=subprocess.PIPE)
n = 0; t0 = 0.0; montage = []
for si, (f, ss, bars, big, em, sub, ty) in enumerate(SEGS):
    dur = bars * BAR; nf = int(round((t0 + dur) * FPS)) - n
    la = 1.5 * BAR if si == 0 else 0.15  # babak 1: hook dulu, kemudian label
    for k, fr in enumerate(frames(f, ss, dur + 0.2)):
        if k >= nf: break
        t = n / FPS; lt = t - t0
        if f == "a1": fr = blur_faces(fr, k)
        if f == "a2":  # sorok teks asal klip ("mashaAllah Tabarakallah cucu tokmama") — label TOK MAMA diletak di situ
            fr = fr.copy(); reg = fr[280:450, 120:960]; bl = cv2.GaussianBlur(reg, (0, 0), 28)
            mk = np.zeros(reg.shape[:2], np.float32); cv2.rectangle(mk, (30, 20), (810, 150), 1, -1); mk = cv2.GaussianBlur(mk, (0, 0), 14)[..., None]
            fr[280:450, 120:960] = (reg * (1 - mk) + bl * mk).astype(np.uint8)
        img = Image.fromarray(np.ascontiguousarray(fr)).convert("RGBA")
        bt = (t % B) / B; z = 1 + 0.02 * math.exp(-bt * 5)
        if si > 0: z += 0.2 * (1 - ease(lt / 0.3))
        img = zoom(img, z)
        if si > 0 and lt < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(210 * (1 - lt / 0.12)))))
        if k == nf // 2: montage.append(img.copy())
        if si == 0 and lt < la:  # hook penuh pada frame 0
            out = ease((lt - (la - 0.25)) / 0.25)
            a = 1 - out
            paste(img, HOOK[0], CX, 360, a); paste(img, HOOK[1], CX, 470, a, 1 + 0.03 * math.exp(-bt * 5));             paste(img, HOOK[3], CX, 1330, a, 1 + 0.04 * math.exp(-bt * 5))
        else:
            l = lt - la; L = LAB[si]
            paste(img, L[0], CX, ty - 120, ease(l / 0.15), back(l / 0.3))
            paste(img, L[1], CX, ty, ease((l - 0.1) / 0.15), back((l - 0.1) / 0.35) * (1 + 0.025 * math.exp(-bt * 5)))
            paste(img, L[2], CX, ty + 115, ease((l - 0.35) / 0.2))
        enc.stdin.write(img.convert("RGB").tobytes()); n += 1
    t0 += dur
# penutup: kolaj 5 bukti kabur + ayat
bg = montage[-1].filter(ImageFilter.GaussianBlur(24)); bg.alpha_composite(Image.new("RGBA", (W, H), (25, 10, 20, 120)))
thumbs = []
for i, m in enumerate(montage):
    th = m.convert("RGB").resize((216, 384), Image.LANCZOS); card = Image.new("RGBA", (236, 404), (255, 255, 255, 255)); card.paste(th, (10, 10)); thumbs.append(card)
POS = [(170, 1370, -8), (350, 1400, 5), (530, 1360, -3), (710, 1405, 7), (890, 1370, -6)]
for k in range(int(round(TOT * FPS)) - n):
    lt = k / FPS; t = (n + k) / FPS; bt = (t % B) / B; img = bg.copy()
    for i, (x, y, r) in enumerate(POS):
        ta = 0.1 + i * B / 2; paste(img, thumbs[i], x - 30, y, ease((lt - ta) / 0.15), back((lt - ta) / 0.3) * 0.82, rot=r)
    paste(img, END[0], CX, 640, ease(lt / 0.2)); paste(img, END[1], CX, 770, ease((lt - 0.4) / 0.2), back((lt - 0.4) / 0.35) * (1 + 0.03 * math.exp(-bt * 5)))
    paste(img, END[2], CX, 900, ease((lt - 0.8) / 0.2))
    paste(img, END[3], CX, 1030, ease((lt - 2.0) / 0.2), back((lt - 2.0) / 0.35)); paste(img, END[4], CX, 1135, ease((lt - 2.4) / 0.2), back((lt - 2.4) / 0.35) * (1 + 0.03 * math.exp(-bt * 5)))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", TOT)
