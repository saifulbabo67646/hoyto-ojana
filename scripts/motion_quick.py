"""Quick motion gate (same motion metric as analyze.py, no audio / cut analysis).
usage: python motion_quick.py render.mp4
Gate (V3.2): motion mean 6.5-8.5, still frames <= 6 %, still 1-s windows 0. Prints a per-5-s profile so you can see
which stretch is dead (raise camera creep / add a mover there) or too busy (damp punches/shakes there).
"""
import os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analyze import motion  # noqa: E402

if len(sys.argv) < 2: raise SystemExit(__doc__)
m = motion(sys.argv[1]); w = [m[i:i + 10].mean() for i in range(0, len(m) - 10, 10)]
mean, still, still1 = float(m.mean()), float((m < 0.6).mean()), float(np.mean([x < 0.8 for x in w])) if w else 0.0
print('motion_mean', round(mean, 2), 'median', round(float(np.median(m)), 2), 'still_frac', round(still, 3), 'still_1s', round(still1, 3))
print('per 5 s:', [round(float(m[i:i + 50].mean()), 1) for i in range(0, len(m), 50)])
ok = 6.5 <= mean <= 8.5 and still <= 0.06 and still1 == 0
print('GATE', 'PASS' if ok else 'CHECK', '(target mean 6.5-8.5, still <= 6 %, still 1-s windows 0)')
