"""Verb-map check: every V("phrase", word_t, start_t, "what") registered in the timeline must start 0-6 frames
(0-0.1 s at 60 fps) BEFORE its spoken word, and word_t must match a real word time. Writes VERB_MAP.md.

usage: python verbcheck.py --actions _build/actions.js.txt [--actions more.js] --words vo/words.tsv
                           [--offset 0.1] [--title "my_reel"] [--out VERB_MAP.md] [--fps 60]
words.tsv = start<TAB>end<TAB>word (ASR word stamps, seconds of the VO file). --offset converts VO time to video
time (= VO_T0 placement - ASR latency; e.g. VO placed at 0.3 s and Deepgram stamps ~0.2 s late -> 0.1).
Exit code 1 when any row needs checking.
"""
import argparse, re, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--actions', action='append', required=True)
ap.add_argument('--words', required=True)
ap.add_argument('--offset', type=float, default=0.1)
ap.add_argument('--fps', type=float, default=60)
ap.add_argument('--lead', type=float, default=0.1, help='max lead in seconds (default 0.1 = 6 frames @60)')
ap.add_argument('--tol', type=float, default=0.06, help='max distance between word_t and the nearest real word')
ap.add_argument('--title', default='reel'); ap.add_argument('--out', default='VERB_MAP.md')
a = ap.parse_args()

src = '\n'.join(open(p, encoding='utf8').read() for p in a.actions)
V = re.findall(r'V\(\s*"([^"]+)",\s*([\d.]+),\s*([\d.]+),\s*"([^"]+)"\s*\)', src)
W = []
for line in open(a.words, encoding='utf8').read().splitlines():
    parts = line.split('\t')
    if len(parts) >= 3:
        try: W.append((float(parts[0]) + a.offset, parts[2]))
        except ValueError: pass          # header line
if not W: sys.exit('no words read from ' + a.words)
rows, bad = [], 0
for ph, wt, st, what in V:
    wt, st = float(wt), float(st); lead = wt - st
    near = min(W, key=lambda x: abs(x[0] - wt))
    ok = -1e-6 <= lead <= a.lead + 1e-6 and abs(near[0] - wt) < a.tol
    bad += not ok
    rows.append(f'| {ph} | {wt:.2f} ({near[1]} @ {near[0]:.2f}) | {what} | {st:.2f} | {lead * a.fps:.0f} fr | {"OK" if ok else "CHECK"} |')
out = (f'# VERB MAP ({a.title})\nVideo time = ASR word start + offset {a.offset:+.2f} s. Rule: action starts 0-{a.lead * a.fps:.0f} frames '
       f'(0-{a.lead:.2f} s) before the word.\n\n| phrase | word time (ASR) | action | action start | lead | status |\n|---|---|---|---|---|---|\n'
       + '\n'.join(rows) + f'\n\n{len(V)} rows, {len(V) - bad} OK, {bad} to check\n')
open(a.out, 'w', encoding='utf8').write(out)
print(f'{len(V)} rows, {len(V) - bad} OK, {bad} to check -> {a.out}')
for r in rows:
    if 'CHECK' in r: print(r)
sys.exit(1 if bad else 0)
