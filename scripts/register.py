# Register a nested-zoom child image inside its parent: find K (zoom factor) and the centre (px,py) in the parent's
# 1080x1920 local frame by multi-scale normalised cross-correlation (numpy FFT, no OpenCV).
# usage: python register.py parent.jpg child.jpg [Kmin Kmax] [--prior px,py]
import sys, numpy as np
from PIL import Image, ImageFilter
G = 0.25                      # work grid: 270x480 for the 1080x1920 frame
def load(p, w, h):
    im = Image.open(p).convert('L').resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    a = np.asarray(im, np.float64); return a
def ncc(A, T):
    th, tw = T.shape; H, W = A.shape
    T = T - T.mean(); tn = np.sqrt((T ** 2).sum()) + 1e-9
    F = np.fft.rfft2(A, (H + th, W + tw)); FT = np.fft.rfft2(T[::-1, ::-1], (H + th, W + tw))
    num = np.fft.irfft2(F * FT, (H + th, W + tw))[th - 1:H, tw - 1:W]
    S = np.cumsum(np.cumsum(np.pad(A, ((1, 0), (1, 0))), 0), 1); S2 = np.cumsum(np.cumsum(np.pad(A ** 2, ((1, 0), (1, 0))), 0), 1)
    box = lambda S: S[th:, tw:] - S[:-th, tw:] - S[th:, :-tw] + S[:-th, :-tw]
    s1 = box(S); s2 = box(S2); n = th * tw
    var = np.maximum(s2 - s1 ** 2 / n, 1e-9)
    return num / (np.sqrt(var) * tn)
if len(sys.argv) < 3: raise SystemExit('usage: python register.py parent.jpg child.jpg [Kmin Kmax] [--prior px,py]')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
prior = None
if '--prior' in sys.argv: prior = tuple(map(float, sys.argv[sys.argv.index('--prior') + 1].split(','))); args = [a for a in args if ',' not in a]
pa, pb = args[0], args[1]; kmin = float(args[2]) if len(args) > 2 else 1.5; kmax = float(args[3]) if len(args) > 3 else 10
W, H = int(1080 * G), int(1920 * G)
A = load(pa, W, H)
res = []
for K in np.geomspace(kmin, kmax, 36):
    tw, th = int(round(W / K)), int(round(H / K))
    if tw < 12: continue
    T = load(pb, tw, th)
    R = ncc(A, T)
    if prior is not None:   # soft prior toward the expected centre
        yy, xx = np.mgrid[0:R.shape[0], 0:R.shape[1]]
        cx = (xx + tw / 2) / G; cy = (yy + th / 2) / G
        R = R - 0.15 * np.hypot(cx - prior[0], cy - prior[1]) / 1000
    i = np.unravel_index(np.argmax(R), R.shape)
    res.append((R[i], K, (i[1] + tw / 2) / G, (i[0] + th / 2) / G))
res.sort(reverse=True)
for r in res[:6]: print('ncc %.3f  K %.2f  centre %.0f,%.0f' % r)
