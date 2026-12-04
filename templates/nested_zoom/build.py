# Nested-zoom reel builder: chain images (2K Flow stills -> jpg q90), sprite crop, index.html from index_src + config + timeline.
# Layout: <reel>/_build/{build.py, index_src.txt, config.js.txt, timeline.js.txt}  <reel>/assets/raw/Z1.jpg ... S1.jpg  -> <reel>/hf/
# usage: python <reel>/_build/build.py [--img]      (edit the Z list / sprite crop below for your chain)
import os, sys
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/')
IMG = R + '/hf/assets/img'; os.makedirs(IMG, exist_ok=True)
if '--img' in sys.argv or not os.path.exists(IMG + '/z1.jpg'):
    for z in ['Z1', 'Z2', 'Z3', 'Z4', 'Z5', 'Z6', 'Z7', 'Z8', 'Z9']:
        Image.open(f'{R}/assets/raw/{z}.jpg').convert('RGB').save(f'{IMG}/{z.lower()}.jpg', quality=90)
    s = Image.open(f'{R}/assets/raw/S1.jpg').convert('RGB')
    s.crop((748 - 450, 1375 - 450, 748 + 450, 1375 + 450)).resize((440, 440), Image.LANCZOS).save(f'{IMG}/s1.jpg', quality=90)
src = open(R + '/_build/index_src.txt', encoding='utf8').read()
src = src.replace('/*__CONFIG__*/', open(R + '/_build/config.js.txt', encoding='utf8').read())
src = src.replace('/*__TIMELINE__*/', open(R + '/_build/timeline.js.txt', encoding='utf8').read())
open(R + '/hf/index.html', 'w', encoding='utf8').write(src)
print('index.html', len(src))
