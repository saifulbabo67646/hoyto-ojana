# Sound & music: swappable stems, breathing bed, −11 LUFS

What the reference does (measured): full-band crisp VO; **deep dips between phrases** (older reels 24–30 % of the audio
below −40 dB, newer ones keep a very low bed but still dip); short tight SFX accents INSIDE phrases (whoosh on a whip,
tick, thud); loud master (≈ −9.5 LUFS). What a typical first attempt does wrong: a continuous bed filling every gap,
long broadband whoosh blocks every 2 s that read as hiss, dull TTS highs, −14 LUFS.

## Pipeline

```
stems.py  --vo vo/final.wav --dur 75 --cues cues.json --sfx-dir assets/sfx --out-dir audio   → vo_stem.wav + sfx_stem.wav
mix.py    --dark dark.mp3 --calm calm.mp3 --switch 41.4 --mute 21.6-22.9 --hush 7.8-8.3 \
          --audio-dir audio --video _work/video_only.mp4 --out final.mp4 [--preview small.mp4]
```
Keep `_work/video_only.mp4` (`ffmpeg -i raw.mp4 -map 0:v -c:v copy -frames:v <N> video_only.mp4`): a music swap re-runs
only `mix.py` (seconds), never the render.

## stems.py

- VO placed at `--vo-t0` (0.3 s), filtered with an air shelf (+3.5 dB @ 5 kHz), 70 Hz high-pass and light
  compression (TTS often has no air above 12 kHz).
- SFX from a cue list (`examples/cues.example.json`): synth accents built in numpy (pitched band-noise whooshes,
  sub hits, shimmer, glitch, bubbles, pours, cracks, squelch, crinkle, riser) + your own sample files (`file` cue).
- Accent map: `whip` on every whip-tilt, `push` (very soft) under every camera punch-in, `rehook` (sub 45 Hz + short
  whoosh + tick) on every re-hook, `cover` on cover passes, `iris`, `hard` (sub thump) on hard cuts, `fly` with a
  contact sound on every landing, `slam` on red-X slams, riser under a dive + `sub` on the landing.
- Keep accents ≤ 0.4 s; fewer hits than events; nothing broadband and long except risers / pours / ambiences.
- Sample SFX: use libraries whose licence allows your use (e.g. Pixabay sound effects, CC0). Music tracks on some
  free sites are registered in Content ID and will claim monetised videos: check before using.

## mix.py

- Each music track is RMS-normalised to −20 dBFS so swapped tracks sit the same under the VO.
- **Dark → calm switch** at the first ★ Fix line ("so what should you do?") with a 0.6 s crossfade and a breath
  (gap −6 dB) just before it.
- **Breathing gate** from the VO envelope: bed `--bed-db −22` under speech, `--gap-db −40` in the phrase gaps;
  `--mute a-b` = music OUT (under a dive riser, "the signal dies"); `--hush a-b` under an impact. Music up for the
  hook start and the end card.
- Loudness: gain + `alimiter=limit=0.72` iterated (8 passes) on WAV to **−11 LUFS / ≈ −1.5 dBTP** — a loudnorm pass
  followed by a limiter undershoots by ~0.7 LU, and two-pass loudnorm can fall back to dynamic mode.
  `asetpts=N/SR/TB` keeps packet timing clean; mux `-c:v copy`, AAC 256k.
- `--preview`: 540×960 30 fps ~520 kbps, AAC 96k, limiter 0.5 (AAC overshoots ~0.5 dB) → < 6 MB for 70 s; messengers
  often silently drop larger files.

## Checks

- `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -` → −11 ± 0.5 LUFS, ≤ −1.3 dBTP.
- Audio packet continuity: `ffprobe -select_streams a -show_entries packet=pts_time -of csv=p=0 final.mp4` → no step
  > 0.1 s (a single ffmpeg pass that overlays many images AND mixes audio once wrote a multi-second hole).
- VO intact: ASR on the first 12 s of the FINAL mp4 vs the script, or correlate 0.2 s RMS envelopes of render vs VO
  (lag 0, corr > 0.9).
- Listen-check the hook and the reveal line: `volumedetect` of the VO-only stem vs the mix over those seconds; a busy
  track masks a punchline even when the VO level is normal.
