# MODNet matte setiap frame slow.mp4 (288x512) -> mattes.npy (uint8)
import onnxruntime as ort, numpy as np, subprocess, os
sess = ort.InferenceSession(os.path.expanduser('~/easy-edit/models/modnet.onnx')); inp = sess.get_inputs()[0].name
W, H = 288, 512
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "slow.mp4", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
out = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    im = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
    m = sess.run(None, {inp: ((im / 255 - 0.5) / 0.5).transpose(2, 0, 1)[None]})[0][0, 0]
    out.append((m * 255).astype(np.uint8))
np.save("mattes.npy", np.array(out)); print(len(out))
