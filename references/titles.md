# Titles (V3.1 "big titles")

The reference's titles are about twice the size most people first try: line 2 spans **60–85 % of the frame width**,
cap height ≈ 6 % of the frame height. Two lines, top-left, 2–5 words each, never subtitles.

| | Line 1 (L1) | Line 2 (L2) |
|---|---|---|
| Role | context, small | the keyword, lands on the STRESSED word |
| Size | ~60–66 px (auto-shrinks to 900 px width) | auto-fit to ~820 px wide (`data-w` per title), clamped 110–240 px |
| Colour | cream `#FFF3DC`, dark text-shadow | vertical gradient + same-hue glow (below) |
| Entrance | fade + 16 px rise, 0.18 s, `power3.out` | rises from a mask, `yPercent 120 → 0`, scale 0.9 → 1, 0.2 s `back.out(1.6)`, 0.4–1.5 s after L1 |
| Time on screen | ≥ 1.0 s per line | ≥ 1.0 s |

- Position: block in the top ~20 % (top 150–200 px; 190 is safe with the top vignette; 150 trips the platform safe
  zone), left margin ~8 % (66–86 px). Scenes whose subject sits high can put titles at the bottom (pass `[top px]`).
- Gradient fills (`background-clip:text` + `filter: drop-shadow(0 0 16–18px <hue>) drop-shadow(0 4–5px 0 rgba(0,0,0,.45–.5))`;
  text-shadow doesn't work on a transparent fill):
  gold `#FFE58A → #FFB23F` (question / fact), peach `#FFD6A8 → #FF8A5B` (story / time / place), pink
  `#FFC1E3 → #FF5FA8` (danger / big number), teal `#B8FFF6 → #3FE0D0` (science / inside the body), green
  `#D4FFB8 → #5BE37A` (the fix, numbered steps "১. …"), red `#FFD0C4 → #FF3B2F` (warning).
- Latin scripts: Anton / Bebas-like ultra-condensed caps. **Bangla**: Anek Bangla variable,
  `font-variation-settings: "wght" 800, "wdth" 75`, letter-spacing 0, line-height 1.08 (fallback Hind Siliguri Bold).
- **Raised Bangla marks** (ঁ over ি, e.g. খিঁচুনি) vanish under `background-clip:text` because it only paints inside
  the element's own box: give `.l2` `padding-top: 26–40px; margin-top: -26…-40px` and the mask
  `padding: 34–40px 30px 22–24px 0`. Zoom-check a frame of every L2 that has ঁ.
- Measure in the browser, not in Python (Pillow can't shape Bangla): `fitTitles()` in `tl_head.js.txt` measures with
  `getBoundingClientRect()` at load and again on `document.fonts.ready`.
- Glyphs: numbers as Bangla digits for Bangla titles; no ➜ / – glyphs in Anek Bangla (use "!" and "-").
- Titles live OUTSIDE the camera rig (never shake, never punched into). A punch about a low focus point still moves
  on-set cards UP into the title zone: keep cards ≥ 120 px below the title block or use k ≤ 1.06.
- Clear a title (0.1 s fade) just before a transition; the next L1 comes 0.1–0.3 s after the new shot settles. Time an
  L2 after a prop has crossed the title zone, not during.
- Hide a masked L2 with `opacity: 0` as well as `yPercent` (a thin coloured line peeks otherwise).
- HyperFrames' layout audit (`check`) flags the mask/padding trick as `text_occluded` / `text_box_overflow`; the
  generator marks `.l1` with `data-layout-allow-occlusion` and the `.l2-mask`/`.l2` with `data-layout-ignore`, so verify
  every title visually on snapshots instead (clipped marks, width, overlap with props).
