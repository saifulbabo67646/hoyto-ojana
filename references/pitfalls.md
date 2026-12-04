# Pitfalls (each one happened at least once)

## Windows / tooling
- Run the CLI as `npx.cmd hyperframes …` on Windows. Native tools (python, ffmpeg, node) need `C:/…` paths; git-bash
  `/c/…` paths are not translated for them.
- A host-wide `PYTHONPATH` can leak into another Python (`cannot import name '_imaging'`): run `env -u PYTHONPATH python …`.
- Killing a bash wrapper doesn't stop its background python child: stop it by command line.
- Long renders/builds: run in the background with a completion notification; a foreground timeout leaves an orphan
  ffmpeg holding files (`Device or resource busy` on the next clean).
- An OS update prompt can steal focus mid-session and schedule a restart that kills renders: postpone it, update later.
- `qc`-style motion metrics read low (~3) on smooth plates (mustard/parchment) even with camera moves: bigger drifts and
  small ambient motion (motes, ripples) fix it.

## HyperFrames composition
- Exactly ONE root `.html` with `data-composition-id` per project folder (`multiple_root_compositions`). Keep generator
  sources as `.txt` in `_build/`.
- No CSS `transform:` on elements GSAP animates (`gsap_css_transform_conflict`): set starts with `tl.set(…, 0)`.
- Never animate layout properties (`letterSpacing`, `width`): `check` errors on non-transform motion.
- `data-layer` is reserved (check error): use `data-pin` etc. for your own attributes.
- Asset paths with `../` are a check error: keep assets inside the project; if JS injects an asset, add a hidden `<img>`
  reference so the copier sees it.
- `check` flags any > 3 s stretch with no change; type floor 28 px; small corner credits get `data-layout-ignore`.
- `check --json > check.json` (never pipe it into `head`); `init` writes a placeholder `index.html`: replace it whole.
- Renders sometimes output N+1 frames: re-mux with `-frames:v N`, verify with `ffprobe -count_frames`.
- Load GSAP + MotionPathPlugin from local `assets/js/`. Drive custom engines from
  `tl.eventCallback("onUpdate", () => { render(t); rig(t); })`: it fires under seek / snapshot / render.
- 60 fps + motion blur: ~1050 frames in 2–5 min on a GPU machine (screenshot mode); a 75 s Short ≈ 8 min with 3 workers.

## GSAP / animation
- `fromTo(…, {immediateRender:false})` leaves the element visible at its END state before the tween: only for elements
  that are otherwise hidden. Drops/slide-ins need the default immediateRender. For hidden-at-start elements use
  `tl.set(el,{opacity:0},0)` + `tl.to(…)`, not two fromTo calls (no-baseline warning, flash on seek).
- A connector that grows later needs `tl.set(el, {scaleX:0}, 0)`.
- A yoyo tween that ends after a later `hide()` on the same element leaves it visible for the rest of the reel: keep
  yoyo windows inside the element's show window.
- Never overlap two jitter tweens on the same wrapper; seeded jitter = ONE keyframes tween per stretch.
- An SVG filter with objectBoundingBox on a perfectly straight line renders nothing: use `filterUnits="userSpaceOnUse"`.
- `mix-blend-mode` inside an element with `mask-image` (or inside a non-blend opacity group) blends with nothing: put the
  blend on the wrapper itself; to tint a masked organ put a copy of the base image inside the masked container.
- `mix-blend-mode:screen` sprites on bright plates disappear: 240–360 px sprites, ~1.3 s flights; split screen-blend
  sprites and normal overlays into separate wrappers (a sprite in a non-blend wrapper shows its black box).
- Pinned overlays keep their last opacity when their world goes invisible unless `render()` zeroes them.
- Screen-space props with a lower `z-index` than a code graphic vanish behind it.
- Hands cut at an image edge: keep the cut edge outside the frame or mask-fade that corner.
- Crop cut-outs to their alpha bbox once (state pairs to the UNION bbox so they stack).

## Camera / nested zoom
- Off-path siblings slide into frame → `on:[t0,t1]`; semantic jumps → radial mask; feather must close to 0; clamp the
  camera centre to the root plate (keys at m ≈ 1 off-centre = black strips).
- Dive streak needs shutter ≈ 7× at the hand-off with 16 samples; 3.8× reads as soft.
- Roll needs scale ≥ cos θ + 1.78 sin θ: compute it in the rig, never by hand.
- A punch about a low focus point pushes cards above it into the title zone.
- Whip without a tall plate: animate the scenes container (y ±240, scale 1.25) with an SVG `feGaussianBlur
  stdDeviation="0 70"` only during the whip; put any AI-video `<video>` INSIDE the container so it whips too, and give
  it the camera transform at the cut so the still → video seam doesn't jump.
- Every `<video data-duration>` must last until the transition that leaves it ENDS (black frames otherwise); pad with
  `tpad=stop_mode=clone`. 24 → 60 fps: `minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`
  (slow, single core: run shots in parallel; it drops 3–5 end frames, pad after).
- Code overlays on a moving clip (a dot riding a nerve): trace the feature on frame 0 (colour threshold), measure the
  camera drift with numpy phase correlation, animate a wrapper with those keyframes.

## Images (Google Flow / Nano Banana or any model)
- Send the next batch only after the previous finished; a second message mid-generation can cancel the first. Drive
  multi-batch runs one batch at a time with a screenshot check between steps, never as a blind loop.
- A STYLE line that names a setting makes props come back staged INSIDE that room: for objects say "product-style studio
  photo of ONE object ALONE on plain flat grey #D9D9D9 — NO room, NO floor, NO furniture". rembg still cuts staged props.
- "State B" images generated in the same batch rarely match state A: regenerate B as an EDIT of A ("use A as the
  reference image, keep everything identical but …"). An edit stacks onto the original's tile: download the version you
  need explicitly.
- Rig parts: "the same X WITHOUT its wheels", "only ONE wheel seen exactly face-on (a perfect circle)"; part removal
  "REMOVE her RIGHT arm completely" (otherwise the body shows two arms).
- Generate floor props at the SET camera angle; top-down props read as standing up.
- The model may add faces/cheek profiles even when told "from behind": crop with the camera (m ≥ 1.4 away from the head)
  or replace the image. Reject anything that reads as a lying body (esp. a child) and red fleshy anatomy (reads as gore).
- Phone screens: abstract colour shapes; darken a phone that must be "off" with a pinned multiply patch.
- Map downloads by content (a numbered contact sheet + vision check), never by the tool's auto title.
- 2K upscales are often free for images; queued rapid-fire downloads can silently drop files: download one at a time and
  verify each file landed. A browser "download multiple files" permission prompt blocks later downloads until allowed.
- Check which account / credit balance the image-video tool is on before planning AI-video clips; report credits used.

## Cut-outs
- rembg CLI per image is slow (minutes while a render runs): run all layers in ONE Python session.
- Colour-key modes shred pale / translucent props (glass, sheer cloth, paper): rembg for opaque pale things, a
  luminance-difference matte for glass.
- Shiny metal discs lose their face: flood-fill alpha holes and restore original RGB.

## Audio
- Two-pass loudnorm then AAC can create a ~0.1 s packet jump: normalise to WAV with `asetpts=N/SR/TB` + `alimiter`, then
  mux `-c:v copy`; verify packet pts and true peak. AAC overshoots ~0.5 dB: limiter 0.72–0.75 for −1.5 dBTP on the mp4.
- Split video and audio work: video-only encode → audio mix in its own call → mux.

## VO / ASR
- TTS can silently drop whole sentences in long takes: diff script tokens vs ASR words (difflib, flag runs ≥ 4 tokens).
- Re-encode TTS downloads (`-ar 24000 -ac 1`) before seeking/clipping (raw downloads gave wrong offsets).
- Some ASR models stamp words ~0.2 s late (measure against `silencedetect`) and write digits for spoken numbers; they can
  garble years: write years in WORDS in the TTS copy and confirm doubtful words on a short clip with a second ASR.
- Bangla TTS: avoid near-homophones the voice blurs; prefer plain colloquial verb forms; use explicit hasant/ZWNJ where
  a name is mis-read; cap long pauses (~0.35–0.5 s) then speed up slightly (`atempo` 1.05–1.12).

## Review
- Vision tools may refuse to reload the same file name many times: write a new name per review round.
- Thumbnails: rendered frames have titles baked in; compose the hero from clean plates + cut-outs instead, with a tight
  crop for any magnifier inset.
- Previews for messengers: keep ≤ 6 MB (540×960, ~520 kbps); larger files may silently fail to arrive.
