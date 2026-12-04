"""Burst sheets: N fps frame strips around every hand-off / verb action / camera accent -> labelled JPG sheets.

usage:
  python bursts.py render.mp4 out/bursts --fps 12 --seg "dive 22.55:22.1-22.95" --seg "whip 2.95:2.8-3.4"
  python bursts.py render.mp4 out/bursts --fps 12 --segs segs.json      # [["label", start, end], ...]
  python bursts.py render.mp4 out/bursts --fps 6 --at 2.7,4.0,4.5 --pad 0.5   # windows around times
Writes out/bursts_0.jpg, _1.jpg ... (8 rows per sheet). Use 6 fps for nested-zoom hand-offs, 12 fps for verb
actions and camera accents (whips, light-dips and Veo bursts under 0.4 s are invisible at 6 fps), 60 fps for forensics.
Look for: continuous move, radial streak at the dive peak, black corners after rolls, props cut at frame edges,
cards pushed into the title zone by a punch-in, shadows leaving the floor, wheel hubs that don't advance.
"""
import argparse, json, os, subprocess
from PIL import Image, ImageDraw, ImageFont


def font(size):
    for f in ('arialbd.ttf', 'Arial Bold.ttf', 'DejaVuSans-Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf'):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('video'); ap.add_argument('out_prefix')
    ap.add_argument('--fps', type=float, default=12)
    ap.add_argument('--seg', action='append', default=[], help='"label:start-end"')
    ap.add_argument('--segs', help='JSON file [[label, start, end], ...]')
    ap.add_argument('--at', help='comma list of times; window = t-pad .. t+pad')
    ap.add_argument('--pad', type=float, default=0.3)
    ap.add_argument('--w', type=int, default=120)
    a = ap.parse_args()
    segs = []
    if a.segs: segs += [tuple(x) for x in json.load(open(a.segs, encoding='utf-8'))]
    for s in a.seg:
        lab, rng = s.rsplit(':', 1); t0, t1 = rng.split('-'); segs.append((lab, float(t0), float(t1)))
    if a.at:
        segs += [(f'{float(t):.2f}', max(0, float(t) - a.pad), float(t) + a.pad) for t in a.at.split(',')]
    if not segs: raise SystemExit('give --seg, --segs or --at')
    W = a.w; H = int(round(W * 16 / 9)); f = font(14)
    rows = []
    for lab, t0, t1 in segs:
        d = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-t', f'{t1 - t0:.3f}', '-i', a.video, '-vf',
                            f'fps={a.fps},scale={W}:{H}', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout
        n = len(d) // (W * H * 3)
        rows.append((lab, t0, [Image.frombytes('RGB', (W, H), d[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(n)]))
    os.makedirs(os.path.dirname(os.path.abspath(a.out_prefix)), exist_ok=True)
    for k in range(0, len(rows), 8):
        part = rows[k:k + 8]; cols = max(1, max(len(r[2]) for r in part))
        img = Image.new('RGB', (cols * W, len(part) * (H + 36)), (18, 18, 18)); dr = ImageDraw.Draw(img)
        for r, (lab, t0, fr) in enumerate(part):
            y = r * (H + 36); dr.text((4, y + 2), str(lab), fill='white', font=f)
            for i, im in enumerate(fr):
                img.paste(im, (i * W, y + 34)); dr.text((i * W + 3, y + 18), f'{t0 + i / a.fps:.2f}', fill='yellow', font=f)
        p = f'{a.out_prefix}_{k // 8}.jpg'; img.save(p, quality=85); print(p, img.size)


if __name__ == '__main__':
    main()
