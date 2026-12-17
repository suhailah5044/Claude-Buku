#!/usr/bin/env python3
"""SFX sintetik lembut (tiada nada 'ting'), berbeza-beza setiap kali, guna pada ~1/3 overlay sahaja.
whoosh: angin halus | pop: tap gelembung lembut | air: desir panjang ringan | tap: klik kertas halus."""
import numpy as np
SR = 48000

def _lp(x, fc):
    fc = np.broadcast_to(fc, x.shape); a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x); z = 0.0
    for i in range(len(x)):
        z = (1 - a[i]) * x[i] + a[i] * z; y[i] = z
    return y

def _norm(x): return (x / (np.abs(x).max() + 1e-9)).astype(np.float32)

def whoosh(seed=0, d=0.42):
    rng = np.random.default_rng(23 + seed); t = np.arange(int(d * SR)) / SR; u = t / d
    n = rng.standard_normal(len(t)); fc = 400 + 4200 * np.sin(np.pi * u) ** 1.6
    return _norm((_lp(n, fc) - _lp(n, 220)) * np.sin(np.pi * u) ** 2.4)

def pop(seed=0):
    rng = np.random.default_rng(11 + seed); t = np.arange(int(0.10 * SR)) / SR
    n = rng.standard_normal(len(t)); band = _lp(n, 2600) - _lp(n, 700)
    burst = band * (1 - np.exp(-t / 0.001)) * np.exp(-t / 0.012)
    body = np.sin(2 * np.pi * 95 * t) * (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.03) * 0.7
    return _norm(burst / (np.abs(burst).max() + 1e-9) + body)

def air(seed=0):
    rng = np.random.default_rng(31 + seed); d = 0.75; t = np.arange(int(d * SR)) / SR; u = t / d
    n = rng.standard_normal(len(t)); x = _lp(n, 7000) - _lp(n, 1800)
    return _norm(x * np.sin(np.pi * u ** 0.6) ** 2)

def tap(seed=0):
    rng = np.random.default_rng(41 + seed); t = np.arange(int(0.06 * SR)) / SR
    n = rng.standard_normal(len(t)); x = (_lp(n, 4500) - _lp(n, 1200)) * np.exp(-t / 0.006)
    x2 = np.zeros_like(x); k = int(0.018 * SR); x2[k:] = x[:-k] * 0.45   # dua lapis = 'selak kertas' halus
    return _norm(x + x2)

def toing(var=0):
    """'Bubble pop' bernada - pengguna suka untuk Gaya Kuning (bunyi pada setiap kotak)."""
    k = [1.0, 1.12, 0.93][var % 3]
    t = np.arange(int(0.13 * SR)) / SR
    f = (320 + 980 * np.exp(-t / 0.016)) * k
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 - np.exp(-t / 0.0012)) * np.exp(-t / 0.032)
    thump = np.sin(2 * np.pi * 140 * k * t) * np.exp(-t / 0.022) * 0.35
    rng = np.random.default_rng(7 + var)
    click = np.diff(np.concatenate([[0], rng.standard_normal(len(t))])) * np.exp(-t / 0.0018) * 0.10
    return _norm(body + thump + click)

def boom(seed=0):
    """Hentakan rendah lembut untuk hook (bukan muzik, bukan 'ting')."""
    t = np.arange(int(0.45 * SR)) / SR
    f = 48 + 70 * np.exp(-t / 0.05)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.16)
    rng = np.random.default_rng(5 + seed); n = rng.standard_normal(len(t))
    hit = (_lp(n, 1800) - _lp(n, 300)) * np.exp(-t / 0.02) * 0.5
    return _norm(body + hit)

KIT = {"boom": [boom(0)], "toing": [toing(i) for i in range(3)], "whoosh": [whoosh(0), whoosh(1, .36)], "pop": [pop(0), pop(1)], "air": [air(0)], "tap": [tap(0)]}
GAIN = {"boom": 0.42, "toing": 0.26, "whoosh": 0.13, "pop": 0.22, "air": 0.07, "tap": 0.18}
LEAD = {"whoosh": 0.12, "air": 0.15}

def make_track(events, dur):
    out = np.zeros(int(dur * SR) + SR, np.float32); cnt = {}
    for t, k in sorted(events):
        c = cnt.get(k, 0); cnt[k] = c + 1
        p = KIT[k][c % len(KIT[k])] * GAIN[k]
        i = int(max(0, t - LEAD.get(k, 0)) * SR)
        out[i:i + len(p)] += p[:len(out) - i]
    return out[:int(dur * SR)]
