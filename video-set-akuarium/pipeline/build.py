#!/usr/bin/env python3
"""Set Akuarium Lengkap - 5 video Shopee Video (9:16, 1080x1920, 30 fps) dari satu footage 21 s (Aquarium.mp4, pembekal).
Footage tiada suara -> audio asal dibuang, SFX sahaja (tukar-tukar: whoosh tiap shot baru, pop/bubble/click/toing tiap overlay).
Gaya Kuning kecil (kotak gelap + border kuning mustard). Teks di ruang dinding atas tangki (y 180-620), elak y<150 & y>1550.
Warna footage tak diubah (scale lanczos 720p -> 1080p sahaja).

Setiap video berbeza KESELURUHAN (konsep, susunan, kelajuan, caption, animasi masuk, peralihan):
  v01 Before->After + langkah 1-4      v02 Timer 15 saat (main 1x)      v03 Rewind
  v04 Detail + senarai isi set          v05 Split sebelum/selepas

Guna: SRC=/path/Aquarium.mp4 python3 pipeline/build.py [vNN ...]
"""
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import style as S
W, H, FPS = 1080, 1920, 30
SRC = os.environ.get("SRC", "/tmp/claude-0/s/061253616111/scratchpad/dl/src.mov")
A = f"{PROJ}/assets"
fr = lambda t: round(round(t * FPS) / FPS, 4)

# ---------- aset ----------
def clip(a, b, sp=1.0, rev=False):
    name = f"c_{a:05.2f}_{b:05.2f}_{sp:.2f}{'_r' if rev else ''}.mp4"
    p = f"{A}/{name}"
    if not os.path.exists(p):
        vf = ("reverse," if rev else "") + f"setpts=PTS/{sp},scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", SRC, "-an", "-vf", vf,
                        "-c:v", "libx264", "-crf", "12", "-preset", "fast", p], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                             capture_output=True, text=True).stdout)
    return name, d

def still(t, name):
    p = f"{A}/{name}"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", SRC, "-frames:v", "1",
                        "-vf", f"scale={W}:{H}:flags=lanczos", "-q:v", "1", p], check=True)
    return name

def split_img():
    """Kiri = sebelum, kanan = selepas: tangki + KABINET penuh (produk = kabinet). Panel 520x768 atas latar kabur gelap.
    Ruang y 150-500 untuk hook; label SEBELUM/SELEPAS atas panel."""
    p = f"{A}/split.jpg"
    if not os.path.exists(p):
        bef, aft = f"{A}/before.jpg", f"{A}/after.jpg"
        fc = ("[1]boxblur=40:3,eq=brightness=-0.28[bg];"
              "[0]crop=840:1240:30:680,scale=520:768:flags=lanczos,pad=532:780:6:6:color=0xFFC21A[a];"
              "[1]crop=840:1240:20:680,scale=520:768:flags=lanczos,pad=532:780:6:6:color=0xFFC21A[b];"
              "[bg][a]overlay=4:560[t];[t][b]overlay=544:560")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bef, "-i", aft, "-filter_complex", fc, "-q:v", "1", p], check=True)
    return "split.jpg"

# Tetingkap sumber yang bersih (saat dalam footage asal)
SEG = dict(empty=(0.0, 1.4), pour=(1.4, 2.5), sand=(2.5, 4.4), ship=(8.0, 9.4), fill=(9.4, 15.5),
           full=(15.5, 18.2), end=(20.6, 21.13))

def V(seg, sp=1.0, rev=False, a=None, b=None, **kw):
    a0, b0 = SEG[seg] if seg else (a, b)
    return dict(kind="v", a=a0, b=b0, sp=sp, rev=rev, **kw)
def I(img, d, **kw):
    return dict(kind="i", img=img, d=d, **kw)

# Pusat tangki/kapal dalam bingkai 1080x1920 (transform-origin untuk zoom)
O_TANK = "45% 55%"; O_CAB = "45% 88%"; O_CAB0 = "45% 92%"; O_SHIP = "45% 57%"; O_SHIP_A = "38% 58%"   # kapal dalam still siap / klip kering

# Produk = KABINET AKUARIUM (Solid Wood Aquarium Cabinet, Heavy Duty Fish Tank Stand, Storage, Tempered Glass).
# Font lain setiap video (pengguna: "pelbagaikan font"): (font paparan hook/tajuk/caption besar, font caption kecil, faktor saiz hook)
FONTS = {
    "v01": ("League Gothic", "Montserrat", 1.45),
    "v02": ("Archivo Black", "Poppins", 0.95),
    "v03": ("Playfair Display", "Outfit", 1.0),
    "v04": ("Oswald", "Nunito", 1.2),
    "v05": ("Poppins", "Oswald", 1.0),
}
def font_css(disp, body):
    up = "" if disp != "Playfair Display" else "font-style:italic;"
    return (f"#gfx{{font-family:'{body}',sans-serif;}}"
            f".hook .ln,.cap.big .g,.tt,#timer{{font-family:'{disp}',sans-serif;{up}letter-spacing:.01em;}}"
            + (".hook .ln,.cap.big .g,.tt{font-weight:400;letter-spacing:.03em;}" if disp == "League Gothic" else "")
            + (".hook .ln,.cap.big .g,.tt{font-weight:400;}" if disp == "Archivo Black" else "")
            + (".hook .ln,.cap.big .g,.tt{font-weight:700;letter-spacing:.02em;}" if disp == "Oswald" else "")
            + (".cap .g{font-weight:600;letter-spacing:.02em;}" if body == "Oswald" else "")
            + (".cap.big .g{font-size:52px;}.tt{font-size:52px;}" if disp == "League Gothic" else ""))

def VIDEOS():
    bef = still(3.2, "before.jpg"); aft = still(21.0, "after.jpg"); full = still(17.2, "full.jpg")
    spl = split_img()
    return {
    # ---------------- v01: Before -> After + 4 sebab ----------------
    "v01": dict(anim="pop", shots=[
        I(aft, 1.9, mv=({"scale": 1.16}, {"scale": 1.0}), o=O_CAB),
        V("empty", 1.0, tr="zoomblur", mv=({"scale": 1.12}, {"scale": 1.2}), o=O_CAB0),
        V("pour", 1.3, tr="whipL"),
        V("ship", 1.1, tr="whipR", mv=({"scale": 1.0}, {"scale": 1.1}), o=O_CAB),
        V("fill", 2.0, tr="zoomblur"),
        V("full", 2.0, tr="spin", mv=({"scale": 1.0}, {"scale": 1.12}), o=O_CAB),
        V("end", 1.0, tr="zoomblur"),
        I(aft, 3.6, tr="flash", mv=({"scale": 1.0}, {"scale": 1.14}), o=O_CAB),
    ], els=lambda T: [
        dict(k="hook", label="KABINET AKUARIUM", lines=["TANGKI BESAR?", "KABINET NI *TAHAN*"], s=0, e=T[1], y=230, sfx="ov"),
        dict(k="card", num="1", title="KAYU SOLID", s=T[1] + .1, e=T[3], y=330),
        dict(k="card", num="2", title="HEAVY DUTY", s=T[3] + .1, e=T[4], y=330),
        dict(k="card", num="3", title="TAMPUNG TANGKI PENUH AIR", s=T[4] + .1, e=T[5], y=330),
        dict(k="card", num="4", title="KEMAS & MODEN", s=T[5] + .1, e=T[7], y=330),
        dict(k="cap", text="KABINET *KAYU SOLID*", big=True, s=T[7] + .15, e=T[7] + 1.7, y=330, sfx="ov"),
        dict(k="cap", text="JOM UPGRADE *KABINET*!", big=True, s=T[7] + 1.8, e=T[8], y=330, sfx="ov", final=True),
    ], punch=lambda T: [(T[7] + .2, 1.06)]),

    # ---------------- v02: Timer - main 1x, 15 saat penuh ----------------
    "v02": dict(anim="slide", timer=True, shots=[
        I(bef, 1.6, mv=({"scale": 1.0}, {"scale": 1.08}), o=O_CAB0),
        V("empty", 1.0, tr="flash"), V("pour", 1.0, tr="zoomblur"), V("sand", 1.0, tr="whipL"),
        V("ship", 1.0, tr="whipR"), V("fill", 1.0, tr="zoomblur"), V("full", 1.0, tr="spin"), V("end", 1.0, tr="zoomblur"),
        I(aft, 2.9, tr="flash", mv=({"scale": 1.12}, {"scale": 1.0}), o=O_CAB),
    ], els=lambda T: [
        dict(k="hook", label="KABINET HEAVY DUTY", lines=["15 SAAT", "TENGOK DIA *TAHAN*"], s=0, e=T[1], y=230),
        dict(k="cap", text="KABINET *KAYU SOLID*", s=T[1] + .2, e=T[4] - .1, y=430, sfx="ov"),
        dict(k="cap", text="TAMPUNG *TANGKI BESAR*", s=T[4] + .1, e=T[5] - .1, y=430, sfx="ov"),
        dict(k="cap", text="ISI AIR *PENUH*", s=T[5] + .3, e=T[6] - .1, y=430, sfx="ov"),
        dict(k="cap", text="TETAP *STABIL*", s=T[6] + .1, e=T[8], y=430, sfx="ov"),
        dict(k="cap", text="KABINET *HEAVY DUTY*!", big=True, s=T[8] + .15, e=T[8] + 1.5, y=330, sfx="ov"),
        dict(k="cap", text="NAK KABINET *MACAM NI*?", big=True, s=T[8] + 1.6, e=T[9], y=330, sfx="ov", final=True),
    ], punch=lambda T: [(T[8] + .2, 1.07)]),

    # ---------------- v03: Rewind ----------------
    "v03": dict(anim="drop", shots=[
        I(aft, 1.7, mv=({"scale": 1.0}, {"scale": 1.1}), o=O_CAB),
        V(None, 13.0, rev=True, a=0.0, b=21.13, tr="flash"),
        V(None, 1.6, a=0.0, b=2.5, tr="zoomblur", mv=({"scale": 1.15}, {"scale": 1.05}), o=O_CAB0),
        V("ship", 1.1, tr="whipL", mv=({"scale": 1.12}, {"scale": 1.0}), o=O_SHIP),
        V("fill", 2.6, tr="spin"),
        V("full", 1.8, tr="whipR"),
        V("end", 1.0, tr="zoomblur"),
        I(full, 1.6, tr="flash", mv=({"scale": 1.05}, {"scale": 1.2}), o=O_CAB),
        I(aft, 2.0, tr="zoomblur", mv=({"scale": 1.08}, {"scale": 1.0}), o=O_CAB),
    ], els=lambda T: [
        dict(k="hook", label="SOLID WOOD CABINET", lines=["KABINET AKUARIUM", "YANG *NAMPAK MEWAH*"], s=0, e=T[1], y=230),
        dict(k="cap", text="« *REWIND* DARI MULA", s=T[1] + .05, e=T[2], y=330, sfx="ov"),
        dict(k="cap", text="KABINET *KAYU SOLID*", s=T[2] + .15, e=T[3], y=330, sfx="ov"),
        dict(k="cap", text="TANGKI BESAR? *NO HAL*", s=T[3] + .1, e=T[4], y=330, sfx="ov"),
        dict(k="cap", text="ISI AIR, *TETAP KUKUH*", s=T[4] + .2, e=T[6], y=330, sfx="ov"),
        dict(k="cap", text="ADA RUANG *STORAGE*", big=True, s=T[7] + .1, e=T[8], y=330, sfx="ov"),
        dict(k="cap", text="JOM DAPATKAN *KABINET NI*!", big=True, s=T[8] + .1, e=T[9], y=330, sfx="ov", final=True),
    ], punch=lambda T: [(T[7] + .15, 1.06)]),

    # ---------------- v04: Detail + kenapa kabinet ni ----------------
    "v04": dict(anim="zoom", shots=[
        I(aft, 2.0, mv=({"scale": 1.0}, {"scale": 1.25}), o=O_CAB),
        V("full", 1.5, tr="whipL", mv=({"scale": 1.15}, {"scale": 1.0}), o=O_CAB),
        V("ship", 1.0, tr="zoomblur", mv=({"scale": 1.1}, {"scale": 1.2}), o=O_CAB),
        V(None, 1.0, a=0.0, b=2.5, tr="whipR", mv=({"scale": 1.2}, {"scale": 1.1}), o=O_CAB0),
        V("fill", 3.0, tr="spin"),
        V("end", 1.0, tr="zoomblur"),
        I(aft, 4.2, tr="flash", mv=({"scale": 1.0}, {"scale": 1.12}), o=O_CAB),
    ], els=lambda T: [
        dict(k="hook", label="FISH TANK CABINET", lines=["KABINET *KAYU SOLID*", "UNTUK AKUARIUM"], s=0, e=T[1], y=230),
        dict(k="cap", text="BINAAN *HEAVY DUTY*", s=T[1] + .15, e=T[2], y=330, sfx="ov"),
        dict(k="cap", text="TAMPUNG *TANGKI BESAR*", s=T[2] + .1, e=T[3], y=330, sfx="ov"),
        dict(k="cap", text="PERMUKAAN *KEMAS*", s=T[3] + .1, e=T[4], y=330, sfx="ov"),
        dict(k="cap", text="ISI AIR, *TETAP STABIL*", s=T[4] + .3, e=T[6], y=330, sfx="ov"),
        dict(k="card", num="✓", title="KENAPA KABINET NI?", s=T[6] + .15, e=T[6] + 2.7, y=300,
             items=[("Kayu Solid", T[6] + .6), ("Heavy Duty", T[6] + .9), ("Storage", T[6] + 1.2), ("Kaca Tempered", T[6] + 1.5)]),
        dict(k="cap", text="JOM *UPGRADE* SEKARANG!", big=True, s=T[6] + 2.8, e=T[7], y=330, sfx="ov", final=True),
    ], punch=lambda T: [(T[6] + .2, 1.05)]),

    # ---------------- v05: Split sebelum / selepas ----------------
    "v05": dict(anim="flip", shots=[
        I(spl, 2.4, mv=({"scale": 1.0}, {"scale": 1.04}), o="50% 50%"),
        V(None, 1.6, a=0.0, b=4.4, tr="zoomblur", mv=({"scale": 1.1}, {"scale": 1.0}), o=O_CAB0),
        V("ship", 1.2, tr="whipR"),
        V("fill", 1.8, tr="whipL"),
        V("full", 1.6, tr="zoomblur", mv=({"scale": 1.0}, {"scale": 1.12}), o=O_CAB),
        V("end", 1.0, tr="spin"),
        I(aft, 3.4, tr="flash", mv=({"scale": 1.14}, {"scale": 1.0}), o=O_CAB),
    ], els=lambda T: [
        dict(k="hook", label="KABINET AKUARIUM", lines=["KOSONG ATAU PENUH,", "*TETAP KUKUH*"], s=0, e=T[1], y=200),
        dict(k="cap", text="SEBELUM", s=.5, e=T[1], y=590, x=270, nohide=True, sfx="ov"),
        dict(k="cap", text="*SELEPAS*", s=1.0, e=T[1], y=590, x=810, nohide=True, sfx="ov"),
        dict(k="cap", text="TENGOK *PROSES* DIA", s=T[1] + .15, e=T[3], y=330, sfx="ov"),
        dict(k="cap", text="TAMPUNG *TANGKI PENUH AIR*", s=T[3] + .2, e=T[5], y=330, sfx="ov"),
        dict(k="cap", text="KABINET *KAYU SOLID*", big=True, s=T[6] + .15, e=T[6] + 1.6, y=330, sfx="ov"),
        dict(k="cap", text="HEAVY DUTY, *JOM GRAB*!", big=True, s=T[6] + 1.7, e=T[7], y=330, sfx="ov", final=True),
    ], punch=lambda T: [(T[6] + .2, 1.06)]),
    }

# ---------- HTML ----------
TRJS = {
    "zoomblur": lambda i, t: [f'tl.fromTo("{i}",{{opacity:0,scale:1.35,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.28,ease:"expo.out"}},{t});'],
    "whipL": lambda i, t: [f'tl.fromTo("{i}",{{opacity:1,x:760,filter:"blur(22px)"}},{{x:0,filter:"blur(0px)",duration:.26,ease:"power3.out"}},{t});'],
    "whipR": lambda i, t: [f'tl.fromTo("{i}",{{opacity:1,x:-760,filter:"blur(22px)"}},{{x:0,filter:"blur(0px)",duration:.26,ease:"power3.out"}},{t});'],
    "spin": lambda i, t: [f'tl.fromTo("{i}",{{opacity:0,rotation:-9,scale:1.4,filter:"blur(10px)"}},{{opacity:1,rotation:0,scale:1,filter:"blur(0px)",duration:.3,ease:"back.out(1.6)"}},{t});'],
    "flash": lambda i, t: [f'tl.fromTo("{i}",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:.2,ease:"power2.out"}},{t});',
                           f'tl.fromTo("#flash",{{opacity:0}},{{opacity:.85,duration:.07,ease:"power1.out",yoyo:true,repeat:1,immediateRender:false}},{t});'],
}

def root_html(dur, shots, punch, timer=None):
    body, js = [], []
    for n, sh in enumerate(shots):
        d = round(sh["e"] - sh["s"] + (0.3 if n + 1 < len(shots) else 0), 3)
        d = min(d, round(dur - sh["s"], 3))
        if sh["kind"] == "v":
            el = (f'<video id="b{n}" src="assets/{sh["f"]}" data-start="{sh["s"]}" data-duration="{d}" data-media-start="0" '
                  f'data-track-index="{2 + n}" class="clip" muted playsinline></video>')
        else:
            el = f'<img id="b{n}" src="assets/{sh["f"]}" data-start="{sh["s"]}" data-duration="{d}" data-track-index="{2 + n}" class="clip" />'
        body.append(f'<div class="bw" id="b{n}w" style="z-index:{2 + n}"><div class="mv" id="b{n}m" style="transform-origin:{sh.get("o", "50% 50%")}">{el}</div></div>')
        if n == 0: js.append(f'tl.set("#b{n}w",{{opacity:1}},0);')
        else: js += TRJS[sh.get("tr", "zoomblur")](f"#b{n}w", sh["s"])
        m0, m1 = sh.get("mv", ({"scale": 1.0}, {"scale": 1.04}))
        f0 = ",".join(f"{k}:{v}" for k, v in m0.items()); f1 = ",".join(f"{k}:{v}" for k, v in m1.items())
        js.append(f'tl.fromTo("#b{n}m",{{{f0}}},{{{f1},duration:{d},ease:"sine.inOut"}},{sh["s"]});')
    for i, (p, amp) in enumerate(sorted(punch)):
        ir = "" if i == 0 else ",immediateRender:false"
        js.append(f'tl.fromTo("#cam",{{scale:1}},{{scale:{amp},duration:.14,ease:"expo.out",yoyo:true,repeat:1{ir}}},{p});')
    tm = ""
    if timer:
        t0, t1 = timer
        tm = '<div id="timer"><span class="dot"></span><span id="tnum">00:00</span></div>'
        js.append(f'tl.set("#timer",{{opacity:0}},0);')
        js.append(f'tl.fromTo("#timer",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.6)"}},{t0});')
        js.append(f'const _c={{v:0}};tl.fromTo(_c,{{v:0}},{{v:{round(t1 - t0, 3)},duration:{round(t1 - t0, 3)},ease:"none",'
                  f'onUpdate:()=>{{const s=Math.min(15,Math.floor(_c.v*15/{round(t1 - t0, 3)}+1e-6));document.getElementById("tnum").textContent="00:"+String(s).padStart(2,"0");}}}},{t0});')
        js.append(f'tl.to("#timer",{{scale:1.25,duration:.15,yoyo:true,repeat:1,ease:"power2.out"}},{round(t1, 3)});')
        js.append(f'tl.to("#timer",{{opacity:0,duration:.25}},{round(t1 + 1.2, 3)});')
    return f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#0d0c0b; }}
#root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; font-family:'Montserrat',sans-serif; }}
#cam {{ position:absolute; inset:0; transform-origin:50% 55%; }}
.bw {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; opacity:0; overflow:hidden; }}
#flash {{ position:absolute; inset:0; background:#fff; opacity:0; z-index:70; pointer-events:none; }}
.mv {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; }}
.bw video, .bw img {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; object-fit:cover; }}
#timer {{ position:absolute; right:56px; top:170px; z-index:75; display:flex; align-items:center; gap:12px;
  background:rgba(16,15,18,.82); border:3px solid {S.ACC}; border-radius:999px; padding:8px 22px 10px 18px;
  color:#fff; font-weight:900; font-size:38px; font-variant-numeric:tabular-nums; box-shadow:0 10px 28px rgba(0,0,0,.4); }}
#timer .dot {{ width:16px; height:16px; border-radius:50%; background:#ff3b30; box-shadow:0 0 10px #ff3b30; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="{W}" data-height="{H}">
<div id="cam">
{chr(10).join(body)}
</div>
<div id="flash"></div>
{tm}
<div id="gfx" data-composition-id="gfx" data-composition-src="compositions/gfx.html" data-start="0" data-duration="{dur}"
  data-track-index="30" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:80"></div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""

def build(vid, cfg):
    shots, t = [], 0.0
    for sh in cfg["shots"]:
        sh = dict(sh)
        if sh["kind"] == "v":
            sh["f"], d = clip(sh["a"], sh["b"], sh["sp"], sh["rev"])
            d = d - 0.04
        else:
            sh["f"], d = sh["img"], sh["d"]
        sh["s"] = fr(t); t = fr(t + d); sh["e"] = t
        shots.append(sh)
    dur = t
    T = [sh["s"] for sh in shots] + [dur]
    els = cfg["els"](T)
    for el in els: el["e"] = min(el["e"], dur)
    P = f"{PROJ}/videos/{vid}"
    if os.path.exists(f"{P}/assets"): shutil.rmtree(f"{P}/assets")
    os.makedirs(f"{P}/assets", exist_ok=True); os.makedirs(f"{P}/compositions", exist_ok=True)
    for f in {s["f"] for s in shots}:
        os.link(f"{A}/{f}", f"{P}/assets/{f}")
    for f in ("hyperframes.json", "package.json"):
        shutil.copy(f"{PROJ}/{f}", P)
    json.dump({"name": f"set-akuarium-{vid}"}, open(f"{P}/meta.json", "w"))
    S.SOUND_ALL = "ov"; S.ANIM = cfg["anim"]
    disp, body, k = FONTS[vid]; S.FONT_CSS = font_css(disp, body); S.HOOK_K = k
    doc, sfx = S.build_gfx(els, dur=dur, y0=330)
    doc = doc.replace("<script>\nconst tl", "<script>\nwindow.__timelines = window.__timelines || {};\nconst tl")
    open(f"{P}/compositions/gfx.html", "w").write(doc)
    timer = (T[1], T[8]) if cfg.get("timer") else None
    html = root_html(dur, shots, cfg["punch"](T), timer).replace("#timer {{", "#timer {{").replace(
        "color:#fff; font-weight:900; font-size:38px;", f"color:#fff; font-family:'{disp}',sans-serif; font-weight:{400 if disp in ('Archivo Black','League Gothic') else 900}; font-size:38px;")
    open(f"{P}/index.html", "w").write(html)
    sfx = sorted(sfx + [[sh["s"], "tr"] for sh in shots[1:]])
    json.dump(sfx, open(f"{P}/sfx.json", "w"))
    json.dump(dict(dur=dur, shots=shots, els=els), open(f"{P}/plan.json", "w"), ensure_ascii=False, indent=1, default=str)
    print(vid, f"{dur:.2f}s | shots {len(shots)} | els {len(els)} | sfx {len(sfx)}", flush=True)

if __name__ == "__main__":
    os.makedirs(A, exist_ok=True)
    only = sys.argv[1:]
    for vid, cfg in VIDEOS().items():
        if only and vid not in only: continue
        build(vid, cfg)
