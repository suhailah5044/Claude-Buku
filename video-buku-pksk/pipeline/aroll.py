#!/usr/bin/env python3
"""assets/aroll.mp4 (dari footage yang dah dibersihkan oleh decap.py): potong & susun kepingan edl.json, speed 1.1x (pitch kekal), naik skala 576x1024 -> 1080x1920.
Tiada ubah warna/cahaya (footage dah diedit). Fade audio 10 ms di setiap potongan.
Guna: python3 pipeline/aroll.py /path/raw.mov"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edl import PIECES, SPEED, HOLD, BROLL
from variants import CFG, SUFFIX
src = sys.argv[1]
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f"assets/aroll{SUFFIX}.mp4")
fc, cat = [], ""
# pecah kepingan pada sempadan B-roll produk
SEGS = []
for lab, a, b in PIECES:
    if a < BROLL[1] < b and a >= 49.3: SEGS += [(lab, a, BROLL[1]), (lab, BROLL[1], b)]
    else: SEGS.append((lab, a, b))
CROP = (CFG["crop"] if CFG else "crop=368:654:104:370") + ",scale=576:1024:flags=lanczos"   # close-up produk (buku + tangan), tanpa muka
HOOK_CLEAN = {7.767: .1, 29.467: .2, 5.267: .133}   # saat sumber -> berapa lama crossfade TikTok asal di awal ayat
for i, (lab, a, b) in enumerate(SEGS):
    d = b - a
    if i == 0 and CFG and a in HOOK_CLEAN:   # varian: frame pertama hook dalam crossfade asal -> beku frame bersih (thumbnail)
        dl = HOOK_CLEAN[a]
        fc.append(f"[0:v]trim={a+dl:.3f}:{b},setpts=PTS-STARTPTS,tpad=start_mode=clone:start_duration={dl:.3f}[v{i}]")
    elif a == 0.0:   # 2 frame pertama footage = shot lain ("Set Combo PKSK") -> ganti dengan frame 0.067 (audio kekal)
        fc.append(f"[0:v]trim=0.0667:{b},setpts=PTS-STARTPTS,tpad=start_mode=clone:start_duration=0.0667[v{i}]")
    elif a < 49.06 < b:   # crossfade asal TikTok mula 49.1 -> beku frame bersih terakhir
        fc.append(f"[0:v]trim={a}:49.067,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={b-49.067:.3f}[v{i}]")
    elif 49.3 <= a < 49.5:      # hujung crossfade -> mula video pada 49.5
        fc.append(f"[0:v]trim=49.5:{b},setpts=PTS-STARTPTS,{CROP},tpad=start_mode=clone:start_duration={49.5-a:.3f}[v{i}]")
    else:
        cr = "," + CROP if (49.3 <= a < BROLL[1] - 1e-3) else ""
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS{cr}[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.010,afade=t=out:st={d-0.010:.3f}:d=0.010[a{i}]")
    cat += f"[v{i}][a{i}]"
fc.append(f"{cat}concat=n={len(SEGS)}:v=1:a=1[vc][ac]")
fc.append(f"[vc]setpts=PTS/{SPEED},fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,tpad=stop_mode=clone:stop_duration={HOLD}[v]")
fc.append(f"[ac]atempo={SPEED},apad=pad_dur={HOLD}[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-g", "15", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                "-shortest", "-movflags", "+faststart", out], check=True)
print("ok", out)
