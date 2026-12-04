# Script, hook & voice-over

## Topic shape that wins as a Short
A sudden everyday emergency or habit + **the wrong reaction almost every family has** (water for choking, a rice ball
for a fish bone, toothpaste on a burn, a spoon in a seizure) → why it is wrong (inside the body) → what doctors / WHO
say to do. Slow habits with no immediate danger perform far worse as Shorts; keep them for long videos.

## Structure (label every line)
| Step | Job | Share |
|---|---|---|
| **Pain / cold open** | open IN the moment (a person + a scene), no greeting, no channel name | first 3–5 s |
| **Myth / Poke** | the usual reaction, then question it; one real sourced number | ~20 % |
| **Reason** | the mechanism in objects you can picture (this is where the dive goes) | ~30 % |
| **★ Fix** | the simple official advice; **music switches dark → calm on this line** | ~20 % |
| **Payoff / recap** | back to the opening set, now solved | ~10 % |
| CTA (optional) | follow with a reason | last 2–3 s |

Add **re-hook lines every 10–20 s** ("but…", "then what?", "one more thing…", "why?") — the edit puts a `rehook()`
pattern interrupt on each.

## Lines
- Spoken, not written: one thought per line, 6–14 words; ~2 words/s (Hindi/Bangla TTS after speed-up: 197 words ≈ 68 s).
- 5th-grade language; introduce any uncommon name/term in one plain line the first time it appears.
- Things, not abstractions: every line must give the picture something to DO (a prop to drop, a number to count, a lid
  to close). If a line has nothing to show, rewrite it.
- Repeat the key word instead of a pronoun — it becomes the L2 title.
- Each action gets its own sentence + its own picture (no jumps in the story).
- Numbers only with a real source, written next to the line; claims no stronger than the source. Health topics: only
  what WHO / the health ministry / doctors advise, "not a substitute for medical care", never mock beliefs.

## Hook (first 3–4 s)
3–4 picture changes with action before the question lands: macro detail → pull-out reveal → push into a second detail
→ punch onto the mystery object (open loop). `shots.py` first4s ≥ 3.

## Voice-over
1. Record (TTS with a consistent voice + style prompt, or a human). Same voice for every reel of a channel.
2. `ffmpeg -i take.wav -ar 24000 -ac 1 clean.wav`, cap pauses (~0.35–0.5 s), speed up 1.05–1.12 (`atempo`).
3. ASR with word timestamps (Deepgram nova-3, whisper / faster-whisper …) on the FINAL file →
   `python scripts/words_tsv.py asr.json vo/words.tsv --shift <latency>`.
4. Diff script tokens vs ASR words; re-record a take that dropped a sentence.
5. Keep API keys in your own environment / credential store — never in the reel folder or this repo.
