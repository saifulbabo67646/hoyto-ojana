"""Layer prep: rembg cut-out -> alpha clean (erode 1px + feather) -> crop to bbox -> optional LAB colour match to a set plate.
Needs: pip install "rembg[cpu]" pillow numpy scikit-image
usage: python prep_layers.py <src_dir> <out_dir> <set_plate.jpg> [name=strength ...]
Writes <out>/<name>.png and layers.json (sizes). Wheels/blades named *wheel*/*tyre*/blades get a concentric circular crop."""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session

def lab_match(rgb, alpha, ref, k):
    """Shift each layer's LAB mean/std a fraction k toward the set's (alpha-weighted)."""
    from skimage import color
    a = alpha > 128
    L = color.rgb2lab(rgb / 255.0); R = color.rgb2lab(ref / 255.0).reshape(-1, 3)
    m, s = L[a].mean(0), L[a].std(0) + 1e-6
    rm, rs = R.mean(0), R.std(0) + 1e-6
    tm = m + k * (rm - m); ts = s + k * 0.5 * (rs - s)   # std moves half as far: keep the object's own contrast
    tm[0] = m[0] + k * 0.5 * (rm[0] - m[0])                # luminance moves half as far too
    L2 = (L - m) / s * ts + tm
    out = np.clip(color.lab2rgb(L2) * 255, 0, 255)
    return out.astype(np.uint8)

def clean_alpha(al):
    im = Image.fromarray(al)
    im = im.filter(ImageFilter.MinFilter(3))          # erode 1 px (kills grey halo)
    im = im.filter(ImageFilter.GaussianBlur(0.8))     # feather
    return np.array(im)

if __name__ == '__main__':
    if len(sys.argv) < 4: raise SystemExit(__doc__)
    src, out, plate = sys.argv[1:4]
    k_over = dict(a.split('=') for a in sys.argv[4:])
    os.makedirs(out, exist_ok=True)
    sess = new_session('isnet-general-use')
    ref = np.array(Image.open(plate).convert('RGB').resize((192, 344)))
    meta = {}
    for f in sorted(os.listdir(src)):
        n, ext = os.path.splitext(f)
        if ext.lower() not in ('.jpg', '.png') or n.endswith('_set'): continue
        im = Image.open(os.path.join(src, f)).convert('RGB')
        cut = np.array(remove(im, session=sess))
        al = clean_alpha(cut[..., 3])
        rgb = np.array(im)
        k = float(k_over.get(n, 0.25))
        if k > 0: rgb = lab_match(rgb.astype(float), al, ref.astype(float), k)
        ys, xs = np.where(al > 8)
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        if any(t in n for t in ('wheel', 'tyre')):   # concentric square crop + circular alpha so rotation is true
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = max(x1 - x0, y1 - y0) / 2
            yy, xx = np.mgrid[:al.shape[0], :al.shape[1]]
            circ = np.clip((r - 1.5 - np.hypot(xx - cx, yy - cy)) * 1.5, 0, 1)
            al = (np.maximum(al / 255.0, 0) * 0 + circ * 255).astype(np.uint8)   # full disc: tyres are solid discs
            x0, x1, y0, y1 = int(cx - r), int(cx + r) + 1, int(cy - r), int(cy + r) + 1
        rgba = np.dstack([rgb, al])[y0:y1, x0:x1]
        Image.fromarray(rgba).save(os.path.join(out, n + '.png'))
        meta[n] = {'w': int(x1 - x0), 'h': int(y1 - y0)}
        print(n, meta[n], flush=True)
    json.dump(meta, open(os.path.join(out, 'layers.json'), 'w'), indent=1)
