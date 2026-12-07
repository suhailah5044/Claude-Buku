#!/usr/bin/env python3
"""5 gaya edit berbeza dari footage yang sama (Set Buku Sains AI Comic Lab).

Pengguna: "olahkan pelbagai jenis edit, tulisan kecilkan sikit, nak cantik (bukan basic), JANGAN ganggu buku,
cari kawasan kosong sahaja, buat pelbagai gaya". Footage = buku penuh skrin hampir setiap shot, jadi tulisan
TIDAK diletak atas footage langsung: masa tulisan keluar, footage jadi bingkai (buku nampak penuh, tiada crop)
dan tulisan duduk di ruang kosong luar bingkai (latar = footage sama dikaburkan). Tiada muzik; suara anak intro;
SFX buku & menulis (pipeline/sfx.py).

  v1 Tulisan Tangan  : polaroid condong, Caveat + Inter, conteng/garis bawah dilukis, transisi "gambar jatuh"
  v2 Editorial       : bingkai asimetri kanan, Fraunces italic + Inter, teks menegak di tepi, potong 36 s
  v3 Lab Notes       : penuh skrin + bingkai 'viewfinder', JetBrains Mono + Plus Jakarta, taip huruf, speed ramp selak
  v4 Kaca Halus      : penuh skrin, zoom-out lembut bila teks keluar, Plus Jakarta + Inter, pil kaca nipis
  v5 Majalah         : bingkai garis berganda, Playfair italic + Inter, transisi selak ke tepi, versi pendek 28 s
Guna: python3 pipeline/variants.py [v1 ...]  -> variants/<v>/ (index.html, sfx.json, assets/)
"""
import json, os, subprocess, sys, shutil, random
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
W, H, FPS = 1080, 1920, 30
SRC_DUR = 39.6667
CUTS = [5.7, 8.67, 18.1, 21.73, 26.63, 34.1]
MOVE_SFX = [(5.55, "pageturn"), (7.45, "pageturn"), (8.67, "pageturn"), (10.95, "pageturn"), (18.10, "pageturn"),
            (21.60, "slide"), (26.63, "pageturn"), (27.70, "pageturn"), (28.62, "pageturn"), (29.52, "pageturn"),
            (30.55, "riffle"), (32.30, "pageturn"), (34.10, "slide"), (36.55, "slide"), (36.95, "thud")]

# ---------------- beat (masa SUMBER) ----------------
# k, mula, tamat, layout ('in' = bingkai biasa, 'low' = bingkai rendah: ruang atas lebih besar untuk gambar/senarai)
BEATS = [("hook", 0.0, 5.45, "in"), ("age", 7.55, 8.62, "in"), ("qa", 8.75, 10.9, "in"), ("komik", 12.4, 17.6, "in"),
         ("ai", 18.15, 22.15, "low"), ("usp", 22.3, 26.5, "low"), ("selak", 27.6, 30.85, "in"), ("sci", 31.0, 33.95, "in"),
         ("set", 34.25, 35.7, "in"), ("end", 35.8, SRC_DUR, "low")]
USP_T = [22.6, 23.3, 24.1, 24.95]
SELAK_T = [27.75, 28.65, 29.55]

TXT = {   # ayat berbeza setiap gaya (semua dari USP pengguna)
 "v1": dict(hook=("Belajar sains,", "cara komik!"), age=("untuk anak", "7 tahun +"), qa=("soalan & jawapan", "senang faham"),
            komik=("ilustrasi", "warna-warni"), ai=("AI Tips", "+ penerangan lebih mendalam"), usp_h="kenapa anak suka",
            usp=["fun Q&A learning", "colourful illustrations", "AI tips & extensions", "boost curiosity"],
            selak=["selak", "baca", "faham!"], sci=("bina", "pemikiran saintifik"), set=("2 buku", "Physics + Chemistry"),
            end=("Set 2 buku", "7 tahun ke atas")),
 "v2": dict(hook=("AI Comic Lab — Fizik & Kimia", "Sains, dalam bentuk komik."), age=("Sesuai untuk", "kanak-kanak 7 tahun+"),
            qa=("Fun Q&A learning", "Soalan & jawapan yang mudah."), komik=("Colourful illustrations", "Lebih menarik, lebih engaging."),
            ai=("AI Tips & Extensions", "Tip tambahan & penerangan mendalam."), usp_h="Kelebihan",
            usp=["Sains dalam bentuk komik", "Konsep Q&A interaktif", "AI tips & extensions", "Galakkan anak meneroka"],
            selak=["Selak.", "Baca.", "Faham."], sci=("Build scientific thinking", "Bantu pemikiran saintifik."),
            set=("Physics + Chemistry", "Dua buku, satu set."), end=("Set 2 buku · 7 tahun+", "Fun learning.")),
 "v3": dict(hook=("eksperimen_01", "sains + komik = seronok"), age=("umur", "7+ tahun"), qa=("format", "Q&A interaktif"),
            komik=("visual", "komik berwarna"), ai=("bonus", "AI tips + AI extension"), usp_h="hasil_ujikaji",
            usp=["fun learning", "boost curiosity", "explore science", "scientific thinking"],
            selak=["selak", "baca", "faham"], sci=("output", "pemikiran saintifik"), set=("set", "physics + chemistry"),
            end=("2 books set", "kids 7+")),
 "v4": dict(hook=("AI Comic Lab", "sains dalam bentuk komik"), age=("Suitable for kids", "7 tahun +"), qa=("Fun Q&A", "soalan & jawapan mudah"),
            komik=("Belajar sains", "cara komik"), ai=("AI Tips & Extensions", "penerangan lebih mendalam"), usp_h="kenapa anak suka",
            usp=["Colourful illustrations", "Fun Q&A learning", "AI tips & extensions", "Boost kids' curiosity"],
            selak=["selak,", "baca,", "faham."], sci=("Build", "scientific thinking"), set=("Physics + Chemistry", "2 books set"),
            end=("Set 2 buku", "7 tahun+")),
 "v5": dict(hook=("Vol. 01 — Set Buku Sains", "Science, made fun."), age=("Edisi kanak-kanak", "7 tahun ke atas"),
            qa=("No. 01", "Q&A yang interaktif"), komik=("No. 02", "Sains dalam bentuk komik"), ai=("No. 03", "AI tips & extensions"),
            usp_h="Dalam set ini", usp=["Ilustrasi berwarna-warni", "Fun learning", "Boost curiosity", "Scientific thinking"],
            selak=["selak", "baca", "faham"], sci=("No. 04", "Scientific thinking"), set=("Physics + Chemistry", "2 books set."),
            end=("Set 2 buku", "Kids 7+")),
}

CFG = {   # layout bingkai + segmen potongan (sumber a, b, laju)
 "v1": dict(segs=[(0, SRC_DUR, 1)], always=True, inset=dict(s=.70, y=360, r=6, border=16, rot=True), low=dict(s=.56, y=690),
            tr="drop", anim="write"),
 "v2": dict(segs=[(0, 11.2, 1), (12.2, 15.6, 1), (18.0, SRC_DUR, 1)], always=True, inset=dict(s=.72, y=350, r=10, right=True),
            low=dict(s=.58, y=680, right=True), tr="rise", anim="mask"),
 "v3": dict(segs=[(0, 26.6, 1), (26.6, 34.0, 1.6), (34.0, SRC_DUR, 1)], always=False, inset=dict(s=.74, y=350, r=0, brackets=True),
            low=dict(s=.6, y=660, brackets=True), tr="zoom", anim="type"),
 "v4": dict(segs=[(0, SRC_DUR, 1)], always=False, inset=dict(s=.74, y=340, r=44), low=dict(s=.6, y=670), tr="zoom", anim="soft"),
 "v5": dict(segs=[(0, 8.65, 1), (8.67, 10.9, 1), (12.4, 15.0, 1), (18.1, 20.8, 1), (21.6, 25.2, 1), (27.3, 30.4, 1), (34.05, SRC_DUR, 1)],
            always=True, inset=dict(s=.70, y=370, r=0, double=True), low=dict(s=.56, y=700, double=True), tr="slide", anim="spread"),
}

FONTS = {"v1": [("Caveat", "caveat-latin-600-normal", 600), ("Caveat", "caveat-latin-700-normal", 700), ("Inter", "inter-latin-500-normal", 500)],
         "v2": [("Fraunces", "fraunces-latin-400-italic", 400, "italic"), ("Fraunces", "fraunces-latin-300-normal", 300), ("Inter", "inter-latin-500-normal", 500)],
         "v3": [("JBM", "jetbrains-mono-latin-500-normal", 500), ("PJS", "plus-jakarta-sans-latin-700-normal", 700)],
         "v4": [("PJS", "plus-jakarta-sans-latin-700-normal", 700), ("Inter", "inter-latin-500-normal", 500), ("Inter", "inter-latin-400-normal", 400)],
         "v5": [("Playfair", "playfair-display-latin-500-italic", 500, "italic"), ("Playfair", "playfair-display-latin-400-normal", 400), ("Inter", "inter-latin-500-normal", 500)]}

# ---------------- masa: sumber -> output ----------------
def mapper(segs):
    outs, o = [], 0.0
    for a, b, sp in segs:
        outs.append((a, b, sp, o)); o += (b - a) / sp
    def m(t, clamp=False):
        for a, b, sp, o0 in outs:
            if a - 1e-6 <= t <= b + 1e-6: return round(o0 + (t - a) / sp, 3)
        if clamp:   # masa dalam bahagian yang dibuang -> mula segmen seterusnya
            for a, b, sp, o0 in outs:
                if t < a: return round(o0, 3)
            return round(o, 3)
        return None
    return m, round(o, 3), outs

def make_footage(v, segs, out_dir):
    src = f"{PROJ}/assets/footage.mp4"
    parts, fl = [], []
    for i, (a, b, sp) in enumerate(segs):
        fl.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps=30[s{i}]"); parts.append(f"[s{i}]")
    fc = ";".join(fl) + ";" + "".join(parts) + f"concat=n={len(segs)}:v=1:a=0,format=yuv420p,setparams=color_trc=bt709:color_primaries=bt709:colorspace=bt709[v]"
    fo = f"{out_dir}/assets/footage.mp4"; bo = f"{out_dir}/assets/bg.mp4"
    if not os.path.exists(fo):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
                        "-g", "30", "-color_trc", "bt709", "-color_primaries", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", fo], check=True)
    if not os.path.exists(bo):   # latar kabur (footage sama), sedikit gelap supaya tulisan putih jelas
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", fo, "-vf", "scale=216:384,boxblur=14:2,eq=brightness=-0.10:saturation=0.85,scale=1080:1920,format=yuv420p,setparams=color_trc=bt709:color_primaries=bt709:colorspace=bt709",
                        "-c:v", "libx264", "-crf", "24", "-preset", "medium", "-g", "30", "-color_trc", "bt709", "-color_primaries", "bt709", "-colorspace", "bt709", fo.replace("footage", "bg")], check=True)

# ---------------- HTML setiap gaya ----------------
def esc(s): return s.replace("&", "&amp;").replace("'", "&#39;")

def text_html(v, k, T, region):
    """region = (x0, y0, x1, y1) ruang kosong untuk teks (luar bingkai). Kembali html (div.el)."""
    x0, y0, x1, y1 = region
    t = T[k] if k in T else None
    ww = x1 - x0
    if v == "v1":
        def blk(a, b, extra=""):
            return (f'<div class="b1" style="left:{x0}px;top:{y0}px;width:{ww}px;text-align:center">'
                    f'<div class="sm">{esc(a)}</div><div class="hw"><span class="wr">{esc(b)}</span></div>'
                    f'<svg class="ul" viewBox="0 0 300 20" preserveAspectRatio="none"><path d="M4 12 C 80 4, 160 18, 296 8"/></svg>{extra}</div>')
    elif v == "v2":
        def blk(a, b, extra=""):
            return (f'<div class="b2" style="left:{x0}px;top:{y0}px;width:{ww}px"><div class="cap2"><span class="ln"></span><span class="m"><span>{esc(a)}</span></span></div>'
                    f'<div class="ser"><span class="m"><span>{esc(b)}</span></span></div>{extra}</div>')
    elif v == "v3":
        def blk(a, b, extra=""):
            return (f'<div class="b3" style="left:{x0}px;top:{y0}px;width:{ww}px"><div class="mono">[ {esc(a)} ]</div>'
                    f'<div class="ty"><span class="tw" data-txt="{esc(b)}"></span><span class="cur"></span></div>{extra}</div>')
    elif v == "v4":
        def blk(a, b, extra=""):
            return (f'<div class="b4" style="left:{x0}px;top:{y0}px;width:{ww}px;text-align:center"><span class="pill">{esc(a)}</span>'
                    f'<div class="tt4">{esc(b)}</div>{extra}</div>')
    else:
        def blk(a, b, extra=""):
            return (f'<div class="b5" style="left:{x0}px;top:{y0}px;width:{ww}px;text-align:center"><div class="kick">{esc(a)}</div>'
                    f'<div class="pf">{esc(b)}</div><div class="rule"></div>{extra}</div>')
    if k in ("hook", "age", "qa", "komik", "sci", "set"):
        return blk(*t)
    if k == "selak":
        words = T["selak"]
        if v == "v3":
            inner = " ".join(f'<span class="sw" id="sw{i}">{esc(w)}</span>' for i, w in enumerate(words))
            return f'<div class="b3" style="left:{x0}px;top:{y0}px;width:{ww}px"><div class="mono">[ cara guna ]</div><div class="ty">{inner}</div></div>'
        cls = {"v1": "hw", "v2": "ser", "v4": "tt4", "v5": "pf"}[v]
        inner = "&nbsp; ".join(f'<span class="sw" id="sw{i}">{esc(w)}</span>' for i, w in enumerate(words))
        al = "left" if v == "v2" else "center"
        return f'<div class="bs" style="left:{x0}px;top:{y0 + 20}px;width:{ww}px;text-align:{al}"><div class="{cls}">{inner}</div></div>'
    if k == "usp":
        rows = "".join(f'<div class="ur" id="ur{i}"><span class="mk">{["✓", "—", "›", "·", "0" + str(i + 1)][["v1", "v2", "v3", "v4", "v5"].index(v)] if v != "v5" else "0" + str(i + 1)}</span>{esc(r)}</div>'
                       for i, r in enumerate(T["usp"]))
        head = {"v1": f'<div class="hw" style="font-size:52px">{esc(T["usp_h"])}</div>',
                "v2": f'<div class="cap2"><span class="ln"></span>{esc(T["usp_h"])}</div>',
                "v3": f'<div class="mono">[ {esc(T["usp_h"])} ]</div>', "v4": f'<span class="pill">{esc(T["usp_h"])}</span>',
                "v5": f'<div class="kick">{esc(T["usp_h"])}</div>'}[v]
        al = "center" if v in ("v1", "v4", "v5") else "left"
        return (f'<div class="bu u{v}" style="left:{x0}px;top:{y0}px;width:{ww}px;height:{y1-y0}px;text-align:{al};display:flex;flex-direction:column;justify-content:center;'
                f'align-items:{"center" if al=="center" else "flex-start"}"><div>{head}</div><div class="ul2">{rows}</div></div>')
    if k in ("ai", "end"):
        img = "img4997" if k == "ai" else "img5002"
        a, b = t
        side = 300
        ph = f'<div class="ph p{v}" style="background-image:url(assets/img/{img}.jpg);width:{side}px;height:{side}px"></div>'
        # gambar kiri + teks kanan dalam ruang atas
        if v == "v3":
            tx = f'<div class="mono">[ {esc(a)} ]</div><div class="ty"><span class="tw" data-txt="{esc(b)}"></span><span class="cur"></span></div>'
        elif v == "v1":
            tx = f'<div class="sm">{esc(a if k=="end" else "bonus")}</div><div class="hw" style="font-size:58px">{esc(b if k=="end" else a)}</div>' + ("" if k == "end" else f'<div class="sm" style="margin-top:2px">{esc(b)}</div>')
        elif v == "v2":
            tx = f'<div class="cap2"><span class="ln"></span>{esc(a)}</div><div class="ser" style="font-size:40px">{esc(b)}</div>'
        elif v == "v4":
            tx = f'<span class="pill">{esc(a)}</span><div class="tt4" style="font-size:38px">{esc(b)}</div>'
        else:
            tx = f'<div class="kick">{esc(a)}</div><div class="pf" style="font-size:44px">{esc(b)}</div>'
        return (f'<div class="bi" style="left:{x0}px;top:{y0}px;width:{ww}px;height:{y1-y0}px;justify-content:center">{ph}<div class="bit">{tx}</div></div>')
    return ""

CSS = {
 "v1": """
.b1,.bs,.bu,.bi{position:absolute}
.sm{font:500 21px Inter;letter-spacing:.2em;text-transform:uppercase;opacity:.9}
.hw{font-family:Caveat;font-weight:700;font-size:70px;line-height:1.02;margin-top:2px}
.ul{display:block;width:62%;height:16px;margin:2px auto 0}
.ul path{fill:none;stroke:#fff;stroke-width:3.2;stroke-linecap:round;stroke-dasharray:320;stroke-dashoffset:320}
.ur{font-family:Caveat;font-weight:600;font-size:46px;line-height:1.12}
.ur .mk{display:inline-block;width:34px;font-weight:700}
.ul2{display:inline-block;text-align:left;margin-top:6px}
.bi{display:flex;align-items:center;gap:26px}
.ph{flex:none;border-radius:4px;background-size:cover;background-position:center;border:8px solid #fff;box-shadow:0 14px 30px rgba(0,0,0,.35);transform:rotate(-3deg)}
""",
 "v2": """
.b2,.bs,.bu,.bi{position:absolute}
.cap2{font:500 17px Inter;letter-spacing:.28em;text-transform:uppercase;display:flex;align-items:center;gap:14px;opacity:.95}
.cap2 .ln{display:inline-block;width:46px;height:1.5px;background:#fff;transform-origin:left}
.ser{font-family:Fraunces;font-style:italic;font-weight:400;font-size:50px;line-height:1.08;margin-top:10px;letter-spacing:-.01em}
.m{display:inline-block;overflow:hidden;vertical-align:bottom}.m>span{display:inline-block}
.ur{font-family:Fraunces;font-weight:300;font-size:33px;line-height:1.3}
.ur .mk{display:inline-block;width:40px;opacity:.7}
.ul2{margin-top:10px}
.bi{display:flex;align-items:center;gap:28px}
.ph{flex:none;border-radius:8px;background-size:cover;background-position:center;box-shadow:0 14px 30px rgba(0,0,0,.35)}
.vert{position:absolute;left:58px;top:960px;transform:translate(-50%,-50%) rotate(-90deg);font:500 15px Inter;letter-spacing:.5em;text-transform:uppercase;opacity:.75;white-space:nowrap}
""",
 "v3": """
.b3,.bs,.bu,.bi{position:absolute}
.mono{font-family:JBM;font-weight:500;font-size:21px;letter-spacing:.08em;opacity:.85}
.ty{font-family:PJS;font-weight:700;font-size:54px;letter-spacing:-.02em;margin-top:8px;line-height:1.1}
.cur{display:inline-block;width:3px;height:46px;background:#fff;margin-left:6px;vertical-align:-4px}
.ur{font-family:JBM;font-weight:500;font-size:30px;line-height:1.5}
.ur .mk{display:inline-block;width:34px;opacity:.7}
.ul2{margin-top:8px}
.sw{opacity:.2}
.bi{display:flex;align-items:center;gap:26px}
.ph{flex:none;background-size:cover;background-position:center;outline:1.5px solid rgba(255,255,255,.9);outline-offset:6px}
.brk{position:absolute;width:44px;height:44px;border:0 solid #fff}
""",
 "v4": """
.b4,.bs,.bu,.bi{position:absolute}
.pill{display:inline-block;font:500 17px Inter;letter-spacing:.22em;text-transform:uppercase;padding:9px 18px;border-radius:99px;
  background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.45);backdrop-filter:blur(10px)}
.tt4{font-family:PJS;font-weight:700;font-size:50px;letter-spacing:-.03em;line-height:1.06;margin-top:14px}
.ur{font:400 29px Inter;line-height:1.5}
.ur .mk{display:inline-block;width:26px;opacity:.6}
.ul2{display:inline-block;text-align:left;margin-top:12px}
.bi{display:flex;align-items:center;gap:26px}
.ph{flex:none;border-radius:22px;background-size:cover;background-position:center;border:1.5px solid rgba(255,255,255,.6)}
""",
 "v5": """
.b5,.bs,.bu,.bi{position:absolute}
.kick{font:500 18px Inter;letter-spacing:.42em;text-transform:uppercase;opacity:.9}
.pf{font-family:Playfair;font-style:italic;font-weight:500;font-size:60px;line-height:1.05;margin-top:10px}
.rule{width:70px;height:1.5px;background:#fff;margin:16px auto 0}
.ur{font-family:Playfair;font-weight:400;font-size:38px;line-height:1.32}
.ur .mk{display:inline-block;width:44px;font:500 15px Inter;letter-spacing:.12em;opacity:.8;vertical-align:4px}
.ul2{display:inline-block;text-align:left;margin-top:10px}
.bi{display:flex;align-items:center;gap:28px}
.ph{flex:none;background-size:cover;background-position:center;outline:1.5px solid #fff;outline-offset:8px}
""",
}

def build(v):
    C, T = CFG[v], TXT[v]
    m, DUR, outs = mapper(C["segs"])
    DUR = round(DUR, 3)
    P = f"{PROJ}/variants/{v}"
    os.makedirs(f"{P}/assets/img", exist_ok=True); os.makedirs(f"{P}/assets/fonts", exist_ok=True)
    for d in ("img", "fonts"):
        for f in os.listdir(f"{PROJ}/assets/{d}"):
            dst = f"{P}/assets/{d}/{f}"
            if not os.path.exists(dst): os.link(f"{PROJ}/assets/{d}/{f}", dst)
    for f in ("hyperframes.json", "package.json"): shutil.copy(f"{PROJ}/{f}", P)
    json.dump({"name": f"buku-fizik-kimia-{v}"}, open(f"{P}/meta.json", "w"))
    make_footage(v, C["segs"], P)

    # --- beat dalam masa output
    beats = []
    for k, s, e, lay in BEATS:
        s2 = m(s); e2 = m(e)
        if s2 is None: s2 = m(s, clamp=True)
        if e2 is None:   # tamat dalam bahagian yang dibuang -> tamat di hujung segmen yang ada s
            seg = next(o for o in outs if o[0] - 1e-6 <= s <= o[1] + 1e-6) if m(s) is not None else None
            e2 = round(seg[3] + (seg[1] - seg[0]) / seg[2], 3) if seg else None
        if e2 is None or e2 - s2 < 0.9: continue
        beats.append(dict(k=k, s=s2, e=min(e2, DUR), lay=lay))
    cuts = []
    for c in sorted(set([round(o[3], 3) for o in outs[1:]] + [x for x in (m(c) for c in CUTS) if x is not None])):
        if not cuts or c - cuts[-1] > 0.5: cuts.append(c)   # buang cut berganda (sambungan potongan ~ cut asal)

    # --- geometri bingkai
    def geo(mode):
        if mode == "full": return dict(s=1, x=0, y=0)
        g = C["inset"] if mode == "in" else C["low"]
        s = g["s"]; x = (W - W * s) / 2
        if g.get("right"): x = W - W * s - 46
        return dict(s=s, x=round(x, 1), y=g["y"])
    def region(mode):
        g = geo(mode)
        if mode == "low": return (110, 175, 970, g["y"] - 40)
        if C["inset"].get("right"): return (150, 170, 1010, g["y"] - 30)
        return (110, 165, 970, g["y"] - 30)

    js, sfx = [], []
    # layout keyframes
    cur = "in" if True else "full"
    js.append(f'gsap.set("#cam",{{x:{geo("in")["x"]},y:{geo("in")["y"]},scale:{geo("in")["s"]}}});')
    timeline = []   # (t, mode)
    for i, b in enumerate(beats):
        want = b["lay"]
        if b["s"] > 0.01: timeline.append((round(b["s"] - 0.45, 3), want))
        nxt = beats[i + 1]["s"] if i + 1 < len(beats) else None
        if not C["always"] and (nxt is None or nxt - b["e"] > 1.3) and b["e"] < DUR - 0.5:
            timeline.append((round(b["e"] + 0.05, 3), "full"))
        elif C["always"] and nxt is not None and nxt - b["e"] > 1.3:
            timeline.append((round(b["e"] + 0.05, 3), "in"))
    prev = "in"
    for t, mode in timeline:
        if mode == prev: continue
        g = geo(mode)
        js.append(f'tl.to("#cam",{{x:{g["x"]},y:{g["y"]},scale:{g["s"]},duration:.5,ease:"power3.inOut"}},{max(t,0)});')
        prev = mode
    # transisi pada cut (pada #fx dalam bingkai)
    rnd = random.Random(7)
    for c in cuts:
        if c < 0.3 or c > DUR - 0.3: continue
        if C["tr"] == "drop":
            r = rnd.choice([-3.2, -2, 2.4, 3.4])
            js.append(f'tl.fromTo("#fx",{{y:-90,rotation:{r},opacity:.0}},{{y:0,rotation:{r/3:.2f},opacity:1,duration:.42,ease:"back.out(1.4)",immediateRender:false}},{c});')
        elif C["tr"] == "rise":
            js.append(f'tl.fromTo("#fx",{{y:70,opacity:.2}},{{y:0,opacity:1,duration:.45,ease:"power3.out",immediateRender:false}},{c});')
        elif C["tr"] == "zoom":
            js.append(f'tl.fromTo("#fx",{{scale:1.09,filter:"blur(10px)"}},{{scale:1,filter:"blur(0px)",duration:.38,ease:"expo.out",immediateRender:false}},{c});')
        else:
            d = rnd.choice([1, -1])
            js.append(f'tl.fromTo("#fx",{{x:{d*260},skewX:{-d*4},opacity:.3}},{{x:0,skewX:0,opacity:1,duration:.42,ease:"power3.out",immediateRender:false}},{c});')
    if C["tr"] == "drop":   # polaroid sentiasa condong sikit, tukar arah setiap cut
        js.append('gsap.set("#fx",{rotation:-1.2});')

    # --- teks
    els = []
    for i, b in enumerate(beats):
        k, s, e = b["k"], b["s"], b["e"]
        reg = region(b["lay"])
        if k == "hook": s = 0.0
        html = text_html(v, k, T, reg)
        eid = f"e{i}"
        els.append(f'<div class="el" id="{eid}"{"" if k == "hook" else " style=\"opacity:0\""}>{html}</div>')
        a = C["anim"]
        ts = s if k == "hook" else s + 0.1
        if k != "hook":
            js.append(f'tl.fromTo("#{eid}",{{opacity:0}},{{opacity:1,duration:.3,ease:"power1.out"}},{ts});')
        # animasi dalaman ikut gaya (hook: statik, nampak penuh dari frame 0)
        if k == "hook":
            js.append(f'document.querySelectorAll("#{eid} .tw").forEach(el=>el.textContent=el.dataset.txt);')
            js.append(f'tl.to("#{eid} .ul path",{{strokeDashoffset:0,duration:.5,ease:"power2.out"}},0.4);')
        elif a == "write":
            js.append(f'tl.fromTo("#{eid} .hw, #{eid} .bit",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:.7,ease:"power1.inOut"}},{ts});')
            js.append(f'tl.to("#{eid} .ul path",{{strokeDashoffset:0,duration:.45,ease:"power2.out"}},{ts+0.6});')
        elif a == "mask":
            js.append(f'tl.fromTo("#{eid} .m>span",{{yPercent:110}},{{yPercent:0,duration:.6,ease:"power3.out",stagger:.12}},{ts});')
            js.append(f'tl.fromTo("#{eid} .ln",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power2.out"}},{ts});')
        elif a == "type":
            js.append(f'(function(){{const el=document.querySelector("#{eid} .tw"); if(!el) return; const s=el.dataset.txt; const o={{n:0}};'
                      f'tl.to(o,{{n:s.length,duration:{min(0.9, 0.045*20)},ease:"none",onUpdate:()=>{{el.textContent=s.slice(0,Math.round(o.n))}}}},{ts});'
                      f'el.textContent="";}})();')
            js.append(f'tl.fromTo("#{eid} .cur",{{opacity:1}},{{opacity:0,duration:.25,repeat:{int((e-ts)/0.5)},yoyo:true,ease:"steps(1)"}},{ts});')
        elif a == "soft":
            js.append(f'tl.fromTo("#{eid} > div",{{y:18,filter:"blur(6px)"}},{{y:0,filter:"blur(0px)",duration:.55,ease:"power2.out"}},{ts});')
        else:
            js.append(f'tl.fromTo("#{eid} .pf, #{eid} .kick",{{scaleX:1.18,opacity:0,filter:"blur(6px)"}},{{scaleX:1,opacity:1,filter:"blur(0px)",duration:.7,ease:"power3.out",stagger:.1}},{ts});')
            js.append(f'tl.fromTo("#{eid} .rule",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power2.out"}},{ts+0.3});')
        if k in ("ai", "end"):
            js.append(f'tl.fromTo("#{eid} .ph",{{scale:.85,rotation:{-8 if v=="v1" else 0}}},{{scale:1,rotation:{-3 if v=="v1" else 0},duration:.6,ease:"back.out(1.5)"}},{ts});')
        if e < DUR - 0.05:
            js.append(f'tl.to("#{eid}",{{opacity:0,duration:.28,ease:"power1.in"}},{round(e-0.28,3)});')
        # bunyi menulis ikut gaya (bertukar)
        wsnd = {"v1": "scribble", "v2": "underline", "v3": "tick", "v4": "tick", "v5": "underline"}[v]
        if k != "hook": sfx.append([ts, wsnd if k not in ("ai", "end") else "pageturn"])
        if k == "usp":
            for j, st in enumerate(USP_T):
                t2 = m(st)
                if t2 is None: continue
                js.append(f'tl.fromTo("#ur{j}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:.4,ease:"power2.out"}},{t2});')
                sfx.append([t2, "tick"])
            js.append(f'gsap.set(".ur",{{opacity:0}});')
        if k == "selak":
            for j, st in enumerate(SELAK_T):
                t2 = m(st)
                if t2 is None: continue
                js.append(f'tl.fromTo("#sw{j}",{{opacity:.2}},{{opacity:1,duration:.22,ease:"power1.out"}},{t2});')
            js.append('gsap.set(".sw",{opacity:.2});')
    sfx.append([0.10, "scribble_soft"])
    for t, kk in MOVE_SFX:
        t2 = m(t)
        if t2 is not None: sfx.append([t2, kk])
    for o in outs[1:]:   # sambungan potongan baru -> selak
        if not any(abs(o[3] - x[0]) < 0.25 for x in sfx): sfx.append([o[3], "pageturn"])

    deco = ""
    if C["inset"].get("brackets"):
        deco = ('<div id="brk" style="position:absolute;inset:0;pointer-events:none">' +
                "".join(f'<div class="brk" style="{p}"></div>' for p in [
                    "left:-22px;top:-22px;border-left-width:5px;border-top-width:5px", "right:-22px;top:-22px;border-right-width:5px;border-top-width:5px",
                    "left:-22px;bottom:-22px;border-left-width:5px;border-bottom-width:5px", "right:-22px;bottom:-22px;border-right-width:5px;border-bottom-width:5px"]) + "</div>")
    frame_css = ""
    g = C["inset"]
    if g.get("border"): frame_css = f"#fx{{box-shadow:0 0 0 {g['border']/g['s']:.0f}px #fff, 0 30px 60px rgba(0,0,0,.45);border-radius:{g['r']}px}}"
    elif g.get("double"): frame_css = "#fx{box-shadow:0 30px 60px rgba(0,0,0,.45)}#fx::after{content:'';position:absolute;inset:-34px;border:3px solid #fff;pointer-events:none}"
    else: frame_css = f"#fx{{border-radius:{g['r']}px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.4)}}"
    vert = f'<div class="vert">AI Comic Lab &nbsp;·&nbsp; Physics + Chemistry</div>' if v == "v2" else ""
    font = "".join(f"@font-face{{font-family:'{f[0]}';src:url(assets/fonts/{f[1]}.woff2) format('woff2');font-weight:{f[2]};font-style:{f[3] if len(f) > 3 else 'normal'};}}" for f in FONTS[v])
    doc = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8" /><meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{font}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#111}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;color:#fff;font-family:Inter,sans-serif}}
#bg{{position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover}}
#shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.30) 0%,rgba(0,0,0,.12) 40%,rgba(0,0,0,.18) 100%)}}
#cam{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;transform-origin:0 0}}
#fx{{position:absolute;inset:0;transform-origin:50% 50%}}
#fx video{{position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover;border-radius:inherit}}
{frame_css}
.el{{position:absolute;inset:0;pointer-events:none;text-shadow:0 2px 16px rgba(0,0,0,.35)}}
{CSS[v]}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<video id="bg" src="assets/bg.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="1" class="clip" muted playsinline></video>
<div id="shade"></div>
<div id="cam"><div id="fx">
<video id="ft" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="2" class="clip" muted playsinline></video>
{deco}
</div></div>
{vert}
{chr(10).join(els)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>
"""
    open(f"{P}/index.html", "w").write(doc)
    json.dump(sorted(sfx), open(f"{P}/sfx.json", "w"))
    json.dump(dict(dur=DUR, beats=beats, cuts=cuts, timeline=timeline), open(f"{P}/plan.json", "w"), indent=1)
    print(v, f"{DUR}s", "beats", len(beats), "cuts", len(cuts), "sfx", len(sfx))

if __name__ == "__main__":
    for v in (sys.argv[1:] or list(CFG)):
        build(v)
