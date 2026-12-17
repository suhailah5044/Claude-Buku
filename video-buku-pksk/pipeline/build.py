#!/usr/bin/env python3
"""Projek HyperFrames video Buku PKSK (persediaan 2027).
Gaya (permintaan pengguna): teks PUTIH sahaja, TIADA kotak, 2 font kemas & senang dibaca
(Montserrat tajuk + Poppins sub - tiada font berlengkar), saiz kecil-sederhana, satu overlay pada
satu masa, setiap overlay 3-4 s, animasi masuk berbeza-beza tapi lembut (gerak ~50%).
SFX lembut pada ~1/3 overlay sahaja. Overlay di ruang dinding kosong (bukan tutup muka/tangan/buku).
Logo MRSM sebenar menutup logo rosak dalam footage (0:00-0:04 sumber)."""
import json, html, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from edl import out_t, total
W, H = 1080, 1920
DUR = total()
END = round(out_t(60.533, "cta"), 3)

# (mula_out, tamat_out, tajuk, sub/None, items/None, y, anim, sfx, align)
def o(seg, s, e, title, sub=None, items=None, y=360, anim="rise", sfx=None, num=None, align="c", final=False):
    st = 0.0 if seg == "intro" and s is None else out_t(s, seg)
    en = DUR if final else out_t(e, seg)
    its = [(t, out_t(ts, seg)) for t, ts in items] if items else None
    return dict(s=st, e=en, title=title, sub=sub, items=its, y=y, anim=anim, sfx=sfx, num=num, align=align, final=final)

EL = [
 o("intro", None, 49.40, "Anak selalu blank?", "Soalan Pengetahuan Am", y=400, anim="hook", sfx="whoosh"),
 o("main", 0.07, 4.00, "Jangan tunggu bulan 8!", "Persediaan PKSK 2027", y=600, anim="rise"),
 o("main", 5.20, 9.00, "Bukan setakat", items=[("BM", 6.06), ("BI", 6.46), ("Math", 6.82), ("Sains", 7.22)], y=360, anim="words", sfx="pop"),
 o("main", 11.40, 15.00, "Ledakan Booster PKSK", "Khas Tahun 6", y=360, anim="slideL"),
 o("main", 17.00, 21.60, "Set Combo", "Semua lengkap dalam satu set", y=360, anim="blur", sfx="air"),
 o("main", 22.90, 26.15, "Latihan Akademik", "Ledakan Booster", num="01", y=360, anim="mask"),
 o("main", 26.25, 29.45, "EQ & SQ", "Psikometrik", num="02", y=360, anim="slideR"),
 o("main", 30.20, 34.60, "Karangan Artikulasi", "± 80 jenis karangan", num="03", y=360, anim="drop", sfx="tap"),
 o("main", 37.20, 41.60, "30 Tip Cemerlang", "Matematik · Teknik menjawab", num="04", y=360, anim="rise"),
 o("main", 42.30, 46.033, "Ujian Setara", items=[("Bahagian A", 44.36), ("B", 45.00), ("C", 45.60)], num="05", y=360, anim="words"),
 o("cta", 50.10, 54.30, "Set Lengkap<br>PKSK", "Semua dalam<br>satu set", y=370, anim="slideL", sfx="pop", align="l"),
 o("cta", 54.60, 58.60, "Memang<br>berbaloi", "Sangat-sangat<br>lengkap", y=370, anim="blur", align="l"),
 o("cta", 59.00, None, "Mula dari sekarang", "Persediaan PKSK 2027", y=430, anim="mask", sfx="whoosh", final=True),
]
CUTS = [out_t(49.40, "intro"), out_t(46.033, "main")]   # potongan baru -> transisi zoom-blur lembut
LOGO = (out_t(0.0, "main"), out_t(4.0, "main"))       # logo rosak dalam footage kelihatan

TS = "text-shadow:0 2px 14px rgba(0,0,0,.55),0 1px 3px rgba(0,0,0,.55),0 0 1px rgba(0,0,0,.4);"
CSS = f"""
#gfx{{position:absolute;inset:0;color:#fff;}}
.ov{{position:absolute;left:0;width:{W}px;text-align:center;{TS}}}
.ov.l{{left:54px;width:330px;text-align:left;}}
.in{{display:inline-block;}}
.num{{display:block;font:500 22px/1 'Poppins',sans-serif;letter-spacing:.32em;margin-bottom:12px;opacity:.95}}
.num::after{{content:"";display:block;width:34px;height:2px;background:#fff;margin:10px auto 0;box-shadow:0 1px 4px rgba(0,0,0,.5)}}
.ov.l .num::after{{margin-left:0}}
.tt{{display:block;font:700 56px/1.08 'Montserrat',sans-serif;letter-spacing:-.005em;}}
.ov.l .tt{{font-size:48px}}
.hook .tt{{font-size:64px}}
.sub{{display:block;margin-top:14px;font:500 26px/1.3 'Poppins',sans-serif;letter-spacing:.22em;text-transform:uppercase;}}
.items{{display:block;margin-top:14px;font:500 34px/1.2 'Poppins',sans-serif;letter-spacing:.06em;}}
.it{{display:inline-block;margin:0 6px}}
.dot{{display:inline-block;margin:0 4px;opacity:.8}}
.w{{display:inline-block;white-space:pre}}
"""

def enter(sel, anim, t, js, dur):
    t = round(t, 3)
    if anim == "hook":   # frame 0 mesti penuh (thumbnail) -> hanya denyut halus
        js.append(f'tl.fromTo("{sel}",{{scale:1}},{{scale:1.03,duration:.35,ease:"sine.inOut",yoyo:true,repeat:1}},0.25);')
        return
    m = {
     "rise":   ('{opacity:0,y:28,filter:"blur(6px)"}', '{opacity:1,y:0,filter:"blur(0px)",duration:.6,ease:"power3.out"}'),
     "blur":   ('{opacity:0,scale:1.08,filter:"blur(14px)"}', '{opacity:1,scale:1,filter:"blur(0px)",duration:.7,ease:"power2.out"}'),
     "slideL": ('{opacity:0,x:-46}', '{opacity:1,x:0,duration:.65,ease:"power3.out"}'),
     "slideR": ('{opacity:0,x:46}', '{opacity:1,x:0,duration:.65,ease:"power3.out"}'),
     "mask":   ('{opacity:1,clipPath:"inset(0% 100% 0% 0%)"}', '{clipPath:"inset(0% 0% 0% 0%)",duration:.8,ease:"power2.inOut"}'),
     "drop":   ('{opacity:0,y:-26}', '{opacity:1,y:0,duration:.6,ease:"power3.out"}'),
     "words":  ('{opacity:0,y:20}', '{opacity:1,y:0,duration:.5,ease:"power3.out"}'),
    }[anim]
    js.append(f'tl.fromTo("{sel}",{m[0]},{m[1]},{t});')
    # hidup sikit semasa duduk (gerak perlahan, 50%) - pada pembalut luar
    js.append(f'tl.fromTo("{sel[:-3]}",{{y:0}},{{y:-8,duration:{round(dur,3)},ease:"none"}},{t});')

def build_gfx():
    body, js, sfx = [], [], []
    for n, e in enumerate(EL):
        i = f"o{n}"; st, en = e["s"], e["e"]; d = round(en - st, 3)
        num = f'<span class="num">{e["num"]}</span>' if e["num"] else ""
        if e["anim"] == "words" and not e["items"]:
            tt = "".join(f'<span class="w">{html.escape(w)} </span>' for w in e["title"].split())
        else:
            tt = html.escape(e["title"]).replace("&lt;br&gt;", "<br>")
        sub = f'<span class="sub" id="{i}-sub">{html.escape(e["sub"]).replace("&lt;br&gt;", "<br>")}</span>' if e["sub"] else ""
        items = ""
        if e["items"]:
            parts = []
            for j, (tx, _) in enumerate(e["items"]):
                if j: parts.append(f'<span class="dot" id="{i}-d{j}">·</span>')
                parts.append(f'<span class="it" id="{i}-i{j}">{html.escape(tx)}</span>')
            items = f'<span class="items">{"".join(parts)}</span>'
        cls = "ov" + (" l" if e["align"] == "l" else "") + (" hook" if e["anim"] == "hook" else "")
        body.append(f'<div id="{i}" class="clip {cls}" data-start="{st}" data-duration="{d}" data-track-index="{2+n%2}" style="top:{e["y"]}px">'
                    f'<div class="in" id="{i}-in">{num}<span class="tt">{tt}</span>{sub}{items}</div></div>')
        enter(f"#{i}-in", e["anim"], st, js, d)
        if e["sub"] and e["anim"] not in ("hook",):
            js.append(f'tl.fromTo("#{i}-sub",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{round(st+.35,3)});')
        for j, (_, t) in enumerate(e["items"] or []):
            tt0 = round(max(st + .3, t - .05), 3)
            js.append(f'tl.fromTo("#{i}-i{j}",{{opacity:0,y:14,filter:"blur(4px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.4,ease:"power3.out"}},{tt0});')
            if j: js.append(f'tl.fromTo("#{i}-d{j}",{{opacity:0}},{{opacity:.8,duration:.3}},{tt0});')
        if e["sfx"]:
            sfx.append([round(st, 3), e["sfx"]])
        if not e["final"]:
            js.append(f'tl.to("#{i}-in",{{opacity:0,filter:"blur(6px)",duration:.3,ease:"power2.in"}},{round(en-.32,3)});')
    doc = f"""<template>
<style>{CSS}</style>
<div id="gfx" data-composition-id="gfx" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{chr(10).join(body)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["gfx"] = tl;
</script>
</template>
"""
    return doc, sfx

def build_root():
    # baris logo: plate (dinding bersih dari sumber 4.1 s) padam logo+label lama, kemudian 3 logo sebenar
    from PIL import Image
    L0, L1 = LOGO; LD = round(L1 - L0, 3)
    logos = []
    for k, (f, w, cx) in enumerate([("logo-mrsm", 230, 195), ("logo-smka", 290, 540), ("logo-sbp", 280, 888)]):
        iw, ih = Image.open(f"{PROJ}/assets/{f}.png").size; h = round(w * ih / iw)
        logos.append(f'<img id="lg{k}" class="clip lg" src="assets/{f}.png" data-start="{L0}" data-duration="{LD}" data-track-index="{6+k}" '
                     f'style="left:{round(cx-w/2)}px;top:{round(335-h/2)}px;width:{w}px;height:{h}px" />')
    js = ['tl.set("#cam",{scale:1,transformOrigin:"50% 58%"},0);']
    # gerak kamera perlahan & berbeza setiap bahagian (maks 1.04 supaya tak kabur)
    marks = [0] + [e["s"] for e in EL[1:]] + [DUR]
    for k in range(len(marks) - 1):
        a, b = round(marks[k], 3), round(marks[k + 1], 3)
        z0, z1 = (1.0, 1.035) if k % 2 == 0 else (1.035, 1.0)
        ir = "" if k == 0 else ",immediateRender:false"
        js.append(f'tl.fromTo("#cam",{{scale:{z0}}},{{scale:{z1},duration:{round(b-a,3)},ease:"sine.inOut"{ir}}},{a});')
    for k, c in enumerate(CUTS):
        ir = ",immediateRender:false"
        js.append(f'tl.fromTo("#inner",{{scale:1.06,filter:"blur(8px)"}},{{scale:1,filter:"blur(0px)",duration:.32,ease:"expo.out"{ir}}},{round(c,3)});')
    for k in range(3):
        js.append(f'tl.fromTo("#lg{k}",{{opacity:0,scale:.82,y:14}},{{opacity:1,scale:1,y:0,duration:.5,ease:"back.out(1.6)"}},{round(L0+.05+k*.14,3)});')
        js.append(f'tl.to("#lg{k}",{{opacity:0,duration:.22,ease:"power1.in"}},{round(L1-.26,3)});')
    js.append(f'tl.fromTo("#fade",{{opacity:0}},{{opacity:1,duration:.5,ease:"power1.in"}},{round(DUR-.5,3)});')
    ff = "\n".join(f"@font-face{{font-family:'{f}';src:url('assets/fonts/{f}-{w}.woff2') format('woff2');font-weight:{w};font-display:block}}"
                   for f, w in [("Montserrat", 600), ("Montserrat", 700), ("Poppins", 500)])
    return f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{ff}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; }}
#cam {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; z-index:2; }}
#inner {{ position:absolute; inset:0; }}
#aroll {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; object-fit:cover; }}
.lg {{ position:absolute; filter:drop-shadow(0 3px 6px rgba(0,0,0,.30)); }}
#plate {{ position:absolute; left:70px; top:216px; width:995px; height:284px; }}
#fade {{ position:absolute; inset:0; background:#000; opacity:0; z-index:40; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<div id="cam"><div id="inner"><video id="aroll" class="clip" src="assets/aroll.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="1" playsinline data-has-audio="true"></video>
<img id="plate" class="clip" src="assets/plate-logo.png" data-start="{L0}" data-duration="{LD}" data-track-index="5" />
{chr(10).join(logos)}</div></div>
<div id="gfx" data-composition-id="gfx" data-composition-src="compositions/gfx.html" data-start="0" data-duration="{DUR}" data-track-index="30" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:20"></div>
<div id="fade" class="clip" data-start="{round(DUR-.6,3)}" data-duration="0.6" data-track-index="40"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""

if __name__ == "__main__":
    doc, sfx = build_gfx()
    open(f"{PROJ}/compositions/gfx.html", "w").write(doc)
    json.dump(sfx, open(f"{HERE}/sfx.json", "w"))
    open(f"{PROJ}/index.html", "w").write(build_root())
    print("ok dur", DUR, "overlays", len(EL), "sfx", sfx)
    for e in EL: print(f'{e["s"]:6.2f}-{e["e"]:6.2f} ({e["e"]-e["s"]:.1f}s) {e["title"]}')
