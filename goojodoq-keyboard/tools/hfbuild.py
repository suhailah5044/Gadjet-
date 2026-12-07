import json
"""Shared builder for the Goojodoq keyboard cut-downs (same look as the main edit).

A variant is: CLIPS (src_in, dur, transform-origin, transition), TEXT (kind, text, start, end, zone),
IMGS (file, caption, start, left, top), VOL {src_in: volume}, EXTRA_SFX [(file, start, dur, vol, track)].
Text kinds: "h" hook (plain words on frame 0, *accent* words pop at .45s), "u" USP glass box,
"c" catchy no box. Words wrapped in *..* get the Instrument Serif italic accent.
"""

# Empty-space zones per kind of shot (1080x1920, inside the TikTok safe area)
TOP_R = dict(left=258, top=296, width=630, align="right")   # ceiling band
TOP_L = dict(left=120, top=300, width=500, align="left")
LOW_L = dict(left=120, top=1110, width=560, align="left")    # dress / floor, below the mouse close-up

CSS = '''
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #cam { position: absolute; inset: 0; }
      #cam video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      #flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 5; pointer-events: none; }
      .ov { position: absolute; z-index: 12; color: #fff; }
      .w { display: inline-block; will-change: transform, opacity; }
      .a { font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; }
      .u .box { display: inline-block; padding: 14px 26px 15px; border-radius: 18px;
        background: rgba(18, 18, 20, .26); border: 1px solid rgba(255, 255, 255, .32);
        backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
        font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 38px; line-height: 1.2;
        letter-spacing: -.2px; text-shadow: 0 1px 6px rgba(0, 0, 0, .28); }
      .u .box .a { font-size: 44px; }
      .u .box .dot { display: inline-block; width: 9px; height: 9px; border-radius: 50%; background: #fff;
        margin-right: 14px; vertical-align: middle; transform: translateY(-3px); opacity: .9; }
      .c .box { font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 42px; line-height: 1.15;
        letter-spacing: -.3px; text-shadow: 0 2px 16px rgba(0, 0, 0, .6), 0 1px 3px rgba(0, 0, 0, .5); }
      .c .box .a { font-size: 54px; letter-spacing: 0; }
      .h .box { font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 48px; line-height: 1.1;
        letter-spacing: -.4px; text-shadow: 0 2px 16px rgba(0, 0, 0, .55), 0 1px 3px rgba(0, 0, 0, .4); }
      .h .box .a { font-size: 64px; letter-spacing: 0; }
      .im { position: absolute; z-index: 11; width: 250px; padding: 10px 10px 12px; border-radius: 22px;
        background: rgba(18, 18, 20, .22); border: 1px solid rgba(255, 255, 255, .34);
        backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); box-shadow: 0 14px 34px rgba(0, 0, 0, .22); }
      .im img { display: block; width: 100%; height: 166px; object-fit: cover; border-radius: 14px; }
      .im .cap { margin-top: 9px; text-align: center; color: #fff; font-family: "DM Sans", sans-serif;
        font-weight: 500; font-size: 28px; letter-spacing: 0; line-height: 1.15; }
      .im .cap i { font-family: "Instrument Serif", serif; font-size: 32px; }
'''


def starts_of(clips):
    out, t = [], 0.0
    for c in clips:
        out.append(round(t, 2)); t += c[1]
    return out, round(t, 2)


def accent_words(text):
    res, on = [], False
    for w in text.split(" "):
        if w.startswith("*"): on = True
        res.append((w.strip("*"), on))
        if w.endswith("*"): on = False
    return " ".join(f'<span class="w{" a" if a else ""}">{w}</span>' for w, a in res)


def auto_sfx(clips, starts, imgs, quiet=False):
    sfx = []
    if quiet:
        return sfx
    for i, c in enumerate(clips):
        tr, s = c[3], starts[i]
        if tr in ("whip", "whipy"):
            sfx.append(("whoosh1.wav" if i % 2 else "whoosh_air.wav", s - 0.12, 0.6, 0.30))
        elif tr == "settle":
            sfx.append(("swoosh.wav", s - 0.05, 0.6, 0.28))
        elif tr == "hook":
            sfx.append(("pop.wav", s + 0.45, 0.45, 0.32))
        elif tr == "slam":
            sfx.append(("whoosh_air.wav", s - 0.18, 0.5, 0.32))
            sfx.append(("thump.wav", s + 0.02, 0.9, 0.42, 7))
        elif tr == "flash":
            sfx.append(("shimmer.wav", s - 0.05, 0.45, 0.30))
    for f, cap, s, *_ in imgs:
        sfx.append(("pop.wav", s, 0.45, 0.30, 7))
    return sfx


def build(out, clips, text, imgs=(), vol=None, extra_sfx=(), quiet=False, base_vol=0.55, zoom=None, grade=None, extra_html="", extra_js=()):
    """zoom=(scale, origin) reframes every shot; grade=data-color-grading payload; a clip may carry a 5th
    item: {"rate": 0.8} or {"ramp": [(t, v), ...]} (speed ramp, clip seconds)."""
    vol = vol or {}
    starts, total = starts_of(clips)
    sfx = auto_sfx(clips, starts, imgs, quiet) + list(extra_sfx)
    h = [f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500&family=Instrument+Serif:ital@0;1&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <div id="cam">''']
    if zoom:
        h.append(f'        <div id="frame" style="position:absolute;inset:0;transform:scale({zoom[0]});transform-origin:{zoom[1]}">')
    gattr = f" data-color-grading='{json.dumps(grade)}'" if grade else ""
    for i, c in enumerate(clips):
        src, dur, org, tr = c[:4]
        opt = c[4] if len(c) > 4 else {}
        extra = ""
        if "rate" in opt:
            extra += f' data-playback-rate="{opt["rate"]}"'
        if "ramp" in opt:
            lane = {"version": 1, "lanes": [{"target": "rate", "points": [{"t": t, "v": v} for t, v in opt["ramp"]]}]}
            extra += f" data-automation='{json.dumps(lane)}'"
        h.append(f'''        <video id="v{i:02d}" class="clip" src="assets/footage.mp4" playsinline data-has-audio="true" data-volume="{vol.get(src, base_vol)}"
          data-start="{starts[i]}" data-duration="{dur}" data-media-start="{src}" data-track-index="0"{extra}{gattr}></video>''')
    if zoom:
        h.append('        </div>')
    h.append('      </div>\n      <div id="flash"></div>')
    if extra_html:
        h.append(extra_html)
    for k, (kind, txt, s, e, z) in enumerate(text):
        dot = '<span class="dot"></span>' if kind == "u" else ""
        h.append(f'''      <div id="t{k:02d}" class="ov {kind} clip" data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="{2 + k % 2}"
        style="left:{z['left']}px;top:{z['top']}px;width:{z['width']}px;text-align:{z['align']}"><div class="box">{dot}{accent_words(txt)}</div></div>''')
    for k, (f, cap, s, l, tp) in enumerate(imgs):
        h.append(f'''      <div id="i{k}" class="im clip" data-start="{s}" data-duration="4" data-track-index="4"
        style="left:{l}px;top:{tp}px"><img src="assets/img/{f}" alt="" /><div class="cap">{cap}</div></div>''')
    for k, (f, s, d, v, *trk) in enumerate(sfx):
        h.append(f'''      <audio id="sfx{k:02d}" class="clip" src="assets/sfx/{f}" data-start="{round(max(0, s), 2)}" data-duration="{d}" data-volume="{v}" data-track-index="{trk[0] if trk else 6}"></audio>''')

    js = ["const tl = gsap.timeline({ paused: true });", 'tl.set("#flash", { opacity: 0 }, 0);']
    for i, c in enumerate(clips):
        src, dur, org, tr = c[:4]
        s = starts[i]
        js.append(f'tl.set("#cam", {{ transformOrigin: "{org}", x: 0, y: 0, filter: "blur(0px)" }}, {s});')
        if tr in (None, "cut"):
            js.append(f'tl.fromTo("#cam", {{ scale: 1.0 }}, {{ scale: 1.04, duration: {dur}, ease: "none" }}, {s});')
        elif tr == "whip":
            js.append(f'tl.fromTo("#cam", {{ x: 90, scale: 1.08, filter: "blur(14px)" }}, {{ x: 0, scale: 1.02, filter: "blur(0px)", duration: 0.32, ease: "power3.out" }}, {s});')
            js.append(f'tl.to("#cam", {{ scale: 1.0, duration: {round(dur - 0.32, 2)}, ease: "none" }}, {round(s + 0.32, 2)});')
        elif tr == "whipy":
            js.append(f'tl.fromTo("#cam", {{ y: -110, scale: 1.08, filter: "blur(14px)" }}, {{ y: 0, scale: 1.02, filter: "blur(0px)", duration: 0.32, ease: "power3.out" }}, {s});')
            js.append(f'tl.to("#cam", {{ scale: 1.0, duration: {round(dur - 0.32, 2)}, ease: "none" }}, {round(s + 0.32, 2)});')
        elif tr == "hook":
            js.append(f'tl.fromTo("#cam", {{ scale: 1.16 }}, {{ scale: 1.04, duration: 0.45, ease: "power3.out" }}, {s});')
            js.append(f'tl.fromTo("#cam", {{ scale: 1.1 }}, {{ scale: 1.02, duration: {round(dur - 0.45, 2)}, ease: "power2.out", immediateRender: false }}, {round(s + 0.45, 2)});')
        elif tr == "slam":
            js.append(f'tl.fromTo("#cam", {{ scale: 1.22, filter: "blur(10px)" }}, {{ scale: 1.05, filter: "blur(0px)", duration: 0.3, ease: "power4.out" }}, {s});')
            js.append(f'tl.to("#cam", {{ scale: 1.0, duration: {round(dur - 0.3, 2)}, ease: "none" }}, {round(s + 0.3, 2)});')
        elif tr == "punch":
            js.append(f'tl.fromTo("#cam", {{ scale: 1.07 }}, {{ scale: 1.03, duration: {dur}, ease: "power2.out" }}, {s});')
        elif tr == "settle":
            js.append(f'tl.fromTo("#cam", {{ scale: 1.14 }}, {{ scale: 1.0, duration: 0.55, ease: "power3.out" }}, {s});')
        elif tr == "flash":
            js.append(f'tl.fromTo("#flash", {{ opacity: 0.38 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, {s});')
            js.append(f'tl.fromTo("#cam", {{ scale: 1.06 }}, {{ scale: 1.0, duration: {dur}, ease: "power1.out" }}, {s});')
    for k, (kind, txt, s, e, z) in enumerate(text):
        sel = f"#t{k:02d}"
        if kind == "h":
            js.append(f'tl.set("{sel} .w:not(.a)", {{ opacity: 1, y: 0 }}, {s});')
            js.append(f'tl.fromTo("{sel} .w.a", {{ opacity: 0, y: 12, scale: 1.1, filter: "blur(5px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: .38, stagger: .08, ease: "power3.out" }}, {round(s + .45, 2)});')
        elif kind == "u":
            js.append(f'tl.fromTo("{sel} .box", {{ opacity: 0, y: 10, scale: .98 }}, {{ opacity: 1, y: 0, scale: 1, duration: .38, ease: "power2.out" }}, {s});')
            js.append(f'tl.fromTo("{sel} .w", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: .32, stagger: .045, ease: "power2.out" }}, {round(s + .06, 2)});')
        else:
            js.append(f'tl.fromTo("{sel} .w", {{ opacity: 0, y: 14, filter: "blur(4px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .42, stagger: .06, ease: "power2.out" }}, {s});')
        js.append(f'tl.to("{sel}", {{ opacity: 0, y: -6, duration: .22, ease: "power1.in" }}, {round(e - .22, 2)});')
    for k, (f, cap, s, l, tp) in enumerate(imgs):
        sel = f"#i{k}"
        js.append(f'tl.fromTo("{sel}", {{ opacity: 0, y: 18, scale: .94, rotation: -2 }}, {{ opacity: 1, y: 0, scale: 1, rotation: 0, duration: .45, ease: "back.out(1.3)" }}, {s});')
        js.append(f'tl.to("{sel}", {{ y: -6, duration: 3.0, ease: "sine.inOut" }}, {round(s + .45, 2)});')
        js.append(f'tl.to("{sel}", {{ opacity: 0, scale: .96, duration: .28, ease: "power1.in" }}, {round(s + 4 - .3, 2)});')
    js.extend(extra_js)
    js.append('window.__timelines["main"] = tl;')
    h.append('    </div>\n    <script>\n      ' + "\n      ".join(js) + '\n    </script>\n  </body>\n</html>\n')
    open(out, "w").write("\n".join(h))
    return starts, total
