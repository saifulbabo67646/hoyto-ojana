# Layered-scene reel generator (V3.3 layered sets + rigs, V3.2 camera rig, V3.1 titles/verb map) -> hf/index.html
# Layout (scripts/new_reel.py creates it):  <reel>/_build/{gen.py, spec.py, actions.js.txt, page.txt, engine.js.txt,
#   rig.js.txt, tl_head.js.txt}   <reel>/assets/layers/*.png (prep_layers.py output)   <reel>/assets/plates/*.jpg (empty sets)
#   <reel>/hf/ (HyperFrames project: assets/js gsap + MotionPathPlugin, assets/fonts)
# usage (from anywhere): python <reel>/_build/gen.py      (Python 3.10+, Pillow)
import os, json, shutil
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/')
HF = R + '/hf'; IMG = HF + '/assets/img'; os.makedirs(IMG, exist_ok=True); os.makedirs(R + '/_work', exist_ok=True)
LAY = R + '/assets/layers'; PLT = R + '/assets/plates'
exec(open(R + '/_build/spec.py', encoding='utf8').read())      # SCENES, CAMS, TITLES, TITLE_TEXT, FG, OC, SRC, DUR, DAMP, NODAMP

META = {}
def layer_html(L, kids):
    src = os.path.join(LAY, L['img'] + '.png')
    iw, ih = Image.open(src).size
    w = L.get('w') or L['h'] * iw / ih
    h = w * ih / iw
    ax, ay = L.get('anchor', [0.5, 1]); px, py = L.get('pivot', [ax, ay])
    dst = os.path.join(IMG, L['img'] + '.png')
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src): shutil.copy(src, dst)
    META[L['id']] = dict(w=round(w, 1), h=round(h, 1))
    style = f"left:{L['x'] - ax * w:.1f}px;top:{L['y'] - ay * h:.1f}px;width:{w:.1f}px;height:{h:.1f}px;z-index:{L.get('zi', 10)};"
    if L.get('hidden'): style += 'opacity:0;'
    sh = ''; S = L.get('shadow')
    if S:
        cw, ch = S.get('cw', 0.8) * w, S.get('ch', 26); bx, by = ax * w, ay * h
        cast = ''
        if S.get('cast', 0) > 0:
            cast = (f'<img class="cast" src="assets/img/{L["img"]}.png" style="--b:{S.get("blur", 7)}px;--o:{S["cast"]};left:{-w / 2:.1f}px;top:{-h:.1f}px;'
                    f'width:{w:.1f}px;height:{h:.1f}px;transform:scaleY({S.get("len", 0.35)}) skewX({S.get("skew", -40)}deg){" scaleX(-1)" if L.get("flip") else ""};">')
        ao = f'<div class="ao" style="--o:{S.get("contact", 0.45)};left:{-cw / 2 + S.get("dx", 0):.1f}px;top:{-ch / 2 + S.get("dy", 0):.1f}px;width:{cw:.1f}px;height:{ch:.1f}px;"></div>' if S.get('contact', 0) > 0 else ''
        sh = f'<div class="sh" id="{L["id"]}_sh" style="left:{bx:.1f}px;top:{by:.1f}px;">{cast}{ao}</div>'
    tf = []
    if L.get('flip'): tf.append('scaleX(-1)')
    if L.get('rot'): tf.append(f'rotate({L["rot"]}deg)')
    filt = f'filter:{L["filter"]};' if L.get('filter') else ''
    img = f'<img class="im" src="assets/img/{L["img"]}.png" style="{"transform:" + " ".join(tf) + ";" if tf else ""}{filt}">'
    kid_un = ''.join(k for k, a in kids if a == 'under'); kid_bd = ''.join(k for k, a in kids if a == 'bd'); kid_ly = ''.join(k for k, a in kids if a == 'ly')
    extra = L.get('html', '')
    body = f'<div class="bd" id="{L["id"]}_b" style="transform-origin:{px * 100:.2f}% {py * 100:.2f}%;">{kid_un}{img}{kid_bd}{extra}</div>'
    return f'<div class="ly" id="{L["id"]}" style="{style}">{sh}{kid_ly}{body}</div>'

def plate_src(name):
    src = os.path.join(PLT, name + '.jpg'); dst = os.path.join(IMG, name + '.jpg')
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        im = Image.open(src).convert('RGB'); im = im.resize((1296, 2304), Image.LANCZOS) if im.width > 1296 else im; im.save(dst, quality=92)
    return f'assets/img/{name}.jpg'

# damp per-scene camera moves by DAMP (a first render measured motion mean 10.9 vs target 6.5-8.5); NODAMP scenes keep their keys
import math
for sid, keys in CAMS.items():
    if sid in NODAMP or len(keys) < 2: continue
    mx = sum(k[1] for k in keys) / len(keys); my = sum(k[2] for k in keys) / len(keys); mk = sum(math.log(k[3]) for k in keys) / len(keys)
    for k in keys:
        k[1] = round(mx + (k[1] - mx) * DAMP, 1); k[2] = round(my + (k[2] - my) * DAMP, 1); k[3] = round(math.exp(mk + (math.log(k[3]) - mk) * DAMP), 4)
scenes_html = []; cfg = []; refs = set()
for f in os.listdir(LAY):
    if f.endswith('.png') and (not os.path.exists(os.path.join(IMG, f)) or os.path.getmtime(os.path.join(IMG, f)) < os.path.getmtime(os.path.join(LAY, f))): shutil.copy(os.path.join(LAY, f), os.path.join(IMG, f))
for S in SCENES:
    Ls = S.get('layers', [])
    def build(L):
        kids = [(build(c), c.get('attach', 'bd')) for c in Ls if c.get('parent') == L['id']]
        return layer_html(L, kids)
    planes = {}
    for L in [L for L in Ls if not L.get('parent')]: planes.setdefault((L.get('z', 1), L.get('zi', 10)), []).append(build(L))
    ps = plate_src(S['plate']); refs.add(ps)
    filt = S.get('filt', 'saturate(1.55) contrast(1.08)')
    gh = ''.join(f'<img class="plate gh" src="{ps}" style="filter:{filt}">' for _ in range(6)) if S.get('ghosts') else ''
    html = [f'<div class="cam" data-z="1" style="z-index:0"><img class="plate" src="{ps}" style="filter:{filt}">{gh}{S.get("under", "")}</div>']
    for (z, zi), items in sorted(planes.items(), key=lambda kv: kv[0][1]):
        html.append(f'<div class="cam" data-z="{z}" style="z-index:{zi}">' + ''.join(items) + '</div>')
    if S.get('over'): html.append(f'<div class="cam" data-z="1" style="z-index:{S.get("over_zi", 50)}">{S["over"]}</div>')
    if S.get('over2'): html.append(f'<div class="cam" data-z="{S.get("over2_z", 0.8)}" style="z-index:{S.get("over2_zi", 55)}">{S["over2"]}</div>')
    scenes_html.append(f'<div class="scene" id="sc_{S["id"]}">' + '\n'.join(html) + '</div>')
    cfg.append(dict(id=S['id'], t0=S['t0'], t1=S['t1'], tr=S.get('tr'), wdir=S.get('wdir', 1), cam=CAMS[S['id']], gh=S.get('gh', [])))

CONFIG = ('const SCENES_CFG = ' + json.dumps(cfg) + ';\nconst TITLES = ' + json.dumps(TITLES) + ';\n')
T = open(R + '/_build/page.txt', encoding='utf8').read()
T = T.replace('/*__CONFIG__*/', CONFIG)
T = T.replace('/*__ENGINE__*/', open(R + '/_build/engine.js.txt', encoding='utf8').read() + '\n' + open(R + '/_build/rig.js.txt', encoding='utf8').read())
tlj = open(R + '/_build/tl_head.js.txt', encoding='utf8').read().replace('/*__ACTIONS__*/', open(R + '/_build/actions.js.txt', encoding='utf8').read())
T = T.replace('/*__TIMELINE__*/', tlj)
T = T.replace('<!--__SCENES__-->', '\n'.join(scenes_html))
T = T.replace('<!--__FG__-->', FG).replace('<!--__OC__-->', OC).replace('<!--__SRC__-->', SRC)
tit = ''.join(f'<div class="title g-{c}" id="{i}"{(" data-w=" + chr(34) + str(w) + chr(34)) if w else ""}{(" style=" + chr(34) + "top:" + str(y[0]) + "px" + chr(34)) if y else ""}>' + (f'<div class="l1" data-layout-allow-occlusion>{a}</div>' if a else '') +
              f'<div class="l2-mask" data-layout-ignore><div class="l2" data-layout-ignore>{b}</div></div></div>\n' for i, c, a, b, w, *y in TITLE_TEXT)
T = T.replace('<!--__TITLES__-->', tit)
for f in os.listdir(IMG):
    if f.endswith('.png'): refs.add('assets/img/' + f)
T = T.replace('<!--__REFS__-->', ''.join(f'<img src="{s}">' for s in sorted(refs)))
T = T.replace('__DUR__', str(DUR))
open(HF + '/index.html', 'w', encoding='utf8').write(T)
json.dump(META, open(R + '/_work/layer_meta.json', 'w'), indent=0)
print('index.html', len(T), 'scenes', len(SCENES), 'layers', len(META))
