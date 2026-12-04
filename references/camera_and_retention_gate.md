# Camera & retention gate (V3.2): mandatory before every final render

The camera is the narrator's finger: it goes to what the voice names, when the voice names it. Ask for every
phrase: *while these words play, where should the viewer look, and why?* That answer is the move.

Implementation: `templates/layered_build/rig.js.txt` (also works over the nested-zoom engine).
`#rigBG` (worlds + pinned overlays) / `#rigFG` (screen-space props, parallax ×1.15) / `#rigOC` (foreground
occluders, ×2.4) get one camera transform per frame from `rig(t)`, called next to `render(t)` in `onUpdate`.
**Titles, source chips and vignettes stay OUTSIDE the rig** (they never shake). The rig raises its scale to cover any
roll (scale ≥ cos θ + 1.78 sin θ, e.g. 4° → 1.12), so corners never go black; velocity → directional SVG blur.

| Helper | Meaning | Typical values |
|---|---|---|
| `SH(t0, t1, {s:[a,b], p:[[x0,y0],[x1,y1]], r:[r0,r1]})` | base creep / pan / slow roll for one shot (linear creep, never parks) | s 1.03 → 1.08, pan ±20 px, roll ±0.6° |
| `PU(t, k, fx, fy, {d, hold, rel})` | punch-in about a screen point, 0.04–0.1 s before the stressed word | k 1.05–1.2 |
| `RO(t, deg, d, settle)` | roll impulse on whips / re-hooks | 2–5° |
| `SK(t, amp, rot, d)` | sign-flip decaying shake on impacts | 8–18 px, 0.25–0.35 s |
| `DF(t, px, d)` / `FDF` | background / foreground blur keys = rack focus | 3–6 px on macro plates, back to 0 |
| `occ(id, T, x0, x1, y, d, s, rot)` | an occluder passes the lens, centre crossing at T (hides a cut) | d 0.36 s |
| `rehook(T, deg, fx, fy)` | roll + crash zoom 1.16 + shake + flash (+ `rehook` SFX cue) | every 10–20 s |
| `PU_F`, `SK_F` | global accent strength | damp to 0.6–0.75 if motion mean > 8.5 |

## What the line says → which move

| Words | Move |
|---|---|
| Name one thing | push in on it, landing on the stressed word |
| Cause → effect | travel / follow from A to B with the arrow or the moving prop |
| Something inside | nested zoom-through (dive) |
| How big / how many | start close on one, pull back to the whole |
| Compare A and B | reframe A then B in one set, or whip A → B |
| Steps of a process | track along the steps, one stop per step word |
| Before → after | tilt to the next state, or hold while the state swaps |
| Hit / shock / danger | short shake on the impact frame |
| Look at this detail | rack focus: set blurs, subject sharp |
| Calm ending | slow pull-back to the opening set |

Rules: one deliberate move per phrase, aimed at what the words name; start 0.1 s early so it settles ON the word;
fast moves 0.25–0.45 s, travels 0.6–1.2 s; hold 0.5–1 s after a big move; never the same move 3× in a row; ≥ 5 kinds
per 45 s. A punch about a LOW focus point pushes everything above it UP: with a card or title on screen use k ≤ 1.06
or a focus near the card.

## The 12-point gate (tick every line in the reel's AUDIT.md)

1. **Every shot moves**: base creep ≥ +4 %/shot + handheld float (±6 px, ±0.3°). Measure: motion mean **6.5–8.5**,
   still frames **≤ 6 %**, still 1-s windows 0 (`scripts/motion_quick.py`).
2. **Push-in on the stressed word** on ≥ 1 noun per phrase; the camera agrees with the prop (follows its landing).
3. **Pull-back to reveal** at least 2× (an over-the-shoulder reveal, a "how many" reveal, the ending).
4. **Tilt/pan reveals** (wall → table, sky → building); whip-tilts go in the story's direction.
5. **Rolls 2–5°** on every whip and re-hook, settling back; slow 1–2° roll on top-down shots.
6. **Shake on every impact** (red-X slam, landing, "stuck", danger).
7. **Rack focus / DOF** by shot size: macro / low-angle plates bg 3–6 px; rack to the prop/card while it speaks.
8. **Foreground occluders** in ≥ 1/4 of seams/holds (a cover pass hides a hard cut; glass/bokeh sweep on holds).
9. **Shot size & angle variety**: per 15 s ≥ 3 of wide / medium / close / macro AND ≥ 2 of eye-level / top-down /
   low-angle / OTS. Never > 5 s on one flat eye-level wall: generate alternative-angle plates
   (`prompts.md` § F).
10. **Re-hooks every 10–20 s** on the script's "but / then what / one more thing" lines: `rehook()` + sub-hit SFX +
    a question title or a big "?" object. First 3 s: crash/punch onto the mystery object (open loop).
11. **Payoff + loop-back**: the last shot is the opening set with the fix applied, slow pull-back.
12. Keep V3.1: big titles, verb map 0–6 frames (re-run `verbcheck.py` after moving actions), 1–2 movers,
    transition palette, colourfulness ≥ 0.32, −11 LUFS; every camera accent gets a soft whoosh (`push` cue),
    re-hooks `rehook`, cover passes `cover`.

QA: 1 fps sheet + 12 fps bursts of every camera accent (black corners, props cut at frame edges, cards pushed into
the title zone).

## The 40-point AUDIT

Copy `templates/AUDIT_TEMPLATE.md` per reel and mark each row PASS / PARTIAL / FAIL with timestamps. **Ship only
with 0 FAIL in sections A (camera) and C (retention).** Example filled audits: `examples/burn_reference/AUDIT.md`
(35 PASS / 5 PARTIAL / 0 FAIL). Typical first-render FAILs: no roll, no rack focus, no occluders, no parallax (props
glued to the screen), camera doesn't follow props, no operator lead.

## Critic pass (after the render, before showing anyone)

Spawn a fresh reviewer (subagent) that gets ONLY the mp4, the beat sheet and reference sheets. It extracts its own
frames (1 fps sheet + 12 fps windows ±0.3 s around every seam), compares title size, movers-at-once, action per verb,
camera accents and seams against the reference, and returns P0 / P1 / P2 with timestamps. Fix all P0, re-render
once, re-run the metrics. Keep a taste file of every rejection the user ever made and give it to the critic.
