# Reference teardown: what the Meanwhile Mayank reels actually do

Our measurements of the creator's public YouTube Shorts (Nov 2026; 12 reels; 1080×1920, **60 fps**). No reference
footage is included in this repo; re-run the scripts on your own downloads (`scripts/analyze.py`, `shots.py`,
`color.py`, `sheets.sh`). Study the style; never reuse their footage, images, titles or voice.

## 1. Metrics (6 fps pass)

| Era | Shots/min | Avg shot | Changes in first 4 s | Look |
|---|---|---|---|---|
| Oct (old) | 11–16 | 3.7–5.5 s | 1 | sepia paper / 2.5D illustration |
| 5–21 Nov | 27–34 | 1.8–2.3 s | 1–4 | tactile 3D diorama, prop stage |
| **18–30 Nov (recent 8, mean)** | **25.5** | **2.40 s** | **3.0** | dioramas + nested dives + micro-worlds |

| Measure | Reference (recent) | Our early reels (30 fps, before V3) |
|---|---|---|
| Frame-diff motion mean (10 fps) | 6.3–8.8 | 7.0–8.2 |
| Still frames (diff < 0.6) | 2.5–14.7 % (median 7 %) | 19–24 % |
| Colourfulness (Hasler, 1 fps) | 0.26–0.34 | 0.16–0.20 |
| Mean saturation | 0.63–0.79 | 0.49–0.61 |
| Audio below −40 dB | 24–30 % (older); ~5 % newest | 1–2 % |
| Loudness | ≈ −9.5 LUFS | −14.3 |

Finding: we were NOT cutting too slowly (32.8 vs 25.5 changes/min). The gaps were what moves inside a shot, how shots
join (camera travel vs slide-wipes), colour richness, 60 fps and a mix that breathes. Plain `scene > 0.3` detection
misses almost all his transitions (they are motion-blurred whips and pushes): count framings with `shots.py`
(histogram + structure 0.5 s apart, title zone ignored).

## 2. The 12 fps / 60 fps correction

A 6 fps pass first suggested "50–65 % AI video". Burst sheets at 12 fps and every frame (60 fps) around anything
shorter than 0.4 s showed a **hybrid**:
- Most "world" shots are **still plates**; code moves cut-out props on top (texture pixel-identical across frames).
- Nested-zoom dives are stills (arm on a yellow wall → skin → radial-blur hand-off → skin macro → cells, ~0.7 s/image).
- Only **1–3 very short AI-video bursts** per reel, where organic motion sells it (a leg shaking in the hook, a hand
  placing an ice cube, a vessel fly-through).
- Forensic check before claiming AI video: tile 6–12 fps frames of one shot and ask whether objects keep identical
  shape/texture (still + camera) or boil/drift (generated video).

## 3. Transitions (frames @ 60 fps)

| Type | Example | Frames |
|---|---|---|
| Hard cut to an empty coloured plate, prop flies in | cut, 6–8 fr of plate | ~0.1 s empty only |
| Whip-tilt inside one tall set | leg → glass | 12–20 |
| Heavy whip-down | | ~29 (≈ 12 fully blurred) |
| Iris / portal (title already inside) | tunnel wall opens | ~36 |
| Light-dip blink | objects appear | 3–4 |
| Nested zoom (stills) | arm → skin → cells | ~40 per image |

## 4. Props, verbs, titles

- Each prop enters with a physical action matching the spoken verb: a hand places an ice cube (≈ 12 fr), a ball flies
  on an arc with spin and hits (≈ 15 fr), a heart pops at full size, a red arrow path draws on (≈ 30 fr, arrowhead
  last), a card slides up (≈ 10 fr, strong ease-out), a towel folds (scaleX squash ≈ 8 fr), then a timer pops.
- 1–2 things move at a time; no idle wobble. Props are rigid cut-outs with contact shadows.
- Word-to-action: every noun appears on its word, every verb is performed, every number becomes objects; action
  starts 0–6 frames before the word, done within ~0.5 s. → `verb_map.md`.
- Titles: ultra-condensed heavy caps, two lines, L2 ≈ 1.5× L1 with a gradient + glow, top ~20 %, left ~8 %,
  L2 spans 60–85 % of the width (ours spanned 35–50 % before V3.1). → `titles.md`.

## 5. Structure & look

- Hook: 3–4 picture changes with real action in the first 4 s.
- Colour-world switching per act: warm everyday sets (mustard, teal, terracotta) ↔ saturated science worlds
  (blue-cyan micro, red-magenta vessels) ↔ the mustard "prop stage" for evidence. Each world has its own grade, so
  a world change reads as a chapter change.
- Calm "inside the body" worlds held for long stretches: still plate, a few designed sprites moving with purpose,
  light rays, slight parallax, a creeping camera.
- Faceless people: from behind, hands, feet, cropped bodies.
- Bookend: the ending returns to the opening set.
- Sound: crisp VO, dips between phrases, tight accents inside phrases, loud master.

## 6. What we built from it

| Finding | Where it lives |
|---|---|
| stills + code camera + nested dives | `nested_zoom.md`, `templates/nested_zoom/` |
| layered sets, rigs, contact shadows | `layered_scenes.md`, `templates/layered_build/`, `templates/rigs/` |
| word-to-action | `verb_map.md`, `scripts/verbcheck.py` |
| transition palette | `transitions.md` |
| big gradient titles | `titles.md` |
| breathing mix, −11 LUFS | `sound_and_music.md`, `scripts/stems.py`, `scripts/mix.py` |
| camera that explains + retention | `camera_and_retention_gate.md`, `templates/AUDIT_TEMPLATE.md` |
| metrics gates | `scripts/analyze.py`, `shots.py`, `color.py`, `motion_quick.py` |
