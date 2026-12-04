# mm-reels-pro

A Claude Code skill for making **tactile 3D-diorama explainer reels / Shorts** in the style popularised by
Meanwhile Mayank: layered miniature sets with rigged props, "let's go inside" nested-zoom dives built from AI stills,
a camera that pushes on every stressed word, big gradient titles, a word-to-action verb map, a breathing −11 LUFS mix,
and measured QA gates against the reference reels.

It is the standard (V3.3) we use for a Bangla health-myth Shorts channel. Shorts built with it reached tens to hundreds
of thousands of views each (best: 1M+), and the metrics of our shipped reels sit inside the reference creator's
measured range (motion, framings/min, colourfulness, loudness — see `references/standard.md` § 5).

| | |
|---|---|
| Output | 1080×1920, 60 fps with motion blur, −11 LUFS, + a < 6 MB preview copy |
| Engines | HyperFrames compositions generated from Python specs: layered sets + rigs + camera rig, or pure nested-zoom chains |
| Images | any image model with reference-image input (we use Google Flow / Nano Banana; 0 credits for stills) |
| AI video | optional 1–2 s bursts only (we budget 10–30 credits per Short) |
| QA | verb-map check, 12 fps bursts, motion / framings / colour metrics, 40-point camera & retention AUDIT, critic pass |

![layers](examples/previews/layers_sheet.jpg)

## Install as a Claude Code skill

```bash
# per project
git clone https://github.com/saifulbabo67646/hoyto-ojana .claude/skills/mm-reels-pro
# or for every project
git clone https://github.com/saifulbabo67646/hoyto-ojana ~/.claude/skills/mm-reels-pro
cd .claude/skills/mm-reels-pro && npm install        # GSAP (copied into each HyperFrames project)
```
Claude Code picks the skill up from `SKILL.md`; ask for "a Meanwhile-Mayank-style reel about …" or run the skill by name.

## Requirements

- **Node 20+** and the HyperFrames CLI via `npx hyperframes` (`npx.cmd` on Windows)
- **Python 3.10+** (tested on 3.13) with `pip install pillow numpy`; for cut-outs `pip install "rembg[cpu]" scikit-image`
- **ffmpeg / ffprobe** on PATH
- Fonts (OFL, from Google Fonts) in `assets/fonts/`: `AnekBangla.ttf` for Bangla titles (or Anton for Latin scripts),
  or set `MM_FONTS_DIR`
- Optional: Google Flow (Nano Banana stills, Veo bursts) or any other image / image-to-video tool; an ASR with word
  timestamps (Deepgram, whisper / faster-whisper) for the VO

## Quick start

```bash
python scripts/new_reel.py ../reels/burn_v1                    # layered engine (or --engine nested)
python scripts/words_tsv.py asr.json ../reels/burn_v1/vo/words.tsv --shift -0.2
#  … fill BEAT_SHEET.md / VERB_MAP.md, generate images with references/prompts.md …
python scripts/prep_layers.py ../reels/burn_v1/assets/src ../reels/burn_v1/assets/layers ../reels/burn_v1/assets/plates/stove.jpg
#  … edit _build/spec.py + _build/actions.js.txt …
python ../reels/burn_v1/_build/gen.py
cd ../reels/burn_v1/hf && npx hyperframes check . && npx hyperframes render . --fps 60 -q delivery -o ../_work/raw.mp4
python scripts/stems.py --vo vo/final.wav --dur 75 --cues cues.json --out-dir audio
python scripts/mix.py --dark dark.mp3 --calm calm.mp3 --switch 41.4 --video _work/video_only.mp4 --out final.mp4
python scripts/motion_quick.py final.mp4 && python scripts/shots.py final.mp4 && python scripts/color.py final.mp4
python scripts/verbcheck.py --actions _build/actions.js.txt --words vo/words.tsv
```
Try the 12 s layered demo first: `examples/layered_scene/` (bring your own images, see its README).

## Repository layout

```
SKILL.md                 the workflow Claude follows (V3.3, in order)
references/              standard, layered sets, nested zoom, camera & retention gate, verb map, titles,
                         transitions, sound & music, teardown of the reference, prompts, script & VO, pitfalls
scripts/                 new_reel, words_tsv, prep_layers, compose, register, stems, mix, verbcheck,
                         bursts, sheet, sheets.sh, motion_quick, analyze, shots, color, vendor
templates/               layered_build/ (gen.py + engine + camera rig + timeline helpers), nested_zoom/,
                         rigs/rigs.js, AUDIT / VERB_MAP / BEAT_SHEET / PROMPTS templates, hyperframes.json
examples/                layered_scene (spec + timeline), burn_reference (a shipped 75 s reel's spec, actions,
                         AUDIT, VERB_MAP), cues.example.json, previews/
```

## Credits

- Inspired by **[growithAST/mm-reels](https://github.com/growithAST/mm-reels)** (the original "Meanwhile Mayank style
  reels" skill: layered props, a camera that explains, beat sheets). This repository does not include its files; see
  `NOTICE.md`.
- Style reference: the public reels of **Meanwhile Mayank**. We measured them; we never reuse their footage, images,
  titles or voice, and neither should you.
- Built on [HyperFrames](https://github.com/heygen-com/hyperframes), [GSAP](https://gsap.com),
  [rembg](https://github.com/danielgatis/rembg), ffmpeg, numpy and Pillow.

## License

MIT for the files in this repository (see `LICENSE`). Third-party tools and fonts keep their own licences.
