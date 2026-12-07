#!/usr/bin/env python3
"""SFX buku & menulis (sintetik, deterministik) - pengguna: "bunyi berkaitan dengan buku, macam menulis", tukar-tukar.
  pageturn  : selak satu muka surat (angin kertas + kerutan + tepuk halus)
  riffle    : selak laju banyak muka surat (thumb flip)
  scribble  : pensel menconteng atas kertas (overlay teks)
  tick      : pen tanda ✓ (2 calit pendek) - baris senarai / label kecil
  underline : pen tarik garis bawah
  slide     : buku digeser atas meja
  thud      : buku diletak atas meja (lembut)
Setiap jenis ada beberapa variasi; make_track() pusing variasi -> tak sama setiap kali. Tiada muzik."""
import numpy as np
SR = 48000
RNG = np.random.default_rng

def _lp(x, fc):
    fc = np.broadcast_to(np.asarray(fc, dtype=float), x.shape); a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x); z = 0.0
    for i in range(len(x)):
        z = (1 - a[i]) * x[i] + a[i] * z; y[i] = z
    return y
def _bp(x, lo, hi):
    h = _lp(_lp(x, hi), hi)          # 2-pole: jalur lebih tajam (kurang desis)
    return h - _lp(_lp(h, lo), lo)
def _n(x): return (x / (np.abs(x).max() + 1e-9)).astype(np.float32)
def _t(d): return np.arange(int(d * SR)) / SR

def crinkle(n, density, rng, lo=2500, hi=9000):
    """bintik-bintik kerutan kertas: impuls rawak (density = kebarangkalian sesampel, boleh array)."""
    imp = (rng.random(n) < density) * rng.standard_normal(n) * (0.4 + rng.random(n))
    return _bp(imp, lo, hi)

def pageturn(seed=0, dur=0.42):
    rng = RNG(500 + seed); t = _t(dur); u = t / dur; n = len(t)
    peak = 0.45 + 0.15 * rng.random()
    env = np.where(u < peak, (u / peak) ** 1.8, ((1 - u) / (1 - peak)) ** 1.4)
    air = _bp(rng.standard_normal(n), 180, 900 + 2600 * env) * env            # angin kertas (sapuan)
    cr = crinkle(n, 0.010 * env ** 1.2 + 0.0006, rng, 1800, 6500) * 1.6                     # kerutan kertas
    slap_t = t - dur * (0.80 + 0.08 * rng.random())                             # tepuk muka surat jatuh
    slap = np.where(slap_t > 0, np.exp(-np.maximum(slap_t, 0) / 0.012), 0) * _bp(rng.standard_normal(n), 300, 3500)
    return _n(air * 1.0 + cr * env + slap * 0.9)

def riffle(seed=0, dur=1.0, rate=22):
    rng = RNG(600 + seed); t = _t(dur); u = t / dur; n = len(t)
    out = _bp(rng.standard_normal(n), 300, 2500) * np.sin(np.pi * u) ** 1.5 * 0.35   # angin berterusan
    k = 0.0
    while k < dur - 0.04:
        i = int(k * SR); L = int(0.03 * SR)
        tt = np.arange(L) / SR
        tick = _bp(rng.standard_normal(L), 900, 6500) * np.exp(-tt / (0.004 + 0.003 * rng.random()))
        a = np.sin(np.pi * k / dur) ** 0.7 * (0.6 + 0.4 * rng.random())
        out[i:i + L] += tick[:len(out) - i] * a
        k += (1 / rate) * (0.7 + 0.6 * rng.random())
    return _n(out)

def scribble(seed=0, dur=0.55, strokes=None):
    """pensel atas kertas: geseran kasar 1.5-7 kHz, dimodulasi ikut calitan (5-9 Hz) + butiran grafit."""
    rng = RNG(700 + seed); t = _t(dur); u = t / dur; n = len(t)
    f = strokes or (5.5 + 3 * rng.random())
    ph = 2 * np.pi * np.cumsum(f * (0.85 + 0.3 * np.sin(2 * np.pi * 1.3 * t + seed))) / SR
    stroke = np.clip(np.sin(ph), 0, None) ** 0.7                                  # tekan-angkat pensel
    grit = 0.55 + 0.45 * np.abs(_lp(rng.standard_normal(n), 220)) * 6            # butiran grafit
    hiss = _bp(rng.standard_normal(n), 1500 + 400 * rng.random(), 6500)
    fade = np.minimum(1, u / 0.06) * np.minimum(1, (1 - u) / 0.12)
    return _n(hiss * stroke * np.clip(grit, 0, 2) * fade)

def _stroke(dur, f_lo, f_hi, rng, shape=1.0):
    t = _t(dur); u = t / dur; n = len(t)
    env = np.sin(np.pi * u ** shape) ** 1.2
    grit = 0.6 + 0.4 * np.abs(_lp(rng.standard_normal(n), 300)) * 6
    return _bp(rng.standard_normal(n), f_lo, f_hi) * env * np.clip(grit, 0, 2)

def tick(seed=0):
    """pen tanda ✓: calit pendek ke bawah, jeda kecil, calit panjang ke atas."""
    rng = RNG(800 + seed)
    a = _stroke(0.05 + 0.02 * rng.random(), 1800, 7000, rng, 0.8)
    gap = np.zeros(int((0.012 + 0.01 * rng.random()) * SR))
    b = _stroke(0.12 + 0.05 * rng.random(), 2200 + 300 * (seed % 3), 8000, rng, 1.3)
    return _n(np.concatenate([a * 0.8, gap, b]))

def underline(seed=0):
    rng = RNG(900 + seed)
    return _n(_stroke(0.32 + 0.06 * rng.random(), 1600, 7000, rng, 1.0))

def slide(seed=0, dur=0.45):
    """buku digeser atas meja marmar: geseran rendah-tengah, licin."""
    rng = RNG(1000 + seed); t = _t(dur); u = t / dur; n = len(t)
    env = np.sin(np.pi * u) ** 1.6
    x = _bp(rng.standard_normal(n), 120, 1400 + 900 * env) * env
    return _n(x + crinkle(n, 0.002 * env, rng, 800, 4000) * 0.6)

def thud(seed=0):
    rng = RNG(1100 + seed); t = _t(0.22); n = len(t)
    body = np.sin(2 * np.pi * (78 + 10 * seed) * t) * np.exp(-t / 0.045)
    knock = _lp(rng.standard_normal(n), 900) * np.exp(-t / 0.018) * 2.2
    paper = _bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.01) * 0.5
    return _n(body + knock + paper)

KIT = {
 "pageturn": [pageturn(i, 0.38 + 0.05 * (i % 3)) for i in range(5)],
 "riffle": [riffle(0, 1.0, 22), riffle(1, 0.8, 26)],
 "scribble": [scribble(0, 0.55), scribble(1, 0.48), scribble(2, 0.6)],
 "scribble_soft": [scribble(3, 0.7)],
 "tick": [tick(i) for i in range(5)],
 "underline": [underline(0), underline(1)],
 "slide": [slide(0), slide(1, 0.38), slide(2, 0.5)],
 "thud": [thud(0), thud(1)],
}
GAIN = {"pageturn": 0.34, "riffle": 0.26, "scribble": 0.26, "scribble_soft": 0.07, "tick": 0.30, "underline": 0.26,
        "slide": 0.22, "thud": 0.40}
LEAD = {"pageturn": 0.12, "riffle": 0.05, "slide": 0.15}

def make_track(events, dur):
    out = np.zeros(int(dur * SR) + SR, np.float32); cnt = {}
    for t, k in sorted(events):
        c = cnt.get(k, 0); cnt[k] = c + 1
        p = KIT[k][c % len(KIT[k])] * GAIN[k]
        i = int(max(0, t - LEAD.get(k, 0)) * SR)
        if i < len(out): out[i:i + len(p)] += p[:len(out) - i]
    return out[:int(dur * SR)]

if __name__ == "__main__":   # demo: semua bunyi berturut-turut -> sfx_demo.wav
    import wave, sys
    gap = np.zeros(SR // 3, np.float32)
    x = np.concatenate([np.concatenate([p * GAIN[k] * 2.2, gap]) for k in KIT for p in KIT[k]])
    w = wave.open(sys.argv[1] if len(sys.argv) > 1 else "sfx_demo.wav", "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
