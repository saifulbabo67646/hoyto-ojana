"""Swappable-music STEMS: audio/vo_stem.wav (processed VO placed at --vo-t0) + audio/sfx_stem.wav (synth accents +
your own sample SFX), both 48 kHz stereo and exactly --dur seconds. Music is NOT here: mix.py adds it, so you can
swap tracks without touching the SFX.

usage: python stems.py --vo vo/final.wav --dur 75 --cues cues.json [--sfx-dir assets/sfx] [--out-dir audio] [--vo-t0 0.3]

cues.json = list of cues in VIDEO seconds, e.g.
  [ {"t": 2.95, "fx": "whip"},                     synth whoosh for a whip-tilt (starts 0.16 s before T)
    {"t": 11.08, "fx": "fly", "land": 0.24, "kind": "thud"},   prop flies in and lands (soft|thud|click)
    {"t": 18.76, "fx": "slam"},                    red-X slam (thud + buzzer if --sfx-dir has error_buzzer.*)
    {"t": 21.5, "fx": "riser", "dur": 1.1},        dive riser, put a "sub" on the landing
    {"t": 22.62, "fx": "sub", "f": 48, "dur": 0.9, "gain": -9},
    {"t": 32.25, "fx": "cover"}, {"t": 39.2, "fx": "rehook"}, {"t": 52.4, "fx": "iris"}, {"t": 42.7, "fx": "hard"},
    {"t": 7.82, "fx": "splash"}, {"t": 13.0, "fx": "crack"}, {"t": 15.07, "fx": "shimmer", "dur": 1.0},
    {"t": 0.0, "fx": "bubbles", "dur": 3.0}, {"t": 43.87, "fx": "pour", "dur": 4.4}, {"t": 37.7, "fx": "glitch"},
    {"t": 2.04, "fx": "file", "name": "pop.mp3", "gain": -22, "dur": 0.3},
    {"fx": "push", "times": [0.15, 2.04, 3.56]} ]  soft whoosh under every camera punch-in (list form)
Every cue accepts "gain" (dB) and "pan" (-1..1) where it makes sense. Rule of thumb: whoosh on every whip/punch,
a contact sound on every landing, sub hit on every re-hook and dive landing, nothing longer than 0.4 s except
risers / pours / ambiences (long broadband whooshes read as hiss on phones).
"""
import argparse, json, os, subprocess, wave
import numpy as np

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--vo', required=True); ap.add_argument('--dur', type=float, required=True)
ap.add_argument('--cues', required=True); ap.add_argument('--sfx-dir', default=None)
ap.add_argument('--out-dir', default='audio'); ap.add_argument('--vo-t0', type=float, default=0.3)
ap.add_argument('--vo-af', default='highshelf=f=5000:g=3.5,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80:makeup=2',
                help='ffmpeg filter for the VO (air shelf + light compression; TTS often has no air above 12 kHz)')
A = ap.parse_args()
SR = 48000; DUR = A.dur; N = int(SR * DUR); VO_T0 = A.vo_t0
os.makedirs(A.out_dir, exist_ok=True)
def dec(path, ch=2, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()
def db(g): return 10 ** (g / 20)
def wr(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
rng = np.random.default_rng(7)
def dec(path, ch=2, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()
def db(g): return 10 ** (g / 20)
def wr(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
sfx = np.zeros((N, 2), np.float32)
def place(x, t, gain_db=0.0, pan=0.0):
    if x.ndim == 1: x = np.stack([x * np.sqrt(0.5 - pan / 2) * 1.41, x * np.sqrt(0.5 + pan / 2) * 1.41], 1)
    i = int(t * SR); j = min(N, i + len(x))
    if j > i: sfx[i:j] += x[:j - i] * db(gain_db - 2.0)
def env(n, a, r, shape=2.0):
    t = np.arange(n) / SR; return (np.minimum(1, t / max(a, 1e-4)) * np.clip(1 - (t - a) / max(r, 1e-4), 0, 1) ** shape).astype(np.float32)
def bandnoise(n, f0, f1, q=3.0):
    x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); fs = np.geomspace(f0, f1, n); y1 = y2 = 0.0
    for k in range(0, n, 64):
        w = 2 * np.pi * fs[k] / SR; r = np.exp(-w / (2 * q)); a1 = -2 * r * np.cos(w); a2 = r * r; g = (1 - r)
        for m in range(k, min(n, k + 64)):
            v = g * x[m] - a1 * y1 - a2 * y2; y2 = y1; y1 = v; y[m] = v
    return y / (np.abs(y).max() + 1e-9)
def whoosh(dur=0.3, f0=500, f1=3500, f2=900, pan0=-0.7, pan1=0.7):
    n = int(dur * SR); h = n // 2
    s = np.concatenate([bandnoise(h, f0, f1, 2.2), bandnoise(n - h, f1, f2, 2.2)]) * env(n, dur * 0.55, dur * 0.45, 1.6)
    pan = np.linspace(pan0, pan1, n); return np.stack([s * np.sqrt((1 - pan) / 2), s * np.sqrt((1 + pan) / 2)], 1) * 1.3
def tone(f, dur, a=0.004, r=None, harm=((1, 1),), sweep=None):
    n = int(dur * SR); fr = f * (np.geomspace(1, sweep, n) if sweep else 1); ph = 2 * np.pi * np.cumsum(fr) / SR
    return (sum(g * np.sin(k * ph) for k, g in harm) * env(n, a, r or dur - a, 2.5)).astype(np.float32)
def sub_hit(f=55, dur=0.6): return tone(f, dur, 0.003, dur, harm=((1, 1), (2, .3)), sweep=0.6)
def shimmer(dur=0.8, base=1800):
    n = int(dur * SR); s = np.zeros(n, np.float32)
    for k in range(14):
        st = int(rng.uniform(0, dur * 0.7) * SR); f = base * rng.choice([1, 1.25, 1.5, 2, 2.5, 3])
        b = tone(f, 0.35, 0.002, 0.33, harm=((1, 1), (2.01, .25))) * rng.uniform(.3, 1); s[st:st + len(b)] += b[:n - st]
    return s * env(n, 0.05, dur - 0.05, 1.2) * 0.35
def glitch(dur=0.45):
    n = int(dur * SR); s = rng.standard_normal(n).astype(np.float32); hold = np.repeat(s[::40], 40)[:n]
    gate = (np.sin(np.arange(n) / SR * 2 * np.pi * 23) > -0.2).astype(np.float32); zap = tone(420, dur, 0.002, dur, harm=((1, 1), (3, .4)), sweep=0.25)
    return (hold * 0.55 * gate + zap * 0.8) * env(n, 0.005, dur, 1.5)
def sample(name, dur=None):
    """A user SFX file from --sfx-dir (e.g. Pixabay sound effects, CC0 libraries). Missing file -> silence + warning."""
    if not A.sfx_dir: return None
    p = os.path.join(A.sfx_dir, name)
    if not os.path.exists(p):
        stem = os.path.splitext(name)[0]
        hits = [f for f in os.listdir(A.sfx_dir) if os.path.splitext(f)[0] == stem]
        if not hits: print('warning: missing sfx', name); return None
        p = os.path.join(A.sfx_dir, hits[0])
    x = dec(p, 2); return x[:int(dur * SR)] if dur else x
click = lambda: tone(1800, 0.05, 0.001, 0.045, harm=((1, 1), (2.7, .4)))
def contact(kind):
    if kind == 'thud': return sample('thud.mp3', 0.4) if sample('thud.mp3', 0.4) is not None else sub_hit(80, 0.25)
    if kind in ('click', 'clk'): return click()
    s = sample('soft_impact.mp3', 0.3); return s if s is not None else sub_hit(120, 0.15) * 0.6
def slamfx(t):
    place(contact('thud'), t + 0.12, -12); b = sample('error_buzzer.mp3', 0.35)
    if b is not None: place(b, t + 0.1, -22)
    place(whoosh(0.16, 2000, 5000, 1500, 0, 0), t, -20)
def flyfx(t, land=0.24, g=-16, lp=-15, kind='soft'):
    place(whoosh(0.26, 700, 4200, 1200, -0.5, 0.5), t, g); place(contact(kind), t + land, lp)
def riser(t, d=1.1, g=-12):
    n = int(d * SR); r = bandnoise(n, 160, 6800, 1.6) * env(n, d - 0.1, 0.1, 1.0)
    r = r + tone(90, d, d - 0.1, 0.1, harm=((1, 1), (2, .5), (3, .25)), sweep=4.0) * 0.5; place(r, t, g)
def whipfx(T): place(whoosh(0.36, 400, 5200, 900, 0, 0), T - 0.16, -11)
def irisfx(T): place(whoosh(0.6, 300, 2600, 500, -0.3, 0.3), T - 0.05, -17); place(shimmer(0.6, 1800), T + 0.1, -22)
def hardfx(T): place(sub_hit(70, 0.3), T, -17)
bloop = lambda f=900: tone(f, 0.12, 0.002, 0.11, harm=((1, 1),), sweep=1.8)
fizz = lambda d: bandnoise(int(d * SR), 3000, 7000, 1.2) * env(int(d * SR), 0.15, d - 0.15, 1.0) * 0.6
def coverfx(T): place(whoosh(0.42, 250, 1800, 300, 0.6, -0.6), T - 0.24, -15); place(sub_hit(60, 0.25), T, -22)
def rehookfx(T): place(sub_hit(45, 0.7), T, -12); place(whoosh(0.2, 1500, 6000, 2000, 0, 0), T - 0.1, -17); place(tone(2200, 0.12, 0.001, 0.11), T, -27)
def pushfx(t): place(whoosh(0.18, 900, 3200, 1400, 0, 0), t - 0.06, -29)
def bubbles(dur, rate=14, f0=180, f1=520):
    n = int(dur * SR); s = np.zeros(n, np.float32)
    for k in range(int(dur * rate)):
        st = int(rng.uniform(0, dur - 0.1) * SR); b = tone(rng.uniform(f0, f1), 0.07, 0.002, 0.065, sweep=rng.uniform(1.5, 2.6)) * rng.uniform(0.3, 1)
        s[st:st + len(b)] += b[:n - st]
    return s * env(n, 0.1, dur - 0.1, 1.0) * 0.6
def pourn(dur, f0=350, f1=2600):          # liquid pour / running water: band noise with flutter
    n = int(dur * SR); x = bandnoise(n, f0, f1, 0.9); fl = 0.75 + 0.25 * np.sin(2 * np.pi * np.cumsum(rng.uniform(6, 14, n)) / SR)
    return (x * fl * env(n, 0.06, dur - 0.06, 0.6)).astype(np.float32)
def splashfx(t, g=-10): place(bandnoise(int(0.35 * SR), 600, 5000, 1.0) * env(int(0.35 * SR), 0.004, 0.33, 2.0), t, g); place(sub_hit(55, 0.35), t, g - 4)
def crackfx(t, g=-14):
    for k in range(5): place(bandnoise(int(0.03 * SR), 2500, 6000, 1.5) * env(int(0.03 * SR), 0.001, 0.028, 2.0), t + k * rng.uniform(0.02, 0.05), g + rng.uniform(-4, 0))
def squelch(t, d=0.5, g=-18): place(bandnoise(int(d * SR), 200, 900, 2.5) * env(int(d * SR), 0.05, d - 0.05, 1.2), t, g)
def crinkle(t, d=1.2, g=-20):
    n = int(d * SR); x = bandnoise(n, 2000, 7000, 1.0); gate = (rng.uniform(0, 1, n // 400 + 1) > 0.55).repeat(400)[:n].astype(np.float32)
    place(x * gate * env(n, 0.05, d - 0.05, 1.0), t, g)

# ---------------- VO stem
vo = dec(A.vo, 2, A.vo_af)
vost = np.zeros((N, 2), np.float32); i0 = int(VO_T0 * SR); vost[i0:i0 + len(vo)] = vo[:N - i0]
# ---------------- SFX from cues
FX = {
    'whip': lambda c: whipfx(c['t']), 'iris': lambda c: irisfx(c['t']), 'hard': lambda c: hardfx(c['t']),
    'cover': lambda c: coverfx(c['t']), 'rehook': lambda c: rehookfx(c['t']), 'push': lambda c: pushfx(c['t']),
    'slam': lambda c: slamfx(c['t']), 'fly': lambda c: flyfx(c['t'], c.get('land', 0.24), c.get('gain', -16), c.get('land_gain', -15), c.get('kind', 'soft')),
    'splash': lambda c: splashfx(c['t'], c.get('gain', -10)), 'crack': lambda c: crackfx(c['t'], c.get('gain', -14)),
    'squelch': lambda c: squelch(c['t'], c.get('dur', 0.5), c.get('gain', -18)), 'crinkle': lambda c: crinkle(c['t'], c.get('dur', 1.2), c.get('gain', -20)),
    'riser': lambda c: riser(c['t'], c.get('dur', 1.1), c.get('gain', -12)),
    'sub': lambda c: place(sub_hit(c.get('f', 55), c.get('dur', 0.6)), c['t'], c.get('gain', -12)),
    'shimmer': lambda c: place(shimmer(c.get('dur', 0.8), c.get('base', 1800)), c['t'], c.get('gain', -18)),
    'glitch': lambda c: place(glitch(c.get('dur', 0.45)), c['t'], c.get('gain', -16)),
    'bubbles': lambda c: place(bubbles(c.get('dur', 2.0)), c['t'], c.get('gain', -14)),
    'pour': lambda c: place(pourn(c.get('dur', 1.0), c.get('f0', 350), c.get('f1', 2600)), c['t'], c.get('gain', -14)),
    'whoosh': lambda c: place(whoosh(c.get('dur', 0.3), c.get('f0', 500), c.get('f1', 3500), c.get('f2', 900), c.get('pan0', -0.5), c.get('pan1', 0.5)), c['t'], c.get('gain', -16)),
    'tone': lambda c: place(tone(c.get('f', 440), c.get('dur', 0.3)), c['t'], c.get('gain', -20)),
}
cues = json.load(open(A.cues, encoding='utf-8'))
for c in cues:
    if c['fx'] == 'push' and 'times' in c:
        for t in c['times']: pushfx(t)
    elif c['fx'] == 'file':
        x = sample(c['name'], c.get('dur'))
        if x is not None: place(x, c['t'], c.get('gain', -16), c.get('pan', 0.0))
    elif c['fx'] in FX: FX[c['fx']](c)
    else: print('warning: unknown fx', c)
wr(os.path.join(A.out_dir, 'vo_stem.wav'), vost); wr(os.path.join(A.out_dir, 'sfx_stem.wav'), sfx)
print('stems written', DUR, 's, cues', len(cues), ' vo peak', round(float(np.abs(vost).max()), 3), 'sfx peak', round(float(np.abs(sfx).max()), 3))
