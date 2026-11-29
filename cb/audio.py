"""Original procedural soundtrack (epic military march) + SFX from render events."""
import json
import numpy as np, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

SR = 44100
import os
info = json.load(open(os.environ.get("INFO", "info.json")))
tl = json.load(open(os.environ.get("TLF", "timeline.json")))
OUTP = os.environ.get("OUTP", "")
DEFI = float(os.environ.get("DEFI", "0.65"))
END = info["END"]
N = int((END + 1) * SR)
rng = np.random.default_rng(7)


def lp(x, f, o=2):
    return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)


def hp(x, f, o=2):
    return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)


def bp(x, lo, hi, o=2):
    return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)


def saw(f, n, det=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f * (1 + det)) % 1) - 1


def note_f(m):
    return 440 * 2 ** ((m - 69) / 12)


def add(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf) or i + len(x) <= 0:
        return
    if i < 0:
        x = x[-i:]; i = 0
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i] * g


# ---------------- intensity curve per block ----------------
blocks = {}
for l in tl["lines"]:
    b = l["block"]
    blocks.setdefault(b, [l["start"], l["end"]])
    blocks[b][1] = l["end"]
order = list(blocks.keys())
INT = {"twist": 0.8, "deu": 0.8, "hook": 1.0, "explain": 0.35, "top4": 0.85, "outro": 0.9, "usa": 1.0, "rus": 0.95, "chn": 0.9, "ind": 0.85, "pak": 0.7}
INT.update(json.loads(os.environ.get("INTJSON", "{}")))
def intensity(t):
    cur = "hook"
    for b in order:
        s = blocks[b][0] - (1.5 if b not in ("hook", "explain", "top4", "outro") else 0.5)
        if t >= s:
            cur = b
    return DEFI if os.environ.get("FLAT") else INT.get(cur, DEFI)

BPM = 100
beat = 60 / BPM
bar = beat * 4
nbars = int(END / bar) + 2
# chord progression (D minor epic): Dm Bb F C ; roots as midi
PROG = [(50, [62, 65, 69]), (46, [58, 62, 65]), (53, [60, 65, 69]), (48, [60, 64, 67])]

music = np.zeros(N)
drums = np.zeros(N)

# ---------- instruments ----------
def taiko(n=int(.6 * SR)):
    t = np.arange(n) / SR
    f = 55 + 70 * np.exp(-t * 30)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 6)
    noi = lp(rng.standard_normal(n), 900) * np.exp(-t * 25) * .5
    return (body + noi) * .9

def snare(n=int(.25 * SR), g=1.0):
    t = np.arange(n) / SR
    noi = bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t * 22)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .4
    return (noi * .7 + tone) * g

def hat(n=int(.06 * SR)):
    t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 7000) * np.exp(-t * 70) * .25

TK, SN = taiko(), snare()
for b in range(nbars):
    t0 = b * bar
    I = intensity(t0 + .01)
    root, ch = PROG[b % 4]
    # drums
    if I >= .5:
        add(drums, TK, t0, .9); add(drums, TK, t0 + beat * 2, .75)
        if I >= .8:
            add(drums, TK, t0 + beat * 2.75, .5); add(drums, TK, t0 + beat * 3.5, .6)
        add(drums, SN, t0 + beat, .55); add(drums, SN, t0 + beat * 3, .55)
        # march ghost notes / rolls
        for k in [1.75, 2.5, 3.25, 3.5, 3.75] if I >= .8 else [3.5, 3.75]:
            add(drums, snare(g=.35), t0 + beat * k, .5)
        for k in range(8):
            add(drums, hat(), t0 + beat * k / 2, .5 if k % 2 else .8)
    else:
        add(drums, TK, t0, .45)
    # bass ostinato (8ths)
    for k in range(8):
        n = int(beat / 2 * SR * .9)
        f = note_f(root - 12 + (12 if k in (3, 7) else 0))
        x = (saw(f, n) + saw(f, n, .004)) * .5
        env = np.exp(-np.arange(n) / SR * 5) * np.minimum(1, np.arange(n) / (SR * .005))
        add(music, lp(x, 400 + 900 * I) * env, t0 + k * beat / 2, .22 * (.5 + .5 * I))
    # string pad (whole bar, soft attack)
    n = int(bar * SR * 1.05)
    t = np.arange(n) / SR
    pad = sum(saw(note_f(m), n, d) for m in ch for d in (-.003, .003)) / 6
    env = np.minimum(1, t / .35) * np.minimum(1, (bar * 1.05 - t) / .3)
    add(music, lp(pad, 1800 + 1200 * I) * env, t0, .14)
    # high ostinato (16ths) for energy
    if I >= .6:
        arp = ch + [ch[0] + 12]
        for k in range(16):
            n = int(beat / 4 * SR * .8)
            f = note_f(arp[k % 4] + 12)
            tt = np.arange(n) / SR
            x = np.sign(np.sin(2 * np.pi * f * tt)) * np.exp(-tt * 18)
            add(music, lp(x, 3500), t0 + k * beat / 4, .035 * I)
    # brass hit on bar start for high intensity
    if I >= .9 and b % 2 == 0:
        n = int(1.2 * SR); tt = np.arange(n) / SR
        br = sum(saw(note_f(m - 12), n, d) for m in ch for d in (-.002, .002)) / 6
        add(music, lp(br, 1400) * np.exp(-tt * 2.2) * np.minimum(1, tt / .03), t0, .18)

music = music + drums * .55
# fade in / out
music *= np.minimum(1, np.arange(N) / (SR * .5))
fo = int((END - 2.5) * SR)
music[fo:] *= np.linspace(1, 0, N - fo)

# ---------------- SFX ----------------
def env_exp(n, k):
    return np.exp(-np.arange(n) / SR * k)

def whoosh(d=.6):
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); u = t / d
    lo = bp(x, 200, 900) * np.sin(np.pi * u) ** 2
    mid = bp(x, 900, 2500) * np.sin(np.pi * np.clip(u * 1.2 - .1, 0, 1)) ** 4
    hi = bp(x, 2500, 7000) * np.sin(np.pi * np.clip(u * 1.4 - .3, 0, 1)) ** 6
    return (lo * .8 + mid * .7 + hi * .5) * 1.4

def boom(d=1.6):
    n = int(d * SR); t = np.arange(n) / SR
    f = 30 + 60 * np.exp(-t * 12)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3)
    x += lp(rng.standard_normal(n), 300) * np.exp(-t * 4) * .6
    return x

IR = rng.standard_normal(int(1.8 * SR)) * np.exp(-np.arange(int(1.8 * SR)) / SR * 3.5)
IR = lp(IR, 3000) * .06

def slam():
    b = boom(2.0)
    n = len(b); t = np.arange(n) / SR
    crack = hp(rng.standard_normal(n), 1200) * np.exp(-t * 25) * .5
    x = b + crack
    return x + fftconvolve(x, IR)[:n]

def hit():
    n = int(.5 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (60 + 80 * np.exp(-t * 25)) * t) * np.exp(-t * 9) + hp(rng.standard_normal(n), 2000) * np.exp(-t * 40) * .3

def pop():
    n = int(.12 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (500 + 900 * t / .12) * t) * np.exp(-t * 30) * .6

def thud():
    n = int(.45 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (45 + 90 * np.exp(-t * 35)) * t) * np.exp(-t * 10) + lp(rng.standard_normal(n), 500) * np.exp(-t * 25) * .4

def tick():
    n = int(.08 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 60) * .5

def ding():
    n = int(1.4 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) * a for f, k, a in [(1320, 3, .5), (2640, 5, .25), (3960, 8, .12), (1980, 4, .15)])

def riser(d=1.5):
    n = int(d * SR); t = np.arange(n) / SR
    f = 200 + 1800 * (t / d) ** 2
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .25 + hp(rng.standard_normal(n), 1500) * .25
    return x * (t / d) ** 2

def thunder():
    n = int(2.5 * SR); t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 220, 4) * 4
    crack = hp(rng.standard_normal(n), 800) * np.exp(-t * 12) * .6
    return (x * np.exp(-t * 1.3) * np.minimum(1, t / .05) + crack)

def cheer():
    n = int(3 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 400, 3000) * .5 * np.minimum(1, t / .3) * np.exp(-t * .8)
    for k in range(60):
        add(x, hp(rng.standard_normal(int(.03 * SR)), 1500) * .6, rng.uniform(0, 2.5), rng.uniform(.3, 1))
    return x

def click():
    n = int(.05 * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 3000) * np.exp(-t * 120) * .8

FX = {"whoosh": lambda: whoosh(.6), "swoosh": lambda: whoosh(.35), "boom": boom, "slam": slam, "hit": hit, "pop": pop,
      "thud": thud, "tick": tick, "ding": ding, "riser": riser, "thunder": thunder, "cheer": cheer, "click": click}
GAIN = {"whoosh": .5, "swoosh": .35, "boom": .7, "slam": .85, "hit": .6, "pop": .45, "thud": .6, "tick": .35, "ding": .25,
        "riser": .5, "thunder": .7, "cheer": .35, "click": .6}
cache = {}
sfx = np.zeros(N)
for e in info["EVENTS"]:
    k = e["type"]
    if k not in cache or k in ("whoosh", "swoosh", "cheer"):
        cache[k] = FX[k]()
    x = cache[k]
    st = e["t"] - (len(x) / SR if k == "riser" else 0)
    add(sfx, x, st, GAIN[k] * e["v"])

def norm(x, peak=.9):
    return x / (np.max(np.abs(x)) + 1e-9) * peak

sf.write(OUTP + "music.wav", norm(music, .8).astype(np.float32), SR)
sf.write(OUTP + "sfx.wav", norm(sfx, .85).astype(np.float32), SR)
print("audio ok", round(N / SR, 1))
