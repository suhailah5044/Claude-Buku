"""EDL: bahagian sumber -> kepingan (jeda > 0.14 s dipendekkan ke ~0.08 s, filler/ulangan dibuang).
Speed 1.1x. Potongan pada grid frame 30 fps. Kepingan dijana oleh pipeline/cutlist.py -> edl.json."""
import json, os
FPS = 30
SPEED = 1.1
HOLD = 1.3
PARTS = [  # (label, mula, tamat)
    ("intro", 46.767, 49.400),   # "Selalunya anak-anak kita mesti blank kalau dapat soalan pengetahuan am."
    ("main", 5.267, 46.033),     # "PKSK pula bukan setakat..." -> "...bahagian A, B dan juga C"
                                 # (0–5.27 "jangan tunggu bulan 8 / pendaftaran buka nanti" DIBUANG: rujukan tarikh 2026)
    ("cta", 49.367, 60.533),     # "Ibu ayah nak dapatkan set lengkap..." -> "Mula daripada sekarang tau ibu ayah."
]
DROP = [(14.43, 14.77, "So"), (17.68, 18.00, "terus (ulang)"), (21.98, 22.37, "Okey,"),
        (55.57, 59.02, "sangat-sangat lengkap... beli satu-satu (ulang; subtitle lama atas mata)")]
BROLL = (49.367, 55.6)   # close-up: subtitle lama atas mata -> potong ke close-up produk (buku + tangan)
HERE = os.path.dirname(os.path.abspath(__file__))
from variants import CFG, SUFFIX, parts as _vparts
if CFG: PARTS = _vparts()          # varian v2-v5: susunan ayat sendiri (label = S1..SC2)
EDLF = os.path.join(HERE, f"edl{SUFFIX}.json")
PIECES = json.load(open(EDLF)) if os.path.exists(EDLF) else []

def out_src(src):
    """Saat sumber -> saat output, cari bahagian yang mengandungi src (None jika ayat itu tiada dalam video ni)."""
    for lab, a, b in PARTS:
        if a - 1e-3 <= src <= b + 1e-3: return out_t(src, lab)
    return None

def out_t(src, part):
    """Saat sumber (dalam bahagian `part`) -> saat output. Masa dalam jeda yang dibuang -> titik potong."""
    acc = 0.0
    for lab, a, b in PIECES:
        if lab == part:
            if src < a - 1e-6: return round(acc, 3)
            if src <= b + 1e-6: return round(acc + (src - a) / SPEED, 3)
        acc += (b - a) / SPEED
    if any(l == part for l, *_ in PIECES): 
        # selepas kepingan terakhir bahagian ini
        acc = 0.0
        last = None
        for lab, a, b in PIECES:
            acc += (b - a) / SPEED
            if lab == part: last = acc
        return round(last, 3)
    raise ValueError((src, part))

def total():
    return round(sum(b - a for _, a, b in PIECES) / SPEED + HOLD, 3)
