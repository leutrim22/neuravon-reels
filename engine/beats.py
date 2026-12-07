"""Original, royalty-free reel beats (made from scratch with numpy — no samples, no copyrighted music).
Styles: house, trap, phonk, afro, edm.   Usage: python3 beats.py out.wav <style> [seconds] [seed]
Each call with another seed changes key, chord order and melody, so no two reels sound the same."""
import sys, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR; e = np.exp(-t / d); k = int(a * SR)
    if k: e[:k] *= np.linspace(0, 1, k)
    return e
def mtof(m): return 440 * 2 ** ((m - 69) / 12)

def kick(punch=1.0, d=0.35):
    t = t_(d); f = 45 + 110 * np.exp(-t * 28)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (d * 0.45))
    x[:200] += np.random.randn(200) * 0.3 * punch
    return np.tanh(x * 1.6)
def snare(d=0.22):
    t = t_(d); n = hp(np.random.randn(len(t)), 1500) * np.exp(-t / 0.07)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.05)
    return (n * 0.7 + tone * 0.5)
def clap():
    t = t_(0.25); n = bp(np.random.randn(len(t)), 900, 5000); e = np.zeros_like(t)
    for o in (0, 0.012, 0.024): s = int(o * SR); e[s:] += np.exp(-(t[: len(t) - s]) / 0.06)
    return n * e * 0.6
def hat(open_=False):
    d = 0.25 if open_ else 0.05; t = t_(d)
    return hp(np.random.randn(len(t)), 7000, 4) * np.exp(-t / (0.08 if open_ else 0.015)) * 0.35
def shaker():
    t = t_(0.08); return hp(np.random.randn(len(t)), 5000) * np.sin(np.pi * t / 0.08) * 0.18
def cowbell(m, d=0.25):
    t = t_(d); f = mtof(m)
    x = np.sign(np.sin(2 * np.pi * f * t)) + np.sign(np.sin(2 * np.pi * f * 1.48 * t))
    return bp(x, f * 0.8, f * 3) * np.exp(-t / 0.09) * 0.35
def sub808(m, d, glide_from=None):
    t = t_(d); f = np.full_like(t, mtof(m))
    if glide_from is not None: f = mtof(m) + (mtof(glide_from) - mtof(m)) * np.exp(-t * 18)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return np.tanh(x * 2.2) * env(len(t), 0.003, d * 0.8) * 0.9
def saw(f, t, det=0.0):
    out = 0
    for dv in (-det, 0, det): out = out + 2 * ((t * f * (1 + dv)) % 1) - 1
    return out / 3
def stab(ms, d=0.18, cut=2500):
    t = t_(d); x = sum(saw(mtof(m), t, 0.006) for m in ms) / len(ms)
    return lp(x, cut) * env(len(t), 0.004, d * 0.35) * 0.55
def pad(ms, d, cut=1800):
    t = t_(d); x = sum(saw(mtof(m), t, 0.01) for m in ms) / len(ms)
    e = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.2 + 0.001)
    return lp(x, cut) * e * 0.28
def pluck(m, d=0.3):
    t = t_(d); f = mtof(m)
    x = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2 * f * t) + 0.15 * np.sin(2 * np.pi * 3 * f * t))
    return x * env(len(t), 0.002, 0.09) * 0.35
def bell(m, d=0.5):
    t = t_(d); f = mtof(m)
    x = np.sin(2 * np.pi * f * t + 2.0 * np.sin(2 * np.pi * f * 3.5 * t) * np.exp(-t / 0.2))
    return x * env(len(t), 0.002, 0.25) * 0.25

PROGS = [[0, 8, 3, 10], [0, 5, 8, 7], [0, 8, 5, 7], [0, 3, 8, 10], [0, 10, 8, 7]]  # minor-key degrees
def chord(root, deg):
    third = 3 if deg in (0, 5, 7) else 4
    if deg == 7: third = 4
    r = root + deg
    return [r, r + third, r + 7]

def render(style, dur=15.0, seed=1):
    rng = np.random.default_rng(seed); np.random.seed(seed)
    bpm = {'house': 124, 'trap': 142, 'phonk': 128, 'afro': 108, 'edm': 128}[style]
    beat = 60 / bpm; bar = beat * 4
    root = 57 + int(rng.integers(-4, 4))          # around A3
    prog = PROGS[int(rng.integers(len(PROGS)))]
    N = int(SR * (dur + 1)); L = np.zeros(N); R = np.zeros(N); side = np.ones(N)
    def put(x, at, pan=0.0, g=1.0):
        s = int(at * SR)
        if s >= N: return
        x = x[: N - s] * g
        L[s:s + len(x)] += x * (1 - max(0, pan)); R[s:s + len(x)] += x * (1 + min(0, pan))
    def duck(at, depth=0.65, rel=0.18):
        s = int(at * SR); n = int(rel * SR); e = 1 - depth * np.exp(-np.arange(n) / (rel * SR / 4))
        side[s:s + n] = np.minimum(side[s:s + n], e[: max(0, min(n, N - s))])
    nbars = int(np.ceil(dur / bar)) + 1
    mel_scale = [0, 3, 5, 7, 10, 12, 15]
    motif = [int(x) for x in rng.choice(mel_scale, 8)]
    music = np.zeros(N)  # elements that get sidechained
    Lm = np.zeros(N); Rm = np.zeros(N)
    def putm(x, at, pan=0.0, g=1.0):
        s = int(at * SR)
        if s >= N: return
        x = x[: N - s] * g
        Lm[s:s + len(x)] += x * (1 - max(0, pan)); Rm[s:s + len(x)] += x * (1 + min(0, pan))
    for b in range(nbars):
        t0 = b * bar; deg = prog[b % 4]; ch = chord(root, deg)
        if style in ('house', 'edm'):
            for k in range(4): put(kick(), t0 + k * beat, g=0.95); duck(t0 + k * beat)
            for k in (1, 3): put(clap(), t0 + k * beat, g=0.8)
            for k in range(4): put(hat(True), t0 + k * beat + beat / 2, pan=0.2, g=0.7)
            for k in range(8): put(hat(), t0 + k * beat / 2, pan=-0.2, g=0.5)
            for k in range(4): putm(sub808(root - 24 + deg, beat * 0.45), t0 + k * beat + beat / 2, g=0.55)
            if style == 'house':
                for k in (0.5, 1.5, 2.75, 3.5): putm(stab([m + 12 for m in ch], 0.2, 3000), t0 + k * beat, g=0.9)
            else:
                putm(pad([m + 12 for m in ch] + [ch[0] + 24], bar, 2600), t0, g=1.1)
                for k in range(8): putm(pluck(root + 24 + motif[(b * 8 + k) % 8]), t0 + k * beat / 2, pan=0.3 if k % 2 else -0.3, g=0.8)
        elif style == 'trap':
            for k in (0, 2.5): put(kick(), t0 + k * beat, g=0.9)
            put(snare(), t0 + 2 * beat, g=0.9); put(clap(), t0 + 2 * beat, g=0.5)
            for k in range(16):
                put(hat(), t0 + k * beat / 4, pan=0.15, g=0.5 if k % 2 else 0.7)
                if b % 2 == 1 and k in (13, 14, 15):
                    for r in range(1, 3): put(hat(), t0 + k * beat / 4 + r * beat / 12, pan=0.15, g=0.4)
            put(sub808(root - 24 + deg, beat * 2.4, glide_from=root - 24 + prog[(b - 1) % 4] if b else None), t0, g=0.85)
            putm(pad([m + 12 for m in ch], bar, 1400), t0, g=0.9)
            for k in range(4): putm(bell(root + 24 + motif[(b * 4 + k) % 8]), t0 + k * beat, pan=0.25, g=0.9)
        elif style == 'phonk':
            for k in (0, 1.5, 2.5): put(kick(1.3), t0 + k * beat, g=1.0); duck(t0 + k * beat, 0.5)
            for k in (1, 3): put(snare(), t0 + k * beat, g=0.85)
            for k in range(8): put(hat(), t0 + k * beat / 2, g=0.45)
            put(np.tanh(sub808(root - 24 + deg, beat * 3.5) * 2.5) * 0.8, t0, g=0.8)
            for k in range(8): putm(cowbell(root + 12 + motif[(b * 8 + k) % 8]), t0 + k * beat / 2, pan=-0.2 if k % 2 else 0.2, g=1.0)
        elif style == 'afro':
            for k in (0, 1.5, 2, 3.5): put(kick(0.6), t0 + k * beat, g=0.85)
            for k in (1, 3): put(snare(0.15), t0 + k * beat, g=0.3); put(clap(), t0 + k * beat, g=0.36)
            for k in range(16): put(shaker(), t0 + k * beat / 4, pan=0.3, g=0.9 if k % 4 == 2 else 0.6)
            for k in (0.75, 2.25, 3.25): put(bp(np.random.randn(int(0.06 * SR)), 300, 900) * env(int(0.06 * SR), 0.001, 0.02) * 0.6, t0 + k * beat, pan=-0.4)
            putm(sub808(root - 24 + deg, beat * 1.2), t0, g=0.6); putm(sub808(root - 24 + deg, beat * 0.6), t0 + 2.5 * beat, g=0.5)
            for k in range(8): putm(pluck(ch[k % 3] + 12 + (12 if k in (3, 6) else 0), 0.25), t0 + k * beat / 2, pan=0.2, g=0.9)
            putm(pad([m + 12 for m in ch], bar, 1200), t0, g=0.6)
    side = lp(side, 40, 1)
    L += Lm * side; R += Rm * side
    # 1 s riser into the beat start is skipped – reels need energy from frame 1; impact on beat 1
    imp = lp(np.random.randn(int(1.2 * SR)), 300) * env(int(1.2 * SR), 0.001, 0.4) * 0.8
    L[:len(imp)] += imp; R[:len(imp)] += imp
    n = int(SR * dur); x = np.stack([L[:n], R[:n]], 1)
    x = hp(x.T, 28).T
    fade = int(1.5 * SR); x[-fade:] *= np.linspace(1, 0, fade)[:, None]
    rms = np.sqrt(np.mean(x ** 2)); x *= 0.2 / max(rms, 1e-9)       # ~ -14 dBFS RMS
    x = np.tanh(x * 1.1) / np.tanh(1.1)                              # soft limiter
    x *= 0.95 / np.max(np.abs(x))
    return x

if __name__ == '__main__':
    out, style = sys.argv[1], sys.argv[2]
    dur = float(sys.argv[3]) if len(sys.argv) > 3 else 15.0
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    wavfile.write(out, SR, (render(style, dur, seed) * 32767).astype(np.int16))
