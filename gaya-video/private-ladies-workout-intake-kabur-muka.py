"""Promo PRIVATE LADIES WORKOUT — intake baru dibuka (<1 minit). 10 babak workout dipotong ikut bar 128 BPM, punch-zoom + flash setiap potongan,
denyut zoom ikut beat, teks interaktif warna-warni (kaunter rep, emoji, tag kawan), pil "INTAKE BARU DIBUKA" kekal di atas.
PRIVASI: muka semua klien dikaburkan — YuNet (bingkai penuh + jalur cermin dibesarkan 2x) dilebarkan ±5 frame, + latar dikaburkan MODNet;
muka CH dikecualikan ikut zon (KEEP). Muzik rancak dijana sendiri (bebas lesen), bunyi asal dibuang."""
import subprocess, json, math, numpy as np, cv2, onnxruntime as ort
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from importlib import import_module; globals().update(vars(import_module("private-ladies-workout-intake-seg")))  # seg.py
W, H, FPS = 1080, 1920, 30
BLK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
GV = "/root/.fonts/Great_Vibes_.woff2"
F = lambda p, s: ImageFont.truetype(p, s); CX = (W - 60) / 2
HOT, WHITE, DARK, YEL, MINT = (255, 70, 150), (255, 255, 255), (30, 12, 24), (255, 214, 10), (90, 230, 190)
FACES = json.load(open("faces.json"))
sess = ort.InferenceSession("/root/easy-edit/models/modnet.onnx"); INP = sess.get_inputs()[0].name
KEEP = {1: lambda cx, cy: cx > 250 and cy < 560, 3: lambda cx, cy: cx < 620 and cy < 560, 9: lambda cx, cy: cx < 620 and cy < 560,
        5: lambda cx, cy: 440 < cx < 640 and 470 < cy < 610, 10: lambda cx, cy: cx > 560}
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
# ---------- aset teks
TITLE = [stext("PRIVATE", F(BLK, 150), HOT, 6), stext("LADIES WORKOUT", F(BLK, 96), WHITE, 5), pill("INTAKE BARU DIBUKA!", F(BLK, 50), DARK, YEL, icon="🎉")]
LOC = pill("KLTS Gombak", F(BLK, 46), DARK, WHITE, icon="📍")
TAG = pill("INTAKE BARU DIBUKA", F(BLK, 34), WHITE, HOT, 30)
TX = {1: [stext("Jom masuk!", F(BLK, 100), WHITE), row([emoji("🚪", 80), stext("terus workout", F(BLK, 70), YEL)])],
      2: [stext("Mana orang", F(BLK, 90), WHITE), row([stext("GOMBAK?", F(BLK, 130), YEL), emoji("🙋", 110)])],
      3: [stext("KHAS WANITA", F(BLK, 104), WHITE), row([stext("SAHAJA", F(BLK, 120), HOT), emoji("🧕", 110)])],
      4: [pill("LIMITED SLOT", F(BLK, 56), WHITE, HOT, icon="⏳"), row([stext("Tak ramai", F(BLK, 96), WHITE), emoji("👭", 90)]), pill("satu kelas, lebih FOKUS!", F(BLK, 46), DARK, MINT, icon="🎯")],
      5: [row([stext("Angkat dumbbell!", F(BLK, 86), WHITE), emoji("🏋️", 86)])],
      6: [row([stext("Peluh =", F(BLK, 86), WHITE), stext("SERONOK", F(BLK, 104), YEL), emoji("💦", 90)])],
      7: [stext("Ruang PRIVATE", F(BLK, 96), WHITE), row([stext("& selesa", F(BLK, 96), MINT), emoji("✨", 90)])],
      8: [stext("Semangat", F(BLK, 86), WHITE), row([stext("SAMPAI HABIS!", F(BLK, 100), HOT), emoji("💪", 96)])],
      9: [row([stext("Tag kawan workout", F(BLK, 76), WHITE), emoji("👭", 80)]), pill("@kawan_anda", F(BLK, 48), WHITE, HOT, icon="👉")],
      10: [row([stext("Siapa nak join?", F(BLK, 92), WHITE), emoji("✋", 90)])]}
HAND = emoji("🙋", 96)
END = [stext("INTAKE BARU", F(BLK, 120), WHITE, 6), row([stext("DIBUKA SEKARANG!", F(BLK, 84), YEL), emoji("🎉", 84)]),
       pill("PRIVATE LADIES WORKOUT", F(BLK, 44), DARK, WHITE, icon="🧕"), pill("Berminat? DM saya!", F(BLK, 58), WHITE, HOT, 50)]
# ---------- privasi
def matte(rgb):
    s = cv2.resize(rgb, (288, 512)).astype(np.float32); x = ((s / 255 - 0.5) / 0.5).transpose(2, 0, 1)[None]
    m = sess.run(None, {INP: x})[0][0, 0]; m = cv2.dilate(np.clip(m * 1.6, 0, 1), np.ones((9, 9), np.uint8)); return cv2.GaussianBlur(cv2.resize(m, (W, H)), (0, 0), 8)[..., None]
def privacy(rgb, si, k, mod):
    out = rgb
    if mod:
        m = matte(rgb); bg = cv2.GaussianBlur(rgb, (0, 0), 9); out = (rgb * m + bg * (1 - m)).astype(np.uint8)
    fl = FACES[si]; boxes = [b for j in range(max(0, k - 6), min(len(fl), k + 7)) for b in fl[j]]
    out = out.copy()
    for x, y, w, h, sc in boxes:
        cx, cy = x + w / 2, y + h / 2
        if IDS[si] in KEEP and KEEP[IDS[si]](cx, cy): continue
        if IDS[si] in (6, 8) and cy > 1100: continue
        if IDS[si] == 1 and cx >= 250: continue  # babak masuk: hanya CH di depan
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
END_D = 3 * BAR; TOT = sum(s[2] for s in SEGS) * BAR + END_D
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "music_rancak.wav",
    "-filter_complex", f"[1:a]atrim=0:{TOT:.3f},afade=t=out:st={TOT - 1.2:.3f}:d=1.2[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "reel-private-ladies-workout-intake.mp4"], stdin=subprocess.PIPE)
n = 0; last = None; t0 = 0.0
for si, (f, ss, bars, kab, mod) in enumerate(SEGS):
    cid = IDS[si]; dur = bars * BAR; nf = int(round((t0 + dur) * FPS)) - n
    for k, fr in enumerate(frames(f, ss, dur + 0.2)):
        if k >= nf: break
        t = n / FPS; lt = t - t0
        arr = privacy(fr, si, k, mod) if kab else fr
        img = Image.fromarray(arr).convert("RGBA")
        bt = (t % B) / B; z = 1 + 0.022 * math.exp(-bt * 5)
        if si > 0: z += 0.18 * (1 - ease(lt / 0.3))
        img = zoom(img, z)
        if si > 0 and lt < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - lt / 0.12)))))
        last = img.copy()
        if si == 0:
            paste(img, TITLE[0], CX, 420, 1, 1 + 0.02 * math.sin(t * 6)); paste(img, TITLE[1], CX, 560); paste(img, TITLE[2], CX, 700, 1, 1 + 0.03 * math.exp(-bt * 5)); paste(img, LOC, CX, 830)
        else:
            paste(img, TAG, CX, 300, 1); d = ImageDraw.Draw(img)
            if int(t * 2) % 2 == 0: d.ellipse([CX - TAG.width / 2 + 22, 288, CX - TAG.width / 2 + 40, 306], fill=WHITE)
            if cid == 2: paste(img, LOC, CX, 1550, ease((lt - 1.2) / 0.2), back((lt - 1.2) / 0.3))
            if cid == 1: paste(img, LOC, CX, 1540, ease((lt - 0.6) / 0.2), back((lt - 0.6) / 0.3))
            items = TX[cid]; ys = {1: [1300, 1420], 2: [1180, 1310], 3: [1290, 1420], 4: [1250, 1370, 1490], 5: [1300], 6: [1380], 7: [1300, 1420], 8: [1290, 1420], 9: [1300, 1440], 10: [1300]}[cid]
            for j, (im_, y) in enumerate(zip(items, ys)):
                ta = 0.15 + j * B; paste(img, im_, CX, y + 30 * (1 - ease((lt - ta) / 0.25)), ease((lt - ta) / 0.2), back((lt - ta) / 0.35) * (1 + 0.025 * math.exp(-bt * 5)))
            if cid == 5:  # kaunter rep ikut beat
                cnt = min(8, int(lt / B) + 1); c = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
                cd.ellipse([10, 10, 210, 210], fill=HOT, outline=WHITE, width=8); cd.text((110, 108), str(cnt), font=F(BLK, 120), fill=WHITE, anchor="mm")
                paste(img, c, CX, 1460, 1, back(bt / 0.4)); paste(img, stext("REP", F(BLK, 40), YEL, 3), CX + 150, 1390)
            if cid in (10, 2):
                for j in range(5):
                    ta = 0.6 + j * B; paste(img, HAND, CX - 320 + 160 * j, 1450, ease((lt - ta) / 0.15), back((lt - ta) / 0.3), rot=8 * math.sin(t * 8 + j))
        enc.stdin.write(img.convert("RGB").tobytes()); n += 1
    t0 += dur
blur = last.filter(ImageFilter.GaussianBlur(22)); blur.alpha_composite(Image.new("RGBA", (W, H), (30, 10, 25, 110)))
for k in range(int(round(TOT * FPS)) - n):
    lt = k / FPS; t = (n + k) / FPS; bt = (t % B) / B; img = blur.copy()
    paste(img, END[0], CX, 760, ease(lt / 0.2), back(lt / 0.35)); paste(img, END[1], CX, 890, ease((lt - 0.3) / 0.2), back((lt - 0.3) / 0.35))
    paste(img, END[2], CX, 1010, ease((lt - 0.7) / 0.2)); paste(img, LOC, CX, 1110, ease((lt - 0.9) / 0.2)); paste(img, END[3], CX, 1240, ease((lt - 1.1) / 0.2), back((lt - 1.1) / 0.35) * (1 + 0.03 * math.exp(-bt * 5)))
    enc.stdin.write(img.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); print("done", TOT)
