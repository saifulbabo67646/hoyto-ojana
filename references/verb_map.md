# Verb map (V3.1): every word gets an action

Found at 12 fps in the reference reels: the picture performs the sentence.

- Every spoken **noun** = a prop that appears ON that word.
- Every **verb** = that prop performing it (a hand places, an object flies on an arc with spin and hits, an arrow
  path draws on, a card slides up, a fold/flip, a timer pops, a pot tips about its base edge).
- Every **number** = visible objects (2 spoons, 6 dots, a 2-hour clock, 20-minute timer).
- The L2 title keyword lands on the STRESSED word.
- The action **starts 0–6 frames (0–0.1 s @ 60 fps) before the word** and completes within ~0.5 s.
- 1–2 movers at a time; the camera agrees with the action (punch on the noun, follow the landing).

## Workflow

1. Word stamps: `python scripts/words_tsv.py asr.json vo/words.tsv [--shift -0.2]`.
2. Write `VERB_MAP.md` rows (template `templates/VERB_MAP_TEMPLATE.md`) BEFORE building:
   `phrase | word time | prop | action | start | end`. Video time = word start + offset (VO placed at
   `VO_T0` = 0.3 s; subtract the ASR's systematic latency, e.g. 0.2 s → offset +0.1).
3. Drive the timeline from it: one action + one `V("phrase", word_t, start_t, "what")` call per row in
   `actions.js.txt`:
   ```js
   flyL("tube", 11.08, 700, -300, { spin: 220 });  V("টুথপেস্ট", 11.14, 11.08, "tube flies in, lands nozzle-down on the burn");
   rotL("pot2", 6.84, -42, 0.4);                    V("উল্টে", 6.90, 6.84, "RIG: pot tips over around its base edge");
   ```
4. Check: `python scripts/verbcheck.py --actions _build/actions.js.txt --words vo/words.tsv --offset 0.1 --title <reel>`
   → regenerates `VERB_MAP.md`, flags every row whose lead is outside 0–6 frames or whose word time doesn't match a
   real word (exit 1). Re-run after every timing change.
5. QA: `scripts/bursts.py --fps 12` on every verb action; the critic checks "one action per verb".

## Good action vocabulary (rigid cut-outs, code-animated)

| Verb kind | Action |
|---|---|
| arrive / bring / put | hand slides in and places (≈ 12 frames), or the prop flies in on an arc with spin + squash landing |
| hit / throw | fly + impact shake + contact SFX |
| fall / drop | drop from above (power2.in) → squash 0.06 s → elastic settle; shadow grows 0.35 → 1 |
| pour / spill / burn / spread | SVG ribbon from a moving lip, splash dots, a glow that grows / sinks (screen blend) |
| wrong / myth | red X slams (scale 2.3 → 1, −25° → 0, light-dip) |
| ask / why | big "?" slams; question title in gold |
| time / wait | clock pops and spins, wedge fills; timer counts |
| compare / list | items pop in a row on their words; ticks/crosses BELOW each item, never on it |
| go inside / why it happens | nested dive (see `nested_zoom.md`) |
| fix / do this | numbered step title "১. …" in green + the action performed on the set |

Never draw a "goes to" line without direction (red `#E3243B` with an arrowhead popped when the line finishes); never
show a story object as an abstract dot when a cut-out exists; hidden strokes and masked titles stay at opacity 0
until their entrance (round caps show a dot early).
