"""LAYERED SCENE COMPOSER: scene spec JSON -> HyperFrames project (index.html + assets/).
usage: python compose.py spec.json out_dir
Spec:
{ "fps":60, "duration":12, "motion_blur":true, "shutter":180,
  "assets_dirs":["layers","src"],            # where images are looked up (relative to the spec)
  "timeline":"timeline.js",                  # user GSAP script; gets `tl` + rigs.js helpers
  "scenes":[ { "id":"room", "start":0, "end":9,
     "plate":{"img":"room_set.jpg", "z":1},  # empty set, drawn cover 1080x1920
     "layers":[ {
        "id":"bed", "img":"bed.png", "x":620, "y":1420,   # anchor point in frame px (children: parent-local px)
        "w":520,                       # display width (height from the image aspect) - or "h"
        "anchor":[0.5,1],              # which point of the image sits at x,y (floor objects: bottom-centre)
        "pivot":[0.5,1],               # transform-origin of the body (shoulder, hub, hinge); default = anchor
        "z":1,                         # depth for camera parallax (1 = set plane; 0.6 = near; 2 = far)
        "zi":20,                       # stacking order inside the scene
        "parent":null, "attach":"bd",  # rig child: parent's body ("bd"), body-but-behind ("under") or ground mover ("ly")
        "hidden":true,                 # starts invisible (a rig action shows it)
        "flip":false, "rot":0,         # static mirror / static rotation of the image inside the body
        "squash":null,                 # static perspective squash container scaleY (fan blades seen from below: 0.3)
        "shadow":{"cast":0.32, "len":0.35, "skew":-40, "blur":7, "contact":0.45, "cw":0.8, "ch":26}
     } ] } ],
  "sfx":[["thud.mp3", 0.6, -10], ...]       # handled by mix.py, not the page
}
Shadow model (light from upper-left-front): cast = the layer's own silhouette, blackened, squashed to `len` of
its height, sheared by `skew` deg, blurred, multiplied at opacity `cast`; contact = AO ellipse `cw`*w by `ch` px
at the base with opacity `contact`. Both live in #id_sh inside the ground mover, so they stay on the floor while
the body drops/bobs and travel with the mover.
"""
import json, os, shutil, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vendor import copy_gsap                      # GSAP from node_modules or $MM_GSAP_DIR
RIGS = os.path.join(os.path.dirname(HERE), 'templates', 'rigs', 'rigs.js')

CSS = """* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #07090d; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #07090d; }
.scene { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; opacity: 0; }
.cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; pointer-events: none; }
.plate { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
.ly, .bd { position: absolute; }
.bd { left: 0; top: 0; width: 100%; height: 100%; }
.bd > img.im { position: absolute; left: 0; top: 0; width: 100%; height: 100%; display: block; }
.sh { position: absolute; width: 0; height: 0; mix-blend-mode: multiply; }
.sh .cast { position: absolute; filter: brightness(0) blur(var(--b)); opacity: var(--o); transform-origin: 50% 100%; }
.sh .ao { position: absolute; border-radius: 50%; background: radial-gradient(closest-side, rgba(20,10,0,var(--o)), rgba(20,10,0,0)); }
.sq { position: absolute; left: 0; top: 0; width: 100%; height: 100%; }
"""

def find(spec_dir, dirs, name):
    for d in dirs:
        p = os.path.join(spec_dir, d, name)
        if os.path.exists(p): return p
    raise FileNotFoundError(name)

def layer_html(L, kids, spec_dir, dirs, assets, meta):
    src = find(spec_dir, dirs, L['img'])
    iw, ih = Image.open(src).size
    w = L.get('w') or L['h'] * iw / ih
    h = w * ih / iw
    ax, ay = L.get('anchor', [0.5, 1])
    px, py = L.get('pivot', [ax, ay])
    shutil.copy(src, os.path.join(assets, L['img']))
    meta[L['id']] = dict(w=round(w, 1), h=round(h, 1))
    style = f"left:{L['x'] - ax * w:.1f}px;top:{L['y'] - ay * h:.1f}px;width:{w:.1f}px;height:{h:.1f}px;z-index:{L.get('zi', 10)};"
    if L.get('hidden'): style += 'opacity:0;'
    sh = ''
    S = L.get('shadow')
    if S:
        cw, ch = S.get('cw', 0.8) * w, S.get('ch', 26)
        bx, by = ax * w, ay * h                               # shadow origin = anchor point (floor contact)
        cast = ''
        if S.get('cast', 0) > 0:
            cast = (f'<img class="cast" src="assets/{L["img"]}" style="--b:{S.get("blur", 7)}px;--o:{S["cast"]};left:{-w / 2:.1f}px;top:{-h:.1f}px;'
                    f'width:{w:.1f}px;height:{h:.1f}px;transform:scaleY({S.get("len", 0.35)}) skewX({S.get("skew", -40)}deg)'
                    f'{" scaleX(-1)" if L.get("flip") else ""};">')
        ao = f'<div class="ao" style="--o:{S.get("contact", 0.45)};left:{-cw / 2:.1f}px;top:{-ch / 2:.1f}px;width:{cw:.1f}px;height:{ch:.1f}px;"></div>' if S.get('contact', 0) > 0 else ''
        sh = f'<div class="sh" id="{L["id"]}_sh" style="left:{bx:.1f}px;top:{by:.1f}px;">{cast}{ao}</div>'
    tf = []
    if L.get('flip'): tf.append('scaleX(-1)')
    if L.get('rot'): tf.append(f'rotate({L["rot"]}deg)')
    img = f'<img class="im" src="assets/{L["img"]}" style="{"transform:" + " ".join(tf) if tf else ""}">'
    kid_un = ''.join(k for k, a in kids if a == 'under')         # inside the body but BEHIND its image (arm behind torso)
    kid_bd = ''.join(k for k, a in kids if a == 'bd')
    kid_ly = ''.join(k for k, a in kids if a == 'ly')
    body = f'<div class="bd" id="{L["id"]}_b" style="transform-origin:{px * 100:.2f}% {py * 100:.2f}%;">{kid_un}{img}{kid_bd}</div>'
    if L.get('squash'):
        body = f'<div class="sq" style="transform:scaleY({L["squash"]});transform-origin:{px * 100:.2f}% {py * 100:.2f}%;">{body}</div>'
    return f'<div class="ly" id="{L["id"]}" style="{style}">{sh}{kid_ly}{body}</div>'

def compose(spec_path, out):
    spec_dir = os.path.dirname(os.path.abspath(spec_path))
    spec = json.load(open(spec_path, encoding='utf-8'))
    dirs = spec.get('assets_dirs', ['.'])
    assets = os.path.join(out, 'assets'); os.makedirs(os.path.join(assets, 'js'), exist_ok=True)
    copy_gsap(os.path.join(assets, 'js'))
    meta, scenes = {}, []
    for sc in spec['scenes']:
        Ls = sc['layers']; byid = {L['id']: L for L in Ls}
        def build(L):
            kids = [(build(c), c.get('attach', 'bd')) for c in Ls if c.get('parent') == L['id']]
            return layer_html(L, kids, spec_dir, dirs, assets, meta)
        tops = [L for L in Ls if not L.get('parent')]
        planes = {}
        for L in tops: planes.setdefault((L.get('z', 1), L.get('zi', 10)), []).append(build(L))
        P = sc['plate']; shutil.copy(find(spec_dir, dirs, P['img']), os.path.join(assets, P['img']))
        html = [f'<div class="cam" data-z="{P.get("z", 1)}" style="z-index:0"><img class="plate" src="assets/{P["img"]}"></div>']
        for (z, zi), items in sorted(planes.items(), key=lambda kv: kv[0][1]):
            html.append(f'<div class="cam" data-z="{z}" style="z-index:{zi}">' + ''.join(items) + '</div>')
        scenes.append(f'<div class="scene" id="sc_{sc["id"]}" data-t0="{sc["start"]}" data-t1="{sc["end"]}">' + '\n'.join(html) + '</div>')
    rigs = open(RIGS, encoding='utf-8').read()
    user = open(os.path.join(spec_dir, spec['timeline']), encoding='utf-8').read()
    dur = spec['duration']; fps = spec.get('fps', 60)
    mb = f'data-motion-blur="on" data-motion-blur-shutter="{spec.get("shutter", 180)}"' if spec.get('motion_blur', True) else ''
    page = f"""<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920">
<!-- generated by scripts/compose.py from {os.path.basename(spec_path)} -->
<script src="assets/js/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920" data-fps="{fps}" {mb}>
{chr(10).join(scenes)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
window.__META = {json.dumps(meta)};
{rigs}
const tl = gsap.timeline({{ paused: true }});
document.querySelectorAll('.scene').forEach(s => {{ tl.set(s, {{ opacity: 1 }}, +s.dataset.t0); tl.set(s, {{ opacity: 0 }}, +s.dataset.t1); }});
{user}
tl.set({{}}, {{}}, {dur});
tl.eventCallback('onUpdate', () => runCons(tl.time()));
runCons(0);
window.__timelines['main'] = tl;
</script></body></html>"""
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    if not os.path.exists(os.path.join(out, 'hyperframes.json')):
        json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"assets": "assets"}}, open(os.path.join(out, 'hyperframes.json'), 'w'), indent=2)
    json.dump(meta, open(os.path.join(out, 'layer_meta.json'), 'w'), indent=1)
    print('wrote', os.path.join(out, 'index.html'), len(meta), 'layers')

if __name__ == '__main__':
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    compose(sys.argv[1], sys.argv[2])
