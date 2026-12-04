"""Swappable music mix (stems -> final mp4).
  python mix.py --dark <file> --calm <file> --switch 41.4 [--dark-start 0] [--calm-start 0] --video _work/video_only.mp4 --out final.mp4
  python mix.py --music <file> [--music-start 0] ...          (one track for the whole Short)
  options: --audio-dir audio (holds vo_stem.wav + sfx_stem.wav from stems.py)
           --bed-db -22 (music under speech) --gap-db -40 (music in the phrase gaps: "breathing") --lufs -11 --no-mux
           --mute 21.6-22.9 (music OUT, e.g. under a dive riser; repeatable)  --hush 7.8-8.3 (gap-8 dB; repeatable)
           --preview small.mp4 (540x960 30 fps ~520 kbps copy for phone review / messengers, < 6 MB for 70 s)
Writes music_stem.wav, mix_raw.wav, mix_norm.wav (-11 LUFS, ~-1.5 dBTP: gain + alimiter iterated, because loudnorm
then a limiter undershoots) and muxes with -c:v copy (no re-encode of the 60 fps render).
Switch (dark -> calm) = the first "fix" line of the script (e.g. "so what should you do?")."""
import argparse, os, subprocess, wave, numpy as np, re
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--dark'); ap.add_argument('--calm'); ap.add_argument('--music')
ap.add_argument('--switch', type=float, default=None)
ap.add_argument('--dark-start', type=float, default=0.0); ap.add_argument('--calm-start', type=float, default=0.0); ap.add_argument('--music-start', type=float, default=0.0)
ap.add_argument('--audio-dir', default='audio')
ap.add_argument('--video', default=os.path.join('_work', 'video_only.mp4'))
ap.add_argument('--out', default='final.mp4')
ap.add_argument('--preview', default=None)
ap.add_argument('--mute', action='append', default=[]); ap.add_argument('--hush', action='append', default=[])
ap.add_argument('--bed-db', type=float, default=-22.0); ap.add_argument('--gap-db', type=float, default=-40.0)
ap.add_argument('--lufs', type=float, default=-11.0); ap.add_argument('--no-mux', action='store_true')
a = ap.parse_args()
SR = 48000; AUD = a.audio_dir
rng = lambda r: tuple(map(float, r.split('-')))
def rd(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32767; return x.reshape(-1, 2)
def dec(path, start, n):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(start), '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
    if len(x) < n: x = np.concatenate([x, x[:n - len(x)]]) if len(x) else np.zeros((n, 2), np.float32)   # loop once if short
    return x[:n]
def db(g): return 10 ** (g / 20)
vo = rd(os.path.join(AUD, 'vo_stem.wav')); sfx = rd(os.path.join(AUD, 'sfx_stem.wav')); N = len(vo); DUR = N / SR
# --- music: one track or dark -> calm with a 0.6 s crossfade at the switch
tt = np.arange(N) / SR
if a.music:
    mus = dec(a.music, a.music_start, N)
else:
    assert a.dark and a.calm and a.switch is not None, 'give --music, or --dark + --calm + --switch'
    d = dec(a.dark, a.dark_start, N); i = int(a.switch * SR); c = np.zeros_like(d); c[i:] = dec(a.calm, a.calm_start, N - i)
    x = np.clip((tt - (a.switch - 0.3)) / 0.6, 0, 1)[:, None]; mus = d * (1 - x) + c * x
# normalise each track's level roughly (RMS -20 dBFS) so swapped tracks sit the same under the VO
def rms(z): return float(np.sqrt(np.mean(z ** 2)) + 1e-9)
if a.music: mus *= db(-20) / rms(mus)
else:
    sw = int(a.switch * SR); g1 = db(-20) / rms(mus[:sw]); g2 = db(-20) / rms(mus[sw:]); gx = np.where(tt < a.switch, g1, g2).astype(np.float32)
    mus *= gx[:, None]
# --- breathing gate from the VO envelope (bed under speech, dips in the phrase gaps)
hop = 480; nh = N // hop; vm = np.abs(vo[:, 0])
ve = np.array([vm[k * hop:(k + 1) * hop].max() for k in range(nh)])
speak = (20 * np.log10(ve + 1e-9) > -38).astype(np.float32)
speak = np.array([speak[max(0, i - 6):i + 1].max() for i in range(nh)]); speak = np.array([speak[i:i + 6].max() for i in range(nh)])
g = np.where(speak > 0, db(a.bed_db), db(a.gap_db)).astype(np.float32); th = np.arange(nh) * hop / SR
for r in a.mute: t0, t1 = rng(r); g[(th > t0) & (th < t1)] = 0.0              # music OUT (dive riser, "signal dies")
for r in a.hush: t0, t1 = rng(r); g[(th > t0) & (th < t1)] = db(a.gap_db - 8)  # hush under an impact
if a.switch is not None and not a.music:
    g[(th > a.switch - 0.5) & (th < a.switch + 0.15)] = db(a.gap_db - 6)       # breath before the calm music
g[th < 0.05] = db(-16); g[th > DUR - 2.5] = db(-17)                    # music up for the hook start and the end card
sm = np.zeros_like(g); s = 0.0
for i, v in enumerate(g): s += (v - s) * (0.30 if v < s else 0.25); sm[i] = s
gain = np.interp(tt, th, sm).astype(np.float32)
mstem = mus * gain[:, None] * 0.9
mstem *= np.clip((DUR - tt) / 0.5, 0, 1)[:, None]
def wr(p, x):
    w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
wr(os.path.join(AUD, 'music_stem.wav'), mstem)
out = vo + sfx + mstem; pk = np.abs(out).max(); out = out / max(pk, 1) * 0.98
wr(os.path.join(AUD, 'mix_raw.wav'), out)
# --- loudness: gain + true-peak limiter iterated to the target
def meas(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]); return I, P
raw = os.path.join(AUD, 'mix_raw.wav'); nrm = os.path.join(AUD, 'mix_norm.wav')
G = a.lufs - meas(raw)[0]
for it in range(8):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f'volume={G}dB,alimiter=limit=0.72:attack=3:release=60:level=disabled,aresample=48000,asetpts=N/SR/TB', '-c:a', 'pcm_s16le', nrm], check=True)
    I, P = meas(nrm); print(f'loudness pass {it + 1}: gain {G:.2f} dB -> {I} LUFS, TP {P} dBTP', flush=True); G += a.lufs - I
if a.no_mux: raise SystemExit
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.video, '-i', nrm, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', a.out], check=True)
I, P = meas(a.out); print('final', a.out, I, 'LUFS', P, 'dBTP')
if not a.preview: raise SystemExit
tg = a.preview
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.out, '-vf', 'scale=540:960:flags=lanczos,fps=30', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '520k', '-maxrate', '700k', '-bufsize', '1400k',
                '-af', 'volume=-1dB,alimiter=limit=0.5:level=disabled', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', tg], check=True)
print('preview', tg, round(os.path.getsize(tg) / 1e6, 2), 'MB', meas(tg))
