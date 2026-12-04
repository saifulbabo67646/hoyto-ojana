# AUDIT — <reel name> (<length> s) — V3.2 camera & retention gate + V3.3 layered sets

PASS = done well · PARTIAL = present but weak/inconsistent · FAIL = missing. Fill the Status column with timestamps.
**Ship only with 0 FAIL in A and C.** Re-run after every round (r1, r2, …) and keep the history at the bottom.

## A. Camera (the camera explains)
| # | Technique | Status (timestamps) |
|---|---|---|
| A1 | Every shot moves: creep (≥ +4 %/shot) + handheld float on every hold | |
| A2 | Push-in on the stressed word (PU 0.04–0.1 s before the word, focus = named prop) on ≥ 1 noun per phrase | |
| A3 | Pull-back to reveal (≥ 2: OTS / "how many" / ending) | |
| A4 | Camera follows the prop (cause → effect travel; pans to the landing point) | |
| A5 | Tilt / pan reveals; whip-tilt inside one tall set | |
| A6 | Rolls 2–5° on whips / re-hooks; slow roll drifts | |
| A7 | Shake on impacts (sign-flip, decaying, 0.25–0.35 s) | |
| A8 | Rack focus / DOF by shot size | |
| A9 | Foreground occluders in ≥ 1/4 of seams/holds | |
| A10 | Parallax: near layers move more than far (FG ×1.15, OC ×2.4, depth planes) | |
| A11 | Shot size + angle variety (per 15 s: ≥ 3 sizes, ≥ 2 angles; no flat wall > 5 s) | |
| A12 | Zoom-through / dive into the subject | |
| A13 | Move variety (≥ 5 kinds per 45 s, never the same move 3× in a row) | |
| A14 | Camera leads the subject by ~0.1 s | |
| A15 | Never a black edge / corner (rig roll-cover scale, camera clamp) | |
| A16 | Stillness 0.3–0.75 s before a climax; landed titles dead still | |

## B. Pictures change, sets are layers
| # | Technique | Status |
|---|---|---|
| B1 | Tight set plate + 2–4 big cut-out layers at the same angle, with contact/cast shadows | |
| B2 | Something changes every ≤ 2 s (verb-map rows) | |
| B3 | New set / framing every ~2–3 s (shots.py) | |
| B4 | Hook: ≥ 3 picture changes in the first 4 s | |
| B5 | A traveller carries across a cut (prop leaves frame-right, enters frame-right) | |
| B6 | Organic AI-video bursts (1–3 × 1–2 s) where they sell the moment — or a stated reason for none | |
| B7 | Ambient life between beats (steam, motes, light sweep, water highlights) | |
| B8 | Rigs where the story needs them (wheels from travel, pivots, lids, pours) | |

## C. Retention (script + edit)
| # | Device | Status |
|---|---|---|
| C1 | Open loop / question / mystery object in the first 3 s | |
| C2 | Re-hook every 10–20 s on "but / then what / one more thing" (rehook + SFX) | |
| C3 | Pattern interrupts (angle / scale / colour changes, bursts, dives) | |
| C4 | Payoff: the fix shown solved | |
| C5 | Loop-back ending on the opening set | |
| C6 | Progress cues (numbered steps, timers, counters) | |
| C7 | Curiosity titles (question L2 in gold) | |
| C8 | Pain → Myth → Reason → ★Fix → Payoff → CTA, music switch on ★ | |
| C9 | SFX on every camera accent (push / rehook / cover / whip / iris) | |

## D. V3.1 rules
| # | Rule | Status |
|---|---|---|
| D1 | Big gradient titles (L2 60–85 % of the width), outside the rig | |
| D2 | Verb map: 100 % rows with a 0–6 frame lead (verbcheck.py) | |
| D3 | 1–2 movers at a time | |
| D4 | Transition palette ≥ 3 kinds | |
| D5 | 60 fps + motion blur | |
| D6 | −11 LUFS, dark → calm music at the ★ fix line | |
| D7 | Source chips / cards for every number | |

## Counts
PASS __ · PARTIAL __ · FAIL __ (of 40). Remaining PARTIALs and why:

## Metrics (analyze.py / shots.py / color.py / mix.py)
| metric | r1 | final | target |
|---|---|---|---|
| motion mean / median | | | 6.5–8.5 |
| still frames / still 1-s windows | | | ≤ 6 % / 0 |
| framings / per min | | | 21–34 / min |
| first-4-s changes | | | ≥ 3 |
| colourfulness | | | ≥ 0.32 |
| loudness | | | −11 LUFS, ≤ −1.5 dBTP |
| verb map | | | 100 % |
| AI-video credits | | | budget |

## What changed per round
- r1 → r2:
