# Set Akuarium Lengkap — 5 video Shopee Video

Sumber: `Aquarium.mp4` (Google Drive, footage pembekal) — 21 s, 720×1280, timelapse set up akuarium, **tiada suara**.
Output: 9:16, 1080×1920, 30 fps, 14–19 s. Audio asal dibuang → **SFX sahaja** (muzik boleh tambah dalam Shopee).
Gaya Kuning kecil (kotak gelap + border kuning mustard). Warna footage asal tak diubah (scale lanczos sahaja).

| Video | Konsep | Hook | Penutup |
| --- | --- | --- | --- |
| v01 | Before→After + langkah 1–4 | DARI KOSONG JADI MACAM NI | JOM SET UP SENDIRI! |
| v02 | Timer 00:00→00:15, main 1× | 15 SAAT SET UP PENUH | NAK SET MACAM NI? |
| v03 | Rewind dari hasil ke mula | NAK RUMAH NAMPAK MEWAH? | JOM DAPATKAN SET NI! |
| v04 | Detail + senarai isi set (Tangki/Pasir/Hiasan/Lampu) | TERUS CANTIK MACAM KEDAI | JOM UPGRADE RUMAH! |
| v05 | Split sebelum/selepas | BEZA DIA NAMPAK TAK? | SET LENGKAP, JOM GRAB! |

## Pipeline
```bash
SRC=/path/Aquarium.mp4 python3 pipeline/build.py [vNN ...]   # assets/ (klip & still) + videos/vNN/
cd videos/vNN && npx --yes hyperframes@0.9.6 render --quality delivery -o r.mp4
python3 pipeline/mux.py r.mp4 vNN final/Set_Akuarium_vNN.mp4  # SFX (pipeline/sfx.py) + H.264
```
