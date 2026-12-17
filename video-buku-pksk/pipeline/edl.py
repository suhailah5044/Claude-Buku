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
PIECES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edl.json"))) if os.path.exists(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "edl.json")) else []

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
