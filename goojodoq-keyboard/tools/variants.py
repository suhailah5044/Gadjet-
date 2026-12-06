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

# ---------- 1. "3 sebab" (~12s) ----------
C = [(13.45, 2.3, "55% 45%", "hook"),   # typing close-up
     (11.35, 0.8, "35% 30%", "slam"),
     (18.0, 2.0, "50% 35%", "whip"),    # wide typing
     (22.6, 2.4, "50% 40%", "whip"),    # numpad
     (33.8, 2.2, "50% 40%", "whip"),    # keyboard tilted, mouse in hand
     (36.2, 2.5, "50% 35%", "flash")]   # box
S, T = starts_of(C)
build(project("3sebab"), C, [
    ("h", "3 sebab aku suka *keyboard ni*", 0.0, S[1] - 0.05, dict(TOP_R, left=168, width=720)),
    ("u", "*1.* Bunyi keys tak bising.", S[2] + 0.05, S[3] - 0.05, TOP_R),
    ("u", "*2.* Numpad memang lifesaver!", S[3] + 0.1, S[4] - 0.05, TOP_R),
    ("u", "*3.* No cable, no problem!", S[4] + 0.1, S[5] - 0.05, TOP_L),
    ("c", "Keyboard comel, function *padu!*", S[5] + 0.1, T, TOP_L),
], imgs=[("typing.jpg", "Soft &amp; <i>senyap</i>", S[2] + 0.3, IMG_R, 430)],
    vol={**TYPING, 36.2: 0.6})

# ---------- 2. ASMR typing (~12s): hard cuts, real sound, almost no SFX ----------
C = [(13.45, 2.3, "55% 45%", "cut"),
     (15.3, 2.6, "50% 40%", "cut"),
     (18.0, 2.0, "50% 35%", "cut"),
     (20.0, 1.8, "45% 30%", "cut"),
     (22.6, 3.2, "50% 40%", "cut")]
S, T = starts_of(C)
build(project("asmr"), C, [
    ("h", "Dengar ni… *senyap gila*", 0.0, S[1] - 0.05, TOP_R),
    ("u", "Bunyi keys tak bising.", S[2] + 0.05, S[3] - 0.05, TOP_R),
    ("c", "Typing mood *terus ON!*", S[4] + 0.3, T, TOP_R),
], vol={13.45: 1.0, 15.3: 1.0, 18.0: 1.0, 20.0: 1.0, 22.6: 1.0}, quiet=True,
    extra_sfx=[("pop.wav", 0.45, 0.45, 0.22)])

# ---------- 3. Mouse focus (~10s) ----------
C = [(28.45, 1.45, "50% 30%", "hook"),  # mouse close-up, already lifted
     (30.0, 3.7, "45% 40%", "settle"),  # mouse + keyboard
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
    vol={36.2: 0.6})

# ---------- 4. Teaser (~7s) ----------
C = [(13.45, 2.0, "55% 45%", "hook"),
     (11.35, 0.8, "35% 30%", "slam"),
     (20.0, 1.6, "45% 30%", "punch"),   # face close-up, smile
     (36.2, 2.5, "50% 35%", "flash")]
S, T = starts_of(C)
build(project("teaser"), C, [
    ("h", "Keyboard comel, function *padu!*", 0.0, S[1] - 0.05, TOP_R),
    ("c", "Office setup *upgrade!*", S[3] + 0.1, T, TOP_L),
], vol={**TYPING, 36.2: 0.6})

print("built")
