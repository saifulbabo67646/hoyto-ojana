# Nested zoom-through (V3): the dive engine

The reference creator's "let's go inside" dives are **still images**: a wide plate → a constant exponential push
into one spot → at full zoom the next still (the *magnified detail of exactly that spot*) takes over on the same
screen point, with a radial zoom blur peaking at the hand-off → the push continues → next world. The camera never
stops. ~0.7 s per image (≈ 40 frames @ 60 fps).

Template: `templates/nested_zoom/` (`index_src.txt` engine + `config.js.txt` + `timeline.js.txt` → `build.py`).
Registration: `scripts/register.py`. Image prompts: `prompts.md` § A.

## 1. Image chain

- Generate the chain **sequentially, each image using the previous one as the reference input**: "N2 is the
  magnified close-up of the EXACT CENTRE of N1, as if the camera kept pushing straight into that point: same colours,
  same light direction".
- Name ONE tiny glowing point as the hand-off target ("a soft glowing cyan point exactly in the centre"); it
  survives every link and makes registration easy.
- Body-layer ladder that works: wide room → back of head → hair crown → scalp skin → skin cells (with a gap) →
  tissue/organ → cells/neurons.
- State changes: "the SAME picture as [X] (same camera, same framing) but …" (plate full → empty; room → refilled).
- Sprites for the micro-world: one shaped glowing object (comet signal with a tapering tail, 4-point sparkle with a
  streak, a cell with trailing tendrils) **alone on PURE BLACK** → use with `mix-blend-mode: screen`, no cut-out.
- 2K stills (≈ 1536×2752) are enough for a local zoom up to ~1.8 on a 1080 frame; past that the child takes over.

## 2. Register each link

`python scripts/register.py parent.jpg child.jpg Kmin Kmax [--prior px,py]` → multi-scale NCC (numpy FFT, no
OpenCV) finds **K** (= parent width / child width) and the child's centre (px, py) in the parent's 1080×1920 frame.
NCC ≥ 0.8 = trust it. Semantic jumps (hair → brain) won't register: align the glow points instead,
`px = glowParent − (glowChild − 540)/K` (find each glow with a colour-score argmax in a central window), and use a
radial mask with a late fade.

## 3. Engine

```js
const LAYERS = [
  { id:'z1', world:'wA', src:'assets/img/z1.jpg' },                                     // root: s = 1
  { id:'z2', world:'wA', src:'assets/img/z2.jpg', parent:'z1', px:514, py:956, K:3.52 },   // magnified (px,py) of parent
  { id:'z4', world:'wA', parent:'z3', px:559.7, py:955.3, K:3.0, mask:'radial', feather:0.2, fade:[0.6,1.0] }, // semantic jump
  { id:'z6', world:'wA', parent:'z5', px:540, py:960, K:1, alphaT:[[5.7,0],[6.7,1]] },     // state-change crossfade
  { id:'z9', world:'wA', parent:'z1', px:600, py:1500, K:4, on:[14.3,99] },                  // off-path sibling: time window!
];
// layer world transform: s = parent.s / K ; X = parent.X + (px-540)*parent.s ; Y = parent.Y + (py-960)*parent.s
const CAMS = { wA: [ { t:2.90, at:['z2',547,952], m:0.95 }, … ] };   // camera centre = a point of a layer, m = zoom vs it
const WORLD_FX = { wA: { alpha:[[t,a]…], blur:[[t,px]…] /* rack focus */, shutter:[[t,mult]…] /* blur boost */ } };
```
`render(t)`:
- **Zoom = monotone cubic (Fritsch–Butland) through log-zoom keys** → exponential zoom, speed continuous across
  hand-offs, no overshoot.
- Camera centre: zoom-to-point interpolation `c = c1 + (c0−c1)·(1/M − 1/M1)/(1/M0 − 1/M1)`, then **clamped inside the
  world's root plate** (no black strips; keys at m ≈ 1 off-centre get clamped, plan for it).
- Each layer: `k = M·s`, `translate((X−cx)·M + 540 − 540k, …) scale(k)`, transform-origin 0 0.
- **Hand-off**: child alpha = smoothstep(fade[0], fade[1], k); edge feather (rect) or a growing radial ellipse
  (`mask:'radial'`) while it is an inset, **closing to 0 as k → 1.12** so a landed world is solid. Hide a parent
  once an opaque descendant covers the frame.
- **Radial zoom blur = temporal supersampling**: N copies of each visible layer drawn at camera(t − shutter·j/(N−1)),
  copy j at opacity 1/(j+1) (equal average). N from the smear (`|Δln M|·1100 + pan px`)/7, max 12–16. Shutter
  0.75 frame × boost; at each dive hand-off peaks `[t−0.3, 1.4], [t, 7.0], [t+0.22, 1.4]` with 16 samples
  (≈ 3.8× read as soft). Put the worlds in `data-motion-blur="off"` (HyperFrames' own blur only softens zooms) and
  keep it on for titles/sprites.
- **Pinned overlays** `<div class="att" data-pin="z5" data-par="1.18">` follow a layer (par > 1 = foreground
  parallax). Render sets opacity = layer α × world α and **zeroes overlays whose world is invisible**. Put
  `mix-blend-mode` on the `.att` itself; split sprite (`screen`) and normal overlays into separate `.att`s.
  `data-layer` is reserved by HyperFrames: use `data-pin`.
- Rack focus between worlds: world `blur` + `alpha` keys (A 0 → 22 px while B 20 → 0 over 0.35 s) + a small tilt.

## 4. Dive recipe

One camera key per image, `(t_i, layer_i, glow_x, glow_y, 1.0)`, **0.65–0.7 s apart**; riser under the dive, a tight
0.22 s whoosh per hand-off, sub hit on the landing, music OUT under the dive (`mix.py --mute`).
Zoom back out: the same chain as children of the END-state plate, ~0.2 s per image, shutter 4.5×.
In the layered template a dive is a scene with `ghosts=True` + `gh` keys (radial streak copies of the plate) and a
last camera key with a large k and ease `'i'`, followed by an `in` transition.

## 5. Pitfalls

- Siblings off the camera path are huge while you are deep in one branch and slide into frame → `on:[t0,t1]`.
- A rectangular feather on a semantic jump shows the inset frame → radial bloom mask + later fade `[0.6, 1.0]`.
- A landed child with a constant feather lets the parent bleed through → feather must close to 0.
- Keep chain links optical where possible; semantic links read as softer blooms (acceptable, but less punchy).
