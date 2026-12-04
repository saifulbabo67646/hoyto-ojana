#!/usr/bin/env bash
# Teardown / QA sheets for any reel (yours or a reference you are studying).
#   sheets.sh video.mp4 name [outdir=sheets]          -> 1 fps overview + 6 fps hook (first 4.2 s)
#   sheets.sh --burst video.mp4 start dur fps name    -> one burst tile (use 12 fps; 60 fps for <0.4 s events)
# FONT=/path/to/font.ttf overrides the label font (default: DejaVu/Arial if found).
set -euo pipefail
FONT=${FONT:-}
if [ -z "$FONT" ]; then
  for f in /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf /c/Windows/Fonts/arialbd.ttf /System/Library/Fonts/Supplemental/Arial.ttf; do
    if [ -f "$f" ]; then FONT="$f"; break; fi
  done
  case "$FONT" in /c/*) FONT="C\\:/${FONT#/c/}";; esac   # ffmpeg on Windows needs C\:/ in filter args
fi
DT="drawtext=fontfile='${FONT}'"
if [ "${1:-}" = "--burst" ]; then
  V=$2; S=$3; D=$4; F=$5; N=$6; O=${7:-sheets}; mkdir -p "$O"
  n=$(python -c "print(int($D*$F))"); cols=6; rows=$(( (n+cols-1)/cols ))
  ffmpeg -v error -y -ss "$S" -t "$D" -i "$V" -vf "fps=$F,scale=270:480,$DT:text='%{pts\:hms}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=${cols}x${rows}" -frames:v 1 "$O/burst_${N}.jpg"
  echo "$O/burst_${N}.jpg"; exit 0
fi
V=$1; N=$2; O=${3:-sheets}; mkdir -p "$O"
ffmpeg -v error -y -i "$V" -vf "fps=1,scale=144:256,$DT:text='%{eif\:t\:d}':x=4:y=4:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=12x12" -frames:v 1 "$O/${N}_overview_1fps.jpg"
ffmpeg -v error -y -t 4.2 -i "$V" -vf "fps=6,scale=216:384,$DT:text='%{pts\:hms}':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=9x3" -frames:v 1 "$O/${N}_hook_6fps.jpg"
echo "$O/${N}_overview_1fps.jpg $O/${N}_hook_6fps.jpg"
