"""EDL: segmen sumber (saat, pada footage asal raw.mov) -> susunan output. Speed 1.1x.
Potongan pada grid frame 30 fps, hanya pada jeda/sempadan perkataan."""
FPS = 30
SPEED = 1.1
# (mula, tamat, label)
SEGS = [
    (46.767, 49.400, "intro"),   # "Selalunya anak-anak kita mesti blank kalau dapat soalan pengetahuan am."
    (0.000, 46.033, "main"),     # hook "Ibu ayah jangan tunggu bulan 8..." -> "...bahagian A, B dan juga C"
    (49.367, 60.533, "cta"),     # "Ibu ayah nak dapatkan set lengkap..." -> "Mula daripada sekarang tau ibu ayah."
]                                # 60.5-63.7 DIBUANG: "dah penghujung bulan enam, pejam celik nak masuk..." (video lama)
HOLD = 1.3                       # freeze frame terakhir (senyap) supaya caption penutup cukup 3 s

def out_t(src, seg=None):
    """Saat sumber -> saat output (selepas speed 1.1x)."""
    acc = 0.0
    for i, (a, b, lab) in enumerate(SEGS):
        if (seg is None or seg == lab) and a - 1e-6 <= src <= b + 1e-6:
            return round(acc + (src - a) / SPEED, 3)
        acc += (b - a) / SPEED
    raise ValueError(src)

def total():
    return round(sum(b - a for a, b, _ in SEGS) / SPEED + HOLD, 3)
