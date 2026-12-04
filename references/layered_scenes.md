# Layered sets & rigs (V3.3): cut-out compositing / 2.5D puppet animation

Tools: `scripts/prep_layers.py`, `scripts/compose.py` (single-scene JSON composer), `templates/rigs/rigs.js`,
`templates/layered_build/` (full-reel generator). Example: `examples/layered_scene/` (bedroom + bus rig, 12 s).

## 1. Method

One baked AI image per shot can only be pushed or zoomed. Build each scene like a stop-motion set:

1. an **EMPTY set plate** (room / road / shelf / counter / wall): nothing that will move or arrive;
2. every object that arrives, moves or is touched is **its own cut-out layer**, generated at the **same camera
   angle and light** as the set;
3. anything articulated is a **rig of parts** (car body + wheels, bus body + tyres, fan housing + blades, child body
   with the arm removed + a separate arm on a shoulder pivot, remote + lid + battery), parented so parts inherit
   the parent's travel;
4. each layer has its own **floor shadow** (cast silhouette + contact/AO ellipse) that stays on the floor while the
   body drops/bobs, and travels with the ground mover;
5. a **depth camera** (plane parallax by z), creep and push-ins, 60 fps + motion blur.

**Use TIGHT sets**: 2–4 big objects filling the frame on a coloured wall / tabletop / close room corner. A wide
layered room failed (tiny props, empty floor, a model-box look, top-down props standing upright). Keep wide
establishing shots as single plates.

## 2. Cut-out & matching: `prep_layers.py src_dir out_dir set_plate.jpg [name=k ...]`

- rembg `isnet-general-use`, ONE session for all layers (~10 s/layer; the CLI per image is minutes);
  alpha **erode 1 px + 0.8 px feather** (kills the grey halo); crop to the alpha bbox (CSS box = visible content).
- **LAB colour match** toward the set plate: mean shift k (default 0.25; luminance and std move half as far). Use
  0.15 for white objects so they stay white; `name=0` to skip.
- Files named `*wheel*` / `*tyre*`: concentric square crop + perfect circular alpha so rotation never wobbles.
- Shiny flat discs (button battery, coins): rembg may drop the face → flood-fill interior alpha holes and paste the
  ORIGINAL RGB under the new alpha.
- Glass / sheer cloth: use a luminance-difference matte against a fitted grey background instead of rembg (keeps
  them see-through; put props BEHIND glass to look inside it).
- Baked-in set elements that must move (a curtain): colour-key a crop of the plate, fill per row, cut the hem with a
  line; it sways over the baked copy so a small skew never reveals a hole.
- Rig wheel positions: measure arches from the alpha bottom profile (columns whose bottom is ≥ 12 % higher than the
  base); shallow arches → place by eye and verify in a snapshot.

## 3. Composer: `python scripts/compose.py spec.json out_dir` (single scene / demo)

Spec schema (full comment at the top of `compose.py`):
```json
{ "fps":60, "duration":12, "motion_blur":true, "shutter":180, "assets_dirs":["layers","src"], "timeline":"timeline.js",
  "scenes":[{ "id":"room", "start":0, "end":9, "plate":{"img":"room_set.jpg","z":1},
    "layers":[
      {"id":"bed","img":"bed.png","x":330,"y":1400,"w":430,"anchor":[0.5,1],"zi":10,"hidden":true,
       "shadow":{"cast":0.30,"len":0.30,"skew":-42,"blur":8,"contact":0.55,"cw":0.85,"ch":34}},
      {"id":"car","img":"car.png","x":735,"y":1612,"w":150,"zi":16,"hidden":true},
      {"id":"cw1","parent":"car","attach":"ly","img":"carwheel.png","x":30,"y":47,"w":30,"anchor":[0.5,0.5]},
      {"id":"arm","parent":"girl","attach":"under","img":"arm2.png","x":158,"y":175,"w":118,"anchor":[0.03,0.5],"pivot":[0.03,0.5]},
      {"id":"blades","parent":"fan","img":"blades.png","x":75,"y":170,"w":600,"anchor":[0.5,0.52],"squash":0.2}
    ]}]}
```
- `x,y` = frame px of the anchor (children: parent-local px). Floor objects `anchor:[0.5,1]`; `pivot` =
  transform-origin of the body (shoulder, hub, hinge). `z` = depth for parallax (1 = set plane, < 1 nearer); `zi`
  stacking; `attach`: `bd` (moves with the body), `ly` (ground mover: wheels don't bob), `under` (inside the body but
  behind its image: arm behind torso); `squash` = static perspective container (blades from below 0.2).
- DOM per layer: `#id` (ground mover, carries `#id_sh` shadow) → `#id_b` (body). Shadows never leave the floor.
- Camera: `RIG.cam {x,y,k,r}`; each `.cam` plane gets `kl = 1 + (k−1)/z`, look-at `540 + (x−540)/z` → true depth
  parallax. Keep floor-contact objects at z = 1 (same plane as the plate) or their feet slide.
- Never put CSS transforms on anything GSAP animates (the generator only puts transforms on `.cast`, `.sq`, `.cam`).

For a whole reel use `templates/layered_build/gen.py`: the same layer model (`L(id, img, x, y, w, ...)` in
`spec.py`), many scenes, per-scene depth cameras `[t, x, y, k, ease]`, dive ghosts, titles, FG props, occluders,
source chips, plus the V3.2 camera rig (`rig.js.txt`). See `examples/burn_reference/spec.py` for a 25-set reel.

## 4. Rig library: `templates/rigs/rigs.js`

Constraints are pure functions of time / other transforms evaluated on every update → exact under seek, snapshot
and render.
```js
spinWheel(['cw1','cw2'], 'car', 15);   // rotation(deg) = (mover.x - x0) / r * 180/π  -> wheels can't slip, any ease
bob('bus', 'bus', 3.5, 120, 0.5);      // body y/rock from travel distance; tyres attach:"ly" stay on the road
fanSpin('blades', 760, t0, spinUp);    // deg/s, optional quadratic spin-up
curtainSway('curtain', 2.0, 2.8);      // skewX two-sine + scaleX breathing about pivot [0.5,0]
dropIn(tl, 'bed', t, 900, 0.2, 0.12);  // fall (power2.in) -> squash 0.06 s -> elastic settle; shadow grows 0.35 -> 1
popIn(tl, 'ball', t);                  // scale 0 -> back.out + hop; shadow grows
slideIn(tl, 'girl', t, -700, 0.6);     // ground mover in from dx (shadow travels along)
pivotRotate(tl, 'arm', t, deg, dur);   // body rotation about its pivot (shoulder)
travel(tl, 'car', t, dx, dur);         // ground travel; wheels follow via spinWheel
lidPop(tl, 'lid', t, dx, up, spin);    tumble(tl, 'battery', t, dx, dy, spin);
puffs(tl, ['p1',...], t0, every, t => [x, y]);   // dust spawned at a moving point
camTo(tl, t, dur, {x, y, k}, ease);
```
Rest poses go in `tl.set(..., 0)` (e.g. arm hanging = rotation 80).
In the full-reel template the equivalents are `dropL / popL / slideL / flyL / rotL` plus `constrain(t => …)` for
wheels, liquids (an SVG ribbon whose start follows the rotating lip: pivot + R(θ)·lip offset) and steam (`steamC`).

## 5. QA

- Snapshot while placing (`npx hyperframes snapshot --at …`, ~30 s for 8 frames); fix scale/placement before rendering.
- 12 fps bursts of every rig action: wheel hub marks advance by travel/r each frame (rolling right = clockwise);
  shadow under the contact point in every frame of drops/slides; no grey fringe on dark/light parts of the set.
- Perspective/light: every object generated with the same camera-angle line + light from the upper left; cast
  shadows all skew the same way (−40…−45°). Floor props generated top-down read as standing up: regenerate at the
  SET angle.

## 6. Cost / time (measured)

18 images + 1 edit, 0 credits, ~5 min generation + ~2 min download; cut-outs ~3 min for 16 layers; 4 snapshot
rounds of placement (~25 min). A new layered scene ≈ 45–60 min once the tooling exists.
