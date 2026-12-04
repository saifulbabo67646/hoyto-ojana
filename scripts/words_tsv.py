"""Convert ASR JSON with word timestamps into words.tsv (start<TAB>end<TAB>word) for beat sheets and verbcheck.py.
Supports Deepgram (results.channels[0].alternatives[0].words), whisper / faster-whisper style
(segments[].words[] with start/end/word) and a flat list [{start,end,word}].
usage: python words_tsv.py asr.json words.tsv [--shift -0.2]
--shift corrects systematic ASR latency (Deepgram nova-3 Bangla stamps ran ~0.2 s late vs silencedetect).
No network calls: run your ASR yourself and keep API keys in your own environment, never in this repo.
"""
import json, sys

if len(sys.argv) < 3: raise SystemExit(__doc__)
d = json.load(open(sys.argv[1], encoding='utf-8'))
shift = float(sys.argv[sys.argv.index('--shift') + 1]) if '--shift' in sys.argv else 0.0
if isinstance(d, dict) and 'results' in d:
    ws = d['results']['channels'][0]['alternatives'][0]['words']
    rows = [(w['start'], w['end'], w.get('punctuated_word', w['word'])) for w in ws]
elif isinstance(d, dict) and 'segments' in d:
    rows = [(w['start'], w['end'], w['word'].strip()) for s in d['segments'] for w in s.get('words', [])]
else:
    rows = [(w['start'], w['end'], w['word']) for w in d]
with open(sys.argv[2], 'w', encoding='utf-8') as f:
    for a, b, w in rows: f.write(f'{max(0, a + shift):.3f}\t{max(0, b + shift):.3f}\t{w}\n')
print(len(rows), 'words ->', sys.argv[2])
