"""Generate the short edits (v1 ... v10) from one spec each; writes index.html for one video at a time.

Footage: assets/footage.mp4 is the cleaned master (watermark + letterbox removed), same
timeline as the original upload, so `src` below is seconds in the original clip.
Usable ranges (no "OH!!" stickers, no end card): 2.0-25.9, 28.0-46.5, 48.1-59.2.

Shot library (original seconds):
  A 3.0-6.0  angled wide      B 6.0-9.0  doors open + light   C 9.1-16  front wide
  D 16-25.9  hand tour        E 28.3-31  LED bar close        F 31.2-34.2 water flow, top tray
  G 35.4-36.8 top tray pipes  H 38.9-42  sump chambers        I 42.5-44.3 pipes
  J 45.0-46.3 filter sock     K 50.3-52  blue mat / plugs     L 52.5-55  bubbles close
  M 55.2-56.0 tank + light    N 56.0-59.1 hero: doors open, light on

Run: tools/render_all.sh  (builds index.html for each video, checks, renders to renders/)
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEAT = 0.5  # 120 BPM: every cut lands on a beat

YELLOW = "#FFD21F"

VIDEOS = {
    "v1": {
        "title": "POV glow up bilik",
        "hook": ["POV: bilik kau lepas ada ni", "terus *GLOW UP* ✨"],
        "shots": [
            # src, beats, zoom from, zoom to, caption, chip
            (56.3, 5, 1.16, 1.06, None, None),
            (9.3, 3, 1.00, 1.08, "bilik biasa je...", None),
            (3.3, 3, 1.04, 1.12, "tambah *SATU* tank", None),
            (28.6, 3, 1.12, 1.00, "terus nampak *MAHAL*", "💡 LAMPU LED"),
            (6.2, 3, 1.00, 1.08, "kabinet bawah? *SIMPAN SEMUA*", "🗄️ KABINET STORAGE"),
            (52.6, 3, 1.04, 1.16, "bubbles dia *SATISFYING* 🫧", None),
            (57.6, 3, 1.00, 1.06, "jujur, rate *1-10?* 👇", None),
            (12.0, 5, 1.05, 1.00, None, None),
        ],
        "cta": ["Nak tank ni? 🛒", "Tekan link produk kat bawah"],
    },
    "v2": {
        "title": "Rahsia dalam kabinet",
        "hook": ["Orang nampak tank je...", "tapi *TENGOK DALAM* ni 👀"],
        "shots": [
            (13.0, 5, 1.00, 1.08, None, None),
            (17.2, 3, 1.04, 1.10, "luar nampak *SIMPLE*", None),
            (6.1, 4, 1.00, 1.10, "tapi bila buka... *JENG JENG*", None),
            (39.0, 3, 1.10, 1.02, "filter semua *SOROK* dalam", "🫧 FILTER DALAM KABINET"),
            (42.6, 3, 1.02, 1.10, "paip pun *KEMAS*", None),
            (50.4, 3, 1.08, 1.00, "takde wayar *BERSELERAK*", None),
            (56.1, 6, 1.00, 1.08, None, None),
        ],
        "cta": ["Clean gila kan? 🛒", "Tekan link produk kat bawah"],
    },
    "v3": {
        "title": "Lampu nampak mahal",
        "hook": ["Lampu tank ni...", "nampak *MAHAL* weh 💡"],
        "shots": [
            (28.4, 5, 1.14, 1.00, None, None),
            (31.2, 3, 1.00, 1.08, "bila on lampu...", "💡 LAMPU LED"),
            (6.3, 3, 1.04, 1.10, "terus ada *VIBE*", None),
            (55.2, 2, 1.00, 1.06, "malam-malam pun", None),
            (52.6, 3, 1.06, 1.16, "tengok bubbles je dah *TENANG*", None),
            (35.3, 3, 1.00, 1.08, "healing sikit 🫧", None),
            (56.6, 5, 1.00, 1.08, None, None),
        ],
        "cta": ["Upgrade bilik? 🛒", "Tekan link produk kat bawah"],
    },
    "v4": {
        "title": "Satisfying aliran air",
        "hook": ["Satisfying alert ⚠️", "tengok air dia *MENGALIR* 🤤"],
        "shots": [
            (31.6, 5, 1.00, 1.10, None, None),
            (35.3, 3, 1.08, 1.00, "tengok aliran air dia", None),
            (39.2, 3, 1.00, 1.08, "filter *BERLAPIS* dalam kabinet", "🫧 SISTEM FILTER"),
            (45.0, 3, 1.04, 1.12, "filter sock pun *ADA*", None),
            (52.5, 4, 1.04, 1.16, "air nampak *JERNIH* ✨", None),
            (9.5, 3, 1.00, 1.08, "ikan confirm *HAPPY* 🐟", None),
            (56.5, 5, 1.00, 1.08, None, None),
        ],
        "cta": ["Nak setup macam ni? 🛒", "Tekan link produk kat bawah"],
    },
    "v5": {
        "title": "Aesthetic fast cut",
        "hook": ["Tank aesthetic", "untuk bilik *MINIMALIS* ✨"],
        "shots": [
            (13.5, 3, 1.12, 1.04, None, None),
            (28.8, 2, 1.10, 1.02, None, None),
            (3.4, 2, 1.04, 1.12, "putih ✔️ clean ✔️", None),
            (32.2, 1, 1.00, 1.06, None, None),
            (52.8, 2, 1.06, 1.16, "lampu ✔️ bubbles ✔️", None),
            (35.5, 1, 1.02, 1.08, None, None),
            (6.6, 2, 1.00, 1.08, "kabinet storage ✔️", None),
            (42.8, 1, 1.06, 1.00, None, None),
            (20.0, 2, 1.00, 1.08, "vibe? *PREMIUM*", None),
            (39.4, 1, 1.06, 1.00, None, None),
            (10.5, 2, 1.00, 1.06, "rate *1-10* 👇", None),
            (56.6, 5, 1.00, 1.08, None, None),
        ],
        "cta": ["Nak satu? 🛒", "Tekan link produk kat bawah"],
    },
    "v6": {
        "title": "Jom tour tank",
        "hook": ["Jom tour tank baru 🏠", "tengok *DEKAT-DEKAT* 👀"],
        "shots": [
            (9.2, 5, 1.00, 1.08, None, None),
            (16.0, 4, 1.00, 1.10, "mula dari *LUAR*...", None),
            (18.5, 4, 1.04, 1.12, "kaca dia *CLEAR*", None),
            (21.5, 4, 1.00, 1.08, "grid bawah pun *KEMAS*", None),
            (28.4, 3, 1.10, 1.00, "atas ada *LAMPU*", "💡 LAMPU LED"),
            (39.0, 3, 1.00, 1.08, "bawah ada *FILTER*", "🫧 FILTER DALAM KABINET"),
            (56.4, 5, 1.00, 1.08, None, None),
        ],
        "cta": ["Lengkap kan? 🛒", "Tekan link produk kat bawah"],
    },
    "v7": {
        "title": "3 sebab worth",
        "hook": ["3 sebab tank ni", "*WORTH* gila 🔥"],
        "shots": [
            (13.0, 5, 1.12, 1.02, None, None),
            (28.5, 4, 1.10, 1.00, "lampu terang, nampak *MAHAL*", "#1 LAMPU LED"),
            (6.1, 4, 1.00, 1.10, "simpan barang dalam *KABINET*", "#2 KABINET STORAGE"),
            (39.0, 3, 1.06, 1.00, "filter *SOROK* dalam", "#3 FILTER DALAM"),
            (31.6, 3, 1.00, 1.08, "air nampak *JERNIH* ✨", None),
            (56.5, 5, 1.00, 1.08, None, None),
        ],
        "cta": ["Worth tak? 🔥", "Tekan link produk kat bawah"],
    },
    "v8": {
        "title": "Healing corner",
        "hook": ["Penat kerja?", "tengok ni *KEJAP* 🫧"],
        "shots": [
            (52.5, 5, 1.00, 1.12, None, None),
            (31.3, 4, 1.00, 1.06, "dengar air mengalir...", None),
            (10.0, 4, 1.00, 1.06, "tengok bubbles naik...", None),
            (28.6, 3, 1.06, 1.00, "tutup lampu bilik 💡", None),
            (3.5, 3, 1.00, 1.08, "terus rasa *TENANG*", None),
            (57.0, 4, 1.00, 1.06, None, None),
        ],
        "cta": ["Healing corner kau 🛒", "Tekan link produk kat bawah"],
    },
    "v9": {
        "title": "Tag kawan",
        "hook": ["Tag kawan yang", "*WAJIB* ada tank ni 👀"],
        "shots": [
            (56.2, 5, 1.12, 1.02, None, None),
            (16.5, 3, 1.00, 1.08, "yang suka bela *IKAN* 🐟", None),
            (6.2, 3, 1.00, 1.08, "yang suka bilik *KEMAS*", None),
            (29.0, 3, 1.10, 1.00, "yang suka *AESTHETIC* ✨", None),
            (52.8, 3, 1.04, 1.14, "yang perlu *HEALING* 🫧", None),
            (11.5, 5, 1.04, 1.00, None, None),
        ],
        "cta": ["Tag dia sekarang 👇", "atau tekan link produk kat bawah"],
    },
    "v10": {
        "title": "Green flag tank",
        "hook": ["Green flag tank ikan", "yang *KITA SUKA* 🟢"],
        "shots": [
            (9.5, 5, 1.00, 1.08, None, None),
            (6.2, 3, 1.00, 1.10, "kabinet *TUTUP KEMAS*", "🟢 GREEN FLAG"),
            (42.6, 3, 1.04, 1.10, "paip *TERSOROK*", "🟢 GREEN FLAG"),
            (28.5, 3, 1.10, 1.00, "lampu *TERANG*", "🟢 GREEN FLAG"),
            (3.4, 3, 1.04, 1.12, "design putih *CLEAN*", "🟢 GREEN FLAG"),
            (56.5, 5, 1.00, 1.08, None, None),
        ],
        "cta": ["Semua green flag 🟢", "Tekan link produk kat bawah"],
    },
}

# usable (sticker-free) ranges in the master
SAFE = [(2.0, 25.9), (28.0, 46.5), (48.1, 59.2)]


def rich(text):
    """*word* -> yellow highlight; returns list of (word_html, is_highlight)."""
    out = []
    for part in re.split(r"(\*[^*]+\*)", text):
        if not part:
            continue
        hl = part.startswith("*")
        for w in part.strip("*").split():
            out.append((html.escape(w), hl))
    return out


def build(vid, spec):
    shots, t = [], 0.0
    for i, (src, beats, z0, z1, cap, chip) in enumerate(spec["shots"]):
        dur = beats * BEAT
        ok = any(a <= src and src + dur <= b for a, b in SAFE)
        if not ok:
            raise SystemExit(f"{vid} shot {i}: {src}+{dur} leaves the clean ranges")
        shots.append(dict(i=i, src=src, start=t, dur=dur, z0=z0, z1=z1, cap=cap, chip=chip))
        t += dur
    total = round(t, 2)
    hook_end = next(s["start"] for s in shots if s["cap"])
    last = shots[-1]
    cta_start = last["start"] + 0.25

    vids, caps, chips, sfx, js = [], [], [], [], []
    for s in shots:
        vids.append(
            f'<video id="s{s["i"]}" class="clip shot" src="assets/footage.mp4" muted playsinline '
            f'data-start="{s["start"]:.2f}" data-duration="{s["dur"]:.2f}" data-media-start="{s["src"]:.2f}" '
            f'data-track-index="0"></video>')
        js.append(f'tl.fromTo("#s{s["i"]}",{{scale:{s["z0"]}}},{{scale:{s["z1"]},duration:{s["dur"]:.2f},ease:"none"}},{s["start"]:.2f});')
        if s["i"] > 0:
            # punchy cut: quick scale kick + flash on every other cut
            js.append(f'tl.fromTo("#cam",{{scale:1.06}},{{scale:1,duration:.22,ease:"power3.out",immediateRender:false}},{s["start"]:.2f});')
            if s["i"] % 2 == 1:
                js.append(f'tl.fromTo("#flash",{{opacity:.55}},{{opacity:0,duration:.16,ease:"power1.out",immediateRender:false}},{s["start"]:.2f});')
            sfx.append((s["start"] - 0.06, "whoosh1" if s["i"] % 2 else "whoosh2", 0.4, 0.45))
        if s["cap"]:
            words = rich(s["cap"])
            cid = f'cap{s["i"]}'
            spans = "".join(
                f'<span id="{cid}w{k}" class="w{" hl" if hl else ""}">{w}</span> ' for k, (w, hl) in enumerate(words))
            cstart, cdur = s["start"] + 0.05, s["dur"] - 0.1
            caps.append(f'<div id="{cid}" class="clip cap" data-start="{cstart:.2f}" data-duration="{cdur:.2f}" '
                        f'data-track-index="3">{spans}</div>')
            step = min(0.16, (cdur * 0.5) / max(1, len(words)))
            for k, (_, hl) in enumerate(words):
                wt = cstart + k * step
                js.append(f'tl.fromTo("#{cid}w{k}",{{opacity:0,y:26,scale:.7}},{{opacity:1,y:0,scale:{1.08 if hl else 1},duration:.18,ease:"back.out(3)"}},{wt:.2f});')
                if hl:
                    js.append(f'tl.fromTo("#{cid}w{k}",{{rotation:-4}},{{rotation:0,duration:.35,ease:"elastic.out(1.2,.35)"}},{wt:.2f});')
        if s["chip"]:
            hid = f'chip{s["i"]}'
            chips.append(f'<div id="{hid}" class="clip chip" data-start="{s["start"]+0.1:.2f}" '
                         f'data-duration="{s["dur"]-0.15:.2f}" data-track-index="2">{html.escape(s["chip"])}</div>')
            js.append(f'tl.fromTo("#{hid}",{{x:-420,opacity:0}},{{x:0,opacity:1,duration:.32,ease:"back.out(1.8)"}},{s["start"]+0.1:.2f});')
            sfx.append((s["start"] + 0.1, "pop1", 0.09, 0.35))

    # hook card
    l1 = html.escape(spec["hook"][0])
    l2 = "".join(f'<span class="{"hl" if hl else ""}">{w}</span> ' for w, hl in rich(spec["hook"][1]))
    js.append('tl.fromTo("#hook",{y:-60,opacity:0,scale:.9},{y:0,opacity:1,scale:1,duration:.35,ease:"back.out(2)"},0.05);')
    js.append('tl.fromTo("#hook-l2",{scale:1.25},{scale:1,duration:.4,ease:"back.out(3)"},0.35);')
    js.append('tl.fromTo("#hook",{x:-14},{x:0,duration:.4,ease:"elastic.out(1.4,.3)"},0.38);')
    js.append(f'tl.to("#hook",{{y:-40,opacity:0,duration:.22,ease:"power2.in"}},{hook_end-0.25:.2f});')
    sfx += [(0.0, "whoosh2", 0.3, 0.45), (0.35, "impact", 0.6, 0.6)]

    # CTA
    c1, c2 = (html.escape(x) for x in spec["cta"])
    cdur = total - cta_start
    js.append(f'tl.fromTo("#cta",{{y:120,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"back.out(1.7)"}},{cta_start:.2f});')
    js.append(f'tl.fromTo("#cta-arrow",{{y:0}},{{y:16,duration:.3,yoyo:true,repeat:{int(cdur/0.6)*2-1},ease:"sine.inOut"}},{cta_start+0.4:.2f});')
    js.append(f'tl.fromTo("#cta-btn",{{scale:1}},{{scale:1.06,duration:.25,yoyo:true,repeat:{int(cdur/0.5)*2-1},ease:"sine.inOut"}},{cta_start+0.4:.2f});')
    sfx += [(cta_start - 1.0, "riser", 1.0, 0.25), (cta_start, "pop2", 0.11, 0.4)]

    sfx_html = "\n      ".join(
        f'<audio id="fx{k}" class="clip" src="assets/sfx/{n}.wav" data-start="{max(0,a):.2f}" '
        f'data-duration="{d:.2f}" data-volume="{v}" data-track-index="6"></audio>'
        for k, (a, n, d, v) in enumerate(sorted(sfx)))

    doc = f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{html.escape(spec["title"])}</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      body {{ font-family: "Montserrat", sans-serif; }}
      #cam {{ position: absolute; inset: 0; overflow: hidden; }}
      .shot {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 45%; }}
      #grade {{ position: absolute; inset: 0; z-index: 4; pointer-events: none;
        background: linear-gradient(180deg, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 52%, rgba(0,0,0,.5) 100%),
                    radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.35) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 5; pointer-events: none; }}
      #hook {{ position: absolute; left: 90px; right: 150px; top: 330px; z-index: 12; text-align: center; }}
      #hook-l1 {{ display: inline-block; padding: 10px 26px; border-radius: 999px; background: rgba(10,10,14,.78);
        color: #fff; font-weight: 700; font-size: 40px; letter-spacing: .3px; }}
      #hook-l2 {{ margin-top: 18px; color: #fff; font-weight: 900; font-size: 84px; line-height: 1.04;
        letter-spacing: -1.5px; text-transform: uppercase;
        -webkit-text-stroke: 3px rgba(0,0,0,.85); paint-order: stroke fill;
        text-shadow: 0 6px 0 rgba(0,0,0,.55), 0 0 30px rgba(0,0,0,.4); }}
      .hl {{ color: {YELLOW}; }}
      .cap {{ position: absolute; left: 60px; right: 190px; top: 1110px; z-index: 11; text-align: center;
        font-weight: 900; font-size: 70px; line-height: 1.1; color: #fff; letter-spacing: -.5px;
        -webkit-text-stroke: 2.5px rgba(0,0,0,.9); paint-order: stroke fill;
        text-shadow: 0 5px 0 rgba(0,0,0,.6), 0 0 24px rgba(0,0,0,.45); }}
      .cap .w {{ display: inline-block; margin: 0 .13em; }}
      .chip {{ position: absolute; left: 56px; top: 470px; z-index: 11; padding: 14px 26px; border-radius: 18px;
        background: {YELLOW}; color: #111; font-weight: 900; font-size: 40px; letter-spacing: .5px;
        box-shadow: 0 10px 30px rgba(0,0,0,.35), 6px 6px 0 #111; }}
      #cta {{ position: absolute; left: 60px; right: 190px; top: 900px; z-index: 13; text-align: center; }}
      #cta-l1 {{ color: #fff; font-weight: 900; font-size: 76px; line-height: 1.05; letter-spacing: -1px;
        -webkit-text-stroke: 3px rgba(0,0,0,.9); paint-order: stroke fill; text-shadow: 0 6px 0 rgba(0,0,0,.55); }}
      #cta-btn {{ display: inline-block; margin-top: 26px; padding: 20px 34px; border-radius: 999px;
        background: {YELLOW}; color: #111; font-weight: 900; font-size: 40px; box-shadow: 0 12px 34px rgba(0,0,0,.45), 0 0 0 6px rgba(255,255,255,.85); }}
      #cta-arrow {{ margin-top: 14px; font-size: 64px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="{vid}" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <div id="cam">
      {chr(10).join("        " + v for v in vids).strip()}
      </div>
      <div id="grade"></div>
      <div id="flash"></div>
      <div id="hook" class="clip" data-start="0" data-duration="{hook_end:.2f}" data-track-index="2">
        <div id="hook-l1">{l1}</div>
        <div id="hook-l2">{l2.strip()}</div>
      </div>
      {chr(10).join("      " + c for c in chips + caps).strip()}
      <div id="cta" class="clip" data-start="{cta_start:.2f}" data-duration="{cdur:.2f}" data-track-index="4">
        <div id="cta-l1">{c1}</div>
        <div id="cta-btn">{c2}</div>
        <div id="cta-arrow">👇</div>
      </div>
      <audio id="music" class="clip" src="assets/music/{vid}.wav" data-start="0" data-duration="{total}" data-volume="0.55" data-track-index="5"></audio>
      {sfx_html}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + j for j in js).strip()}
      window.__timelines["{vid}"] = tl;
    </script>
  </body>
</html>
"""
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(doc)
    return total


if __name__ == "__main__":
    import sys
    # python3 tools/build.py v3  -> writes index.html for v3 (one root composition at a time)
    vid = sys.argv[1] if len(sys.argv) > 1 else "v1"
    print(vid, build(vid, VIDEOS[vid]))
