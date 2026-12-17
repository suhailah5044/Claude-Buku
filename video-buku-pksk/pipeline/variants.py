"""4 video tambahan (v2-v5) dari footage yang sama. Pilih dengan env PKSK_V=2..5 (tiada = video utama).
Setiap varian berbeza KESELURUHAN: hook (ayat pembuka lain), susunan ayat, panjang, tulisan dinding belakang kepala,
teks overlay, animasi masuk, SFX, crop b-roll produk.
Gaya editing lain setiap video (pipeline/styles.py): v2 kuning, v3 kaca, v4 reel, v5 algebra.
Muzik latar footage asal dibuang (Demucs vocals). Permintaan pengguna: "xbk dua 3 line, just overlay je" -> overlay SATU baris sahaja, tiada subtitle.
Semua suara asal pengguna. Tiada rujukan tarikh (bulan 8 / pendaftaran) - video untuk persediaan 2027."""
import os

# Ayat dalam footage sumber (saat sumber, sempadan dalam senyap)
SENT = {
    "S1": (5.267, 7.767),    # PKSK pula bukan setakat BM, BI, Math dan Sains tau
    "S2": (7.767, 14.433),   # Ibu ayah tak tahu nak mula dengan apa ... Ledakan Booster PKSK, khas untuk anak-anak Tahun 6
    "S3": (14.767, 22.000),  # Kalau ibu ayah tak nak pening ... set combo ... semuanya lengkap
    "S4": (22.367, 25.400),  # Kita start dulu dengan buku Ledakan Booster ni untuk latihan akademik
    "S5": (25.400, 29.467),  # Lepas tu kita juga ada buku EQ, SQ untuk psikometrik
    "S6": (29.467, 36.400),  # Kita juga ada buku Karangan Artikulasi, lebih kurang 80 jenis karangan ... membantu anak-anak
    "S7": (36.400, 42.133),  # Lepas tu kita juga ada 30 Tip Cemerlang Matematik ... teknik menjawab
    "S8": (42.133, 46.033),  # Dalam set combo ni ada juga ujian setara untuk bahagian A, B dan juga C
    "SI": (46.767, 49.400),  # Selalunya anak-anak kita mesti blank kalau dapat soalan Pengetahuan Am
    "SC1": (49.367, 55.567), # Ibu ayah nak dapatkan set lengkap ... memang berbaloi  (b-roll produk)
    "SC2": (59.033, 60.533), # Mula daripada sekarang tau ibu ayah
}

# overlay: (indeks perkataan words_src, teks SATU baris, animasi, sfx|None)
V = {
 "2": dict(
    style="kuning",
    order=["S2", "S1", "S4", "S5", "S6", "S7", "S8", "SI", "SC1", "SC2"],
    hook="*Tahun 6* nak mula dengan apa?", hook_word=None,
    wall=("PERSEDIAAN PKSK TAHUN 6", "BOOSTER"), end_wall="2027",
    crop="crop=368:654:104:370",
    ov=[(59, "*Ledakan Booster* PKSK", "drop", "whoosh"),
        (34, "Bukan setakat *BM · BI · Math · Sains*", "pop", None),
        (106, "*Nota* & *Latihan*", "slideL", None),
        (116, "Kecerdasan Insaniah · Keperibadian", "zoom", "pop"),
        (124, "*Artikulasi* Penulisan", "flip", None),
        (151, "*30 Tip* Cemerlang Matematik", "slideR", None),
        (170, "Contoh Soalan + Penerangan Jawapan", "pop", "tap"),
        (1, "*Pengetahuan Am* pun ada!", "drop", None),
        (184, "Set Combo PKSK lengkap", "zoom", "air"),
        (214, "Target *MRSM · SBP · SMKA*", "rise", "whoosh")]),
 "3": dict(
    style="kaca",
    order=["S3", "SI", "S1", "S4", "S5", "S6", "S8", "SC1", "SC2"],
    hook="Tak nak pening? Ambil Set Combo!", hook_word=None,
    wall=("SET LENGKAP PKSK", "COMBO"), end_wall="PKSK",
    crop="crop=340:604:122:400",
    ov=[(96, "Semua subjek dalam satu set", "pop", "pop"),
        (5, "Pengetahuan Am", "zoom", None),
        (38, "BM · BI · Math · Sains", "slideR", None),
        (104, "Latihan Akademik", "drop", "whoosh"),
        (116, "Kecerdasan Insaniah", "flip", None),
        (124, "± 80 Jenis Karangan", "slideL", None),
        (170, "Ujian Setara A · B · C", "pop", "tap"),
        (183, "Nota · Latihan · Contoh Soalan", "rise", None),
        (214, "Khusus calon PKSK Tahun 6", "zoom", "air")]),
 "4": dict(
    style="reel",
    order=["S6", "S1", "S2", "S5", "S7", "S8", "SC1", "SC2"],
    hook="*80 jenis* karangan PKSK!", hook_word=None,
    wall=("JENIS KARANGAN", "80"), end_wall="2027",
    crop="crop=360:640:120:384",
    ov=[(125, "*Artikulasi* Penulisan", "slideL", "pop"),
        (38, "Bukan setakat BM · BI · Math · Sains", "rise", None),
        (59, "Mula dengan Ledakan Booster", "drop", "whoosh"),
        (116, "*EQ · SQ* · Psikometrik", "zoom", None),
        (151, "*30 Tip* Cemerlang Matematik", "flip", "tap"),
        (170, "Ujian Setara Bahagian A · B · C", "rise", None),
        (183, "Ada Penerangan Jawapan", "pop", None),
        (214, "Target *MRSM · SBP · SMKA*", "slideR", "air")]),
 "5": dict(
    style="algebra",
    order=["S1", "S7", "SI", "S8", "S3", "S5", "SC1", "SC2"],
    hook="PKSK bukan setakat *4 subjek!*", hook_word=None,
    wall=("PERSEDIAAN AWAL PKSK", "TAHUN 6"), end_wall="PKSK",
    crop="crop=356:633:112:385",
    ov=[(151, "*30 Tip* Cemerlang Matematik", "drop", "whoosh"),
        (5, "*Pengetahuan Am*", "pop", None),
        (170, "Ujian Setara A · B · C", "slideL", None),
        (82, "Set *Combo* PKSK", "zoom", "pop"),
        (96, "Tak perlu beli satu-satu", "rise", None),
        (116, "Kecerdasan Insaniah · Keperibadian", "flip", "tap"),
        (183, "Nota & Latihan · Contoh Soalan", "slideR", None),
        (214, "Persediaan awal *2027*", "pop", "air")]),
}

CUR = os.environ.get("PKSK_V")
CFG = V.get(CUR) if CUR else None
SUFFIX = f"_v{CUR}" if CFG else ""

def parts():
    return [(k, *SENT[k]) for k in CFG["order"]]
