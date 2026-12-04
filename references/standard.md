# The standard (V3 → V3.3), merged

This is the build standard every reel follows. Each version added a layer on top of the previous one; none was
dropped. Numbers in brackets are what our shipped Shorts measured.

| Version | What it added | Why |
|---|---|---|
| **V3** | High-res AI **stills** moved by a code camera; every join is a move; **nested zoom-through** dives; one root composition generated from a config; 60 fps; swappable music stems; metric QA gates | A frame-level teardown showed the reference creator's "video" is mostly stills + camera, not AI video |
| **V3.1** | Titles ~2× bigger with gradient + glow; **VERB MAP** (every spoken noun/verb/number = a prop action 0–6 frames before the word); 1–2 movers at a time; **transition palette** (cut-to-plate, whip-tilt, iris, light-dip, dive); 1–3 short AI-video bursts | 12 fps / 60 fps teardown (see `mayank_teardown.md`) |
| **V3.2** | **Camera rig + retention gate**: creep + handheld float on every shot, punch-ins on stressed words, rolls, shakes, rack focus, foreground occluders, parallax planes, alternative-angle plates, re-hooks every 10–20 s, loop-back ending; a 40-point **AUDIT** before every final render | A reel that passed V3.1 still "felt dead": props glued to the screen, 31 s of flat eye-level walls, motion mean 5.4 |
| **V3.3** | **Layered sets & rigs**: an EMPTY set plate + every arriving/moving object as its own cut-out with its own floor shadow; articulated things as rigs of parts; depth camera (parallax by z) | One baked image per shot can only be pushed; the reference builds stop-motion-like sets |

## 0. Pipeline at a glance (≈ 4–6 h for a 60–80 s Short once the tooling exists)

1. **Script** (`script_and_vo.md`): Pain → Myth/Poke → Reason → ★Fix → Payoff → (CTA); 5th-grade language; every
   number sourced; mark re-hook lines ("but…", "then what?", "one more thing") and the ★ music-switch line.
2. **VO**: TTS or a human take → trim long pauses (cap ~0.35–0.5 s) → light speed-up (`atempo` 1.05–1.12) →
   ASR word stamps → `words.tsv` (`scripts/words_tsv.py`). Check that every sentence is present (TTS drops lines).
3. **Beat sheet + VERB MAP** (`verb_map.md`): from the word stamps: one row per phrase: set, shot size/angle,
   camera move → target (on "word"), prop action, title, SFX. Transitions chosen from `transitions.md`.
4. **Image plan** (`prompts.md`): nested-zoom chains, EMPTY sets, same-angle objects, rig parts, part removals,
   alternative angles, sprites on black. Generate in batches (Google Flow / Nano Banana or any image model).
5. **Cut-outs** `scripts/prep_layers.py` (rembg, 1 px erode + feather, LAB match to the set, circular wheels).
6. **Compose**: `templates/layered_build` (`spec.py` + `actions.js.txt` → `gen.py`) or the quick
   `scripts/compose.py spec.json` for a single layered scene; nested chains: `scripts/register.py` + the
   nested-zoom engine (`nested_zoom.md`).
7. **Camera rig** (`camera_and_retention_gate.md`): `SH` per shot, `PU` on stressed words, `RO`, `SK`, `DF`, `occ`, `rehook`.
8. **Titles** (`titles.md`), **transitions** (`transitions.md`).
9. **Sound** (`sound_and_music.md`): `stems.py` (VO + SFX cues) → `mix.py` (swappable dark → calm music, −11 LUFS).
10. **Check → snapshot → render**: `npx hyperframes check` (0 errors) → `snapshot --at …` sheets → render 60 fps with
    motion blur, in the background → keep `video_only.mp4` so music swaps never need a re-render.
11. **QA gates + AUDIT + critic pass** (below). Fix every P0, re-render once.

## 1. Engine rules (HyperFrames, one root composition)

- One root `.html` with `data-composition-id` per project folder; generator sources live as `.txt` in `_build/`.
- Drive everything from a paused GSAP timeline and an `onUpdate` hook that calls the pure functions
  `render(t)` (scenes/nested zoom) and `rig(t)` (camera). They are functions of time only, so seek / snapshot /
  render are exact.
- **One world per scene**: scene list `(id, t0, t1, transition)`; transitions `in|out|rack` (crossfade ±0.06–0.1 s
  + blur), `hard|whip|iris|cover` (step). Every scene must creep (≥ +4–8 % zoom or a drift).
- Grade per scene: `saturate(1.35–1.8) contrast(1.08)`; top vignette (0 → .62 black over the top ~760 px) + soft
  edge vignette. Pale plates need the higher saturation to reach colourfulness ≥ 0.32.
- Cards (research / data): paper card + highlighter on the key phrase, rows pop on the spoken words, always a
  `source: …` line. A number with no source gets no card.
- Child safety (health topics): children only from behind / hands; no faces in AI images or clips; check every
  AI-video clip at 2 fps for heads turning.

## 2. Motion discipline (V3.1)

- **1–2 movers at a time**; everything else holds. No idle wobble or bobbing as filler.
- Moves 8–15 frames (0.13–0.25 s @ 60 fps) with a strong ease-out (`power3.out`, `back.out(1.4)`); flying props
  spin 90–360° on an arc and land with a small squash/settle; rigid props carry a soft contact shadow that scales
  with height above the floor.
- The **action carries the verb**, the camera agrees with it (follows the landing point, punches on the noun).
- Arrival decelerates; leave faster than you land; a landed title is dead still; 0.3–0.75 s of stillness before a
  big reveal.

## 3. AI-video bursts (optional)

1–3 bursts of **1–2 s** only where organic motion sells it (a hand placing, a liquid pouring, a boiling pot).
Image-to-video from the SAME still so it cuts in seamlessly; convert 24 → 60 fps with `minterpolate` and pad the end.
Budget them explicitly and report credits before/after. Never make AI video the base layer: a pilot that did so cost
~5× more, looked busier and drifted in identity; the stills method scored closer to the reference.

## 4. QA gates (fix all P0, then re-render once)

| Gate | Tool | Target |
|---|---|---|
| 1 fps contact sheet + vision critic | `ffmpeg fps=1,scale=180:320,tile=10x8` | no black edges, no faces where forbidden, titles not clipped, nothing resting on anything |
| Bursts of every hand-off / verb action / camera accent | `scripts/bursts.py --fps 12` (6 fps for dives) | continuous move, radial streak at the dive peak, no black corners, shadows on the floor |
| Motion | `scripts/motion_quick.py` / `analyze.py` | **mean 6.5–8.5**, still frames **≤ 6 %**, still 1-s windows 0 |
| Framings | `scripts/shots.py` | 21–34 / min, **first 4 s ≥ 3** changes |
| Colour | `scripts/color.py` | colourfulness **≥ 0.32** |
| Verb map | `scripts/verbcheck.py` | 100 % rows with a 0–6 frame lead |
| Loudness | `mix.py` (ebur128) | **−11 LUFS**, ≤ −1.5 dBTP (small preview copies ≤ −1 dBTP) |
| Audio integrity | `ffprobe` packet pts | max step < 0.1 s |
| VO | ASR on the final mp4 | every sentence present |
| AUDIT | `templates/AUDIT_TEMPLATE.md` | 0 FAIL in Camera (A) and Retention (C) |
| Critic pass | fresh subagent, reference sheets | P0 list fixed |

## 5. Measured results of shipped reels (1080×1920, 60 fps)

| Metric | Reference (recent 8) | V3 first Short | V3.2 (battery, 73 s) | V3.3 (burn, 75 s) |
|---|---|---|---|---|
| Motion mean / median | 6.3–8.8 / ~5.5 | 7.67 / 3.78 | 8.47 / 4.09 | 8.93 / 5.6 |
| Still frames | ~7 % | 7.6 % | 0.5 % | 0.9 % |
| Framings / min | 25.5 | 24.9 | 31.2 | ~29 |
| First-4-s changes | 3–4 | 3 | 3 | 3 |
| Colourfulness | 0.337 | 0.333 | 0.341 | 0.34 |
| Loudness | ≈ −9.5 LUFS | −11.2 | −11.4 | −11.2 |
| Verb map | — | — | 67/67 | 88/88 |
| AI-video credits | — | 0 | 10 | 20 |
