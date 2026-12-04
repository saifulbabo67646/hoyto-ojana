# AUDIT — burn_mm_v3 (75.0 s) — V3.2 camera & retention gate + V3.3 layered sets
Template: `templates/AUDIT_TEMPLATE.md`. PASS = done well, PARTIAL = present but weak, FAIL = missing.
Shipped render: r6. r1 = first full render (motion 10.9, colourfulness 0.313,
first-4-s changes 2) → r2/r3/r4 fixes listed at the bottom.

## A. Camera
| # | Technique | Status (timestamps) |
|---|---|---|
| A1 | Every shot moves (creep + handheld float) | PASS — `SH()` creep/pan/roll on all 25 shots + seeded float; per-scene depth cameras (`CAMS`) creep inside every set |
| A2 | Push-in on the stressed word | PASS — ~60 `PU` punches 0.04–0.1 s before the word (চা 2.04, পাতিল 6.28, টুথপেস্ট 11.08, ডিম 12.68, বরফ 14.2, এতেই/ক্ষত/গভীর 18.76/19.24/19.96, তাপটা 24.12, মেন্থল 29.63, ঢাকনার 34.35, জীবাণু 37.71, কলের 43.87, ২০ মিনিট 45.95, আংটি 49.86, টেনে 53.86, প্লাস্টিক 55.89, টুথপেস্ট 68.66 …) |
| A3 | Pull-back to reveal (≥2) | PASS — 1.05 tea macro → stove pull-out, 22.55 dive landing pull to the whole skin model, 45.93 tap close → wide sink with timer, 69.99–75 end pull-back on the safe stove |
| A4 | Camera follows the prop | PARTIAL — follows the pour (7.24 Veo), the heat sinking (26.28 cut + follow down), arm into the stream (43.6), roll across the arm (56.45); most flights still land in a held frame |
| A5 | Tilt / pan reveals | PARTIAL — tilt from the tap lever down to the basin 42.7–43.75, follow-down through the skin layers 26.3–28.7; no tall-plate whip-tilt |
| A6 | Rolls 2–5° on whips / re-hooks | PASS — RO at 2.83, 4.38, 7.8, 21.5, 49.78, 54.83, 58.83 + every `rehook()`; slow roll drifts in SH r |
| A7 | Shake on impacts | PASS — splash 7.82, cry 8.24, egg crack 13.02, X slams 18.9/19.38/20.1/54.3/59.5/69.42, heat trapped 25.36/35.55, ice cracks 39.69/40.8, '?' slams 20.92/41.95 |
| A8 | Rack focus / DOF | PASS — DF 4.5 (arm), 11.1 (tube), 17.72–18.6 (stethoscope), 28.7 (paste lid), 44.3–45.9 (stream), 52.4 (cloth) |
| A9 | Foreground occluders ≥ 1/4 of seams/holds | PASS — 7 passes: steam 9.0, glass 13.8, paste 32.25, water 48.3, glass 57.0, bokeh 64.5, ambulance 66.0 |
| A10 | Parallax | PASS — `#rigFG` ×1.15, `#rigOC` ×2.4, depth planes per set (`.cam[data-z]`, steam z 0.85) |
| A11 | Shot size + angle variety | PASS — macro (tea, burn, blister), wide/medium (stove, sink, hospital), close (pot rim, cloth), low angle (floor, skin_b), 3/4 high (stove, table), front (skin_a); per 15 s ≥3 sizes, ≥2 angles |
| A12 | Dive into the subject | PASS — 21.5–22.55 nested dive burn macro → skin cross-section (ghost radial streak) |
| A13 | Move variety | PASS — push, pull, tilt, follow, whip, roll, shake, rack, cover pass, crash zoom, in-set camera cuts |
| A14 | Camera leads by ~0.1 s | PASS |
| A15 | No black edges | PASS — rig roll-cover scale + camera clamp; 1 fps sheet clean |
| A16 | Stillness before a climax | PARTIAL — short holds before the X slams (18.6–18.76) and the '?' (20.7) only |

## B. Layered sets (V3.3)
| # | Technique | Status |
|---|---|---|
| B1 | Tight set plate + 2–4 big cut-out layers at the same angle, contact shadows | PASS — 25 sets (16 empty Flow plates), 36 layers (pot, boy, child arm, mother's hand, tube, clay arm, egg/broken egg, ice, stethoscope, tap + lever, ring/bangle/watch, cloth, pinch, film roll, needle, ambulance + 2 wheels) with cast/contact shadows |
| B2 | Something changes every ≤ 2 s | PASS — 88 verb rows |
| B3 | New set/framing every ~2–3 s | PASS — shots.py 36–38 framings / 75 s |
| B4 | Hook: ≥3 picture changes in the first 4 s | PASS — 0 boiling macro (Veo) → 1.05 pull-out → 2.03 pot-rim close-up → 2.95 whip to the boy (shots.py first4s = 3) |
| B5 | Traveller across a cut | PASS — the toothpaste tube leaves frame-right at 10.86 and flies in from the right at 11.08 |
| B6 | Organic AI-video bursts | PASS — 2 Veo 3.1 Lite bursts: boiling tea 0–1.05, tea pouring/splashing onto the clay hand 7.24–9.0 (20 credits) |
| B7 | Ambient life | PASS — steam puffs, flowing water highlights + splash, handheld float |
| B8 | Rigs where the story needs them | PASS — pot tips about its base edge (6.84), child arm on a shoulder pivot (4.52), egg crack swap (13.0), ice rub (14.67), tube squeeze + paste line (11.5), tap lever (42.67) + stream + timer sweep (46.0/47.22), ring/bangle/watch slide off (51.39), pinch pull cloth (53.86), film roll travel + unroll (56.45), needle (58.93), ambulance wheels from travel (66.02) |

## C. Retention
| # | Device | Status |
|---|---|---|
| C1 | Open loop in the first 3 s | PARTIAL — boiling tea + pull-out + close-up; the VO opens with the story, the question ("কী করলেন?") lands at 10.58 |
| C2 | Re-hooks every 10–15 s | PASS — 11.1, 17.38, 20.8 ('?'), 32.27, 36.7, 41.37 ('?'), 52.42, 60.17, 67.15 → max gap 11.5 s |
| C3 | Pattern interrupts | PASS — Veo bursts, dive, angle changes, red flashes |
| C4 | Payoff | PASS — the stove is off and the pot upright; timer + 'ঠান্ডা পানি' recap |
| C5 | Loop-back ending | PASS — 67.15–75 the opening stove set, slow pull-back |
| C6 | Progress cues | PASS — steps ১.–৪., minutes clock (26.3), 20-minute timer (46.0, 70.02), criteria card rows |
| C7 | Curiosity titles | PASS — "কী করলেন?", "কেন? … চামড়ার ভেতরে", "কী করবেন?" |
| C8 | Pain → Myth → Reason → Fix → Payoff → CTA | PASS — music switch dark → calm track at 41.37 "তাহলে কী করবেন?" |
| C9 | SFX on every camera accent | PASS — pushfx ×40, rehookfx ×9, coverfx ×6, whip/hard/iris fx (stems.py) |

## D. V3.1 rules
| # | Rule | Status |
|---|---|---|
| D1 | Big gradient titles (L2 60–85 % width) | PASS — auto-fit to 820 px; skin_b scenes use bottom titles so the paste lid/germs stay visible |
| D2 | Verb map 0–6 frame lead | PASS — VERB_MAP.md 88/88 OK |
| D3 | 1–2 movers at a time | PASS |
| D4 | Transition palette ≥3 kinds | PASS — hard cut + dip, whip, iris, rack, pull-out, nested dive, cover pass, in-set camera cut |
| D5 | 60 fps + motion blur | PASS |
| D6 | −11 LUFS, music dark → calm at the fix | see metrics |
| D7 | Source chips | PASS — "সূত্র: WHO" (17.78–20.72), "সূত্র: NHS / British Red Cross" (60.3–65.9 + card) |

## Counts
PASS 35 · PARTIAL 5 · FAIL 0 (of 40). PARTIAL: A4 follow, A5 tilt, A16 stillness, C1 open loop (VO-driven), D6 pending → see metrics.

## Metrics (final = r6) vs Mayank targets
| metric | burn | target |
|---|---|---|
| motion mean (analyze.py, 10 fps diff) | 8.93 (r1 10.9) | 6.5–8.5 → slightly high (Veo boil 0–1 s + organic pour + cuts); median 5.6 |
| still fraction | 0.9 % | ≤ 6 % ✓ |
| colourfulness | 0.34 | ≥ 0.32 ✓ |
| framings / 75 s (shots.py) | 36 (2.08 s avg) | ✓ |
| first-4 s changes | 3 | ≥ 3 ✓ |
| loudness | −11.2 LUFS, −1.8 dBTP | −11 / −1.5 ✓ |
| verb map | 88/88 within 0–6 frames | 100 % ✓ |

r2–r6 fixes: Veo pour burst replaces the SVG ribbon; camera keys damped 0.6× (except dive/pull-out/tap); punch/shake 0.7/0.75×;
whips→hard cuts at 11.1/36.7/42.7/54.95/58.95; flash/dip intensities halved; 3 extra re-hooks (32.27/52.42/60.17); 2 extra cover passes;
pot-rim close-up camera cut at 2.03 (first-4 s = 3); cling film made visible; steam moved off the title; grade saturate 1.55.
