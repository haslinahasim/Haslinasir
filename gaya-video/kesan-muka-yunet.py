import subprocess, numpy as np, cv2, json
from importlib import import_module; globals().update(vars(import_module("private-ladies-workout-intake-seg")))  # seg.py
W, H = 1080, 1920
det = cv2.FaceDetectorYN.create("/root/easy-edit/models/yunet.onnx", "", (W, H), 0.55, 0.3, 5000)
dt = cv2.FaceDetectorYN.create("/root/easy-edit/models/yunet.onnx", "", (W * 2, 1000), 0.55, 0.3, 5000)
out = []
for si, (f, ss, bars, kab, mod) in enumerate(SEGS):
    dur = bars * BAR + 0.1; res = []
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", f, "-t", f"{dur:.3f}", "-vf", VF, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        im = np.frombuffer(b, np.uint8).reshape(H, W, 3); boxes = []
        if kab:
            _, r = det.detect(im)
            if r is not None: boxes += [[float(v) for v in x[:4]] + [float(x[14])] for x in r]
            top = cv2.resize(im[200:700], (W * 2, 1000))  # jalur cermin, dibesarkan 2x untuk muka kecil
            _, r = dt.detect(top)
            if r is not None: boxes += [[float(x[0]) / 2, float(x[1]) / 2 + 200, float(x[2]) / 2, float(x[3]) / 2, float(x[14])] for x in r]
        res.append(boxes)
    out.append(res); print(si, f, len(res), sum(len(x) for x in res))
json.dump(out, open("faces.json", "w"))
