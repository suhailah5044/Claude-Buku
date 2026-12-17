# Buku PKSK (Set Combo Tahun 6) — persediaan PKSK 2027

Footage: video TikTok lama pengguna (576×1024, dah ada caption & logo terbakar). Projek HyperFrames.

- **Intro baru:** shot 0:47 sumber ("anak blank soalan Pengetahuan Am"), kemudian hook "Jangan tunggu bulan 8".
- **Dibuang:** 1:00.5–1:03.7 sumber ("dah penghujung bulan enam, pejam celik nak masuk…") — rujukan masa video lama.
- **Logo MRSM/SMKA/SBP:** baris logo lama (logo MRSM rosak, label "NAJU BERSAMA PINTAR") dipadam dengan plate dinding bersih (`assets/plate-logo.png`, dari sumber 4.1 s) dan diganti 3 logo sebenar dari pengguna (`assets/logo-*.png`), masuk satu-satu. 2 frame pertama footage (shot lain) diganti frame 0.067.
- **Gaya:** teks putih sahaja, tiada kotak, Montserrat 700 (tajuk) + Poppins 500 (sub) — font kemas, bukan berlengkar
  (pengguna: "tak mau lengkar-lengkar takut ibu ayah tak faham"). Overlay 3–4 s, satu pada satu masa, di dinding kosong.
- SFX lembut pada 6/13 overlay (whoosh/pop/air/tap — berbeza). Tiada muzik. Speed 1.1x. Audio -11 LUFS, intro +2 dB.

## Pipeline
```bash
python3 pipeline/aroll.py /path/raw.mov     # assets/aroll.mp4 (potong, susun, 1.1x, 1080x1920)
python3 pipeline/build.py                   # index.html + compositions/gfx.html + pipeline/sfx.json
npx hyperframes check && npx hyperframes render --quality delivery -o hf.mp4
python3 pipeline/mux.py hf.mp4 final/pksk-2027.mp4
```
`pipeline/edl.py` = segmen sumber & pemetaan masa sumber → output. Storyboard / transkrip / pilihan font dalam `storyboard/`.
