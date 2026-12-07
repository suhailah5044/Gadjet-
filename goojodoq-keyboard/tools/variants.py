"""Cut-downs from the same Goojodoq footage. Each one becomes its own HyperFrames project
(../../goojodoq-<name>/) whose assets folder links back to goojodoq-keyboard/assets."""
import json, os, shutil
from hfbuild import build, starts_of, TOP_R, TOP_L, LOW_L

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.dirname(MAIN)
IMG_R = 638  # image card left edge (right side, inside the safe area)


def project(name):
    d = os.path.join(ROOT, f"goojodoq-{name}")
    os.makedirs(d, exist_ok=True)
    for f in ("hyperframes.json", "AGENTS.md", "CLAUDE.md"):
        shutil.copy(os.path.join(MAIN, f), d)
    pkg = json.load(open(os.path.join(MAIN, "package.json"))); pkg["name"] = f"goojodoq-{name}"
    json.dump(pkg, open(os.path.join(d, "package.json"), "w"), indent=2)
    json.dump({"id": f"goojodoq-{name}", "name": f"goojodoq-{name}", "createdAt": "2026-12-06T06:00:00.000Z"},
              open(os.path.join(d, "meta.json"), "w"), indent=2)
    link = os.path.join(d, "assets")
    if not os.path.islink(link):
        os.symlink("../goojodoq-keyboard/assets", link)
    return os.path.join(d, "index.html")


TYPING = {13.45: 1.0, 15.3: 1.0, 18.0: 1.0, 20.0: 1.0, 22.6: 0.9}

SLAM_RAMP = {"ramp": [(0, 1.7), (0.28, 0.45), (0.6, 0.45), (0.8, 1.2)]}   # whip in, slow-mo hang, out

# Every cut-down opens on a different shot than the main edit (main opens on the typing close-up at 13.45)
# and gets its own framing + grade, so the five posts don't read as the same video.

# ---------- 1. "3 sebab" (~12s) - opens on the box, clean-studio grade, framed tighter ----------
C = [(0.05, 2.3, "50% 30%", "hook"),     # holding the box (ends before the 2.37s cut)
     (11.35, 0.8, "35% 30%", "slam", SLAM_RAMP),
     (18.0, 2.0, "50% 35%", "whip"),     # wide typing
     (22.6, 2.4, "50% 40%", "whip"),     # numpad
     (33.8, 2.2, "50% 40%", "whip"),     # keyboard tilted, mouse in hand
     (30.0, 2.6, "45% 40%", "flash")]    # mouse + keyboard upright
S, T = starts_of(C)
build(project("3sebab"), C, [
    ("h", "3 sebab aku suka *keyboard ni*", 0.0, S[1] - 0.05, dict(TOP_R, left=168, width=720)),
    ("u", "*1.* Bunyi keys tak bising.", S[2] + 0.05, S[3] - 0.05, TOP_R),
    ("u", "*2.* Numpad memang lifesaver!", S[3] + 0.1, S[4] - 0.05, TOP_R),
    ("u", "*3.* No cable, no problem!", S[4] + 0.1, S[5] - 0.05, TOP_L),
    ("c", "Keyboard comel, function *padu!*", S[5] + 0.1, T, TOP_L),
], imgs=[("typing.jpg", "Soft &amp; <i>senyap</i>", S[2] + 0.3, IMG_R, 430)],
    vol={**TYPING, 0.05: 0.6}, zoom=(1.1, "55% 45%"), grade={"preset": "clean-studio", "intensity": 0.8})

# ---------- 2. ASMR sound journey (20s) - three sound chapters, live sound meter, warm grade ----------
def sound_meter(clips, total, step=0.1, bars=5):
    """A small glass 'sound on' pill whose bars follow the real footage audio of each clip."""
    import subprocess, numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(MAIN, "assets/footage.mp4"), "-vn", "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(float) / 32768
    starts, _ = starts_of(clips)
    js, t = [], 0.0
    while t < total - 1e-6:
        i = max(k for k, s0 in enumerate(starts) if s0 <= t + 1e-6)
        src = clips[i][0] + (t - starts[i])
        lv = []
        for b in range(bars):            # each bar reads a slightly shifted slice so they don't move as one
            o = int((src + b * 0.02) * 16000)
            r = np.sqrt((a[o:o + 1600] ** 2).mean() + 1e-12)
            db = 20 * np.log10(r)
            lv.append(float(round(min(1, max(0.18, (db + 58) / 34)) * (0.75 + 0.25 * ((b * 7 + int(t * 10) * 3) % 5) / 4), 2)))
        js.append(f'tl.to(".eq i", {{ scaleY: (k) => {lv}[k], duration: {step}, ease: "sine.inOut" }}, {round(t, 2)});')
        t = round(t + step, 2)
    html = ('      <div id="meter" class="clip" data-start="0" data-duration="%s" data-track-index="5"><div class="eq">%s</div>'
            '<span>sound <i>on</i></span></div>' % (total, "<i></i>" * bars))
    css = '''
      <style>
        #meter { position: absolute; z-index: 13; left: 120px; top: 300px; display: flex; align-items: center; gap: 14px;
          padding: 11px 20px 12px 18px; border-radius: 999px; background: rgba(18, 18, 20, .24);
          border: 1px solid rgba(255, 255, 255, .32); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
          color: #fff; font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 28px; letter-spacing: .2px; }
        #meter i { font-family: "Instrument Serif", serif; font-size: 31px; }
        #meter .eq { display: flex; align-items: center; gap: 4px; height: 30px; }
        #meter .eq i { display: block; width: 5px; height: 30px; border-radius: 3px; background: #fff; transform: scaleY(.3); }
      </style>'''
    pre = ['tl.fromTo("#meter", { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: .4, ease: "power2.out" }, 0.15);',
           f'tl.to("#meter", {{ opacity: 0, duration: .3 }}, {round(total - .35, 2)});']
    return css + "\n" + html, pre + js


TOP_R2 = dict(TOP_R, top=392)          # below the sound pill
C = [(14.0, 2.5, "55% 45%", "hook"),      # typing close-up, loudest keys
     # 01 unboxing
     (3.2, 1.4, "50% 45%", "flash"),      # lid opening
     (6.25, 0.75, "50% 45%", "cut"),      # pulling the keyboard out
     (36.2, 1.5, "50% 40%", "punch"),     # box handling, paper rustle
     # 02 typing - quick rhythmic cuts
     (18.2, 1.2, "50% 40%", "flash"),
     (19.55, 0.85, "45% 30%", "punch"),
     (20.4, 1.3, "50% 45%", "cut"),
     (16.55, 1.2, "55% 45%", "punch"),
     (22.5, 1.6, "50% 40%", "cut"),       # numpad
     (24.2, 1.75, "50% 40%", "punch"),
     # 03 mouse
     (30.55, 1.0, "45% 40%", "flash"),
     (31.65, 1.1, "45% 40%", "punch"),
     (33.95, 1.7, "50% 40%", "cut"),
     # end
     (26.0, 2.15, "45% 35%", "settle")]
S, T = starts_of(C)
mh, mj = sound_meter(C, T)
build(project("asmr"), C, [
    ("h", "Pakai earphone… *dengar ni*", 0.0, S[1] - 0.05, TOP_R2),
    ("c", "*01* bunyi unboxing", S[1] + 0.15, S[4] - 0.05, TOP_R2),
    ("c", "*02* bunyi typing", S[4] + 0.15, S[6] + 0.6, TOP_R2),
    ("u", "Smooth & comfy.", S[6] + 0.7, S[8] - 0.05, TOP_R2),
    ("u", "Numpad pun *satisfying!*", S[8] + 0.1, S[10] - 0.05, TOP_R2),
    ("c", "*03* klik mouse", S[10] + 0.15, S[13] - 0.05, TOP_R2),
    ("c", "Typing mood *terus ON!*", S[13], T, TOP_R2),
], vol={**{c[0]: 1.0 for c in C}, 36.2: 0.45}, quiet=True,
    extra_sfx=[("pop.wav", 0.45, 0.45, 0.22)],
    zoom=(1.08, "50% 55%"), grade={"preset": "warm-daylight", "intensity": 0.8},
    extra_html=mh, extra_js=mj)
print("asmr", T)

# ---------- 3. Mouse focus (~9s) - mouse reveal in slow-mo, gentle pop grade ----------
C = [(28.45, 1.45, "50% 30%", "hook", {"rate": 0.75}),   # mouse close-up, slowed
     (30.0, 3.7, "45% 40%", "settle"),
     (33.8, 2.2, "50% 40%", "whip"),
     (36.2, 2.5, "50% 35%", "flash")]
S, T = starts_of(C)
build(project("mouse"), C, [
    ("h", "Mouse ni *senyap je*", 0.0, S[1] - 0.03, LOW_L),
    ("u", "Mouse ada 3 DPI levels.", S[1] + 0.1, S[1] + 1.85, TOP_L),
    ("u", "Siap ada forward & back button.", S[1] + 1.9, S[2] - 0.05, TOP_L),
    ("u", "Silent click, tak ganggu orang.", S[2] + 0.1, S[3] - 0.05, TOP_L),
    ("c", "Pretty setup, *practical function!*", S[3] + 0.1, T, TOP_L),
], imgs=[("mouse.jpg", "3 DPI, <i>silent</i>", S[1] + 0.2, IMG_R, 296)],
    vol={36.2: 0.6}, zoom=(1.06, "50% 40%"), grade={"preset": "food-pop", "intensity": 0.45})

# ---------- 4. Teaser (~7s) - opens on the wide typing shot, slow-mo slam, framed tight ----------
C = [(18.0, 2.0, "50% 35%", "hook"),     # wide typing
     (11.35, 0.8, "35% 30%", "slam", SLAM_RAMP),
     (20.0, 1.6, "45% 30%", "punch"),    # face close-up, smile
     (36.2, 2.5, "50% 35%", "flash")]
S, T = starts_of(C)
build(project("teaser"), C, [
    ("h", "Keyboard comel, function *padu!*", 0.0, S[1] - 0.05, TOP_R),
    ("c", "Office setup *upgrade!*", S[3] + 0.1, T, TOP_L),
], vol={**TYPING, 36.2: 0.6}, zoom=(1.12, "50% 50%"), grade={"preset": "warm-daylight", "intensity": 0.5})

print("built")
