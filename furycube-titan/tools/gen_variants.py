#!/usr/bin/env python3
"""Generate Furycube Titan edit variants: same body, a different hook (intro) each.

Overlays are anchored to SOURCE footage time, so they follow their shot whatever the cut.
A segment used as a hook is removed from the body, so nothing repeats.
Run from the project folder:  python3 tools/gen_variants.py
"""
import re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(ROOT, "index.html")).read(), re.S).group(1)

R, L = "right:104px;", "left:76px;"
# id: (anchor_src, duration, side, style, inner_html, [anims], [sfx])
# anims: (kind, selector, offset[, arg]); sfx: (file, offset, dur, vol)
OV = {
 # ---- body ----
 "g3": (0.10, 2.04, "R", R+"top:518px", '<div id="g3a" class="sn top">PEMBELIAN PALING</div><div id="g3b" class="sr">&ldquo;berbaloi&rdquo;</div>',
        [("enter","#g3a",.06),("blur","#g3b",1.36),("leave","#g3",1.80)], []),
 "g4": (2.26, 4.30, "R", R+"top:278px", '<div id="g4a" class="sn top">FURYCUBE</div><div id="g4b" class="sr">Titan 9H</div><div id="g4c" class="ln" style="width:170px;margin-left:auto"></div>',
        [("enter","#g4a",.05),("enter","#g4b",1.40),("draw","#g4c",1.70),("leave","#g4",4.06)], []),
 "g5": (6.86, 2.52, "R", R+"top:288px", '<div id="g5a" class="sn top">DALAM 1 BOX ADA</div><div id="g5b" class="sr XL">2</div><div id="g5c" class="sn">KEPING</div>',
        [("enter","#g5a",.06),("pop","#g5b",1.88,"100% 60%"),("enter","#g5c",2.08)], [("pop2.wav",1.86,.11,.3)]),
 "g6": (16.77, 2.70, "R", R+"top:286px", '<div class="sn" style="margin:0"><span id="g6t">01 &mdash; ONE-STEP</span></div>',
        [("type","#g6t",.05),("leave","#g6",2.45)], [("tick.wav",.05,.03,.22)]),
 "i1": (16.87, 4.0, "R", "right:76px;top:336px;width:230px", '<img src="assets/img/09-one-step.jpg" alt="" />', [("card","#i1",0,60)], []),
 "i2": (20.92, 4.0, "L", "left:76px;top:470px;width:300px", '<img src="assets/img/01-furycube-box.jpg" alt="" />', [("card","#i2",0,-60)], [("whoosh1.wav",-.04,.5,.22)]),
 "g8": (23.12, 3.40, "R", R+"top:500px", '<div id="g8a" class="sr L">28&deg;</div><div id="g8b" class="sn">PRIVACY ANTI-PEEP</div><div id="g8c" class="sn" style="opacity:.85;margin-top:24px">MATTE</div><div id="g8d" class="sn" style="opacity:.85">CLEAR HD</div>',
        [("mask","#g8a",.02),("enter","#g8b",.30),("enter","#g8c",1.85),("enter","#g8d",2.10),("leave","#g8",3.14)], [("tick.wav",.02,.03,.28)]),
 "g9": (28.57, 1.45, "R", R+"top:288px", '<div id="g9a" class="sr">auto align</div><div class="sn"><span id="g9b" class="w">PRESS</span> <span id="g9c" class="w">&middot; PULL</span> <span id="g9d" class="w">&middot; SIAP</span></div>',
        [("enter","#g9a",.03),("enter","#g9b",.17),("enter","#g9c",.31),("enter","#g9d",.45),("leave","#g9",1.21)], [("whoosh2.wav",-.05,.4,.22)]),
 "g10": (41.40, 3.0, "L", L+"top:288px", '<div id="g10a" class="sr L">9H</div><div id="g10b" class="sn">HARDNESS</div><div id="g10c" class="sn soft">anti-crack<br>scratch resistant</div>',
        [("slideL","#g10a",.05),("enter","#g10b",.30),("enter","#g10c",.60),("leave","#g10",2.76)], []),
 "i3": (41.50, 4.0, "R", "right:76px;top:300px;width:250px", '<img src="assets/img/07-perfect-fit.jpg" alt="" />', [("card","#i3",0,60)], []),
 "g11": (64.30, 1.52, "L", "left:56px;top:500px", '<div id="g11a" class="sr" style="font-size:50px">mudah<br>pecah?</div><div id="g11b" class="sn" style="letter-spacing:.08em;font-size:19px">SHOCKPROOF<br>ANTI-CRACK</div>',
        [("enter","#g11a",.04),("enter","#g11b",.60),("leave","#g11",1.30)], []),
 "g12": (79.52, 2.28, "R", R+"top:288px", '<div id="g12a" class="sn top">BUY 1</div><div id="g12b" class="sr">get 1 free</div><div id="g12c" class="sn soft">selagi stok ada</div>',
        [("enter","#g12a",.05),("pop","#g12b",.24,"100% 50%"),("enter","#g12c",.50)], [("impact.wav",.22,.6,.3)]),
 # ---- hooks ----
 "g1": (61.24, 2.24, "R", R+"top:288px", '<div id="g1a" class="sn top">JANGAN BELI LAGI</div><div id="g1b" class="sr">sebelum<br>tengok ni.</div>',
        [("enter","#g1a",.04),("pop","#g1b",.34,"100% 50%"),("leave","#g1",2.0)], [("impact.wav",.32,.6,.26)]),
 "g2": (31.22, 2.30, "L", L+"top:288px", '<div id="g2a" class="sn top">KEDAI CAJ<br>MAHAL?</div><div id="g2b" class="sr" style="font-size:54px">pasang<br>sendiri je.</div>',
        [("enter","#g2a",.06),("enter","#g2b",.48),("leave","#g2",2.04)], [("pop1.wav",.48,.09,.26)]),
 "h02": (28.50, 1.60, "R", R+"top:288px", '<div id="h02a" class="sn top">TANGAN KETAR PUN</div><div id="h02b" class="sr">boleh pasang.</div>',
        [("enter","#h02a",.02),("pop","#h02b",.30,"100% 50%"),("leave","#h02",1.36)], [("pop1.wav",.30,.09,.3)]),
 "h04": (64.30, 1.52, "L", "left:56px;top:500px", '<div id="h04a" class="sn top" style="letter-spacing:.08em;font-size:19px">PHONE JATUH,<br>SCREEN RETAK?</div><div id="h04b" class="sr" style="font-size:50px">cuba<br>yang ni.</div>',
        [("enter","#h04a",.02),("enter","#h04b",.46),("leave","#h04",1.30)], [("impact.wav",.46,.6,.24)]),
 "h07": (41.36, 3.06, "L", L+"top:288px", '<div id="h07a" class="sn top">JANGAN TERTIPU<br>HARGA DIA</div><div id="h07b" class="sr" style="font-size:56px">kualiti<br>on top.</div>',
        [("enter","#h07a",.04),("blur","#h07b",.60),("leave","#h07",2.84)], [("impact.wav",.60,.6,.24)]),
 "h08": (34.72, 1.80, "L", L+"top:288px", '<div id="h08a" class="sn top">KENAPA TAK<br>TAHU AWAL?</div><div id="h08b" class="sr">berbaloi<br>gila.</div>',
        [("enter","#h08a",.04),("pop","#h08b",.42,"0% 50%"),("leave","#h08",1.60)], [("pop1.wav",.42,.09,.3)]),
 "h11": (31.22, 2.30, "L", L+"top:288px", '<div id="h11a" class="sn top">WAIT&hellip; TEMPERED GLASS</div><div id="h11b" class="sr" style="font-size:54px">auto align?!</div>',
        [("enter","#h11a",.06),("pop","#h11b",.30,"0% 50%"),("leave","#h11",2.04)], [("impact.wav",.30,.6,.24)]),
}
BODY_OV = ["g3","g4","g5","g6","i1","i2","g8","g9","g10","i3","g11","g12"]

# camera beats inside long shots: (src, scale at start of that sub-shot)
BEATS = [(0.0,1.0),(2.18,1.03),(6.78,1.0),(16.68,1.04),(19.64,1.0),(26.26,1.02)]

FULL = [(0.0,9.42),(16.68,31.12),(41.3,44.48),(63.54,65.84),(79.4,81.8)]
def body_without(a, b):
    out = []
    for s, e in FULL:
        if e <= a or s >= b: out.append((s, e))
        else:
            if s < a: out.append((s, a))
            if e > b: out.append((b, e))
    return out

VARIANTS = {
 "v1-h12":        dict(hook=[(61.24,63.50),(31.18,34.66)],         hov=["g1","g2"], body=FULL),
 "v2-solusinya":  dict(hook=[(27.72,31.12)],                       hov=["h02"], body=body_without(27.72,31.12)),
 "v3-pecah":      dict(hook=[(63.54,65.84)],                       hov=["h04"], body=body_without(63.54,65.84)),
 "v4-ontop":      dict(hook=[(41.3,44.48)],                        hov=["h07"], body=body_without(41.3,44.48)),
 "v5-berbaloi":   dict(hook=[(34.68,36.56),(31.18,34.66)],         hov=["h08","g2"], body=FULL),
 "v6-montaj":     dict(hook=[(37.2,37.55,1),(45.1,45.45,1),(55.0,55.35,1),(31.18,34.66)], hov=["h11"], body=FULL),
}

def build(name, hook, hov, body):
    segs = [(s[0], s[1], len(s) > 2) for s in hook] + [(s, e, False) for s, e in body]
    nh = len(hook)
    t, placed = 0.0, []
    for i, (s, e, muted) in enumerate(segs):
        placed.append(dict(s=s, e=e, t=round(t, 3), d=round(e - s, 3), muted=muted, hook=i < nh)); t += e - s
    total = round(t, 2)
    def out_time(src, hooks_only):
        for p in placed:
            if p["hook"] == hooks_only and p["s"] <= src < p["e"]: return p["t"] + (src - p["s"])
        return None

    vids, js, aud, html = [], [], [], []
    for i, p in enumerate(placed):
        vids.append(f'<video id="v{i}" class="clip" src="assets/footage.mp4" playsinline '
                    + ('muted ' if p["muted"] else 'data-has-audio="true" ')
                    + f'data-start="{p["t"]}" data-duration="{p["d"]}" data-media-start="{p["s"]}" data-track-index="0"></video>')
    # camera: per sub-shot slow push
    cuts = []
    for p in placed:
        cuts.append((p["t"], 1.0 if p["hook"] else None, p))
        for bs, sc in BEATS:
            if p["s"] < bs < p["e"] - .3: cuts.append((p["t"] + bs - p["s"], sc, p))
    cuts.sort(key=lambda c: c[0])
    for k, (ct, sc, p) in enumerate(cuts):
        if sc is None:
            sc = next((b[1] for b in reversed(BEATS) if b[0] <= p["s"] + .01), 1.0)
        nxt = cuts[k + 1][0] if k + 1 < len(cuts) else total
        js.append(f'push({ct:.3f},{nxt-ct:.3f},{sc});')
    js.append('tl.fromTo("#cam",{scale:1.1},{scale:1.0,duration:.3,ease:"power3.out",immediateRender:false},0);')
    # transitions at segment boundaries
    cyc = ["zoom", "whip", "flash"]; k = 0
    for i in range(1, len(placed)):
        bt = placed[i]["t"]
        if placed[i - 1]["muted"]:
            js.append(f'flash({bt:.3f},.35);'); aud.append(("whoosh2.wav", bt - .08, .4, .2))
        elif i == nh:
            js.append(f'flash({bt:.3f},.55);')
        elif placed[i]["hook"]:
            js.append(f'whip({bt:.3f});'); aud.append(("whoosh2.wav", bt - .1, .4, .26))
        else:
            kind = cyc[k % 3]; k += 1
            js.append(f'{kind}({bt:.3f});')
            if kind != "flash": aud.append(("whoosh1.wav" if kind == "zoom" else "whoosh2.wav", bt - .1, .45, .24))
    if placed[0]["muted"]: aud.append(("whoosh1.wav", 0.0, .45, .24))
    # overlays
    items = [(o, True) for o in hov] + [(o, False) for o in BODY_OV]
    busy = {"L": 0.0, "R": 0.0}  # image-card occupancy per side across cuts
    for oid, is_hook in items:
        anchor, dur, side, style, inner, anims, sfx = OV[oid]
        st = out_time(anchor, is_hook)
        if st is None: continue
        seg = next(p for p in placed if p["hook"] == is_hook and p["s"] <= anchor < p["e"])
        if not oid.startswith("i") and st < busy[side] and busy[side] - st < 1.2:
            st = busy[side] + .1  # wait for the image card on this side to leave
        if oid.startswith("i"):
            busy[side] = max(busy[side], st + dur)
        else:
            dur = min(dur, seg["t"] + seg["d"] - st - .02)
        cls = "clip img" if oid.startswith("i") else "clip ov" + (" r" if side == "R" else "")
        tr = 3 if oid.startswith("i") else 2
        html.append(f'<div id="{oid}" class="{cls}" data-start="{st:.3f}" data-duration="{dur:.3f}" data-track-index="{tr}" style="{style}">{inner}</div>')
        for a in anims:
            kind, sel, off = a[0], a[1], a[2]
            at = st + off
            if kind == "leave" and at > st + dur - .2: at = st + dur - .26
            arg = "" if len(a) < 4 else (f',"{a[3]}"' if isinstance(a[3], str) else f",{a[3]}")
            js.append(f'{kind}("{sel}",{at:.3f}{arg});')
        for f, off, d, v in sfx:
            aud.append((f, st + off, d, v))
    audio = "\n".join(f'<audio id="s{n:02d}" class="clip" src="assets/sfx/{f}" data-start="{max(0,s):.3f}" data-duration="{d}" data-volume="{v}" data-track-index="6"></audio>'
                      for n, (f, s, d, v) in enumerate(sorted(aud, key=lambda a: a[1])))
    doc = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- generated by tools/gen_variants.py ({name}); edit the generator, not this file -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{CSS}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <div id="cam">
        {chr(10).join("        " + v for v in vids).strip()}
      </div>
      <div id="flash"></div>
      {chr(10).join("      " + h for h in html).strip()}
      {audio}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const IN = {{ opacity: 0, y: 24, filter: "blur(8px)" }}, ON = {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "power3.out" }};
      const enter = (s, t) => tl.fromTo(s, IN, ON, t);
      const leave = (s, t) => tl.to(s, {{ opacity: 0, y: -14, duration: 0.24, ease: "power2.in" }}, t);
      const pop = (s, t, o) => tl.fromTo(s, {{ opacity: 0, scale: .84, transformOrigin: o }}, {{ opacity: 1, scale: 1, duration: .45, ease: "back.out(2.2)" }}, t);
      const blur = (s, t) => tl.fromTo(s, {{ opacity: 0, filter: "blur(14px)", scale: 1.06 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: .55, ease: "power2.out" }}, t);
      const draw = (s, t) => tl.fromTo(s, {{ scaleX: 0 }}, {{ scaleX: 1, duration: .6, ease: "power2.inOut" }}, t);
      const type = (s, t) => tl.fromTo(s, {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: .7, ease: "steps(13)" }}, t);
      const mask = (s, t) => tl.fromTo(s, {{ clipPath: "inset(100% 0 0 0)", y: 30 }}, {{ clipPath: "inset(0% 0 0 0)", y: 0, duration: .5, ease: "power3.out" }}, t);
      const slideL = (s, t) => tl.fromTo(s, {{ opacity: 0, x: -50 }}, {{ opacity: 1, x: 0, duration: .45, ease: "power3.out" }}, t);
      const card = (s, t, fx) => {{ tl.fromTo(s, {{ opacity: 0, x: fx, scale: .96 }}, {{ opacity: 1, x: 0, scale: 1, duration: .5, ease: "power3.out" }}, t);
                                   tl.to(s, {{ opacity: 0, scale: .97, duration: .25, ease: "power2.in" }}, t + 3.75); }};
      const push = (t, d, a) => tl.fromTo("#cam", {{ scale: a }}, {{ scale: a + .03, duration: d, ease: "none", immediateRender: false }}, t);
      const whip = t => {{ tl.fromTo("#cam", {{ x: 0, filter: "blur(0px)" }}, {{ x: -70, filter: "blur(14px)", duration: .08, ease: "power2.in", immediateRender: false }}, t - .08);
                          tl.fromTo("#cam", {{ x: 70, filter: "blur(14px)" }}, {{ x: 0, filter: "blur(0px)", duration: .14, ease: "power2.out", immediateRender: false }}, t); }};
      const zoom = t => tl.fromTo("#cam", {{ scale: 1.1 }}, {{ scale: 1.0, duration: .3, ease: "power3.out", immediateRender: false }}, t);
      const flash = (t, o = .55) => tl.fromTo("#flash", {{ opacity: o }}, {{ opacity: 0, duration: .22, ease: "power1.out", immediateRender: false }}, t);
      {chr(10).join("      " + j for j in js).strip()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    os.makedirs(os.path.join(ROOT, "variants"), exist_ok=True)
    open(os.path.join(ROOT, "variants", name + ".html"), "w").write(doc)
    return total, placed

if __name__ == "__main__":
    for n, v in VARIANTS.items():
        total, placed = build(n, **v)
        print(f"{n}: {total}s  hook=" + " + ".join(f'{p["s"]}-{p["e"]}' for p in placed if p["hook"]))
