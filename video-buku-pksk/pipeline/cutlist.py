#!/usr/bin/env python3
"""Jana pipeline/edl.json: setiap bahagian dipecah pada jeda (< -24 dB, > 0.14 s -> tinggal 0.08 s) dan DROP.
Guna: python3 pipeline/cutlist.py audio16k.wav"""
import sys, os, json, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edl import PARTS, DROP, FPS
a, sr = sf.read(sys.argv[1], dtype="float32")
db = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + 320] ** 2)) + 1e-9) for i in range(0, len(a) - 320, 160)])  # 10 ms
low = db < -24
gaps = []; s = None
for i, v in enumerate(low):
    if v and s is None: s = i
    if not v and s is not None:
        if (i - s) >= 14: gaps.append((s / 100 + 0.04, i / 100 - 0.04))
        s = None
rm = sorted(gaps + [(x, y) for x, y, _ in DROP])
q = lambda t: round(round(t * FPS) / FPS, 3)
pieces = []
for lab, A, B in PARTS:
    cur = A
    for x, y in rm:
        if y <= A or x >= B or x < A + 0.25: continue      # jangan usik awal bahagian ("Ibu" lembut)
        x, y = max(x, A), min(y, B)
        if q(x) - cur > 0.1: pieces.append([lab, q(cur), q(x)])
        cur = max(cur, q(y))
    if B - cur > 0.05: pieces.append([lab, q(cur), B])
json.dump(pieces, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edl.json"), "w"), indent=0)
cut = sum(B - A for _, A, B in PARTS) - sum(b - a for _, a, b in pieces)
print(len(pieces), "kepingan; dibuang", round(cut, 2), "s; jeda:", [(round(x, 2), round(y, 2)) for x, y in gaps])
