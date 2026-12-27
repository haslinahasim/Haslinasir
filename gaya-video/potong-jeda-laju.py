"""Pendekkan video bercakap (klien: "cut sikit"): buang jeda senyap > 0.25s (pad 0.08s) + laju 1.1x (atempo, pic suara kekal).
Guna: python3 potong-jeda-laju.py in.mov out.mp4 [laju=1.1] [hujung_saat]"""
import subprocess, re, sys
IN, OUT = sys.argv[1], sys.argv[2]; SP = float(sys.argv[3]) if len(sys.argv) > 3 else 1.1
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", IN], capture_output=True, text=True).stdout)
END = float(sys.argv[4]) if len(sys.argv) > 4 else dur
o = subprocess.run(["ffmpeg", "-i", IN, "-af", "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
P = 0.08; keep = []; cur = 0.0
for s, e in zip(st, en):
    if s <= 0.05: cur = max(0, e - P); continue
    if s >= END: break
    if s + P > cur: keep.append((cur, s + P))
    cur = e - P
if cur < END: keep.append((cur, END))
keep = [(a, b) for a, b in keep if b - a > 0.05]; n = len(keep); fc = ""
for i, (a, b) in enumerate(keep):
    fc += f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-0.015:.3f}:d=0.015[a{i}];"
fc += "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca];[cv]setpts=PTS/{SP},fps=30[v];[ca]atempo={SP}[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", IN, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", OUT], check=True)
print(OUT, n, "segmen")
