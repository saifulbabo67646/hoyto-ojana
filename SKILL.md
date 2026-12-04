---
name: mm-reels-pro
description: Use when making Meanwhile-Mayank-style tactile explainer reels / Shorts (9:16 science, health or myth-buster stories) — layered diorama sets with rigs, nested zoom-through dives of AI stills, a camera that explains every word, big gradient titles, a verb map, a breathing −11 LUFS mix and measured QA gates; also when a reel in this style looks like a slideshow, feels dead, or needs a camera/retention audit.
---

# mm-reels-pro (standard V3.3)

Turn a voice-over into a reel that looks like a small physical set filmed by a moving camera: every spoken noun lands
as a prop, every verb is performed, the camera pushes on the stressed word, dives "inside" through nested stills,
and the reel is checked against measured targets before anyone sees it.

Paths below are relative to this skill folder. Runtime: HyperFrames (`npx hyperframes`, Node 20+), Python 3.10+
(Pillow, numpy; rembg + scikit-image for cut-outs), ffmpeg. GSAP via `npm i` in this folder. On Windows use
`npx.cmd`.

## Files
| Path | Use it for |
|---|---|
| `references/standard.md` | The merged V3 → V3.3 standard, pipeline, QA gate table, measured results — **read first** |
| `references/script_and_vo.md` | Topic shape, script structure, hook, re-hook lines, VO + word stamps |
| `references/verb_map.md` | Word-to-action rule, action vocabulary, `verbcheck.py` |
| `references/prompts.md` | Image prompts: nested chains, EMPTY sets, same-angle objects, rig parts, part removal, angles, sprites |
| `references/layered_scenes.md` | Layered sets, cut-outs, composer schema, rig helpers |
| `references/nested_zoom.md` | Dive engine, registration, hand-off masks, radial blur |
| `references/camera_and_retention_gate.md` | Camera rig helpers, 12-point gate, 40-point AUDIT, critic pass |
| `references/titles.md`, `transitions.md`, `sound_and_music.md` | Look, joins, mix |
| `references/mayank_teardown.md` | What the reference reels measurably do (6/12/60 fps) |
| `references/pitfalls.md` | Every bug we already hit (HyperFrames, GSAP, Windows, image tools, audio, ASR) — **read before building and before showing** |
| `templates/layered_build/` | Full-reel generator (`gen.py` + `spec.py` + `actions.js.txt` + page/engine/rig/timeline) |
| `templates/nested_zoom/` | Pure nested-zoom engine (`build.py` + `index_src.txt` + config/timeline) |
| `templates/rigs/rigs.js` | Rig helpers for `scripts/compose.py` |
| `templates/*_TEMPLATE.md` | AUDIT (40 points), VERB_MAP, BEAT_SHEET, PROMPTS |
| `scripts/` | `new_reel.py`, `words_tsv.py`, `prep_layers.py`, `compose.py`, `register.py`, `stems.py`, `mix.py`, `verbcheck.py`, `bursts.py`, `sheet.py`, `sheets.sh`, `motion_quick.py`, `analyze.py`, `shots.py`, `color.py` |
| `examples/` | 12 s layered demo spec + timeline, a shipped 75 s reel's spec/actions/AUDIT/VERB_MAP, cue list, preview sheets |

## Workflow (in order; stop for the user's OK where marked)

1. **Script** (`script_and_vo.md`): emergency/habit + the wrong family reaction → myth → reason (inside the body) →
   ★ fix → payoff on the opening set. Mark re-hook lines every 10–20 s and the ★ line. Sources next to numbers.
   **OK from the user.**
2. **VO** → trim pauses, slight speed-up → ASR word stamps → `scripts/words_tsv.py` → `vo/words.tsv`; diff against
   the script (TTS drops sentences).
3. **Reel folder**: `python scripts/new_reel.py <reels>/<topic>_v1` (layered engine; `--engine nested` for a pure
   dive reel). Never reuse an old folder.
4. **Beat sheet + VERB MAP** from the word times: one row per phrase (set, size/angle, `move → target (on "word")`,
   action, title, transition, SFX). Hook ≥ 3 changes in 4 s; no flat wall > 5 s; ≥ 3 transition kinds.
   **OK from the user.**
5. **Image plan** (`prompts.md`): nested chains (each image = macro of the previous centre, glowing hand-off point),
   EMPTY tight sets, every moving object at the SAME angle on flat grey, rig bodies + parts + part-removal edits,
   alternative angles, sprites on black, optional 1–2 s AI-video bursts (budget credits). Check a numbered sheet.
6. **Cut-outs**: `python scripts/prep_layers.py assets/src assets/layers assets/plates/<set>.jpg` (white objects
   `name=0.15`); register chain links with `scripts/register.py`.
7. **Compose**: edit `_build/spec.py` (scenes, layers with anchors/pivots/shadows/parents, per-scene cameras, titles,
   FG/OC/SRC) and `_build/actions.js.txt` (one action + `V(...)` per verb-map row) → `python _build/gen.py`.
8. **Camera rig** in `actions.js.txt`: `SH` every shot, `PU` on stressed words, `RO` on whips, `SK` on impacts, `DF`
   racks, `occ` cover passes, `rehook` on re-hook lines, loop-back pull-back at the end.
9. **Titles** (`titles.md`): L2 60–85 % width, gradient + glow, lands on the stressed word, outside the rig.
10. **Transitions** (`transitions.md`): hard-cut-to-plate + fly-in, whip-tilt, iris, light-dip, dive, rack, cover.
11. **Check & render** (inside `hf/`): `npx hyperframes check . --json > ../_work/check.json` (0 errors) →
    `npx hyperframes snapshot . --at <2 per scene> --no-end -o _snaps` → `scripts/sheet.py _snaps sheet_r1.jpg` → fix →
    render in the background: `npx hyperframes render . --fps 60 -q delivery -o ../_work/raw.mp4` →
    `ffmpeg -i ../_work/raw.mp4 -map 0:v -c:v copy ../_work/video_only.mp4`.
12. **Sound**: `scripts/stems.py --cues cues.json …` → `scripts/mix.py --dark … --calm … --switch <★ t> --mute <dive>`
    → −11 LUFS final + small preview.
13. **QA gates** (all must pass, fix P0 and re-render once):
    - `motion_quick.py`: motion mean **6.5–8.5**, still frames **≤ 6 %**, no still 1-s window
    - `shots.py`: 21–34 framings/min, **first 4 s ≥ 3** · `color.py`: colourfulness **≥ 0.32**
    - `verbcheck.py`: 100 % rows with a 0–6 frame lead
    - **−11 LUFS**, ≤ −1.5 dBTP; audio packet steps < 0.1 s; ASR on the final = all sentences
    - `bursts.py --fps 12` on every hand-off / verb action / camera accent; 1 fps sheet vision check
    - Fill `AUDIT.md` (40 points): **0 FAIL in camera (A) and retention (C)**
14. **Critic pass**: a fresh subagent with only the mp4, the beat sheet and reference sheets returns P0/P1/P2; fix P0.
    Then deliver with the metrics, credits used and an honest list of remaining PARTIALs.

## Non-negotiables
- A scene is layers, never one baked image; something changes every ≤ 2 s; the camera never parks.
- 1–2 movers at a time; actions start 0–6 frames before their word.
- No faces of children in AI images/clips; health claims only from official sources, shown on screen.
- Original sets, words and voice: study the reference style, never reuse the creator's footage, titles or voice.
- Report AI-video credits before/after; keep keys and account details out of reel folders and this repo.
