"""Synthesise a royalty-free chill-trap loop (120 BPM) so the edits carry no third-party music.

Usage: python3 tools/make_beat.py assets/music/beat.wav [seconds]
"""
import sys, wave
import numpy as np

SR = 44100
BPM = 120
BEAT = 60 / BPM
out = sys.argv[1]
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
n = int(SR * secs)
mix = np.zeros(n)
rng = np.random.default_rng(7)  # fixed seed: same file every build


def add(sig, t, gain=1.0):
    i = int(t * SR)
    if i >= n:
        return
    j = min(n, i + len(sig))
    mix[i:j] += sig[: j - i] * gain


def env(length, attack=0.002, decay=0.2):
    t = np.arange(int(length * SR)) / SR
    return np.minimum(1, t / attack) * np.exp(-t / decay)


def kick():
    t = np.arange(int(0.45 * SR)) / SR
    f = 45 + 110 * np.exp(-t / 0.04)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(0.45, 0.001, 0.16)


def clap():
    e = env(0.25, 0.001, 0.07)
    noise = rng.standard_normal(len(e))
    # simple band emphasis
    noise = np.convolve(noise, np.ones(4) / 4, "same") - np.convolve(noise, np.ones(40) / 40, "same")
    return noise * e


def hat(open_=False):
    e = env(0.18 if open_ else 0.05, 0.0005, 0.06 if open_ else 0.015)
    noise = rng.standard_normal(len(e))
    noise = noise - np.convolve(noise, np.ones(6) / 6, "same")
    return noise * e


def tone(freq, length, decay=0.6, harm=(1, 0.35, 0.15)):
    t = np.arange(int(length * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * freq * (k + 1) * t) for k, a in enumerate(harm))
    return s * env(length, 0.01, decay)


# chord progression (Fmaj7 - Em7 - Dm7 - Cmaj7), one chord per bar
chords = [[174.6, 220.0, 261.6, 329.6], [164.8, 196.0, 246.9, 293.7],
          [146.8, 174.6, 220.0, 261.6], [130.8, 164.8, 196.0, 246.9]]
bass = [87.3, 82.4, 73.4, 65.4]
bar = 4 * BEAT
nbars = int(np.ceil(secs / bar))
for b in range(nbars):
    t0 = b * bar
    c = chords[b % 4]
    for f in c:  # soft pad
        add(tone(f, bar, 1.2, (1, 0.2)), t0, 0.06)
    add(tone(bass[b % 4], 1.5 * BEAT, 0.5, (1, 0.5, 0.1)), t0, 0.35)
    add(tone(bass[b % 4], 1.0 * BEAT, 0.4, (1, 0.5, 0.1)), t0 + 2.5 * BEAT, 0.3)
    for k in range(4):
        tb = t0 + k * BEAT
        if k in (0, 2):
            add(kick(), tb, 0.9)
        if k == 3 and b % 2 == 1:
            add(kick(), tb + 0.5 * BEAT, 0.6)
        if k in (1, 3):
            add(clap(), tb, 0.35)
        for s in range(2):
            add(hat(), tb + s * BEAT / 2, 0.12 if s else 0.18)
        if b % 2 == 1 and k == 3:  # hat roll every second bar
            for r in range(4):
                add(hat(), tb + BEAT / 2 + r * BEAT / 8, 0.1)
    # pluck melody
    mel = [c[3] * 2, c[2] * 2, c[3] * 2, c[1] * 2]
    for k, f in enumerate(mel):
        add(tone(f, 0.4, 0.15, (1, 0.25)), t0 + k * BEAT + 0.75 * BEAT, 0.07)

# fade in/out, soft clip, normalise
fade = int(0.05 * SR)
mix[:fade] *= np.linspace(0, 1, fade)
fo = int(1.2 * SR)
mix[-fo:] *= np.linspace(1, 0, fo)
mix = np.tanh(mix * 1.2)
mix = mix / np.max(np.abs(mix)) * 0.85
pcm = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", out, secs, "s")
