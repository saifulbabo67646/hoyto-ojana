"""Locate third-party runtime files (GSAP, fonts) without hard-coded machine paths.

Search order for GSAP (gsap.min.js + MotionPathPlugin.min.js):
  1. $MM_GSAP_DIR
  2. <repo>/node_modules/gsap/dist          (run `npm i gsap` once in the repo root)
  3. <cwd>/node_modules/gsap/dist
Fonts: $MM_FONTS_DIR or <repo>/assets/fonts (download Anek Bangla / Anton from Google Fonts, both OFL).
"""
import os, shutil

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GSAP_FILES = ('gsap.min.js', 'MotionPathPlugin.min.js')


def gsap_dir():
    cands = [os.environ.get('MM_GSAP_DIR'), os.path.join(REPO, 'node_modules', 'gsap', 'dist'),
             os.path.join(os.getcwd(), 'node_modules', 'gsap', 'dist')]
    for c in cands:
        if c and os.path.exists(os.path.join(c, 'gsap.min.js')):
            return c
    raise SystemExit('GSAP not found: run `npm i gsap` in the repo root or set MM_GSAP_DIR to a folder with gsap.min.js')


def copy_gsap(dst_js_dir):
    os.makedirs(dst_js_dir, exist_ok=True)
    src = gsap_dir()
    for f in GSAP_FILES:
        p = os.path.join(src, f)
        if os.path.exists(p):
            shutil.copy(p, os.path.join(dst_js_dir, f))


def copy_fonts(dst_font_dir, names=('AnekBangla.ttf',)):
    src = os.environ.get('MM_FONTS_DIR') or os.path.join(REPO, 'assets', 'fonts')
    os.makedirs(dst_font_dir, exist_ok=True)
    for n in names:
        p = os.path.join(src, n)
        if os.path.exists(p):
            shutil.copy(p, os.path.join(dst_font_dir, n))
        else:
            print(f'warning: font {n} not found in {src} (download it from Google Fonts, OFL)')
