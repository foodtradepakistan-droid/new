"""Original pop backing track + mixdown for the Europe Capitals song (procedural, numpy)."""
import json
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
tl = json.load(open("song_timeline.json"))
BEAT, BAR, END = tl["beat"], tl["bar"], tl["end"]
N = int((END + 2) * SR)
rng = np.random.default_rng(11)
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
CH = {"G": [7, 11, 14], "D": [2, 6, 9], "Em": [4, 7, 11], "C": [0, 4, 7], "Bm": [11, 14, 18]}


def hz(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)


def add(buf, x, t, g=1.0):
    i = int(round(t * SR))
    if i < 0: x = x[-i:]; i = 0
    j = min(len(buf), i + len(x))
    if j > i: buf[i:j] += x[: j - i] * g


def adsr(n, a=.005, d=.1, s=.6, r=.05):
    e = np.ones(n) * s
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na = min(na, n); e[:na] = np.linspace(0, 1, na)
    nd = min(nd, n - na); e[na:na + nd] = np.linspace(1, s, nd)
    nr = min(nr, n); e[n - nr:] *= np.linspace(1, 0, nr)
    return e


def saw(f, n, ph=0.0):
    t = np.arange(n) / SR
    x = (t * f + ph) % 1
    return 2 * x - 1


def supersaw(f, n, voices=5, det=.012):
    return sum(saw(f * (1 + det * (v - (voices - 1) / 2) / 2), n, rng.random()) for v in range(voices)) / voices


# ---------------- instruments ----------------
def kick():
    n = int(.42 * SR); t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t * 32)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    x[:200] += rng.normal(0, .5, 200) * np.linspace(1, 0, 200)
    return np.tanh(x * 1.6)


def snare():
    n = int(.3 * SR); t = np.arange(n) / SR
    nz = bp(rng.normal(0, 1, n), 1500, 9000) * np.exp(-t * 17)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 28)
    return nz * .8 + tone * .6


def clap():
    n = int(.35 * SR); t = np.arange(n) / SR
    nz = bp(rng.normal(0, 1, n), 900, 5000)
    e = np.exp(-t * 20)
    for o in (.0, .011, .022):
        e += np.where(t >= o, np.exp(-(t - o) * 140), 0) * .8
    return nz * e * .7


def hat(open_=False):
    n = int((.32 if open_ else .06) * SR); t = np.arange(n) / SR
    return hp(rng.normal(0, 1, n), 7000, 4) * np.exp(-t * (9 if open_ else 70))


def bass_note(m, dur):
    n = int(dur * SR); f = hz(m)
    x = saw(f, n) * .6 + np.sin(2 * np.pi * f * np.arange(n) / SR) * .7
    x = lp(x, 900)
    return np.tanh(x * 1.4) * adsr(n, .004, .12, .75, .03)


def pluck(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    x = (saw(f, n) + saw(f * 1.004, n)) * .5
    cut = 600 + 5000 * np.exp(-t * 18)
    # time-varying LP approximated by two-band crossfade
    bright, dark = lp(x, 5000), lp(x, 700)
    w = np.clip((cut - 700) / 4300, 0, 1)
    return (bright * w + dark * (1 - w)) * np.exp(-t * 7)


def glock(m, dur):
    n = int(max(dur, .9) * SR); t = np.arange(n) / SR; f = hz(m)
    x = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + .15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12)
    return x * np.exp(-t * 3.2) * adsr(n, .002, .01, 1, .05)


def pad_chord(ms, dur, bright=2500):
    n = int(dur * SR)
    x = sum(supersaw(hz(m), n) for m in ms) / len(ms)
    return lp(x, bright) * adsr(n, .08, .3, .85, .25)


def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = hp(rng.normal(0, 1, n), 1200) * (t / dur) ** 2
    return x


def impact():
    n = int(1.8 * SR); t = np.arange(n) / SR
    return (lp(rng.normal(0, 1, n), 400) * 2 + np.sin(2 * np.pi * 45 * t)) * np.exp(-t * 3)


def pop():
    n = int(.12 * SR); t = np.arange(n) / SR
    f = 500 + 900 * t / .12
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30)


# ---------------- arrangement ----------------
drums, bass, keys, pads, lead_inst, fx = (np.zeros(N) for _ in range(6))
K, S_, C_, H_, OH = kick(), snare(), clap(), hat(), hat(True)
secs = tl["secs"]
chords = tl["chords"]


def sec_of(bar):
    for s in secs:
        if s["bar"] <= bar < s["bar"] + s["bars"]:
            return s
    return secs[-1]


for b, ch in enumerate(chords):
    t0 = b * BAR
    s = sec_of(b)
    name, rel = s["name"], b - s["bar"]
    root = NOTE[ch.rstrip("m")]
    tri = [36 + 12 + x for x in CH[ch]]  # pad voicing around C4..
    tri = [m + 12 if m < 55 else m for m in tri]
    last_bar_of_sec = rel == s["bars"] - 1
    # ---- drums
    if name == "intro":
        for i in range(8): add(drums, H_, t0 + i * BEAT / 2, .18)
        if rel >= 2:
            for i in range(4): add(drums, K, t0 + i * BEAT, .7 if rel == 3 else .5)
    elif name == "verse":
        for i in (0, 1.75, 2.5) if rel % 2 else (0, .75, 2, 2.5):
            add(drums, K, t0 + i * BEAT, .95)
        for i in (1, 3): add(drums, S_, t0 + i * BEAT, .6); add(drums, C_, t0 + i * BEAT, .45)
        add(drums, S_, t0 + 3.75 * BEAT, .12)
        for i in range(16):
            sw = .025 if i % 2 else 0  # light swing on the 16ths
            add(drums, H_, t0 + i * BEAT / 4 + sw, (.26, .1, .18, .12)[i % 4])
        add(drums, OH, t0 + 3.5 * BEAT, .18)
        if last_bar_of_sec:
            for i in range(8): add(drums, S_, t0 + 2 * BEAT + i * BEAT / 4, .2 + .05 * i)
    elif name == "chorus":
        for i in range(4): add(drums, K, t0 + i * BEAT, 1.0)
        for i in (1, 3): add(drums, C_, t0 + i * BEAT, .7); add(drums, S_, t0 + i * BEAT, .45)
        for i in range(4): add(drums, OH, t0 + i * BEAT + BEAT / 2, .25)
        for i in range(16): add(drums, H_, t0 + i * BEAT / 4, .12 if i % 2 else .16)
        if last_bar_of_sec and not s.get("final"):
            for i in range(8): add(drums, S_, t0 + 2 * BEAT + i * BEAT / 4, .25 + .06 * i)
    elif name == "outro":
        if rel < 2:
            for i in range(4): add(drums, K, t0 + i * BEAT, .8)
            for i in (1, 3): add(drums, C_, t0 + i * BEAT, .5)
    # ---- bass
    if name in ("verse", "chorus") or (name == "outro" and rel < 2) or (name == "intro" and rel >= 2):
        step = BEAT / 2
        m0 = 36 + root if root < 7 else 24 + root
        if name == "verse":
            pat = [(0, 0, .75), (.75, 0, .25), (1.5, 12, .25), (2, 0, .5), (2.75, 0, .25), (3.25, 12, .25), (3.5, 7, .4)]
        elif name == "chorus":
            pat = [(i * .5, 12 if i % 2 else 0, .4) for i in range(8)]
        else:
            pat = [(i * .5, 0, .45) for i in range(8)]
        for (pos, iv, dl) in pat:
            add(bass, bass_note(m0 + iv, dl * BEAT), t0 + pos * BEAT, .6)
    if name == "outro" and rel >= 2:
        add(bass, bass_note(31, BAR * 2), t0 if rel == 2 else -10, .5)
    # ---- pads
    if name != "verse" or True:
        g = {"intro": .22, "verse": .14, "chorus": .3, "outro": .25}[name]
        pc = pad_chord(tri, BAR + .2, 1800 if name == "verse" else 3500)
        if name == "chorus":  # side-chain pump
            ph = (np.arange(len(pc)) / SR) % BEAT
            pc *= 1 - .6 * np.exp(-ph * 9)
        if not (name == "outro" and rel == 3):
            add(pads, pc, t0, g)
        else:
            add(pads, pad_chord(tri, BAR * 2, 2000), t0, g)
    # ---- arp pluck (verse + chorus)
    if name in ("verse", "chorus"):
        arp = [tri[0], tri[1], tri[2], tri[1] + 12 if tri[1] + 12 < 84 else tri[1], tri[2], tri[1], tri[0] + 12, tri[2]]
        for i in range(16 if name == "chorus" else 8):
            st = BEAT / 4 if name == "chorus" else BEAT / 2
            add(keys, pluck(arp[i % 8] + 12, st * 1.5), t0 + i * st, .13 if name == "chorus" else .17)
    if name == "chorus":
        for i in range(4):
            for m in tri:
                add(keys, pluck(m + 12, BEAT * .4) * 1.0, t0 + i * BEAT + BEAT / 2, .12)
    # ---- fx
    if last_bar_of_sec and name in ("intro", "verse"):
        nxt = sec_of(b + 1)
        if nxt["name"] == "chorus" or name == "intro":
            add(fx, riser(BAR), t0, .25)
    if rel == 0 and name in ("chorus", "verse") :
        add(fx, impact(), t0, .35 if name == "chorus" else .18)

# glock hook: intro + outro play the chorus hook; chorus doubles the melody softly
def mid(n):
    import re
    m = re.match(r"([A-G]#?)(\d)", n); return NOTE[m.group(1)] + 12 * (int(m.group(2)) + 1)

HOOK1 = [("E5", 1), ("D5", .5), ("D5", 1), ("E5", .5), ("D5", .5), ("D5", .5), ("D5", 1.5), ("A4", 2.5)]
HOOK2 = [("D5", .5), ("E5", .5), ("D5", 1.5), ("B4", .5), ("D5", .5), ("B4", .5), ("G4", 4)]
for s in secs:
    if s["name"] in ("intro", "outro"):
        t = s["bar"] * BAR
        for n, d in HOOK1 + HOOK2:
            add(lead_inst, glock(mid(n) + 12, d * BEAT), t, .32); t += d * BEAT
for L in tl["lines"]:
    if L["kind"] == "chorus":
        for sy in L["syl"]:
            pass
    if L["kind"] == "verse":
        add(fx, pop(), L["start"] - .02, .25)

# ---------------- reverb + mix ----------------
def ir(sec_, decay):
    n = int(sec_ * SR); t = np.arange(n) / SR
    return rng.normal(0, 1, n) * np.exp(-t * decay) * .02


IR_L, IR_R = ir(0.9, 7.0), ir(0.9, 7.0)
PRE = int(.025 * SR)


def verb(x):
    x = lp(hp(x, 350), 6500)
    x = np.concatenate([np.zeros(PRE), x])[:N]
    return fftconvolve(x, IR_L)[:N], fftconvolve(x, IR_R)[:N]


def stem(name):
    y, sr = sf.read(f"song_{name}.wav")
    z = np.zeros(N); z[:min(N, len(y))] = y[:N]
    return z


lead, dbl, harm = stem("lead"), stem("dbl"), stem("harm")
lead = hp(lead, 120)
lead = lead - .25 * bp(lead, 250, 500)      # clear out boxiness
lead = lead + .5 * bp(lead, 2500, 5500)     # presence: up-front pop vocal
lead = lp(lead, 10000)                      # tame vocoder fizz
env = np.sqrt(np.maximum(lp(lead ** 2, 12), 0) + 1e-6)
gain = np.minimum(1, (0.07 / env) ** .6)
lead *= gain / gain.mean() * .9
dbl, harm = lp(hp(dbl, 200), 8000), lp(hp(harm, 220), 8000)


def pan(x, p):
    return x * np.cos((p + 1) * np.pi / 4), x * np.sin((p + 1) * np.pi / 4)


# duck the band a little under the vocal so it sits on top
venv = np.sqrt(np.maximum(lp(lead ** 2, 8), 0))
duck = 1 - .3 * np.clip(venv / (venv.max() * .35), 0, 1)
L_ = np.zeros(N); R_ = np.zeros(N)
def put(x, g, p=0.0):
    global L_, R_
    l, r = pan(x * g, p); L_ += l; R_ += r


put(lead, 2.0)
put(dbl, .16, -.7); put(dbl, .16, .7)
put(harm, .32, -.45); put(harm, .32, .45)
put(drums * duck, .42)
put(bass, .5)
put(keys * duck, .95, -.25)
put(pads * duck, 1.3, .15)
put(lead_inst, .8, .2)
put(fx, .35)

send = lead * .12 + harm * .25 + dbl * .1 + keys * .3 + lead_inst * .5 + pads * .1
vl, vr = verb(send)
L_ += vl * .7; R_ += vr * .7
print("rms lead", np.sqrt((lead**2).mean()), "drums", np.sqrt((drums**2).mean()), "bass", np.sqrt((bass**2).mean()), "pads", np.sqrt((pads**2).mean()*.56), "keys", np.sqrt((keys**2).mean()))
out = np.stack([L_, R_], 1)
assert np.isfinite(out).all()
out[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))[:, None]
out /= np.abs(out).max() + 1e-9
sf.write("song_mix_raw.wav", (out * .9).astype(np.float32), SR)
print("mix written", out.shape[0] / SR, "s")
