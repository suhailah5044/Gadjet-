import json
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "index.html")

# (src_in, dur, transform-origin, transition)
CLIPS = [
    (13.45, 1.8, "55% 45%", "hook"),    # COLD OPEN: typing close-up (payoff first)
    (11.35, 0.8, "35% 30%", "slam"),    # keyboard thrust at the lens
    (0.3, 1.7, "50% 30%", "punch"),     # back to the story: the box
    (2.4, 4.2, "50% 40%", "whip"),
    (6.9, 1.5, "40% 35%", "punch"),
    (9.8, 1.5, "50% 30%", "whip"),
    (15.3, 2.6, "50% 40%", "settle"),
    (18.0, 1.9, "50% 35%", "punch"),
    (20.0, 1.8, "45% 30%", "punch"),
    (22.6, 3.2, "50% 40%", "whip"),
    (25.9, 2.0, "50% 35%", "punch"),
    (28.0, 1.9, "50% 30%", "whipy"),
    (30.0, 3.7, "45% 40%", "settle"),
    (33.8, 2.2, "50% 40%", "whip"),
    (36.2, 2.5, "50% 35%", "flash"),
]
# footage volume per clip: real typing + unboxing sounds pushed up, rest stays soft
VOL = {13.45: 1.0, 15.3: 1.0, 18.0: 1.0, 20.0: 1.0, 22.6: 0.9, 2.4: 1.0, 6.9: 0.9, 36.2: 0.6}
starts = []
t = 0.0
for c in CLIPS:
    starts.append(round(t, 2)); t += c[1]
TOTAL = round(t, 2)

# Zones (empty space found per shot)
TOP_R = dict(left=258, top=296, width=630, align="right")      # ceiling band, clear of the clock
TOP_L = dict(left=120, top=300, width=500, align="left")
LOW_R = dict(left=200, top=1040, width=580, align="right")     # floor / sofa
LOW_R2 = dict(left=200, top=1110, width=580, align="right")
LOW_L = dict(left=120, top=1110, width=560, align="left")

# kind: "u" = USP (glass box, DM Sans) ; "c" = catchy (Instrument Serif italic, no box)
# text: words wrapped in *..* get the serif-italic accent
TEXT = [
    ("h", "Typing mood *terus ON!*", 0.00, 1.75, TOP_R),
    ("c", "Office setup *upgrade!*", 2.75, 4.25, TOP_R),
    ("c", "No cable, *no problem!*", 4.45, 6.20, TOP_R),
    ("u", "Plug & play, super easy!", 6.30, 8.05, TOP_R),
    ("u", "Bateri pun dah included!", 8.10, 9.95, TOP_R),
    ("u", "Smooth & comfy.", 11.65, 13.45, TOP_R),
    ("u", "Bunyi keys tak bising.", 13.52, 15.90, TOP_R),
    ("u", "Siap ada numeric keypad!", 17.90, 19.40, TOP_R),
    ("u", "Easy untuk key-in numbers.", 19.45, 21.02, TOP_R),
    ("u", "Adjustable feet for comfy typing.", 21.10, 22.96, TOP_R),
    ("u", "Mouse ada 3 DPI levels.", 23.05, 24.85, LOW_L),
    ("u", "Silent click, tak ganggu orang.", 24.98, 26.76, TOP_L),
    ("u", "Siap ada forward & back button.", 26.80, 28.55, TOP_L),
    ("u", "Wireless connection up to 10m.", 28.70, 30.65, TOP_L),
    ("c", "Pretty setup, *practical function!*", 30.85, 33.30, TOP_L),
]

IMGS = [
    ("keys.jpg", "Retro <i>round keys</i>", 4.80, 638, 430),
    ("typing.jpg", "Soft &amp; <i>senyap</i>", 11.75, 638, 430),
    ("tilt.jpg", "2-level <i>stand</i>", 19.00, 638, 400),
    ("mouse.jpg", "3 DPI, <i>silent</i>", 24.60, 638, 296),
    ("sleep.jpg", "Auto <i>sleep</i>", 28.65, 638, 296),
]

# SFX — kept few, on transitions + image pops only
SFX = []
for i, c in enumerate(CLIPS):
    tr = c[3]; s = starts[i]
    if tr in ("whip", "whipy"):
        SFX.append(("whoosh1.wav" if i % 2 else "whoosh_air.wav", s - 0.12, 0.6, 0.30))
    elif tr == "settle":
        SFX.append(("swoosh.wav", s - 0.05, 0.6, 0.28))
    elif tr == "hook":
        SFX.append(("pop.wav", 0.45, 0.45, 0.32))
    elif tr == "slam":
        SFX.append(("whoosh_air.wav", s - 0.18, 0.5, 0.32))
        SFX.append(("thump.wav", s + 0.02, 0.9, 0.42, 7))
    elif tr == "flash":
        SFX.append(("shimmer.wav", s - 0.05, 0.45, 0.30))
SFX.append(("unbox_rustle.wav", starts[5] + 0.05, 1.45, 0.5, 8))   # silent foam pull-out gets box/paper rustle
for f, cap, s, *_ in IMGS:
    SFX.append(("pop.wav", s, 0.45, 0.30, 7))


def words_html(text):
    out = []
    for w in text.split(" "):
        if w.startswith("*") or w.endswith("*"):
            cls = "w a"
        else:
            cls = "w"
        out.append(f'<span class="{cls}">{w.strip("*")}</span>')
    # fix multi-word accents (*a b*)
    return " ".join(out)


def accent_words(text):
    res, on = [], False
    for w in text.split(" "):
        st = w.startswith("*"); en = w.endswith("*")
        if st: on = True
        res.append((w.strip("*"), on))
        if en: on = False
    return " ".join(f'<span class="w{" a" if a else ""}">{w}</span>' for w, a in res)


html = []
html.append(f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500&family=Instrument+Serif:ital@0;1&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #cam {{ position: absolute; inset: 0; }}
      #cam video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 5; pointer-events: none; }}

      /* two-font system, white only */
      .ov {{ position: absolute; z-index: 12; color: #fff; }}
      .w {{ display: inline-block; will-change: transform, opacity; }}
      .a {{ font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; }}

      /* USP: light glass pill, DM Sans */
      .u .box {{ display: inline-block; padding: 14px 26px 15px; border-radius: 18px;
        background: rgba(18, 18, 20, .26); border: 1px solid rgba(255, 255, 255, .32);
        backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
        font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 38px; line-height: 1.2;
        letter-spacing: -.2px; text-shadow: 0 1px 6px rgba(0, 0, 0, .28); }}
      .u .box .dot {{ display: inline-block; width: 9px; height: 9px; border-radius: 50%; background: #fff;
        margin-right: 14px; vertical-align: middle; transform: translateY(-3px); opacity: .9; }}

      /* Catchy: no box, serif accent + DM Sans */
      .c .box {{ font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 42px; line-height: 1.15;
        letter-spacing: -.3px; text-shadow: 0 2px 16px rgba(0, 0, 0, .6), 0 1px 3px rgba(0, 0, 0, .5); }}
      .c .box .a {{ font-size: 54px; letter-spacing: 0; }}
      /* Hook: same pair, one step up, visible on frame 0 */
      .h .box {{ font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 48px; line-height: 1.1;
        letter-spacing: -.4px; text-shadow: 0 2px 16px rgba(0, 0, 0, .5), 0 1px 3px rgba(0, 0, 0, .35); }}
      .h .box .a {{ font-size: 64px; letter-spacing: 0; }}

      /* image overlay */
      .im {{ position: absolute; z-index: 11; width: 250px; padding: 10px 10px 12px; border-radius: 22px;
        background: rgba(18, 18, 20, .22); border: 1px solid rgba(255, 255, 255, .34);
        backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); box-shadow: 0 14px 34px rgba(0, 0, 0, .22); }}
      .im img {{ display: block; width: 100%; height: 166px; object-fit: cover; border-radius: 14px; }}
      .im .cap {{ margin-top: 9px; text-align: center; color: #fff; font-family: "DM Sans", sans-serif;
        font-weight: 500; font-size: 28px; letter-spacing: 0; line-height: 1.15; }}
      .im .cap i {{ font-family: "Instrument Serif", serif; font-size: 32px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="cam">''')
for i, (src, dur, org, tr) in enumerate(CLIPS):
    html.append(f'''        <video id="v{i:02d}" class="clip" src="assets/footage.mp4" playsinline data-has-audio="true" data-volume="{VOL.get(src, 0.55)}"
          data-start="{starts[i]}" data-duration="{dur}" data-media-start="{src}" data-track-index="0"></video>''')
html.append('      </div>\n      <div id="flash"></div>')

for k, (kind, text, s, e, z) in enumerate(TEXT):
    dot = '<span class="dot"></span>' if kind == "u" else ""
    html.append(f'''      <div id="t{k:02d}" class="ov {kind} clip" data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="{2 + k % 2}"
        style="left:{z['left']}px;top:{z['top']}px;width:{z['width']}px;text-align:{z['align']}"><div class="box">{dot}{accent_words(text)}</div></div>''')

for k, (f, cap, s, l, tp) in enumerate(IMGS):
    html.append(f'''      <div id="i{k}" class="im clip" data-start="{s}" data-duration="4" data-track-index="4"
        style="left:{l}px;top:{tp}px"><img src="assets/img/{f}" alt="" /><div class="cap">{cap}</div></div>''')

for k, (f, s, d, v, *tr) in enumerate(SFX):
    html.append(f'''      <audio id="sfx{k:02d}" class="clip" src="assets/sfx/{f}" data-start="{round(max(0, s), 2)}" data-duration="{d}" data-volume="{v}" data-track-index="{tr[0] if tr else 6}"></audio>''')

# timeline
js = ["const tl = gsap.timeline({ paused: true });", 'tl.set("#flash", { opacity: 0 }, 0);']
for i, (src, dur, org, tr) in enumerate(CLIPS):
    s = starts[i]
    js.append(f'tl.set("#cam", {{ transformOrigin: "{org}", x: 0, y: 0, filter: "blur(0px)" }}, {s});')
    if tr is None:
        js.append(f'tl.fromTo("#cam", {{ scale: 1.08 }}, {{ scale: 1.0, duration: {dur}, ease: "power1.out" }}, {s});')
    elif tr == "whip":
        js.append(f'tl.fromTo("#cam", {{ x: 90, scale: 1.08, filter: "blur(14px)" }}, {{ x: 0, scale: 1.02, filter: "blur(0px)", duration: 0.32, ease: "power3.out" }}, {s});')
        js.append(f'tl.to("#cam", {{ scale: 1.0, duration: {round(dur - 0.32, 2)}, ease: "none" }}, {s + 0.32});')
    elif tr == "whipy":
        js.append(f'tl.fromTo("#cam", {{ y: -110, scale: 1.08, filter: "blur(14px)" }}, {{ y: 0, scale: 1.02, filter: "blur(0px)", duration: 0.32, ease: "power3.out" }}, {s});')
        js.append(f'tl.to("#cam", {{ scale: 1.0, duration: {round(dur - 0.32, 2)}, ease: "none" }}, {s + 0.32});')
    elif tr == "hook":
        js.append(f'tl.fromTo("#cam", {{ scale: 1.16 }}, {{ scale: 1.04, duration: 0.45, ease: "power3.out" }}, {s});')
        js.append(f'tl.fromTo("#cam", {{ scale: 1.1 }}, {{ scale: 1.02, duration: {round(dur - 0.45, 2)}, ease: "power2.out", immediateRender: false }}, {s + 0.45});')
    elif tr == "slam":
        js.append(f'tl.fromTo("#cam", {{ scale: 1.22, filter: "blur(10px)" }}, {{ scale: 1.05, filter: "blur(0px)", duration: 0.3, ease: "power4.out" }}, {s});')
        js.append(f'tl.to("#cam", {{ scale: 1.0, duration: {round(dur - 0.3, 2)}, ease: "none" }}, {s + 0.3});')
    elif tr == "punch":
        js.append(f'tl.fromTo("#cam", {{ scale: 1.07 }}, {{ scale: 1.03, duration: {dur}, ease: "power2.out" }}, {s});')
    elif tr == "settle":
        js.append(f'tl.fromTo("#cam", {{ scale: 1.14 }}, {{ scale: 1.0, duration: 0.55, ease: "power3.out" }}, {s});')
    elif tr == "flash":
        js.append(f'tl.fromTo("#flash", {{ opacity: 0.38 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, {s});')
        js.append(f'tl.fromTo("#cam", {{ scale: 1.06 }}, {{ scale: 1.0, duration: {dur}, ease: "power1.out" }}, {s});')

# text: gentle (50%) motion — small rise + fade, word stagger
for k, (kind, text, s, e, z) in enumerate(TEXT):
    sel = f"#t{k:02d}"
    if kind == "h":
        js.append(f'tl.fromTo("{sel} .w:nth-child(-n+2)", {{ opacity: 1, y: 0 }}, {{ opacity: 1, y: 0, duration: .01 }}, 0);')
        js.append(f'tl.fromTo("{sel} .w:nth-child(n+3)", {{ opacity: 0, y: 12, scale: 1.1, filter: "blur(5px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: .38, stagger: .08, ease: "power3.out" }}, .45);')
    elif kind == "u":
        js.append(f'tl.fromTo("{sel} .box", {{ opacity: 0, y: 10, scale: .98 }}, {{ opacity: 1, y: 0, scale: 1, duration: .38, ease: "power2.out" }}, {s});')
        js.append(f'tl.fromTo("{sel} .w", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: .32, stagger: .045, ease: "power2.out" }}, {s + .06});')
    else:
        js.append(f'tl.fromTo("{sel} .w", {{ opacity: 0, y: 14, filter: "blur(4px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .42, stagger: .06, ease: "power2.out" }}, {s});')
    js.append(f'tl.to("{sel}", {{ opacity: 0, y: -6, duration: .22, ease: "power1.in" }}, {round(e - .22, 2)});')

for k, (f, cap, s, l, tp) in enumerate(IMGS):
    sel = f"#i{k}"
    js.append(f'tl.fromTo("{sel}", {{ opacity: 0, y: 18, scale: .94, rotation: -2 }}, {{ opacity: 1, y: 0, scale: 1, rotation: 0, duration: .45, ease: "back.out(1.3)" }}, {s});')
    js.append(f'tl.to("{sel}", {{ y: -6, duration: 3.0, ease: "sine.inOut" }}, {s + .45});')
    js.append(f'tl.to("{sel}", {{ opacity: 0, scale: .96, duration: .28, ease: "power1.in" }}, {round(s + 4 - .3, 2)});')

js.append('window.__timelines["main"] = tl;')
html.append('    </div>\n    <script>\n      ' + "\n      ".join(js) + '\n    </script>\n  </body>\n</html>\n')
open(OUT, "w").write("\n".join(html))
print("total", TOTAL, "starts", starts)


