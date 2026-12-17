#!/usr/bin/env python3
"""Projek HyperFrames video Buku PKSK (persediaan Tahun 6 / PKSK 2027) - versi 2.
- Subtitle lama (terbakar) dipadam oleh decap.py; subtitle BARU di band atas (y~250) dari pipeline/words.json
  (transkrip aroll, teks dibetulkan). Disorok semasa logo (overlay sama dengan suara -> tak double).
- Overlay point: teks PUTIH sahaja, tiada kotak, Montserrat 700 + Poppins 500, 3-4 s, satu pada satu masa,
  animasi masuk berbeza, SFX lembut ~1/3.
- Jump cut (jeda dibuang) -> punch-in 1.00/1.05 bergilir supaya nampak sengaja & bertenaga.
Semua masa = saat output (assets/aroll.mp4)."""
import json, html, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from edl import out_t, out_src, total, PIECES, SPEED, BROLL, PARTS
from variants import CFG, SUFFIX
W, H = 1080, 1920
DUR = total()
WD = json.load(open(f"{HERE}/words_src.json"))   # [bahagian, mula_sumber, tamat_sumber, perkataan]
w = lambda i: out_t(WD[i][1], WD[i][0])          # mula perkataan i (saat output)
we = lambda i: out_t(WD[i][2], WD[i][0])         # tamat perkataan i
if CFG:   # varian: cari perkataan ikut masa sumber (None jika ayat tiada dalam varian)
    w = lambda i: out_src(WD[i][1])
    we = lambda i: out_src(WD[i][2])

# ------------------------------------------------------------------ subtitle baru (indeks perkataan, teks betul)
SUBS = [(0, 4, "Selalunya anak-anak kita mesti"), (5, 8, "blank kalau dapat soalan"), (9, 11, "Pengetahuan Am"),
        # (34–43 "PKSK pula bukan setakat BM, BI, Math dan Sains" -> overlay "Bukan setakat" sahaja, tak double)
        (45, 52, "Ibu ayah tak tahu nak mula dengan apa?"), (53, 58, "Ibu ayah boleh mula dulu dengan"),
        (59, 62, "buku Ledakan Booster PKSK"), (63, 68, "khas untuk anak-anak Tahun 6"),
        (69, 75, "Kalau ibu ayah tak nak pening"), (76, 84, "terus je ambil set combo macam ni"),
        (85, 90, "sebab set combo macam ni senang"), (91, 96, "tak perlu nak beli satu-satu"), (97, 98, "semuanya lengkap"),
        (99, 105, "Kita start dengan Ledakan Booster"), (106, 109, "untuk latihan akademik"),
        (110, 117, "Lepas tu, buku EQ & SQ"), (118, 119, "untuk psikometrik"),
        (120, 125, "Buku Karangan Artikulasi"), (126, 131, "lebih kurang 80 jenis karangan"),
        (138, 145, "sebab memang sangat membantu anak-anak"),
        (146, 150, "Lepas tu kita juga ada"), (151, 155, "30 Tip Cemerlang Matematik"),
        (156, 163, "bantu anak belajar teknik menjawab"),
        (164, 171, "Dalam set combo ni ada ujian setara"), (172, 179, "untuk bahagian A, B dan juga C"),
        (180, 185, "Ibu ayah nak dapatkan set lengkap"), (186, 188, "buku PKSK ni?"),
        (189, 194, "Boleh tengok di akaun ni sekarang"), (195, 201, "sebab set combo ni memang berbaloi"),
        (214, 219, "Mula daripada sekarang tau ibu ayah!")]

# ------------------------------------------------------------------ overlay point
def o(s, e, title, sub=None, items=None, y=380, anim="rise", sfx=None, pre=None, align="c", final=False, lines=None, grid=None, cls=""):
    return dict(s=round(s, 3), e=round(DUR if final else e, 3), title=title, sub=sub, items=items, y=y, anim=anim, sfx=sfx,
                pre=pre, align=align, final=final, lines=lines, grid=grid, cls=cls)

INTRO_END = None if CFG else out_t(49.40, "intro")
LOGO = None   # ayat "bulan 8 / pendaftaran" (rujukan tarikh) dibuang -> logo terbakar pun tiada lagi
B0, B1 = (None, None) if CFG else (out_t(BROLL[0], "cta"), out_t(BROLL[1], "cta"))
CHECK = ["Bahasa Melayu", "Bahasa Inggeris", "Matematik", "Sains", "Pengetahuan Am", "Kecerdasan Insaniah", "Keperibadian", "Artikulasi Penulisan"]
EL = [] if CFG else [
 o(0.0, INTRO_END, "Anak Tahun 6 nak masuk|MRSM · SMKA · SBP?", None, y=262, anim="hook", sfx="pop", cls="hook"),
 o(w(34) - .1, w(34) + 3.4, "Bukan setakat", items=[("BM", w(38)), ("BI", w(39)), ("Math", w(40)), ("Sains", w(42))], anim="words", sfx="pop"),
 o(w(60) - .15, w(60) + 3.5, "Ledakan Booster PKSK", "Khusus untuk calon PKSK Tahun 6", anim="slideL"),
 o(w(80), w(80) + 3.9, "Set Combo PKSK", "Semua lengkap · Tak perlu beli satu-satu", pre="Sebahagian daripada", anim="blur", sfx="air"),
 o(w(103) - .1, w(116) - .05, "Pelbagai subjek, satu buku", grid=[(t, w(103) + .35 + k * .24) for k, t in enumerate(CHECK)], y=360, anim="mask", sfx="tap"),
 o(w(116), w(123) - .08, "Kecerdasan Insaniah", "Buku EQ & SQ · Psikometrik", anim="slideR"),
 o(w(123), w(123) + 3.8, "Karangan Artikulasi", "± 80 jenis karangan", anim="drop"),
 o(w(151) - .1, w(151) + 3.8, "30 Tip Cemerlang", "Matematik · Teknik menjawab", anim="rise", sfx="whoosh"),
 o(w(165) - .1, w(179) + .42, "Ujian Setara", items=[("Bahagian A", w(174)), ("B", w(176)), ("C", w(179))], anim="words"),
 o(w(183), w(183) + 3.3, None, lines=["Nota & Latihan", "Contoh Soalan", "Penerangan Jawapan"], y=290, anim="lines", sfx="pop"),
 o(w(214) - .05, None, "Mula dari sekarang!", "Target MRSM · SBP · SMKA", pre="Khusus untuk calon PKSK", y=300, anim="mask", sfx="whoosh", final=True),
]
CUTS = [INTRO_END, B0, B1]
if CFG:   # varian: overlay SATU baris sahaja, tiada subtitle ("xbk dua 3 line, just overlay je")
    SUBS = []
    HOOK_END = out_t(PARTS[0][2], PARTS[0][0])
    B0, B1 = out_t(BROLL[0], "SC1"), out_t(BROLL[1], "SC1")
    INTRO_END = HOOK_END
    CUTS = sorted(set([round(out_t(a, l), 3) for l, a, _ in PARTS[1:]] + [B1]))   # zoom-blur setiap sambungan ayat (sorok crossfade asal)
    fs = lambda t, mx=54: min(mx, round(960 / (0.6 * len(t))))
    ovs = sorted([(w(i) - .1, t, a, x) for i, t, a, x in CFG["ov"] if w(i) is not None])
    hook_e = min(HOOK_END, max(2.8, ovs[0][0] - .12), 4.2)      # hook kekal sekurang-kurangnya 2.8 s
    ovs = [(max(st, hook_e + .12), t, a, x) for st, t, a, x in ovs]
    EL = [dict(o(0.0, hook_e, CFG["hook"], None, y=262, anim="hookv", sfx="pop", cls="hook one"), fs=fs(CFG["hook"], 62))]
    for k, (st, t, a, x) in enumerate(ovs):
        last = k == len(ovs) - 1
        en = DUR if last else min(st + 3.6, ovs[k + 1][0] - .12)
        y = 300 if (B0 - .2 <= st <= B1) else 360
        EL.append(dict(o(st, en, t, None, y=y, anim=a, sfx=x, final=last, cls="one"), fs=fs(t)))

TS = "text-shadow:0 2px 14px rgba(0,0,0,.55),0 1px 3px rgba(0,0,0,.6),0 0 1px rgba(0,0,0,.45);"
CSS = f"""
#gfx{{position:absolute;inset:0;color:#fff;}}
.ov{{position:absolute;left:0;width:{W}px;text-align:center;{TS}}}
.in{{display:inline-block;}}
.pre{{display:block;font:500 22px/1 'Poppins',sans-serif;letter-spacing:.3em;text-transform:uppercase;margin-bottom:12px;opacity:.95}}
.tt{{display:block;font:700 56px/1.08 'Montserrat',sans-serif;letter-spacing:-.005em;}}
.tl{{display:inline-block}}
.hook .tt{{font-size:56px;line-height:1.1}}
.hook .tl1{{font-size:84px;letter-spacing:.01em;margin-top:4px}}
.hook .sub{{font-size:28px}}
.sub{{display:block;margin-top:14px;font:500 25px/1.3 'Poppins',sans-serif;letter-spacing:.18em;text-transform:uppercase;}}
.items{{display:block;margin-top:14px;font:500 34px/1.2 'Poppins',sans-serif;letter-spacing:.06em;}}
.it{{display:inline-block;margin:0 6px}}
.dot{{display:inline-block;margin:0 4px;opacity:.8}}
.grid{{display:grid;grid-template-columns:auto auto;column-gap:46px;row-gap:12px;margin:22px auto 0;width:max-content;text-align:left;
  font:500 29px/1.15 'Poppins',sans-serif;}}
.gi::before{{content:"✓";font-weight:700;margin-right:12px;}}
.ln{{display:block;font:700 42px/1.2 'Montserrat',sans-serif;}}
.w{{display:inline-block;white-space:pre}}
.sb{{position:absolute;left:60px;right:60px;top:236px;text-align:center;font:600 36px/1.25 'Poppins',sans-serif;{TS}}}
"""

def enter(sel, anim, t, js, dur):
    t = round(t, 3)
    if anim == "hookv":   # varian: frame 0 penuh (thumbnail) + punch pada seluruh baris
        js.append(f'tl.fromTo("{sel}",{{scale:1}},{{scale:1.1,duration:.16,ease:"power3.out",yoyo:true,repeat:1}},0.12);')
        js.append(f'tl.fromTo("{sel[:-3]}",{{y:0}},{{y:-8,duration:{round(dur,3)},ease:"none"}},0);')
        return
    if anim == "hook":   # frame 0 penuh (thumbnail) -> punch kuat pada MRSM · SMKA · SBP + denyut kedua pada "blank"
        js.append(f'tl.fromTo("{sel[:-3]}-t1",{{scale:1}},{{scale:1.12,duration:.16,ease:"power3.out",yoyo:true,repeat:1}},0.12);')
        js.append(f'tl.fromTo("{sel[:-3]}-t1",{{scale:1}},{{scale:1.06,duration:.18,ease:"power2.out",yoyo:true,repeat:1,immediateRender:false}},{round(w(5),3)});')
        js.append(f'tl.fromTo("{sel[:-3]}",{{y:0}},{{y:-8,duration:{round(dur,3)},ease:"none"}},0);')
        return
    m = {
     "rise":   ('{opacity:0,y:28,filter:"blur(6px)"}', '{opacity:1,y:0,filter:"blur(0px)",duration:.6,ease:"power3.out"}'),
     "blur":   ('{opacity:0,scale:1.08,filter:"blur(14px)"}', '{opacity:1,scale:1,filter:"blur(0px)",duration:.7,ease:"power2.out"}'),
     "slideL": ('{opacity:0,x:-46}', '{opacity:1,x:0,duration:.65,ease:"power3.out"}'),
     "slideR": ('{opacity:0,x:46}', '{opacity:1,x:0,duration:.65,ease:"power3.out"}'),
     "mask":   ('{clipPath:"inset(0% 100% 0% 0%)"}', '{clipPath:"inset(0% 0% 0% 0%)",duration:.8,ease:"power2.inOut"}'),
     "drop":   ('{opacity:0,y:-26}', '{opacity:1,y:0,duration:.6,ease:"power3.out"}'),
     "words":  ('{opacity:0,y:20}', '{opacity:1,y:0,duration:.5,ease:"power3.out"}'),
     "lines":  ('{opacity:1}', '{opacity:1,duration:.01}'),
     "pop":    ('{opacity:0,scale:.6}', '{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}'),
     "zoom":   ('{opacity:0,scale:1.35,filter:"blur(8px)"}', '{opacity:1,scale:1,filter:"blur(0px)",duration:.55,ease:"expo.out"}'),
     "flip":   ('{opacity:0,rotationX:-80,transformPerspective:700}', '{opacity:1,rotationX:0,duration:.6,ease:"power3.out"}'),
    }[anim]
    js.append(f'tl.fromTo("{sel}",{m[0]},{m[1]},{t});')
    js.append(f'tl.fromTo("{sel[:-3]}",{{y:0}},{{y:-8,duration:{round(dur,3)},ease:"none"}},{t});')

def esc(s): return html.escape(s)

def build_gfx_v():
    """Varian: gaya editing sendiri (pipeline/styles.py), overlay satu baris, tiada subtitle."""
    import styles
    st = CFG["style"]
    body, js, sfx = styles.render(EL, st)
    if st == "reel": body.insert(0, '<div id="topgrad"></div>')
    doc = f"""<template>
<style>#gfx{{{{position:absolute;inset:0;}}}}{styles.CSS[st]}</style>
<div id="gfx" data-composition-id="gfx" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{chr(10).join(body)}
</div>
<script>
const tl = gsap.timeline({{{{ paused: true }}}});
{chr(10).join(js)}
window.__timelines["gfx"] = tl;
</script>
</template>
"""
    return doc.replace("{{", "{").replace("}}", "}"), sfx

def build_gfx():
    if CFG: return build_gfx_v()
    body, js, sfx = [], [], []
    for n, e in enumerate(EL):
        i = f"o{n}"; st, en = e["s"], e["e"]; d = round(en - st, 3)
        parts = []
        if e["pre"]: parts.append(f'<span class="pre" id="{i}-pre">{esc(e["pre"])}</span>')
        fsz = f' style="font-size:{e["fs"]}px;white-space:nowrap"' if e.get("fs") else ""
        if e["title"]: parts.append(f'<span class="tt"{fsz}>' + "<br>".join(f'<span class="tl tl{k}" id="{i}-t{k}">{esc(x)}</span>' for k, x in enumerate(e["title"].split("|"))) + '</span>')
        if e["sub"]: parts.append(f'<span class="sub" id="{i}-sub">{esc(e["sub"])}</span>')
        if e["items"]:
            its = []
            for j, (tx, _) in enumerate(e["items"]):
                if j: its.append(f'<span class="dot" id="{i}-d{j}">·</span>')
                its.append(f'<span class="it" id="{i}-i{j}">{esc(tx)}</span>')
            parts.append(f'<span class="items">{"".join(its)}</span>')
        if e["grid"]:   # 2 lajur, isi ikut susunan lajur
            half = (len(e["grid"]) + 1) // 2; order = [k for r in range(half) for k in (r, r + half) if k < len(e["grid"])]
            parts.append('<div class="grid">' + "".join(f'<span class="gi" id="{i}-g{k}">{esc(e["grid"][k][0])}</span>' for k in order) + "</div>")
        if e["lines"]:
            parts += [f'<span class="ln" id="{i}-l{k}">{esc(t)}</span>' for k, t in enumerate(e["lines"])]
        body.append(f'<div id="{i}" class="clip ov {e["cls"]}" data-start="{st}" data-duration="{d}" data-track-index="{2+n%2}" style="top:{e["y"]}px">'
                    f'<div class="in" id="{i}-in">{"".join(parts)}</div></div>')
        enter(f"#{i}-in", e["anim"], st, js, d)
        if e["pre"]:
            js.append(f'tl.fromTo("#{i}-pre",{{opacity:0,y:-8}},{{opacity:.95,y:0,duration:.45,ease:"power2.out"}},{round(st+.05,3)});')
        if e["sub"] and e["anim"] != "hook":
            js.append(f'tl.fromTo("#{i}-sub",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{round(st+.35,3)});')
        for j, (_, t) in enumerate(e["items"] or []):
            t0 = round(max(st + .3, t - .05), 3)
            js.append(f'tl.fromTo("#{i}-i{j}",{{opacity:0,y:14,filter:"blur(4px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.4,ease:"power3.out"}},{t0});')
            if j: js.append(f'tl.fromTo("#{i}-d{j}",{{opacity:0}},{{opacity:.8,duration:.3}},{t0});')
        for k, (_, t) in enumerate(e["grid"] or []):
            js.append(f'tl.fromTo("#{i}-g{k}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.35,ease:"power2.out"}},{round(t,3)});')
        for k, _ in enumerate(e["lines"] or []):
            js.append(f'tl.fromTo("#{i}-l{k}",{{opacity:0,y:22,filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.55,ease:"power3.out"}},{round(st+k*.55,3)});')
        if e["sfx"]: sfx.append([st, e["sfx"]])
        if not e["final"]:
            js.append(f'tl.to("#{i}-in",{{opacity:0,filter:"blur(6px)",duration:.3,ease:"power2.in"}},{round(en-.32,3)});')
    # subtitle baru: disorok semasa logo/hook kedua (sama dengan suara -> tak double)
    hide = [(0.0, INTRO_END), (EL[-1]["s"], DUR + 1)]   # hook: teks hook + tulisan dinding sahaja (tak serabut)
    for n, (a, b, text) in enumerate(SUBS):
        s0 = w(a) - .03
        s1 = (w(SUBS[n + 1][0]) - .03) if n + 1 < len(SUBS) and w(SUBS[n + 1][0]) - we(b) < .6 else we(b) + .25
        if any(h0 - .05 < s0 < h1 for h0, h1 in hide): continue
        if s1 <= s0 + .3: s1 = (w(SUBS[n + 1][0]) - .03) if n + 1 < len(SUBS) else s0 + 1.0   # perkataan di sempadan potongan
        for h0, h1 in hide:
            if s0 < h0 < s1: s1 = h0 - .02          # jangan terbawa ke bahagian logo
        s0, s1 = round(s0, 3), round(min(s1, DUR), 3)
        i = f"s{n}"
        body.append(f'<div id="{i}" class="clip sb" data-start="{s0}" data-duration="{round(s1-s0,3)}" data-track-index="{10+n%2}">{esc(text)}</div>')
        js.append(f'tl.fromTo("#{i}",{{opacity:0,y:8,scale:.97}},{{opacity:1,y:0,scale:1,duration:.16,ease:"power2.out"}},{s0});')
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
    from PIL import Image
    L0, L1 = LOGO or (-99, -99); LD = round(L1 - L0, 3)
    logos = []
    for k, (f, lw, cx) in enumerate([("logo-mrsm", 230, 195), ("logo-smka", 290, 540), ("logo-sbp", 280, 888)] if LOGO else []):
        iw, ih = Image.open(f"{PROJ}/assets/{f}.png").size; lh = round(lw * ih / iw)
        logos.append(f'<img id="lg{k}" class="clip lg" src="assets/{f}.png" data-start="{L0}" data-duration="{LD}" data-track-index="{6+k}" '
                     f'style="left:{round(cx-lw/2)}px;top:{round(335-lh/2)}px;width:{lw}px;height:{lh}px" />')
    js = ['tl.set("#cam",{scale:1,transformOrigin:"50% 58%"},0);']
    marks = [0] + [e["s"] for e in EL[1:]] + [DUR]
    for k in range(len(marks) - 1):
        a, b = round(marks[k], 3), round(marks[k + 1], 3)
        z0, z1 = (1.0, 1.035) if k % 2 == 0 else (1.035, 1.0)
        ir = "" if k == 0 else ",immediateRender:false"
        js.append(f'tl.fromTo("#cam",{{scale:{z0}}},{{scale:{z1},duration:{round(b-a,3)},ease:"sine.inOut"{ir}}},{a});')
    js.append('tl.fromTo("#punch",{scale:1.10},{scale:1,duration:.55,ease:"expo.out"},0);')   # hook: zoom-in pantas
    for c in CUTS:
        js.append(f'tl.fromTo("#inner",{{scale:1.06,filter:"blur(8px)"}},{{scale:1,filter:"blur(0px)",duration:.32,ease:"expo.out",immediateRender:false}},{round(c,3)});')
    # jump cut -> punch-in bergilir (bukan dalam B-roll produk / logo)
    acc, last, alt = 0.0, -9, 0
    for k, (lab, a, b) in enumerate(PIECES):
        acc_next = acc + (b - a) / SPEED
        if k and acc - last > 1.2 and not (B0 - .1 <= acc <= B1 + .1) and not (L0 - .1 <= acc <= L1 + .1) and acc not in CUTS:
            alt ^= 1; last = acc
            js.append(f'tl.set("#punch",{{scale:{1.05 if alt else 1.0}}},{round(acc,3)});')
        acc = acc_next
    for k in range(3 if LOGO else 0):
        js.append(f'tl.fromTo("#lg{k}",{{opacity:0,scale:.82,y:14}},{{opacity:1,scale:1,y:0,duration:.5,ease:"back.out(1.6)"}},{round(L0+.05+k*.14,3)});')
        js.append(f'tl.to("#lg{k}",{{opacity:0,duration:.22,ease:"power1.in"}},{round(L1-.26,3)});')
    js.append(f'tl.fromTo("#fade",{{opacity:0}},{{opacity:1,duration:.5,ease:"power1.in"}},{round(DUR-.5,3)});')
    ff = "\n".join(f"@font-face{{font-family:'{f}';src:url('assets/fonts/{f}-{wt}.woff2') format('woff2');font-weight:{wt};font-display:block}}"
                   for f, wt in [("Montserrat", 600), ("Montserrat", 700), ("Poppins", 500)])
    if CFG:
        import styles
        ff += "\n" + "\n".join(f"@font-face{{font-family:'{f}';src:url('assets/fonts/{fn}') format('woff2');font-weight:{wt};font-display:block}}" for f, fn, wt in styles.FONTS)
    ff += "\n@font-face{font-family:'Poppins';src:url('assets/fonts/Poppins-600.woff2') format('woff2');font-weight:600;font-display:block}"
    plate = f'<img id="plate" class="clip" src="assets/plate-logo.png" data-start="{L0}" data-duration="{LD}" data-track-index="5" />\n' if LOGO else ""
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
#inner, #punch {{ position:absolute; inset:0; }}
#punch {{ transform-origin:50% 45%; }}
#aroll {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; object-fit:cover; }}
.lg {{ position:absolute; filter:drop-shadow(0 3px 6px rgba(0,0,0,.30)); }}
#plate {{ position:absolute; left:70px; top:216px; width:995px; height:284px; }}
#fade {{ position:absolute; inset:0; background:#000; opacity:0; z-index:40; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<div id="cam"><div id="inner"><div id="punch"><video id="aroll" class="clip" src="assets/aroll{SUFFIX}.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="1" playsinline data-has-audio="true"></video>
{plate}{chr(10).join(logos)}</div></div></div>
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
    json.dump(sfx, open(f"{HERE}/sfx{SUFFIX}.json", "w"))
    open(f"{PROJ}/index.html", "w").write(build_root())
    print("ok dur", DUR, "overlays", len(EL), "subs", len(SUBS), "sfx", len(sfx))
    for e in EL: print(f'{e["s"]:6.2f}-{e["e"]:6.2f} ({e["e"]-e["s"]:.1f}s) {e["title"] or e["lines"]}')
