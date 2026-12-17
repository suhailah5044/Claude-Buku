# Buku PKSK (Set Combo Tahun 6) — persediaan PKSK 2027 (v2)

Footage: video TikTok lama pengguna (576×1024, dah ada subtitle & logo terbakar). Projek HyperFrames. Hasil: 48 s.

- **Subtitle lama dibuang** (`pipeline/decap.py`): kamera statik → plate dinding median; perkataan atas orang → salin
  dari frame jiran / inpaint. Close-up 0:49–0:55 sumber (subtitle lama atas mata) → **close-up produk** (crop buku + tangan).
- **Subtitle baru** (Poppins 600, putih, band atas) dari transkrip yang dibetulkan; disorok semasa logo (tak double).
- **Jeda & gagap dibuang** (`pipeline/cutlist.py`): jeda > 0.14 s → 0.08 s; "So", "terus" ulang, "Okey,", dan
  "sangat-sangat lengkap… beli satu-satu" (ulang) dibuang. Jump cut → punch-in 1.00/1.05 bergilir.
- **Hook:** "Anak Tahun 6 nak masuk MRSM · SMKA · SBP? · Persediaan awal PKSK 2027" atas shot 0:47 sumber (crossfade asal TikTok 49.1–49.5 dielak: beku frame bersih).
- **Overlay point** (fakta dari pengguna): Bukan setakat BM·BI·Math·Sains / Ledakan Booster PKSK — khusus calon PKSK Tahun 6 /
  Set Combo PKSK / Pelbagai subjek satu buku (8 ✓) / Kecerdasan Insaniah / Karangan Artikulasi / 30 Tip Cemerlang /
  Ujian Setara A·B·C / Nota & Latihan · Contoh Soalan · Penerangan Jawapan / Khusus calon PKSK · Target MRSM·SBP·SMKA.
- **Logo MRSM/SMKA/SBP** sebenar ganti logo lama (plate dinding dari sumber 4.1 s).
- Teks putih sahaja, tiada kotak, Montserrat 700 + Poppins (bukan font berlengkar). SFX lembut 7/12 overlay. Tiada muzik.
  Speed 1.1x. Audio -11 LUFS, intro +2 dB.

## Pipeline
```bash
python3 pipeline/decap.py raw.mov clean.mp4           # padam subtitle lama
python3 pipeline/cutlist.py audio16k.wav               # pipeline/edl.json (jeda/filler)
python3 pipeline/aroll.py clean.mp4                     # assets/aroll.mp4
python3 pipeline/build.py                               # index.html + compositions/gfx.html + sfx.json
npx hyperframes check && npx hyperframes render --quality delivery -o hf.mp4
python3 pipeline/mux.py hf.mp4 final/pksk-2027.mp4
```
`pipeline/words_src.json` = perkataan (masa sumber) untuk subtitle. Storyboard / transkrip / pilihan font dalam `storyboard/`.

## Gaya C — tulisan besar belakang kepala (pengguna pilih C)
- Hook (0–2.4 s): "PERSEDIAAN AWAL 2027" + **PKSK** besar di dinding, kepala/tangan/buku di depan. Penutup: **2027** di dinding.
- `pipeline/wallplate.py` → `assets/wall-plate.png` (dinding tanpa orang). `node pipeline/behind_text.cjs` → `assets/behind/*.png`.
- `pipeline/behind.py aroll_base.mp4 selfie_multiclass_256x256.tflite` → `assets/aroll.mp4` (matte mediapipe + beza plate; bayang diabaikan, bintik dibuang).
  Model: storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/. Container perlu `apt-get install libegl1 libgles2`.
- Subtitle disorok masa hook & penutup (tak double / tak serabut).
