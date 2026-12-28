#!/usr/bin/env python3
"""Gabung slide-NN.png + audio/vNN.mp3 jadi video 1080x1920, masa slide ikut suara.
Guna: python3 video_ikut_suara.py <folder> <output.mp4>
"""
import subprocess, sys, os, glob
d, out = sys.argv[1], sys.argv[2]
os.chdir(d)
n = len(glob.glob("slide-[0-9][0-9].png")); fade = 0.5; lead = 0.35
dur_of = lambda f: float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
ad = [dur_of(f"audio/v{i:02d}.mp3") for i in range(n)]
dur = [max(3.0, a + lead + 0.75) for a in ad]; dur[-1] += 1.5
starts = []; t = 0
for i in range(n): starts.append(t); t += dur[i] - fade
total = sum(dur) - fade * (n - 1)
ins = []
for i in range(n): ins += ["-loop","1","-t",f"{dur[i]:.3f}","-i",f"slide-{i:02d}.png"]
for i in range(n): ins += ["-i", f"audio/v{i:02d}.mp3"]
fc = []; prev = "[0:v]"; off = 0
for i in range(1, n):
    off += dur[i-1] - fade
    fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={fade}:offset={off:.3f}[v{i}]"); prev = f"[v{i}]"
fc.append(f"{prev}format=yuv420p,fps=30[vo]")
for i in range(n):
    ms = int((starts[i] + (0.15 if i == 0 else lead)) * 1000)
    fc.append(f"[{n+i}:a]adelay={ms}|{ms},aformat=channel_layouts=stereo[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,loudnorm=I=-14:TP=-1.5,apad[ao]")
subprocess.run(["ffmpeg","-y","-loglevel","error",*ins,"-filter_complex",";".join(fc),"-map","[vo]","-map","[ao]",
                "-t",f"{total:.3f}","-c:v","libx264","-crf","20","-c:a","aac","-b:a","192k","-movflags","+faststart",out], check=True)
print(f"{out}: {total:.1f}s")
