#!/usr/bin/env python3
"""SFX sintetik lembut untuk video buku (tiada muzik). Gaya rujukan pengguna: whoosh / selak kertas / tap 'enter' / pop / shimmer.
Setiap jenis ada beberapa variasi -> bunyi bertukar-tukar (tak sama setiap kali)."""
import numpy as np
SR = 48000

def _lp(x, fc):
    fc = np.broadcast_to(fc, x.shape); a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x); z = 0.0
    for i in range(len(x)):
        z = (1 - a[i]) * x[i] + a[i] * z; y[i] = z
    return y
def _n(x): return (x / (np.abs(x).max() + 1e-9)).astype(np.float32)

def whoosh(dur=0.32, lo=400, hi=5200, shape=1.6, rise=0.5, seed=0):
    rng = np.random.default_rng(101 + seed); t = np.arange(int(dur * SR)) / SR; u = t / dur
    env = np.where(u < rise, (u / rise) ** 1.4, ((1 - u) / (1 - rise)) ** 2.2)
    x = (_lp(rng.standard_normal(len(t)), lo + (hi - lo) * env ** shape) - _lp(rng.standard_normal(len(t)) * 0, 1)) 
    x = (x - _lp(x, 180)) * env
    return _n(x)

def paper(dur=0.26, seed=0):
    rng = np.random.default_rng(211 + seed); t = np.arange(int(dur * SR)) / SR; u = t / dur
    n = rng.standard_normal(len(t)); band = _lp(n, 7000) - _lp(n, 1800)
    grain = (rng.random(len(t)) < 0.004) * rng.standard_normal(len(t)) * 3
    env = np.sin(np.pi * u) ** 1.3 * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * u + seed) ** 2)
    return _n(band * env + _lp(grain, 5000) * env)

def pop(seed=0):
    rng = np.random.default_rng(11 + seed); t = np.arange(int(0.09 * SR)) / SR
    n = rng.standard_normal(len(t)); band = _lp(n, 3200) - _lp(n, 900)
    burst = band * (1 - np.exp(-t / 0.0008)) * np.exp(-t / 0.012)
    body = np.sin(2 * np.pi * (105 + 20 * seed) * t) * (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.028) * 0.6
    return _n(burst / (np.abs(burst).max() + 1e-9) + body)

def click(fc=2500, seed=0):
    """tap 'enter' / klik papan kekunci lembut."""
    rng = np.random.default_rng(307 + seed); t = np.arange(int(0.06 * SR)) / SR; n = rng.standard_normal(len(t))
    x = (_lp(n, fc * 1.6) - _lp(n, fc * 0.6)) * np.exp(-t / 0.006) + np.sin(2 * np.pi * fc * 0.18 * t) * np.exp(-t / 0.012) * 0.7
    return _n(x)

def shimmer(dur=0.55, seed=0):
    """kilauan udara (noise frekuensi tinggi naik, tanpa nada 'ting')."""
    rng = np.random.default_rng(401 + seed); t = np.arange(int(dur * SR)) / SR; u = t / dur
    n = rng.standard_normal(len(t)); x = _lp(n, 11000) - _lp(n, 5000)
    sp = (rng.random(len(t)) < 0.0025) * rng.standard_normal(len(t)); sp = _lp(sp, 9000) - _lp(sp, 4000)
    env = (u ** 0.6) * (1 - u) ** 1.8
    return _n(x * env * 0.6 + sp * env * 4)

KIT = {
 "whoosh": [whoosh(0.30, 300, 4800, 1.6, 0.55, 0), whoosh(0.24, 800, 7000, 1.2, 0.35, 1), whoosh(0.34, 400, 5200, 1.8, 0.5, 4)],
 "whooshL": [whoosh(0.55, 250, 4200, 1.8, 0.6, 2)],
 "paper": [paper(0.26, 0), paper(0.20, 2), paper(0.30, 1), paper(0.23, 3)],
 "pop": [pop(0), pop(1), pop(2)],
 "click": [click(2600, 0), click(1900, 1)],
 "tap": [click(2200, 2), click(2900, 3), click(1700, 4), click(2500, 5)],
 "shimmer": [shimmer(0.55, 0), shimmer(0.6, 1)],
 "shimmer_soft": [shimmer(0.7, 2)],
}
GAIN = {"whoosh": 0.20, "whooshL": 0.22, "paper": 0.22, "pop": 0.30, "click": 0.26, "tap": 0.24, "shimmer": 0.16, "shimmer_soft": 0.06}
LEAD = {"whoosh": 0.10, "whooshL": 0.25, "paper": 0.03}

def make_track(events, dur):
    out = np.zeros(int(dur * SR) + SR, np.float32); cnt = {}
    for t, k in sorted(events):
        c = cnt.get(k, 0); cnt[k] = c + 1
        p = KIT[k][c % len(KIT[k])] * GAIN[k]
        i = int(max(0, t - LEAD.get(k, 0)) * SR)
        if i < len(out): out[i:i + len(p)] += p[:len(out) - i]
    return out[:int(dur * SR)]
