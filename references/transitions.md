# Transition palette (use ≥ 3 kinds per reel; the nested dive is only one of them)

Frame counts measured on the reference at 60 fps. Every join is a MOVE; a plain crossfade between unrelated pictures
is never used.

| Type | Frames @ 60 | Recipe | Template |
|---|---|---|---|
| **Hard cut → near-empty coloured plate → prop flies in** | cut, 6–8 fr of plate, prop in ≤ 12 fr | new scene = flat set plate; the prop is already moving when the shot starts (never park on an empty plate); light-dip on the cut | `tr='hard'` + `dip(T)` + `flyL(...)` at T + 0.1 |
| **Whip-tilt** inside one tall plate or between stacked sets | 12–20 fr (heavy whip-down ~29 fr) | `#scenes` y ±240 + scale 1.25, ease-in-out, directional SVG blur `feGaussianBlur stdDeviation="0 70"` (userSpaceOnUse) only during the whip, slight settle; roll 2–5° | `tr='whip'`, `wdir ±1`, `whip(T, dir)` |
| **Iris / round portal** | ~36 fr (0.6 s) | `clipPath: circle(0% → 120% at focus)` on the incoming scene; the next title already inside the hole | `tr='iris'`, `iris(T, scene, "50% 56%")` |
| **Light-dip blink** | 3–4 fr | brightness 1 → 0.55 → 1 exactly when objects pop in | `dip(t, 0.18–0.22)` |
| **Nested zoom dive** | ~42 fr per image | radial streak at each hand-off; music out, riser + sub hit | `nested_zoom.md`; layered: `ghosts=True` scene + `tr='in'` |
| **Rack focus** between worlds | ~20 fr | outgoing blur 0 → 16–22 px while incoming 20 → 0, small tilt in both | `tr='rack'` |
| **Pull-out reveal** | 30–60 fr | start on a macro (child layer / k 1.6), ease-out to the wide plate | camera keys, `tr='out'` |
| **Cover pass** | ~22 fr | a foreground occluder (steam, glass, the hero prop, a dark bar) crosses the lens; the cut happens behind it | `tr='cover'` + `occ(id, T, …)` + `cover` SFX |
| **Traveller** | — | a prop leaves frame-right and enters the next shot from the right | `flyL` on both sides |
| **In-set camera cut** | 1 fr | same plate, new framing (a camera key with ease `'l'` 0.01 s after the previous) | CAMS keys |

Rules: cut mid-motion on both sides with mirrored eases (`power4.in` out → `power4.out` in); never answer a push-in exit
with a grow-from-small entry; the incoming whip plate must sit at ±L AT time T (a delayed `immediateRender:false`
fromTo leaves it at 0 → reads as a hard cut, verify frames n..n+18); every `<video>` must last until the transition
that leaves it ENDS (a video past its end renders black: pad clips with `tpad=stop_mode=clone`).
Sound: `whip` / `iris` / `hard` / `cover` cues in `stems.py`.
