import sys
# Storyboard: Set Buku Sains AI Comic Lab (Fizik & Kimia). Panels 1080x1920 scaled .3.
# Safe area for text: x 110-970, y 260-1560 (not too top/bottom/left/right).
I = {
 'spark': '<path d="M12 3v5M12 16v5M3 12h5M16 12h5M6.5 6.5l2.5 2.5M15 15l2.5 2.5M6.5 17.5L9 15M15 9l2.5-2.5"/>',
 'book': '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5z"/><path d="M4 19a2 2 0 0 1 2-2h13"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4V5z"/><path d="M12 8.5a1.6 1.6 0 1 1 1.6 1.6c-.6 0-1.6.4-1.6 1.4"/>',
 'palette': '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.6-.8 1.6-1.6 0-1.4-1.2-1.6-1.2-2.8 0-.9.7-1.6 1.6-1.6H17a4 4 0 0 0 4-4C21 6.5 17 3 12 3z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
 'bulb': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 'flask': '<path d="M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.3 2h12.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/>',
 'atom': '<circle cx="12" cy="12" r="1.5"/><ellipse cx="12" cy="12" rx="9" ry="3.6"/><ellipse cx="12" cy="12" rx="9" ry="3.6" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.6" transform="rotate(120 12 12)"/>',
 'search': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
}
def ic(n): return f'<span class="ic glass"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg></span>'
def row(n, t): return f'<div class="row">{ic(n)}<span class="rt">{t}</span></div>'

P = []
def panel(img, ov, t, vo, notes, sfx, tr):
    P.append(dict(img=img, ov=ov, t=t, vo=vo, notes=notes, sfx=sfx, tr=tr))

panel('m_1.5.jpg', '''
<div class="abs smoke" style="left:120px;top:280px">
 <div class="eb">AI Comic Lab &middot; Fizik &amp; Kimia</div>
 <div class="serif" style="font-size:72px;line-height:.95;margin-top:12px">sains dalam<br>bentuk komik.</div></div>''',
 '0:00 – 0:04.5', '🔊 SUARA ANAK (asal): "…from rocks and trees to our own bodies."',
 'HOOK dari frame 1. Teks dalam kaca asap nipis atas muka surat kiri (perenggan biasa) — tak tutup kotak AI Extension, jari & jam. Suara anak dipotong selepas "bodies" (elak ayat tergantung "is made of…").',
 'tiada (biar suara anak jelas) — shimmer sangat halus masa teks masuk', 'buka: blur-in 0.4 s')

panel('m_6.4.jpg', '',
 '0:04.5 – 0:07.5', '🔇 tiada suara → SFX',
 'Anak angkat cover Chemistry Explored — TIADA teks, biar cover nampak penuh.',
 'selak kertas + whoosh lembut', 'zoom-blur masuk ke cover')

panel('m_8.3.jpg', '''
<div class="abs smoke" style="left:150px;top:1060px">
 <div class="eb" style="font-size:20px">Suitable for kids</div>
 <div class="serif" style="font-size:68px;line-height:1">7 tahun+</div></div>''',
 '0:07.5 – 0:09', '🔇 SFX',
 'Muka surat tajuk — teks di ruang putih kosong halaman (bawah tajuk, kiri tangan).',
 'pop lembut', 'cut biasa')

panel('m_9.6.jpg', '''
<div class="abs smoke" style="left:430px;top:300px">
 <div class="eb" style="font-size:20px">Fun Q&amp;A learning</div>
 <div class="serif" style="font-size:52px;line-height:1.02">soalan &amp; jawapan<br>mudah faham.</div></div>''',
 '0:09 – 0:10.6', '🔇 SFX',
 'Halaman soalan ("Why is oxygen important for life?") — sama dengan apa yang ditulis. Teks di kanan atas (perenggan biasa) — soalan, komik & kotak AI tak ditutup.',
 'tap "enter"', '—')

panel('m_13.jpg', '''
<div class="abs smoke" style="left:130px;top:1130px">
 <div class="eb" style="font-size:19px">Belajar sains</div>
 <div class="serif" style="font-size:54px;line-height:1">cara komik.</div></div>''',
 '0:11 – 0:17.5', '🔇 SFX',
 'Cover Chemistry Explored — SATU ayat kecil sahaja di kiri bawah (ilustrasi tepi), tajuk & tangan tak ditutup. Tak serabut.',
 'whoosh (masuk shot) + pop', 'whip flip muka surat (11 s)')

panel('m_18.6.jpg', '''
<div class="abs" style="left:560px;top:1000px;width:380px">
 <div class="photo" style="width:380px;height:380px;background-image:url(img4997.jpg)"></div>
 <div class="cap smoke">AI Tips &amp; Extensions<br><span>tip &amp; penerangan lebih mendalam</span></div></div>''',
 '0:17.5 – 0:21.5', '🔇 SFX',
 'OVERLAY GAMBAR 4 s: infografik produk "Discover science with AI as your guide" — match dengan halaman AI Tip / AI Extension yang ditunjuk. Kad di kanan bawah atas teks perenggan; kotak AI Tip kiri & komik tak ditutup.',
 'shimmer + selak kertas', 'kad: slide-up + blur')

panel('m_22.5.jpg', '''
<div class="abs smoke" style="left:130px;top:330px">
 <div class="eb" style="font-size:19px">Kelebihan dia</div>
 <div class="serif" style="font-size:49px;margin:2px 0 16px">kenapa anak suka</div>
 '''+row('palette','Colourful illustrations')+row('chat','Fun Q&amp;A learning')+'''</div>''',
 '0:21.5 – 0:23.5', '🔇 SFX',
 'GAYA USP (rujukan Style 1) atas marmar (whip pan = ruang kosong penuh). Eyebrow + tajuk + baris ikon putih (ikon tanpa kotak sendiri — tak "kotak dalam kotak"). Baris masuk satu-satu.',
 'whoosh panjang + tap x2', 'whip pan (asal footage) + motion blur')

panel('m_25.jpg', '''
<div class="abs smoke" style="left:130px;top:330px">
 <div class="eb" style="font-size:19px">Kelebihan dia</div>
 <div class="serif" style="font-size:49px;margin:2px 0 16px">kenapa anak suka</div>
 '''+row('palette','Colourful illustrations')+row('chat','Fun Q&amp;A learning')+row('bulb','AI tips &amp; extensions')+row('search','Boost kids&#39; curiosity')+'''</div>''',
 '0:23.5 – 0:26.5', '🔇 SFX',
 'Senarai sama BERSAMBUNG ke shot cover (kekal di tempat sama, kiri atas atas marmar) — tambah 2 baris lagi. Hujung shot: keluar fade-up.',
 'tap x2 (bunyi lain)', 'zoom punch kecil 1.04')

panel('m_28.jpg', '''
<div class="abs smoke" style="left:600px;top:330px">
 <div class="serif" style="font-size:52px;line-height:1">selak,<br>baca,<br>faham.</div></div>''',
 '0:26.5 – 0:29.5', '🔇 SFX',
 'Anak selak laju — kinetic 3 perkataan ikut setiap selakan (sync dengan bunyi). Atas marmar kanan atas.',
 'selak kertas x3 (bertukar)', 'speed ramp ringan (pilihan)')

panel('m_30.5.jpg', '''
<div class="abs smoke" style="left:560px;top:290px">
 <div class="eb" style="font-size:19px">Build</div>
 <div class="serif" style="font-size:54px;line-height:1">scientific<br>thinking.</div></div>''',
 '0:29.5 – 0:33.5', '🔇 SFX',
 'Halaman eksperimen (termometer) — teks atas marmar kanan atas; ilustrasi & kotak AI Tip tak ditutup.',
 'click halus', '—')

panel('m_35.jpg', '''
<div class="abs smoke" style="left:50%;transform:translateX(-50%);top:280px;text-align:center;white-space:nowrap">
 <div class="eb">Physics + Chemistry</div>
 <div class="serif" style="font-size:66px;line-height:1;margin-top:6px">2 books set.</div></div>''',
 '0:33.5 – 0:36.5', '🔇 SFX',
 'Teaser set 2 buku — atas cover, atas marmar (ruang kosong atas). Tajuk buku tak ditutup.',
 'whoosh + pop', 'cut ke shot cover')

panel('m_38.5.jpg', '''
<div class="abs smoke" style="left:120px;top:280px;text-align:center">
 <div class="photo" style="width:280px;height:280px;margin:0 auto;background-image:url(img5002.jpg)"></div>
 <div class="eb" style="margin-top:14px;font-size:19px">Set 2 buku &middot; 7 tahun+</div></div>''',
 '0:36.5 – 0:39', '🔇 SFX',
 'REVEAL Physics Unleashed. OVERLAY GAMBAR 4 s (mula 35 s): gambar set 2 buku dari produk — match dengan dua buku atas meja. Kad kecil di kiri atas — atas bucu buku Chemistry di belakang, bukan tajuk Physics. Frame akhir tenang.',
 'shimmer lembut → senyap', 'fade akhir')

css = open('css_part.txt').read()
css = css[css.index("'''")+3: css.rindex("'''")]
cells = ''
for i, p in enumerate(P, 1):
    cells += f'''<div class="cell"><div class="wrap"><span class="num">{i:02d}</span>
<div class="fr" style="background-image:url({p['img']})">{p['ov']}<div class="safe"></div></div></div>
<div class="info"><div class="t">{p['t']}</div><div class="vo">{p['vo']}</div>
<div>{p['notes']}</div><div><span class="k">SFX:</span> {p['sfx']} &nbsp;·&nbsp; <span class="k">Transisi:</span> {p['tr']}</div></div></div>'''
css += '.smoke{background:rgba(25,25,28,.26);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border:1.5px solid rgba(255,255,255,.28);border-radius:26px;padding:22px 30px}\n.smoke .row{margin-bottom:10px}.ic{width:40px!important;height:40px!important;background:none!important;border:none!important;backdrop-filter:none!important}\n.safe{position:absolute;left:110px;top:260px;width:860px;height:1300px;border:3px dashed rgba(255,255,255,.0)}\n.grid{grid-template-columns:repeat(6,324px)!important}\n'
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<h1>Storyboard — Set Buku Sains AI Comic Lab (Fizik &amp; Kimia)</h1>
<div class="meta"><b>TikTok 9:16 · ±39 s · TIADA muzik</b> · suara anak asal untuk intro sahaja (0–4.5 s), selebihnya <b>SFX</b> ikut gerakan (selak kertas, whoosh, tap, pop, shimmer — gaya rujukan).
<b>Font 2 kombinasi:</b> <span style="font-family:'Plus Jakarta Sans';font-weight:700;color:#fff">Plus Jakarta Sans Bold</span> (tajuk, huruf kecil kemas) + <b>Inter</b> (eyebrow huruf besar jarak lebar &amp; senarai). <b>Putih sahaja</b>, saiz kecil, animasi lembut ~50% (fade/blur-in, slide pendek — sesuai buku). Kotak = kaca asap nipis lut sinar (tak heavy) supaya teks putih jelas atas kertas/marmar putih.
Teks sentiasa dalam zon selamat (tak terlalu atas/bawah/kiri/kanan) dan di ruang kosong setiap shot — marmar / ruang putih halaman / perenggan biasa; tak tutup tajuk, komik, kotak AI, tangan. Warna footage asal (HLG → SDR terus, tiada filter).</div>
<div class="grid">{cells}</div></body></html>'''
open(sys.argv[1], 'w').write(html)
