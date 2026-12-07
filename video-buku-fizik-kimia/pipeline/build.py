#!/usr/bin/env python3
"""Set Buku Sains AI Comic Lab (Fizik & Kimia) - satu video TikTok, ikut storyboard (storyboard/storyboard.png).

- Footage asal pengguna (dah diedit): HLG -> SDR terus (tiada filter), +0.7 s pegang frame akhir -> assets/footage.mp4
- Suara anak 0-4.95 s sahaja (potong sebelum "is made of"), selebihnya SFX (tiada muzik)
- Teks putih sahaja: Plus Jakarta Sans 700 (tajuk) + Inter 500/600 (eyebrow & senarai), kaca asap nipis
- Animasi lembut (~50%): fade + naik sikit + blur; transisi zoom-blur pada cut footage
Guna: python3 pipeline/build.py  -> index.html + sfx.json
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
W, H, DUR = 1080, 1920, 39.65
CUTS = [5.7, 8.67, 18.1, 21.73, 26.63, 34.1]          # cut dalam footage (scene detect)

ICON = {
 'palette': '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.6-.8 1.6-1.6 0-1.4-1.2-1.6-1.2-2.8 0-.9.7-1.6 1.6-1.6H17a4 4 0 0 0 4-4C21 6.5 17 3 12 3z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4V5z"/><path d="M12 8.5a1.6 1.6 0 1 1 1.6 1.6c-.6 0-1.6.4-1.6 1.4"/>',
 'bulb': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 'search': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
}
def row(i, ic, t):
    return (f'<div class="row" id="{i}"><svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#fff" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICON[ic]}</svg><span>{t}</span></div>')

# (id, mula, tamat, html, sfx-masuk)
EL = [
 ("hook", 0.0, 5.45, '<div class="box" style="left:120px;top:280px"><div class="eb">AI Comic Lab &middot; Fizik &amp; Kimia</div>'
                      '<div class="tt" style="font-size:78px;margin-top:12px">sains dalam<br>bentuk komik.</div></div>', None),
 ("age", 7.62, 8.62, '<div class="box" style="left:150px;top:1060px"><div class="eb sm">Suitable for kids</div>'
                     '<div class="tt" style="font-size:76px">7 tahun+</div></div>', "tick"),
 ("qa", 8.80, 10.85, '<div class="box" style="left:430px;top:300px"><div class="eb sm">Fun Q&amp;A learning</div>'
                     '<div class="tt" style="font-size:58px">soalan &amp; jawapan<br>mudah faham.</div></div>', "scribble"),
 ("komik", 12.40, 17.70, '<div class="box" style="left:130px;top:1130px"><div class="eb sm">Belajar sains</div>'
                         '<div class="tt" style="font-size:60px">cara komik.</div></div>', "scribble"),
 ("ai", 18.15, 22.15, '<div class="card" style="left:560px;top:1000px"><div class="ph" style="background-image:url(assets/img/img4997.jpg)"></div>'
                      '<div class="box cap"><b>AI Tips &amp; Extensions</b><br>tip &amp; penerangan lebih mendalam</div></div>', "pageturn"),
 ("usp", 22.25, 26.50, '<div class="box" style="left:130px;top:330px"><div class="eb sm">Kelebihan dia</div>'
                       '<div class="tt" style="font-size:54px;margin:4px 0 18px">kenapa anak suka</div>'
                       + row("r1", "palette", "Colourful illustrations") + row("r2", "chat", "Fun Q&amp;A learning")
                       + row("r3", "bulb", "AI tips &amp; extensions") + row("r4", "search", "Boost kids&#39; curiosity") + '</div>', None),
 ("selak", 27.70, 30.80, '<div class="box" style="left:600px;top:330px"><div class="tt" style="font-size:58px;line-height:1.08">'
                         '<span id="w1">selak,</span><br><span id="w2">baca,</span><br><span id="w3">faham.</span></div></div>', None),
 ("sci", 31.00, 33.95, '<div class="box" style="left:560px;top:290px"><div class="eb sm">Build</div>'
                       '<div class="tt" style="font-size:60px">scientific<br>thinking.</div></div>', "underline"),
 ("set", 34.25, 35.70, '<div class="box" style="left:540px;top:280px;transform:translateX(-50%);text-align:center;white-space:nowrap">'
                       '<div class="eb">Physics + Chemistry</div><div class="tt" style="font-size:72px;margin-top:6px">2 books set.</div></div>', "thud"),
 ("end", 35.78, DUR, '<div class="box" style="left:115px;top:270px;text-align:center;padding:18px 22px 18px"><div class="ph sq" style="background-image:url(assets/img/img5002.jpg)"></div>'
                     '<div class="eb sm" style="margin-top:12px;font-size:17px;letter-spacing:.22em">Set 2 buku<br>7 tahun+</div></div>', "tick"),
]
SUB = {"usp": [("r1", 22.55, "tick"), ("r2", 23.25, "tick"), ("r3", 24.10, "tick"), ("r4", 24.95, "tick")],
       "selak": [("w1", 27.80, None), ("w2", 28.70, None), ("w3", 29.60, None)]}
# bunyi gerakan footage (selak kertas / whoosh) - bertukar-tukar
MOVE_SFX = [(5.55, "pageturn"), (7.45, "pageturn"), (8.67, "pageturn"), (10.95, "pageturn"), (18.10, "pageturn"),
            (21.60, "slide"), (26.63, "pageturn"), (27.70, "pageturn"), (28.62, "pageturn"), (29.52, "pageturn"), (30.55, "riffle"),
            (32.30, "pageturn"), (34.10, "slide"), (36.55, "slide"), (36.95, "thud")]

def build():
    font = "".join(f"@font-face{{font-family:'{f}';src:url(assets/fonts/{fn}.woff2) format('woff2');font-weight:{w};}}"
                   for f, fn, w in [("PJS", "plus-jakarta-sans-latin-700-normal", 700), ("PJS", "plus-jakarta-sans-latin-800-normal", 800),
                                    ("Inter", "inter-latin-500-normal", 500), ("Inter", "inter-latin-600-normal", 600)])
    js, sfx = [], []
    # transisi footage: zoom-blur pada setiap cut
    for i, t in enumerate(CUTS):
        ir = ",immediateRender:false"
        if t == 21.73:
            js.append(f'tl.fromTo("#cam",{{filter:"blur(0px)"}},{{filter:"blur(9px)",duration:.12,ease:"power1.in",yoyo:true,repeat:1{ir}}},{t-0.12});')
        else:
            js.append(f'tl.fromTo("#cam",{{scale:1.09,filter:"blur(10px)"}},{{scale:1,filter:"blur(0px)",duration:.38,ease:"expo.out"{ir}}},{t});')
    js.append('tl.fromTo("#pun",{scale:1},{scale:1.035,duration:.16,ease:"expo.out",yoyo:true,repeat:1,immediateRender:false},34.27);')  # zoom punch kecil
    js.append('tl.fromTo("#pun",{scale:1},{scale:1.03,duration:.16,ease:"expo.out",yoyo:true,repeat:1,immediateRender:false},24.97);')
    for k, s, e, html, snd in EL:
        if k == "hook":   # nampak penuh dari frame 0 (thumbnail), drift perlahan
            js.append(f'tl.fromTo("#{k} .box",{{y:0}},{{y:-10,duration:{e},ease:"sine.inOut"}},0);')
        else:
            js.append(f'tl.fromTo("#{k}",{{opacity:0,y:26,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.5,ease:"power2.out"}},{s});')
        if e < DUR - 0.01:
            js.append(f'tl.to("#{k}",{{opacity:0,y:-14,filter:"blur(6px)",duration:.3,ease:"power1.in"}},{round(e-0.3,3)});')
        if snd: sfx.append([s, snd])
        for sid, st, ss in SUB.get(k, []):
            if k == "selak":
                js.append(f'tl.fromTo("#{sid}",{{opacity:.18}},{{opacity:1,duration:.25,ease:"power1.out"}},{st});')
            else:
                js.append(f'tl.fromTo("#{sid}",{{opacity:0,x:-18}},{{opacity:1,x:0,duration:.4,ease:"power2.out"}},{st});')
            if ss: sfx.append([st, ss])
    js.append('tl.fromTo("#ai .ph",{scale:.92},{scale:1,duration:.6,ease:"back.out(1.6)"},18.15);')
    js.append('tl.fromTo("#end .ph",{scale:.92},{scale:1,duration:.6,ease:"back.out(1.6)"},35.78);')
    sfx += [[t, k] for t, k in MOVE_SFX]
    sfx.append([0.10, "scribble_soft"])   # pensel halus bawah suara anak
    els = "\n".join(f'<div class="el" id="{k}"{"" if k == "hook" else " style=\"opacity:0\""}>{html}</div>' for k, s, e, html, snd in EL)
    sets = ""
    doc = f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{font}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; color:#fff; font-family:'Inter',sans-serif; }}
#pun, #cam {{ position:absolute; inset:0; transform-origin:50% 50%; }}
#cam video {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; object-fit:cover; }}
.el {{ position:absolute; inset:0; z-index:20; pointer-events:none; }}
.box {{ position:absolute; background:rgba(25,25,28,.26); backdrop-filter:blur(12px); -webkit-backdrop-filter:blur(12px);
  border:1.5px solid rgba(255,255,255,.28); border-radius:26px; padding:22px 30px 24px;
  text-shadow:0 2px 14px rgba(0,0,0,.35); }}
.eb {{ font:600 22px 'Inter'; letter-spacing:.3em; text-transform:uppercase; opacity:.92; }}
.eb.sm {{ font-size:19px; }}
.tt {{ font-family:'PJS'; font-weight:700; letter-spacing:-.025em; line-height:1.05; }}
.row {{ display:flex; align-items:center; gap:16px; margin-top:12px; font:600 30px 'Inter'; white-space:nowrap; }}
.card {{ position:absolute; width:380px; }}
.ph {{ width:380px; height:380px; border-radius:22px; background-size:cover; background-position:center;
  border:3px solid rgba(255,255,255,.85); box-shadow:0 18px 40px rgba(0,0,0,.35); }}
.ph.sq {{ width:240px; height:240px; margin:0 auto; }}
.box.cap {{ position:relative; margin-top:14px; padding:14px 20px; border-radius:18px; font:500 24px 'Inter'; line-height:1.35; }}
.box.cap b {{ font:600 28px 'Inter'; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<div id="pun"><div id="cam">
<video id="ft" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="1" class="clip" muted playsinline></video>
</div></div>
{els}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{sets}
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
    open(f"{PROJ}/index.html", "w").write(doc)
    json.dump(sorted(sfx), open(f"{PROJ}/sfx.json", "w"))
    print("ok", len(EL), "overlay,", len(sfx), "sfx")

if __name__ == "__main__":
    build()
