# Colourfulness (Hasler & Suesstrunk, on 0..1 RGB) + mean HSV saturation + mean luma, sampled at 1 fps.
# usage: python color.py a.mp4 b.mp4 ...   (numpy, ffmpeg on PATH). Target: colourfulness >= 0.32
import subprocess, sys, json, os, numpy as np
W, H = 108, 192
def frames(p):
    pr = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps=1,scale={W}:{H}', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True)
    a = np.frombuffer(pr.stdout, np.uint8); n = len(a) // (W * H * 3); return a[:n * W * H * 3].reshape(n, H, W, 3).astype(np.float32) / 255
res = {}
for p in sys.argv[1:]:
    fr = frames(p); cf = []; sat = []; lum = []
    for f in fr:
        R, G, B = f[..., 0], f[..., 1], f[..., 2]
        rg = R - G; yb = 0.5 * (R + G) - B
        cf.append(np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2))
        mx = f.max(-1); mn = f.min(-1); sat.append(np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0).mean())
        lum.append((0.2126 * R + 0.7152 * G + 0.0722 * B).mean())
    r = dict(colourfulness=round(float(np.mean(cf)), 3), saturation=round(float(np.mean(sat)), 3), luma=round(float(np.mean(lum)), 3))
    res[os.path.basename(p)] = r; print(os.path.basename(p), r, flush=True)
if os.environ.get('OUTJSON'): json.dump(res, open(os.environ['OUTJSON'], 'w'), indent=1)
