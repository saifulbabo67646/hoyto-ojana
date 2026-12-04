# Examples

No images, video or audio are included except the small preview sheets. Bring your own assets.

## `layered_scene/` — 12 s layered demo (V3.3)
`spec.json` + `timeline.js` for `scripts/compose.py`: a night bedroom set (curtain sway, bed drop, ball/blocks/car pop,
remote with a lid that pops and a battery that tumbles, ceiling fan on a spinning rig, a toddler from behind whose
arm is a separate layer on a shoulder pivot and pushes the car, car wheels rotating from travel) and a road set with a
bus rig (tyres from travel, body bob, dust puffs).

```bash
# folder layout expected by spec.json: layers/ (cut-outs), layers_road/, src/ (room_set.jpg, road_set.jpg)
python ../../scripts/prep_layers.py raw_room layers src/room_set.jpg fanbody=0.15 blades=0.15
python ../../scripts/compose.py spec.json hf
cd hf && npx hyperframes snapshot . --at 1,3.6,5.5,10 --no-end -o _snaps && npx hyperframes render . --fps 60 -o demo.mp4
```
Image list (generate with `references/prompts.md` § B–D, same STYLE line for all): `room_set` (EMPTY bedroom, 9:16),
`road_set` (EMPTY village road, 9:16), `curtain`, `bed`, `ball`, `blocks`, `remote`, `lid_v`, `battery`, `car` (side,
no wheels), `carwheel`, `girl2` (from behind, right arm removed by an edit), `arm2`, `fanbody`, `blades` (from below),
`bus` (side, no wheels), `bustyre`, `dust`. `previews/layers_sheet.jpg` shows what they looked like.

## `burn_reference/` — a shipped 75 s Short (Bangla, burn first-aid myths)
The real `spec.py` (25 sets, 36 layers, liquids, overlays, per-scene cameras, titles) and `actions.js.txt` (88
verb-mapped actions + the camera direction) for `templates/layered_build/gen.py`, with its `VERB_MAP.md` (88/88 OK)
and `AUDIT.md` (35 PASS / 5 PARTIAL / 0 FAIL; motion 8.93, colourfulness 0.34, −11.2 LUFS). Read it as a worked
example of how dense a finished reel is.

## `cues.example.json`
SFX cue list for `scripts/stems.py`.

## `previews/`
`layers_sheet.jpg` (cut-out layers of the demo), `rig_car_roll_12fps.jpg` and `rig_lid_battery_12fps.jpg` (12 fps
bursts used to QA rigs), `burn_short_1fps_sheet.jpg` (1 fps sheet of the shipped burn Short).
