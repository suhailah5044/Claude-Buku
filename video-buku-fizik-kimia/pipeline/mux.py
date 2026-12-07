#!/usr/bin/env python3
"""Audio akhir: suara anak 0-4.97 s (fade, loudnorm -11 LUFS) + SFX (sfx.json). Tiada muzik.
Guna: python3 pipeline/mux.py <render.mp4> <raw_footage.mov> <out.mp4>"""
import sys, subprocess, os, json, wave, tempfile, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from sfx import make_track, SR
src, raw, out = sys.argv[1:4]
VEND = 4.97
vdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
af = f"atrim=0:{VEND},afade=t=in:d=0.01,afade=t=out:st={VEND-0.12}:d=0.12,highpass=f=75"
r = subprocess.run(["ffmpeg", "-i", raw, "-af", af + ",loudnorm=I=-11:TP=-1.5:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r).group(0))
ln = (f"loudnorm=I=-11:TP=-1.5:LRA=7:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", raw, "-af", af + "," + ln, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
voice = np.frombuffer(pcm, np.float32)
mix = np.zeros(int(vdur * SR), np.float32); n = min(len(voice), len(mix)); mix[:n] = voice[:n]
SFXJ = sys.argv[4] if len(sys.argv) > 4 else f"{PROJ}/sfx.json"
mix += make_track(json.load(open(SFXJ)), vdur)[:len(mix)]
tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
w = wave.open(tmp, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", tmp, "-map", "0:v:0", "-map", "1:a:0", "-af", "alimiter=limit=0.89:level=false",
                "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-color_trc", "bt709", "-color_primaries", "bt709", "-colorspace", "bt709",
                "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-shortest", "-movflags", "+faststart", out], check=True)
os.unlink(tmp)
print("ok", out, f"{os.path.getsize(out)/1048576:.1f} MB")
