"""Create a new reel folder from the templates.

usage: python scripts/new_reel.py <reel_dir> [--engine layered|nested] [--force]
  layered (default) = V3.3 layered sets + rigs + V3.2 camera rig (templates/layered_build, gen.py)
  nested            = pure nested-zoom chain engine (templates/nested_zoom, build.py)
Creates:
  <reel>/_build/        generator + page/engine/rig/timeline templates (edit spec.py + actions.js.txt)
  <reel>/assets/{plates,layers,raw,src,sfx}/   <reel>/vo/   <reel>/audio/   <reel>/_work/
  <reel>/hf/            HyperFrames project (hyperframes.json, assets/js GSAP, assets/fonts if found)
  <reel>/AUDIT.md, VERB_MAP.md, BEAT_SHEET.md, PROMPTS.md (from templates/)
Never reuse an old reel folder for a new attempt: copy to <topic>_v2 etc.
"""
import argparse, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from vendor import copy_gsap, copy_fonts  # noqa: E402

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('reel'); ap.add_argument('--engine', choices=['layered', 'nested'], default='layered')
ap.add_argument('--force', action='store_true')
a = ap.parse_args()
R = os.path.abspath(a.reel)
if os.path.exists(R) and os.listdir(R) and not a.force:
    raise SystemExit(f'{R} exists and is not empty (use a new _vN folder, or --force)')
for d in ('_build', 'assets/plates', 'assets/layers', 'assets/raw', 'assets/src', 'assets/sfx', 'vo', 'audio', '_work',
          'hf/assets/img', 'hf/assets/js', 'hf/assets/fonts'):
    os.makedirs(os.path.join(R, d), exist_ok=True)
T = os.path.join(REPO, 'templates')
src = os.path.join(T, 'layered_build' if a.engine == 'layered' else 'nested_zoom')
for f in os.listdir(src):
    shutil.copy(os.path.join(src, f), os.path.join(R, '_build', f))
shutil.copy(os.path.join(T, 'hyperframes.json'), os.path.join(R, 'hf', 'hyperframes.json'))
for f, dst in (('AUDIT_TEMPLATE.md', 'AUDIT.md'), ('VERB_MAP_TEMPLATE.md', 'VERB_MAP.md'),
               ('BEAT_SHEET_TEMPLATE.md', 'BEAT_SHEET.md'), ('PROMPTS_TEMPLATE.md', 'PROMPTS.md')):
    p = os.path.join(T, f)
    if os.path.exists(p) and not os.path.exists(os.path.join(R, dst)):
        shutil.copy(p, os.path.join(R, dst))
try:
    copy_gsap(os.path.join(R, 'hf', 'assets', 'js'))
except SystemExit as e:
    print('warning:', e)
copy_fonts(os.path.join(R, 'hf', 'assets', 'fonts'))
print('reel ready:', R)
if a.engine == 'layered':
    print('next: words.tsv -> BEAT_SHEET.md + VERB_MAP rows -> PROMPTS.md -> prep_layers.py -> edit _build/spec.py + actions.js.txt'
          f' -> python {os.path.join(R, "_build", "gen.py")}')
else:
    print('next: words.tsv -> BEAT_SHEET.md -> chain images into assets/raw (Z1.. + S1) -> register.py per link -> edit'
          f' _build/config.js.txt + timeline.js.txt -> python {os.path.join(R, "_build", "build.py")}')
