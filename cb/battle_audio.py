"""ASIA vs AFRICA: original procedural battle score (140 BPM hybrid-trailer) + SFX from render events."""
import json
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
import os
PFX = os.environ.get("PFX", "battle_")
info = json.load(open(PFX + "info.json"))
tl = json.load(open(PFX + "timeline.json"))["lines"]
END = info["END"]
N = int((END + 1) * SR)
rng = np.random.default_rng(11)
S = lambda i: tl[i]["start"]
E = lambda i: tl[i]["end"]


def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)
def saw(f, n, det=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f * (1 + det)) % 1) - 1
def nf(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf) or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    j = min(len(buf), i + len(x)); buf[i:j] += x[: j - i] * g
def noise(n): return rng.standard_normal(n)
def ex(n, k): return np.exp(-np.arange(n) / SR * k)

# ---------------- intensity map (0 = silent, 1 = full battle) ----------------
A1, A2, A3, A4, AF = E(6) + .25, E(11) + .2, E(16) + .2, E(21) + .2, E(26) + .2
XP = E(27) + .5
KEYS = [(0, .95), (S(2) - .15, .75), (S(3) - .2, 1.0), (S(4) - .3, 1.0), (S(5) - .25, .55),
        (A1, 1.0), (S(7), .7), (S(9) - .3, 1.0), (S(10) - .25, .55), (A2, 1.0), (S(12), .7),
        (S(14) - .3, 1.0), (S(15) - .25, .55), (A3, 1.0), (S(17), .7), (S(19) - .3, 1.0),
        (S(20) - .25, .6), (A4, 1.0), (S(22), .75), (S(24) - .3, 1.0), (S(25) - .25, .85),
        (AF, 1.0), (XP, 0.0), (S(29) - .2, .35), (S(31) - .2, .85)]
def inten(t):
    v = KEYS[0][1]
    for k, val in KEYS:
        if t >= k: v = val
    return v

BPM = 140; beat = 60 / BPM; bar = beat * 4
PROG = [(50, [62, 65, 69]), (46, [58, 62, 65]), (48, [60, 64, 67]), (45, [57, 61, 64])]  # Dm Bb C A
music = np.zeros(N); drums = np.zeros(N)

def taiko(n=int(.7 * SR)):
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(50 + 80 * np.exp(-t * 28)) / SR) * np.exp(-t * 5.5)
    return (body + lp(noise(n), 900) * np.exp(-t * 22) * .5) * .9
def kick(n=int(.35 * SR)):
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(45 + 140 * np.exp(-t * 40)) / SR) * np.exp(-t * 9)
def snare(g=1.0, n=int(.25 * SR)):
    t = np.arange(n) / SR
    return (bp(noise(n), 1500, 7000) * np.exp(-t * 20) * .8 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .4) * g
def hat(n=int(.05 * SR)):
    t = np.arange(n) / SR
    return hp(noise(n), 7000) * np.exp(-t * 80) * .3
TK, KK = taiko(), kick()
nbars = int(END / bar) + 2
for b in range(nbars):
    t0 = b * bar; I = inten(t0 + .01)
    if I <= .05: continue
    root, ch = PROG[(b // 1) % 4]
    if I >= .9:
        for k in (0, 1.5, 2, 3, 3.5): add(drums, TK, t0 + beat * k, .8 if k in (0, 2) else .55)
        for k in (0, 2.5): add(drums, KK, t0 + beat * k, .8)
        for k in (1, 3): add(drums, snare(), t0 + beat * k, .6)
        for k in range(16): add(drums, hat(), t0 + beat * k / 4, .7 if k % 4 == 0 else .35)
        if b % 4 == 3:
            for k in range(8): add(drums, snare(.5 + k * .07), t0 + beat * (2 + k / 4), .5)
    elif I >= .5:
        add(drums, TK, t0, .6); add(drums, TK, t0 + beat * 2.5, .4); add(drums, KK, t0, .5)
        for k in range(8): add(drums, hat(), t0 + beat * k / 2, .3)
    else:
        add(drums, TK, t0, .35)
    # driving 16th bass ostinato
    for k in range(16):
        n = int(beat / 4 * SR * .92); f = nf(root - 12 + (12 if k % 4 == 2 else 0))
        x = (saw(f, n) + saw(f, n, .005)) * .5
        env = np.exp(-np.arange(n) / SR * 9) * np.minimum(1, np.arange(n) / (SR * .003))
        add(music, lp(x, 300 + 1400 * I) * env, t0 + k * beat / 4, .2 * I)
    # strings pad
    n = int(bar * SR * 1.03); t = np.arange(n) / SR
    pad = sum(saw(nf(m), n, d) for m in ch for d in (-.004, .004)) / 6
    add(music, lp(pad, 1500 + 1500 * I) * np.minimum(1, t / .2) * np.minimum(1, (bar * 1.03 - t) / .2), t0, .12)
    # string ostinato (8ths) on high intensity
    if I >= .7:
        arp = [ch[0], ch[1], ch[2], ch[1]]
        for k in range(8):
            n = int(beat / 2 * SR * .85); tt = np.arange(n) / SR
            x = (saw(nf(arp[k % 4] + 12), n) + saw(nf(arp[k % 4] + 12), n, .006)) * .5
            add(music, lp(x, 3200) * np.exp(-tt * 7) * np.minimum(1, tt / .01), t0 + k * beat / 2, .06 * I)
    # brass stab every 2 bars
    if I >= .9 and b % 2 == 0:
        n = int(1.0 * SR); tt = np.arange(n) / SR
        br = sum(saw(nf(m - 12), n, d) for m in ch + [root] for d in (-.003, .003)) / 8
        add(music, (lp(br, 2600) * np.exp(-tt * 3) + lp(br, 1100) * (1 - np.exp(-tt * 3))) * np.exp(-tt * 2.5) * np.minimum(1, tt / .02), t0, .2)

music = music + drums * .6
# post-explosion silence + gentle swell back
i0, i1 = int(XP * SR), int((S(29) - .2) * SR)
music[i0:i1] *= np.linspace(0, .15, i1 - i0) ** 2
music *= np.minimum(1, np.arange(N) / (SR * .05))
fo = int((END - 2.0) * SR); music[fo:] *= np.linspace(1, 0, N - fo)

# ---------------- SFX ----------------
IR = noise(int(1.6 * SR)) * ex(int(1.6 * SR), 3.5); IR = lp(IR, 3000) * .05
def verb(x): return x + fftconvolve(x, IR)[:len(x)]
def whoosh(d=.6):
    n = int(d * SR); u = np.arange(n) / n; x = noise(n)
    return (bp(x, 200, 900) * np.sin(np.pi * u) ** 2 * .8 + bp(x, 900, 3000) * np.sin(np.pi * np.clip(u * 1.2 - .1, 0, 1)) ** 4 * .7 + bp(x, 2500, 8000) * np.sin(np.pi * np.clip(u * 1.4 - .3, 0, 1)) ** 6 * .5) * 1.4
def boom(d=1.8):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(28 + 60 * np.exp(-t * 10)) / SR) * np.exp(-t * 2.5) + lp(noise(n), 300) * np.exp(-t * 3.5) * .7
def slam():
    b = boom(2.0); t = np.arange(len(b)) / SR
    return verb(b + hp(noise(len(b)), 1200) * np.exp(-t * 25) * .6)
def hit():
    n = int(.5 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (60 + 90 * np.exp(-t * 25)) * t) * np.exp(-t * 9) + hp(noise(n), 2000) * np.exp(-t * 40) * .4
def pop():
    n = int(.14 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (450 + 1000 * t / .14) * t) * np.exp(-t * 28) * .7
def thud():
    n = int(.45 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (45 + 90 * np.exp(-t * 35)) * t) * np.exp(-t * 10) + lp(noise(n), 500) * np.exp(-t * 25) * .4
def tick():
    n = int(.1 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1600 * t) * np.exp(-t * 50) * .6
def ding():
    n = int(1.4 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) * a for f, k, a in [(1320, 3, .5), (2640, 5, .25), (3960, 8, .12), (1980, 4, .15)])
def riser(d=1.5):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(200 + 1800 * (t / d) ** 2) / SR) * .25 + hp(noise(n), 1500) * .3) * (t / d) ** 2
def thunder():
    n = int(2.5 * SR); t = np.arange(n) / SR
    return lp(noise(n), 220, 4) * 4 * np.exp(-t * 1.3) * np.minimum(1, t / .05) + hp(noise(n), 800) * np.exp(-t * 12) * .6
def cheer():
    n = int(2.6 * SR); t = np.arange(n) / SR
    x = bp(noise(n), 400, 3000) * .5 * np.minimum(1, t / .2) * np.exp(-t * .9)
    for k in range(50): add(x, hp(noise(int(.03 * SR)), 1500) * .5, rng.uniform(0, 2.2), rng.uniform(.3, 1))
    return x
def bell():
    n = int(2.0 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) * a for f, k, a in [(880, 2, .6), (2216, 3, .3), (3330, 5, .2), (1250, 2.5, .2)])
def horn():
    n = int(.9 * SR); t = np.arange(n) / SR
    x = sum(saw(f, n) for f in (311, 370)) * .5
    return lp(x, 2200) * np.minimum(1, t / .03) * np.minimum(1, (0.9 - t) / .1) * .6
def go():
    n = int(.6 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1046 * t) * np.minimum(1, (0.6 - t) / .1) * .6
def shutter():
    n = int(.25 * SR); t = np.arange(n) / SR
    x = hp(noise(n), 2500) * (np.exp(-t * 90) + np.exp(-np.maximum(0, t - .09) * 90) * (t > .09))
    return x * .9
def rumble(d=1.6):
    n = int(d * SR); t = np.arange(n) / SR
    return lp(noise(n), 120, 4) * 6 * np.sin(np.pi * t / d) + lp(noise(n), 600) * .3 * np.sin(np.pi * t / d)
def crumble():
    n = int(1.4 * SR); x = np.zeros(n)
    for k in range(40):
        m = int(.06 * SR); tt = np.arange(m) / SR
        add(x, bp(noise(m), 300, 3000) * np.exp(-tt * 40), rng.uniform(0, 1.1) ** 1.5, rng.uniform(.3, 1))
    return verb(x)
def fire():
    n = int(1.2 * SR); t = np.arange(n) / SR
    return bp(noise(n), 300, 2500) * np.minimum(1, t / .05) * np.exp(-t * 1.5) * (1 + .5 * np.sin(2 * np.pi * 13 * t)) * .7
def vuvu():
    n = int(1.6 * SR); t = np.arange(n) / SR
    f = 233 * (1 + .01 * np.sin(2 * np.pi * 5 * t))
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .5 + saw(466, n) * .3
    return bp(x, 150, 3000) * np.minimum(1, t / .05) * np.minimum(1, (1.6 - t) / .1) * .7
def stumps():
    n = int(.6 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 18) for f in (620, 910, 1430)) * .4 + hp(noise(n), 1500) * np.exp(-t * 30) * .6
def eagle():
    n = int(.9 * SR); t = np.arange(n) / SR
    f = 2400 - 900 * t / .9 + 200 * np.sin(2 * np.pi * 9 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR)
    return x * np.minimum(1, t / .05) * np.exp(-t * 2.5) * .5 + bp(noise(n), 2000, 5000) * np.exp(-t * 4) * .15
def charge():
    d = 1.6; n = int(d * SR); t = np.arange(n) / SR
    f = 80 + 220 * (t / d) ** 1.5
    x = saw(1, n) * 0
    x = (np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)) * (t / d) + hp(noise(n), 3000) * .2 * (t / d) ** 2
    return x * .6
def beam():
    d = XP - AF + .1; n = int(d * SR); t = np.arange(n) / SR
    base = sum(saw(f, n, k * .003) for k, f in enumerate((55, 82.5, 110))) / 3
    w_ = np.sin(2 * np.pi * 3 * t) ** 2; x = (lp(base, 900) * (1 - w_) + lp(base, 1600) * w_) * (1 + .3 * np.sin(2 * np.pi * 17 * t)) + bp(noise(n), 1500, 6000) * .25
    return x * np.minimum(1, t / .1) * (.7 + .3 * t / d) * .7
def nuke():
    n = int(4.0 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * np.cumsum(22 + 50 * np.exp(-t * 4)) / SR) * np.exp(-t * .9) * 1.2 + lp(noise(n), 400, 4) * 3 * np.exp(-t * 1.0) + hp(noise(n), 1000) * np.exp(-t * 6) * .6
    return verb(x)

def engine():
    n = int(2.4 * SR); t = np.arange(n) / SR
    f = 45 + 110 * np.minimum(1, t / 1.6) ** .7 + 6 * np.sin(2 * np.pi * 7 * t)
    x = saw(1, n) * 0 + np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .4 + np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * .3
    return lp(x, 1800) * np.minimum(1, t / .05) * np.minimum(1, (2.4 - t) / .4) * .8
def splat():
    n = int(.9 * SR); t = np.arange(n) / SR
    x = lp(noise(n), 900) * np.exp(-t * 7) * 1.2 + np.sin(2 * np.pi * (180 - 120 * t) * t) * np.exp(-t * 9) * .6
    for k in range(12): add(x, bp(noise(int(.04 * SR)), 600, 3000) * .4, rng.uniform(.05, .6), rng.uniform(.2, .7))
    return x
def stick():
    n = int(.5 * SR); t = np.arange(n) / SR
    return hp(noise(n), 1500) * np.exp(-t * 50) * 1.2 + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 35) * .5 + np.sin(2 * np.pi * (90 + 120 * np.exp(-t * 30)) * t) * np.exp(-t * 12) * .6
def bong():
    n = int(4.5 * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) * a for f, k, a in [(164.8, .6, .7), (329.6, 1.0, .35), (412, 1.4, .25), (494, 1.8, .2), (659, 2.5, .12), (82.4, .5, .3)])
    return verb(x * np.minimum(1, t / .005))

FX = dict(whoosh=lambda: whoosh(.6), swoosh=lambda: whoosh(.35), boom=boom, slam=slam, hit=hit, pop=pop, thud=thud, tick=tick,
          ding=ding, riser=riser, thunder=thunder, cheer=cheer, bell=bell, horn=horn, go=go, shutter=shutter, rumble=rumble,
          crumble=crumble, fire=fire, vuvu=vuvu, stumps=stumps, eagle=eagle, charge=charge, beam=beam, nuke=nuke, engine=engine, splat=splat, stick=stick, bong=bong)
GAIN = dict(whoosh=.5, swoosh=.35, boom=.7, slam=.85, hit=.6, pop=.45, thud=.6, tick=.35, ding=.25, riser=.5, thunder=.6, cheer=.3,
            bell=.35, horn=.4, go=.35, shutter=.6, rumble=.6, crumble=.55, fire=.4, vuvu=.45, stumps=.5, eagle=.35, charge=.5, beam=.5, nuke=1.0, engine=.45, splat=.6, stick=.6, bong=.7)
sfx = np.zeros(N); cache = {}
for e in info["EVENTS"]:
    k = e["type"]
    if k not in cache or k in ("whoosh", "swoosh", "cheer", "crumble"): cache[k] = FX[k]()
    x = cache[k]
    add(sfx, x, e["t"] - (len(x) / SR if k == "riser" else 0), GAIN[k] * e["v"])
def norm(x, p=.9): return x / (np.max(np.abs(x)) + 1e-9) * p
sf.write(PFX + "music.wav", norm(music, .8).astype(np.float32), SR)
sf.write(PFX + "sfx.wav", norm(sfx, .9).astype(np.float32), SR)
print("audio ok", round(N / SR, 1))
