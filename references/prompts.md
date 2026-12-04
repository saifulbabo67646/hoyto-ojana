# Image prompt templates (Google Flow / Nano Banana, or any image model with reference-image input)

Send one numbered batch per message (~10–20 images), wait for it to finish, then send the next. Ask for **images
only** (no video, no credits) unless you planned an AI-video burst. Give every image a file key in brackets so you can
map downloads (`[N1_scalp]`, `[S_room_empty]`). Check every batch on a numbered contact sheet before using it.

## 0. Shared lines (put them first in every batch of a reel)

**STYLE (same for every batch of a scene):**
`Shared style for ALL: warm tactile miniature clay/diorama realism, soft warm studio light from the upper left,
slightly high 3/4 front camera angle (about 25 degrees down), shallow depth of field, bright saturated colours,
no text, no letters, no numbers, no logos.`

**SAFETY (health / child topics):**
`People: children ONLY from directly behind (no face, no cheek, no ear profile), adults only as hands or from behind.
No text, numbers, logos or UI anywhere; phone screens show abstract colour shapes only.`

## A. Nested zoom chain (true optical continuity)
```
REFERENCE IMAGES ALREADY IN THIS PROJECT: [ROOM] = <describe>. [HAIR] = <describe>.
THIS IS A NESTED ZOOM CHAIN: N1 uses [HAIR] as the reference image input, N2 uses N1 as reference, N3 uses N2 ...
Each N image is the magnified close-up of the EXACT CENTRE of its reference image (as if a camera kept pushing
straight into that centre point): keep the same colours and light direction, the glowing point always EXACTLY IN THE
CENTRE of the frame and growing, so each picture continues optically from the previous one. 9:16.
N1 [N1_scalp] Extreme macro of exactly the centre of [HAIR]: ... the glowing point is now a soft bright disc glowing through the skin
N2 [N2_cells] Extreme macro of exactly the centre of N1: honeycomb of translucent cells ... the glow shines up through a round gap
N3 [N3_organ] Macro of exactly the centre of N2, going deeper through that gap: ... one bright node exactly in the centre
N4 [N4_neurons] The magnified detail of exactly the centre of N3: calm world, lots of dark negative space, one neuron exactly in the centre
N5 [N5_state] The SAME picture as N4 (same framing) but <state change>.
```
Micro-world STYLE: `glowing bio-world, calm and clean, lots of dark negative space, bioluminescent teal and warm orange`.

## B. EMPTY set plate (9:16)
`[S_<name>] EMPTY miniature <Bangladeshi kitchen corner in the morning>: <wall colour/material>, <counter/floor>
occupying the lower 45% of the frame, <one window / shelf detail>, warm light. Completely EMPTY: no people, no pots,
no props, nothing that will move. Keep the top 25% calm and plain (titles go there).`
Prefer TIGHT sets (a counter, a shelf, a wall + table edge) that 2–4 big objects will fill.

## C. Same-angle object (1:1)
`[O_<name>] product-style studio photo of ONE <object>, seen from the same slightly high 3/4 front angle as the set,
centred, whole, not cropped, alone on plain flat light grey #D9D9D9 — NO room, NO floor texture, NO other objects.`

## D. Rig body / parts
- Body: `[R_bus] <vehicle> seen exactly from the SIDE in perfect profile, facing RIGHT, WITHOUT its wheels (empty wheel arches), on flat grey`
- Part: `[R_bus_tyre] only ONE <tyre> seen exactly face-on (a perfect circle), on flat grey`
- `[R_fan_blades] <ceiling fan> blades only, seen exactly from BELOW`; `[R_lid] only the battery lid of that remote`;
  `[R_arm] ONE chubby clay toddler arm from shoulder to hand, lying straight horizontally`
- **Part removal (edit, reference = previous image):** `[R_girl_noarm] edit of [R_girl], use it as the reference image.
  Keep EVERYTHING identical (pose, colours, light, framing) but REMOVE her RIGHT arm completely.`

## E. State pairs
`[X_B] The SAME picture as [X_A] (same camera, same framing, same light) but <one change: plate empty / pot tipped /
stove off / skin healed>.` Better as an edit of A than as a fresh generation.

## F. Alternative angles (to break flat eye-level walls)
`Use [W2] as reference: the SAME tabletop seen from DIRECTLY ABOVE` · `… as a LOW-ANGLE MACRO with the camera lying on
the table` · `… as an OVER-THE-SHOULDER shot from behind the mother` · `… seen from the ceiling, looking down at the child`.

## G. Sprites (pure black, used with mix-blend-mode: screen)
`[SP_signal] One glowing comet-shaped signal with a long tapering tail, alone in the centre on PURE BLACK, nothing else, no text`
`[SP_spark] One 4-point sparkle with a soft streak, alone in the centre on PURE BLACK`
`[SP_cell] One glowing messenger cell with trailing tendrils, alone in the centre on PURE BLACK`

## H. Optional AI-video burst (image-to-video, 1–2 s used)
`Animate [X] (image-to-video, 9:16, no audio): <one organic action: tea boils / a hand places the ice cube / liquid
pours>. The camera stays still. No faces, nobody turns around. Keep every object exactly as in the image.`
Use first/last-frame mode for a state change (A → B). Check each clip at 2 fps for faces and unprompted effects.
