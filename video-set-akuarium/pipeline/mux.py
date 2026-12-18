#!/usr/bin/env python3
"""Audio akhir: SFX sahaja (tiada suara/muzik - pengguna tambah muzik dalam Shopee jika mahu).
Guna: python3 pipeline/mux.py <render.mp4> <vid> <out.mp4>"""
import sys, subprocess, os, json, wave, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from sfx import make_track, SR
src, vid, out = sys.argv[1:4]
vdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                            capture_output=True, text=True).stdout)
mix = make_track(json.load(open(f"{PROJ}/videos/{vid}/sfx.json")), vdur)
mix = mix / (np.abs(mix).max() + 1e-9) * 0.7          # puncak ~ -3 dBFS
tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
w = wave.open(tmp, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", tmp, "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-shortest", "-movflags", "+faststart", out], check=True)
os.unlink(tmp); print("ok", out, round(os.path.getsize(out) / 1e6, 1), "MB")
