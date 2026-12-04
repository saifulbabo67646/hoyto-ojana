"""Tile HyperFrames snapshot frames into one labelled contact sheet.
usage: python sheet.py <snaps_dir> out.jpg [cols=8] [width=200]
(snapshots: npx hyperframes snapshot --at 1.2,3.4,... --no-end -o _snaps). Vision tools may refuse to re-load the
same file name many times: write a new name per review round (sheet_r1.jpg, sheet_r2.jpg ...).
For a whole render use ffmpeg instead:
  ffmpeg -i render.mp4 -vf "fps=1,scale=180:320,tile=10x8" -frames:v 1 sheet_1fps.jpg
"""
import glob, os, re, sys
from PIL import Image, ImageDraw, ImageFont

if len(sys.argv) < 3: raise SystemExit(__doc__)
d, out = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 8; W = int(sys.argv[4]) if len(sys.argv) > 4 else 200; H = int(W * 16 / 9)
t_of = lambda p: float(re.search(r'at-(\d+(?:\.\d+)?)s', p).group(1))
fs = sorted([p for p in glob.glob(os.path.join(d, '*.png')) + glob.glob(os.path.join(d, '*.jpg')) if re.search(r'at-\d', p)], key=t_of)
if not fs: raise SystemExit('no frames in ' + d)
try: f = ImageFont.truetype('arialbd.ttf', 16)
except OSError: f = ImageFont.load_default()
im = Image.new('RGB', (W * cols, (H + 22) * ((len(fs) + cols - 1) // cols)), (20, 20, 20)); dr = ImageDraw.Draw(im)
for i, p in enumerate(fs):
    x = (i % cols) * W; y = (i // cols) * (H + 22)
    im.paste(Image.open(p).convert('RGB').resize((W, H)), (x, y + 22)); dr.text((x + 4, y + 2), f'{t_of(p):.2f}s', fill='yellow', font=f)
im.save(out, quality=85); print(out, im.size)
