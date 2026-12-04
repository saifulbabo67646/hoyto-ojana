# Fonts (not included)

Put the title fonts here (or point `MM_FONTS_DIR` at a folder that has them); `scripts/new_reel.py` copies them into
each reel's `hf/assets/fonts/`.

- `AnekBangla.ttf` — Anek Bangla variable font (Google Fonts, SIL OFL). Used with
  `font-variation-settings: "wght" 800, "wdth" 75` for Bangla titles.
- `Anton-Regular.ttf` — Anton (Google Fonts, SIL OFL) for Latin-script titles (change the `@font-face` in
  `templates/layered_build/page.txt`).

Font files are git-ignored so the repo stays small and licence-clean.
