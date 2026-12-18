# Set Akuarium Lengkap — 5 video Shopee Video

Sumber: `Aquarium.mp4` (Google Drive, footage pembekal) — 21 s, 720×1280, timelapse set up akuarium, **tiada suara**.
Output: 9:16, 1080×1920, 30 fps, 14–19 s. Audio asal dibuang → **SFX sahaja** (muzik boleh tambah dalam Shopee).
Gaya Kuning kecil (kotak gelap + border kuning mustard). Warna footage asal tak diubah (scale lanczos sahaja).

**Produk: Kabinet Akuarium** (Solid Wood Aquarium Cabinet, Heavy Duty Fish Tank Stand, Storage, Tempered Glass).
Font lain setiap video (`FONTS` dalam `pipeline/build.py`, semua font terbina HyperFrames).

| Video | Konsep | Font (hook / caption) | Hook | Penutup |
| --- | --- | --- | --- | --- |
| v01 | Before→After + 4 sebab | League Gothic / Montserrat | TANGKI BESAR? KABINET NI TAHAN | JOM UPGRADE KABINET! |
| v02 | Timer 00:00→00:15, main 1× | Archivo Black / Poppins | 15 SAAT TENGOK DIA TAHAN | NAK KABINET MACAM NI? |
| v03 | Rewind | Playfair Display italik / Outfit | KABINET AKUARIUM YANG NAMPAK MEWAH | JOM DAPATKAN KABINET NI! |
| v04 | Detail + "Kenapa kabinet ni?" | Oswald / Nunito | KABINET KAYU SOLID UNTUK AKUARIUM | JOM UPGRADE SEKARANG! |
| v05 | Split kiri/kanan sebelum/selepas | Poppins / Oswald | KOSONG ATAU PENUH, TETAP KUKUH | HEAVY DUTY, JOM GRAB! |

## Pipeline
```bash
SRC=/path/Aquarium.mp4 python3 pipeline/build.py [vNN ...]   # assets/ (klip & still) + videos/vNN/
cd videos/vNN && npx --yes hyperframes@0.9.6 render --quality delivery -o r.mp4
python3 pipeline/mux.py r.mp4 vNN final/Set_Akuarium_vNN.mp4  # SFX (pipeline/sfx.py) + H.264
```
