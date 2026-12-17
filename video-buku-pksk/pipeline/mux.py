#!/usr/bin/env python3
"""Audio akhir: suara A-roll diproses (intro +3.5 dB paling kuat di depan, highpass, compressor,
loudnorm 2-pass -11 LUFS TP -1.5) + SFX lembut (pipeline/sfx.json) -> ganti audio render HyperFrames.
Guna: python3 pipeline/mux.py render.mp4 out.mp4"""
import sys, os, json, subprocess, tempfile, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sfx import make_track, SR
from edl import out_t, out_src, PARTS
from variants import CFG, SUFFIX
src, out = sys.argv[1], sys.argv[2]
AR = os.path.join(os.path.dirname(HERE), f"assets/aroll{SUFFIX}.mp4")
INTRO = out_t(PARTS[0][2], PARTS[0][0]) if CFG else out_t(49.40, "intro")   # ayat hook paling kuat
pre = (f"volume='if(lt(t,{INTRO}),1.5,1)':eval=frame,highpass=f=75,"
       "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2")
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", AR, "-vn", "-af", pre + ",loudnorm=I=-11:TP=-1.5:LRA=11:print_format=json",
                    "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ln = (f"loudnorm=I=-11:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", AR, "-vn", "-af", pre + "," + ln, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
voice = np.frombuffer(raw, np.float32).copy()
vdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                            capture_output=True, text=True).stdout)
mix = np.zeros(int(vdur * SR), np.float32); n = min(len(voice), len(mix)); mix[:n] = voice[:n]
mix += make_track(json.load(open(os.path.join(HERE, f"sfx{SUFFIX}.json"))), vdur)[:len(mix)]
tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
w = wave.open(tmp, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", tmp, "-map", "0:v:0", "-map", "1:a:0",
                "-af", "alimiter=limit=0.89:level=false", "-c:v", "libx264", "-crf", "19", "-preset", "slow", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-shortest", "-movflags", "+faststart", out], check=True)
os.unlink(tmp); print("ok", out, round(os.path.getsize(out) / 1048576, 1), "MB")
