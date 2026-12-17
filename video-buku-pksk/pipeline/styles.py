"""Gaya editing berbeza untuk setiap varian (pengguna: "tukar gaya editing", "lain-lain setiap video").
Semua: overlay SATU baris sahaja, tiada subtitle. *perkataan* = aksen kuning mustard (gaya yang ada aksen).
  kuning  (v2) Gaya Kuning: kotak gelap kecil, border kuning mustard, perkataan penting kuning, 'toing' setiap kotak
  kaca    (v3) Gaya Kaca: kotak frosted glass putih kecil, teks putih, masuk spring + kilauan kaca, SFX jarang
  reel    (v4) Gaya Reel: font condensed Anton HURUF BESAR (kecil), putih + kuning, zoom-blur masuk + punch kamera, gradient gelap atas
  algebra (v5) Gaya Algebra: teks kinetic besar tanpa kotak, perkataan muncul satu-satu (pop), aksen kuning, punch kamera"""
import html, re
ACC = "#FFC21A"
TS = "text-shadow:0 2px 6px rgba(0,0,0,.7),0 0 16px rgba(0,0,0,.45);"
FONTS = [("Montserrat", "montserrat-latin-800-normal.woff2", 800), ("Montserrat", "montserrat-latin-900-normal.woff2", 900),
         ("Anton", "anton-latin-400-normal.woff2", 400)]

CSS = {
 "kuning": f"""
.ov{{position:absolute;left:0;width:1080px;text-align:center;}}
.g{{display:inline-block;font:800 36px/1.15 'Montserrat',sans-serif;color:#fff;padding:12px 30px 14px;border-radius:999px;white-space:nowrap;
  background:rgba(16,15,18,.82);border:3.5px solid {ACC};box-shadow:0 12px 34px rgba(0,0,0,.45),0 0 22px rgba(255,194,26,.22);}}
.hook .g{{font-weight:900;padding:18px 34px 20px;border-radius:30px;border-width:4px;}}
.hi{{color:{ACC};}}""",
 "kaca": f"""
.ov{{position:absolute;left:0;width:1080px;text-align:center;}}
.g{{position:relative;overflow:hidden;display:inline-block;font:700 34px/1.2 'Montserrat',sans-serif;color:#fff;padding:13px 30px 15px;
  border-radius:22px;white-space:nowrap;background:rgba(255,255,255,.24);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);
  border:1.5px solid rgba(255,255,255,.5);box-shadow:0 10px 30px rgba(0,0,0,.18);{TS}}}
.hook .g{{font-weight:800;padding:18px 34px 20px;border-radius:28px;}}
.g .sh{{position:absolute;top:-20%;left:0;width:30%;height:140%;transform:skewX(-20deg);
  background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));}}
.hi{{color:#fff;}}""",
 "reel": f"""
.ov{{position:absolute;left:0;width:1080px;text-align:center;}}
.g{{display:inline-block;font:400 74px/1.0 'Anton',sans-serif;color:#fff;letter-spacing:.012em;text-transform:uppercase;white-space:nowrap;
  text-shadow:0 2px 6px rgba(0,0,0,.85),0 0 16px rgba(0,0,0,.7),0 6px 30px rgba(0,0,0,.6);}}
.hook .g{{font-size:88px;}}
.hi{{color:{ACC};}}
#topgrad{{position:absolute;left:0;top:0;width:1080px;height:640px;pointer-events:none;
  background:linear-gradient(180deg,rgba(10,10,12,.55) 0%,rgba(10,10,12,.22) 55%,rgba(10,10,12,0) 100%);}}""",
 "algebra": f"""
.ov{{position:absolute;left:0;width:1080px;text-align:center;}}
.g{{display:inline-block;font:900 60px/1.05 'Montserrat',sans-serif;color:#fff;white-space:nowrap;letter-spacing:-.01em;
  text-shadow:0 3px 8px rgba(0,0,0,.6),0 0 24px rgba(0,0,0,.45);}}
.hook .g{{font-size:70px;}}
.g .w{{display:inline-block;white-space:pre;}}
.hi{{color:{ACC};}}""",
}

def _words(text):
    """'Set *Combo* PKSK' -> [(perkataan, kuning?)]"""
    out = []
    for m in re.finditer(r"\*([^*]+)\*|([^*]+)", text):
        if m.group(1): out.append((m.group(1), True))
        else: out += [(w, False) for w in m.group(2).split(" ") if w]
    return out

def _fit(text, style, hook):
    n = len(text.replace("*", ""))
    if style == "reel":
        base, k = (124 if hook else 74), 0.5
    elif style == "algebra":
        base, k = (88 if hook else 60), 0.7
    else:
        base, k = (62 if hook else 38), 0.6
    room = (880 if style in ("reel", "algebra") else 820) if hook else (920 if style in ("reel", "algebra") else 860)   # hook: sebesar mungkin (paling kuat di depan)
    return min(base, int(room / (k * n)))

def render(EL, style):
    """EL: senarai overlay (s, e, title, anim, sfx, y, cls). Pulangkan (body, js, sfx)."""
    body, js, sfx = [], [], []
    n_ov = 0
    for n, e in enumerate(EL):
        i = f"o{n}"; st, en = e["s"], e["e"]; d = round(en - st, 3); hook = "hook" in e["cls"]
        ws = _words(e["title"])
        fs = _fit(e["title"], style, hook)
        if style == "algebra":
            inner = "".join(f'<span class="w{" hi" if h else ""}" id="{i}-w{k}">{html.escape(w)}{" " if k < len(ws) - 1 else ""}</span>'
                            for k, (w, h) in enumerate(ws))
        else:
            inner = " ".join(f'<span class="hi">{html.escape(w)}</span>' if h else html.escape(w) for w, h in ws)
        sh = '<i class="sh" id="%s-sh"></i>' % i if style == "kaca" else ""
        body.append(f'<div id="{i}" class="clip ov {e["cls"]}" data-start="{st}" data-duration="{d}" data-track-index="{2+n%2}" '
                    f'style="top:{e["y"]}px"><div class="g" id="{i}-in" style="font-size:{fs}px">{sh}{inner}</div></div>')
        t = round(st, 3)
        if hook:   # frame 0 penuh (thumbnail) + punch
            if style == "algebra":
                pass
            # hook paling kuat: hentak dari besar ke saiz (frame 0 dah nampak teks), denyut lagi 2x
            js.append(f'tl.fromTo("#{i}-in",{{scale:1.12}},{{scale:1,duration:.38,ease:"back.out(2.4)"}},0);')
            js.append(f'tl.fromTo("#{i}-in",{{scale:1}},{{scale:1.08,duration:.14,ease:"power2.out",yoyo:true,repeat:1,immediateRender:false}},1.05);')
            js.append(f'tl.fromTo("#{i}-in",{{scale:1}},{{scale:1.06,duration:.14,ease:"power2.out",yoyo:true,repeat:1,immediateRender:false}},2.2);')
            if style == "kaca": js.append(f'tl.fromTo("#{i}-sh",{{xPercent:-150}},{{xPercent:450,duration:.9,ease:"power2.inOut"}},0.35);')
        elif style == "kuning":
            js.append(f'tl.fromTo("#{i}-in",{{opacity:0,scale:.4,y:24}},{{opacity:1,scale:1,y:0,duration:.45,ease:"back.out(2.2)"}},{t});')
            js.append(f'tl.to("#{i}-in",{{opacity:0,scale:.85,duration:.2,ease:"power2.in"}},{round(en-.22,3)});')
        elif style == "kaca":
            js.append(f'tl.fromTo("#{i}-in",{{opacity:0,scale:.82,y:18}},{{opacity:1,scale:1,y:0,duration:.7,ease:"elastic.out(1,0.6)"}},{t});')
            js.append(f'tl.fromTo("#{i}-sh",{{xPercent:-150}},{{xPercent:450,duration:.85,ease:"power2.inOut"}},{round(t+.25,3)});')
            js.append(f'tl.to("#{i}-in",{{opacity:0,filter:"blur(6px)",duration:.25,ease:"power2.in"}},{round(en-.27,3)});')
        elif style == "reel":
            js.append(f'tl.fromTo("#{i}-in",{{opacity:0,scale:1.6,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.34,ease:"expo.out"}},{t});')
            js.append(f'tl.fromTo("#{i}-in",{{scale:1}},{{scale:1.06,duration:.14,ease:"power2.out",yoyo:true,repeat:1,immediateRender:false}},{round(t+.36,3)});')
            js.append(f'tl.to("#{i}-in",{{opacity:0,scale:.92,filter:"blur(8px)",duration:.2,ease:"power2.in"}},{round(en-.22,3)});')
        elif style == "algebra":
            for k in range(len(ws)):
                js.append(f'tl.fromTo("#{i}-w{k}",{{opacity:0,y:46,scale:.55,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",'
                          f'duration:.34,ease:"back.out(2.2)"}},{round(t+k*.09,3)});')
            js.append(f'tl.fromTo("#{i}-in",{{scale:1}},{{scale:1.08,duration:.14,ease:"power2.out",yoyo:true,repeat:1,immediateRender:false}},{round(t+len(ws)*.09+.2,3)});')
            js.append(f'tl.to("#{i}-in",{{opacity:0,y:-20,duration:.2,ease:"power2.in"}},{round(en-.22,3)});')
        js.append(f'tl.fromTo("#{i}",{{y:0}},{{y:-8,duration:{d},ease:"none"}},{t});')
        # SFX ikut gaya
        if hook: sfx.append([0.0, "boom"])                                     # hentakan di frame pertama
        if style == "kuning": sfx.append([st, "toing"])                       # bunyi setiap kotak
        elif style == "kaca":
            if hook or e["sfx"] in ("pop", "whoosh"): sfx.append([st, "pop" if (hook or e["sfx"] == "pop") else "whoosh"])   # jarang
        elif style == "reel": sfx.append([st, "whoosh" if n_ov % 2 == 0 else "tap"])
        elif style == "algebra": sfx.append([st, ["pop", "tap", "whoosh"][n_ov % 3]])
        n_ov += 1
    return body, js, sfx
