#!/usr/bin/env python3
"""Padam subtitle lama yang terbakar dalam footage TikTok (teks putih + bayang gelap, band atas y~92-196 @576x1024).
Kamera statik sepanjang video (satu take), jadi:
 1. plate dinding = median bertopeng semua frame;
 2. setiap perkataan (komponen topeng): jika sekeliling padan plate -> ganti dari plate (dinding);
 3. jika di depan orang (tudung/muka bergerak) -> salin dari frame jiran terdekat yang tiada teks di situ
    (dijajar anjakan kecil), tepi dicampur lembut; jika tiada -> cv2.inpaint.
Guna: python3 pipeline/decap.py raw.mov clean.mp4"""
import sys, subprocess, numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
W, H = 576, 1024
Y0, Y1, X0 = 88, 200, 66
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
N = len(F)
B = F[:, Y0:Y1].copy()
Bi = B.astype(np.int16)
mn, mx = Bi.min(-1), Bi.max(-1)
CORE = (mn > 205) & (mx - mn < 40)
CORE[:, :, :X0] = False
K = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
masks = np.zeros(CORE.shape, np.uint8)
for i in range(N):
    m = cv2.morphologyEx(CORE[i].astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.isin(lab, [c for c in range(1, n) if st[c, 4] >= 6]).astype(np.uint8)
    d = cv2.dilate(keep, K(3))
    acc = d.copy()
    for s in (2, 4, 6):                       # bayang jatuh ke kanan-bawah
        sh = np.zeros_like(d); sh[s:, s:] = d[:-s, :-s]; acc |= sh
    masks[i] = acc
stack = B[::8].astype(np.float32); stack[masks[::8] > 0] = np.nan
plate = np.nanmedian(stack, axis=0); holes = np.isnan(plate).any(-1)
plate = np.nan_to_num(plate)
LOG = []
st = {"plate": 0, "jiran": 0, "inpaint": 0}
outB = B.copy()
for i in range(N):
    m = masks[i]
    if not m.any(): continue
    band = B[i].copy()
    n, lab = cv2.connectedComponents(cv2.dilate(m, K(2)))
    inp = np.zeros_like(m)
    for c in range(1, n):
        comp = (lab == c) & (m > 0)
        ring = cv2.dilate(comp.astype(np.uint8), K(4)).astype(bool) & ~cv2.dilate(m, K(1)).astype(bool)
        if not ring.any(): inp[comp] = 1; continue
        e = np.abs(band[ring].astype(np.float32) - plate[ring]).mean() if not holes[comp].any() else 99
        if e < 12:
            off = band[ring].astype(np.float32).mean(0) - plate[ring].mean(0)     # padan kecerahan (auto-exposure)
            band[comp] = np.clip(plate[comp] + off, 0, 255).astype(np.uint8); st["plate"] += 1; continue
        # frame jiran
        ys, xs = np.where(comp); y0, y1, x0, x1 = max(ys.min() - 6, 0), min(ys.max() + 7, band.shape[0]), max(xs.min() - 6, 0), min(xs.max() + 7, W)
        best = None
        for dj in sorted(range(-15, 16), key=abs):
            j = i + dj
            if dj == 0 or j < 0 or j >= N or masks[j][y0:y1, x0:x1].any(): continue
            for dy in range(-3, 4):
                for dx in range(-3, 4):
                    ya, yb, xa, xb = y0 + dy, y1 + dy, x0 + dx, x1 + dx
                    if ya < 0 or xa < 0 or yb > band.shape[0] or xb > W: continue
                    pj = B[j][ya:yb, xa:xb].astype(np.float32); pi = band[y0:y1, x0:x1].astype(np.float32)
                    r = ring[y0:y1, x0:x1]
                    if not r.any(): continue
                    err = np.abs(pj[r] - pi[r]).mean() + abs(dj) * 0.15
                    if best is None or err < best[0]: best = (err, j, dy, dx)
            if best and best[0] < 6: break
        if best and best[0] < 14:
            _, j, dy, dx = best
            src_p = B[j][y0 + dy:y1 + dy, x0 + dx:x1 + dx].astype(np.float32)
            a = cv2.GaussianBlur(comp[y0:y1, x0:x1].astype(np.float32), (5, 5), 1.2)
            a = np.maximum(a, comp[y0:y1, x0:x1])[..., None]
            band[y0:y1, x0:x1] = (src_p * a + band[y0:y1, x0:x1] * (1 - a)).astype(np.uint8); st["jiran"] += 1
        else:
            inp[comp] = 1; st["inpaint"] += 1; LOG.append((round(i / 30, 2), int(xs.min()), int(xs.max()), int(ys.min() + Y0), int(ys.max() + Y0)))
    if inp.any(): band = cv2.inpaint(band, inp, 4, cv2.INPAINT_TELEA)
    outB[i] = band
print(st)
import json; json.dump(LOG, open(out + ".inpaint.json", "w"))
O = F.copy(); O[:, Y0:Y1] = outB
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                      "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "10", "-preset", "medium", "-pix_fmt", "yuv420p",
                      "-c:a", "copy", out], stdin=subprocess.PIPE)
p.stdin.write(O.tobytes()); p.stdin.close(); p.wait(); print("ok", out)
