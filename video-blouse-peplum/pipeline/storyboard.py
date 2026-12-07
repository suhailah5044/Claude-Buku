import sys
# Storyboard generator: panels 1080x1920 (scaled .3) with overlay mockups on real frames.
I = {
 'spark': '<path d="M12 3v5M12 16v5M3 12h5M16 12h5M6.5 6.5l2.5 2.5M15 15l2.5 2.5M6.5 17.5L9 15M15 9l2.5-2.5"/>',
 'shirt': '<path d="M8 3l-5 3 2 4 2-1v12h10V9l2 1 2-4-5-3a4 4 0 0 1-8 0z"/>',
 'layers': '<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/>',
 'cuff': '<circle cx="12" cy="12" r="8"/><path d="M8 12h8M12 8v8"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/>',
 'tag': '<path d="M3 12V4h8l10 10-8 8L3 12z"/><circle cx="7.5" cy="8" r="1.3"/>',
}
def ic(n): return f'<span class="ic glass"><svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg></span>'
def row(n, t, cls=''): return f'<div class="row {cls}">{ic(n)}<span class="rt">{t}</span></div>'

P = []
def panel(img, ov, t, vo, notes, sfx, tr):
    P.append(dict(img=img, ov=ov, t=t, vo=vo, notes=notes, sfx=sfx, tr=tr))

panel('m_0.8.jpg', '''
<div class="abs" style="left:0;right:0;top:175px;text-align:center">
 <div class="eb">Blouse peplum &middot; OOTD</div>
 <div class="serif" style="font-size:92px;line-height:.95;margin-top:12px">Murah, tapi<br>look mahal.</div></div>''',
 '0:00 – 0:04', '"Kalau korang tengah cari blouse yang comel macam ni, nak pakai pergi holiday…"',
 'HOOK — teks dah ada dari frame 1 (thumbnail). Di ATAS kepala, atas siling. Masuk: blur-in huruf demi huruf (serif) + eyebrow slide-up.',
 'creamy whoosh lembut', 'Buka: zoom-out 1.08→1.0')

panel('m_6.5.jpg', '''
<div class="abs sub glass" style="left:50%;transform:translateX(-50%);top:1400px">blouse yang saya beli dari <b>TikTok</b></div>''',
 '0:04 – 0:08', '"Serius korang memang … sangat dengan blouse yang saya beli daripada TikTok."',
 'Subtitle kecil (Inter 600) dalam kaca nipis — bawah, atas seluar (bukan atas blouse / muka).',
 '—', 'cut biasa')

panel('m_10.3.jpg', '''
<div class="abs serif" style="left:640px;top:520px;font-size:120px;transform:rotate(-4deg)">comel.</div>
<div class="abs" style="left:880px;top:470px">'''+'<svg width="70" height="70" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.4">'+I['spark']+'</svg></div>',
 '0:08 – 0:09', '"Comel!"',
 'Satu perkataan kinetic: pop + skala 0.6→1, sparkle garis berpusing. Zoom punch footage 1.06 (0.25 s). Kanan, atas sofa.',
 'pop lembut', 'zoom punch')

panel('m_14.8.jpg', '''
<div class="abs" style="left:60px;top:520px;width:330px">
 <div class="photo" style="width:300px;height:400px;background-image:url(p_10.jpg)"></div>
 <div class="cap glass">Loose cutting<br><span>just nice, look baggy</span></div></div>''',
 '0:10 – 0:15', '"Cutting dia tak labuh, tapi bila kita pakai tu just nice sebab dia look baggy tau."',
 'OVERLAY GAMBAR 4 s (kad foto bucu bulat dari klip produk — depan peplum) + label USP. Kiri, atas pokok — tak tutup badan.',
 'short whoosh + "copy" click', 'kad masuk: slide-up + blur')

panel('m_19.5.jpg', '',
 '0:15 – 0:19', '"Serius lah wah, material dia memang tak panas…"',
 'TIADA overlay — close-up penuh muka + blouse, biar footage bernafas (juga elak claim kain dalam teks, ikut nota). Suara kekal.',
 '—', 'whip pan ringan ke close-up')

panel('m_25.jpg', '''
<div class="abs" style="left:705px;top:560px;width:350px">
 <div class="eb" style="font-size:19px">Padankan dengan</div>
 <div class="serif" style="font-size:64px;margin:4px 0 16px">mix &amp; match</div>
 '''+row('layers','Seluar baggy')+row('layers','Skirt')+row('spark','Apa-apa pun')+'''</div>''',
 '0:19 – 0:26', '"…matching-kan dengan seluar baggy… dengan skirt… dengan apa pun, saya rasa memang sesuai."',
 'GAYA USP (rujukan Style 1): eyebrow + tajuk serif + baris ikon kaca. Setiap baris muncul TEPAT bila disebut (22.3 / 24.4 / 26.5 s). Kanan, atas sofa/langsir.',
 '"enter" tap setiap baris (3 bunyi berbeza)', '—')

panel('m_31.5.jpg', '''
<div class="abs chip glass" style="left:50%;transform:translateX(-50%);top:200px">belakang</div>
<div class="abs chip glass" style="left:50%;transform:translateX(-50%);top:290px;opacity:.35">depan</div>''',
 '0:26 – 0:30', '"Ini bahagian belakang, yang ini bahagian depan, lawa."',
 'Chip kecil atas kepala: "belakang" → bertukar "depan" (flip ke atas) bila dia pusing.',
 'swish kecil', 'spin-blur pendek masa dia pusing')

panel('p_7.6.jpg', '''
<div class="abs" style="left:44px;top:215px">
 <div class="eb" style="font-size:19px">Lengan</div>
 <div class="serif" style="font-size:66px;line-height:1">bergetah.</div></div>''',
 '0:30 – 0:34', '"Bahagian lengan ni bergetah. So kalau kita nak sinsing pun tak ada masalah."',
 'B-ROLL full screen 2.5 s dari klip produk (dia tarik cuff lengan) — sama dengan apa yang disebut. Teks kecil di bucu kiri atas (atas langsir) — tak kena muka & lengan.',
 'creamy whoosh', 'zoom-blur masuk & keluar')

panel('m_43.6.jpg', '''
<div class="abs" style="left:760px;top:330px"><div class="eb" style="font-size:19px">Tip</div><div class="serif" style="font-size:60px;line-height:1">pakai inner,</div><div style="font:500 28px Inter;margin-top:6px">lebih secure</div></div>''',
 '0:34 – 0:39', '"Bahagian leher dia macam ni. So korang kena pakai inner lah nak lebih secure."',
 'Caption kecil di kanan, sebelah muka atas langsir (≈43 s, shot melebar). Masa close-up leher: tiada teks.', '—', 'cut biasa')

panel('m_48.jpg', '''
<div class="abs" style="left:36px;top:1250px;width:380px">
 '''+row('sun','Senang iron')+row('spark','Tak mudah berkedut')+row('tag','Gosok sekali je')+'''</div>''',
 '0:39 – 0:45', '"Material dia senang iron, tak mudah berkedut, gosok sekali je. Memang terus okey."',
 'Senarai ikon kaca (sama keluarga dengan mix &amp; match) — kiri bawah, atas kabinet/lantai. Muncul ikut perkataan; disorok masa close-up 45–46 s.',
 'tap / tap / pop (bertukar)', '—')

panel('m_51.2.jpg', '''
<div class="abs" style="left:0;right:0;top:1330px;text-align:center">
 <div class="eb">5 pilihan warna &middot; satu saiz</div>
 <div class="strip glass">'''+''.join(f'<div class="sw" style="background-image:url(col{i}.jpg)"></div>' for i in range(1,6))+'''</div></div>''',
 '0:45 – 0:50', '"Saya ambil ni warna yang saya rasa macam viral jugalah, ramai jugak yang pakai."',
 'OVERLAY GAMBAR 4 s: 5 warna sebenar (Bunga 1–4, Wain Merah) dari gambar produk, jalur kaca nipis di bawah (atas seluar), mula 51 s masa shot lebar. Masuk satu-satu (stagger).',
 'shimmer + 5 tick lembut', 'kad: slide dari kanan')

panel('m_59.5.jpg', '''
<div class="abs" style="left:745px;top:560px">
 <div class="eb" style="font-size:19px">Sesuai untuk</div>
 <div class="serif" style="font-size:78px;line-height:1.02;margin-top:8px">holiday.<br><span style="opacity:.6">jalan.</span><br><span style="opacity:.6">kerja.</span></div></div>''',
 '0:50 – 0:56', '"…nak pakai pergi holiday, nak pakai pergi jalan, nak pakai pergi kerja."',
 'Kinetic serif: setiap perkataan terang bila disebut (yang lepas pudar). Kanan.',
 'tap ringan x3', '—')

panel('m_63.5.jpg', '''
<div class="abs" style="left:0;right:0;top:1330px;text-align:center">
 <div class="eb">Serius murah</div>
 <div class="serif" style="font-size:96px;margin-top:2px">bawah RM30.</div></div>''',
 '0:56 – 1:00', '"Saya memang recommend. Harga serius murah, korang akan dapat look yang cantik macam ni."',
 'Harga: "bawah RM30" (gambar produk RM27.79, brief From RM23.62). Bawah, atas seluar. Zoom punch kecil pada "murah".',
 'cash/pop lembut', 'zoom punch')

panel('m_68.6.jpg', '''
<div class="abs" style="left:0;right:0;top:190px;text-align:center">
 <div class="serif" style="font-size:76px">grab sementara<br>stok ada.</div></div>''',
 '1:00 – 1:04', '"Pergilah grab, sementara harga pun murah, sementara barang yang saya pakai ni ada stok lagi."',
 'CTA guna ayat Kak Sue sendiri. TIADA teks "bakul kuning". Atas kepala — keluar masa shot lebar (≈68 s), close-up 66–67 s tanpa teks.',
 'creamy whoosh', '—')

panel('m_75.5.jpg', '''
<div class="abs" style="left:0;right:0;top:180px;text-align:center">
 <div class="eb">Serius saya suka</div>
 <div class="serif" style="font-size:88px;line-height:.95;margin-top:10px">Murah, tapi<br>look mahal.</div></div>''',
 '1:04 – 1:12', '"Serius saya suka. Dia tak ketat, longgar-longgar… memang cantik weh. Harga murah. Serius memang selesa."',
 'Penutup: ulang hook (loop TikTok). Teks pudar keluar perlahan di frame akhir.',
 'swell lembut', 'fade akhir')

css = '''
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&display=block');
body{margin:0;background:#111;color:#eee;font-family:Inter,sans-serif;padding:40px 44px}
h1{font-family:'Instrument Serif';font-style:italic;font-weight:400;font-size:64px;margin:0}
.meta{color:#aaa;font-size:17px;line-height:1.55;margin:8px 0 26px;max-width:1700px}
.meta b{color:#fff}
.grid{display:grid;grid-template-columns:repeat(5,324px);gap:28px 30px}
.cell{width:324px}
.wrap{width:324px;height:576px;overflow:hidden;border-radius:14px;position:relative}
.fr{width:1080px;height:1920px;transform:scale(.3);transform-origin:0 0;position:relative;background-size:cover;background-position:center}
.num{position:absolute;left:10px;top:10px;font:700 15px Inter;background:#fff;color:#111;border-radius:20px;padding:3px 10px;z-index:5}
.info{font-size:13px;line-height:1.45;color:#bbb;margin-top:8px}
.info .t{color:#fff;font-weight:700;font-size:14px}
.info .vo{color:#ddd;font-style:italic}
.info .k{color:#fff;font-weight:600}
.abs{position:absolute}
.fr, .fr *{color:#fff}
.fr{text-shadow:0 2px 18px rgba(0,0,0,.35)}
.eb{font:600 24px Inter;letter-spacing:.32em;text-transform:uppercase}
.serif{font-family:'Instrument Serif';font-style:italic;font-weight:400;letter-spacing:-.01em}
.glass{background:rgba(255,255,255,.13);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1.5px solid rgba(255,255,255,.4)}
.sub{font:500 38px Inter;padding:14px 28px;border-radius:40px;white-space:nowrap}
.sub b{font-family:'Instrument Serif';font-style:italic;font-weight:400;font-size:46px}
.chip{font:600 30px Inter;letter-spacing:.2em;text-transform:uppercase;padding:12px 30px;border-radius:40px}
.row{display:flex;align-items:center;gap:14px;margin:0 0 14px}
.ic{width:56px;height:56px;border-radius:18px;display:flex;align-items:center;justify-content:center}
.rt{font:600 29px Inter;white-space:nowrap}
.photo{border-radius:22px;background-size:cover;background-position:center;border:3px solid rgba(255,255,255,.85);box-shadow:0 18px 40px rgba(0,0,0,.35)}
.cap{margin-top:14px;padding:14px 20px;border-radius:18px;font:600 32px Inter;display:inline-block}
.cap span{font:400 italic 34px 'Instrument Serif'}
.strip{display:inline-flex;gap:12px;padding:12px;border-radius:22px;margin-top:14px}
.sw{width:150px;height:156px;border-radius:14px;background-size:cover;background-position:center top}
'''
cells = ''
for i, p in enumerate(P, 1):
    cells += f'''<div class="cell"><div class="wrap"><span class="num">{i:02d}</span>
<div class="fr" style="background-image:url({p['img']})">{p['ov']}</div></div>
<div class="info"><div class="t">{p['t']}</div><div class="vo">{p['vo']}</div>
<div>{p['notes']}</div><div><span class="k">SFX:</span> {p['sfx']} &nbsp;·&nbsp; <span class="k">Transisi:</span> {p['tr']}</div></div></div>'''
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<h1>Storyboard — Blouse Peplum Printed</h1>
<div class="meta"><b>TikTok 9:16 · ≈1:10 (buang jeda + speed 1.1×) · TIADA muzik</b> · suara asal sahaja, SFX lembut (gaya rujukan: whoosh / tap / enter).
<b>Font 2 kombinasi:</b> <i style="font-family:'Instrument Serif';font-size:21px;color:#fff">Instrument Serif Italic</i> (tajuk estetik) + <b>Inter</b> (eyebrow huruf besar jarak lebar &amp; subtitle). <b>Putih sahaja</b>, saiz kecil–sederhana, animasi 50% (lembut). Kotak = kaca nipis putih (tak heavy).
Footage asal: warna/cahaya TIDAK diubah. Overlay sentiasa di ruang kosong (atas kepala / kanan atas sofa / bawah atas seluar) — tak tutup muka &amp; blouse.</div>
<div class="grid">{cells}</div></body></html>'''
open(sys.argv[1], 'w').write(html)
