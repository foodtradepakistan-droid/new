"""Original soundtrack + SFX for the birthday-party story (mood follows the shots)."""
import json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

SR = 44100
import os
PFX = os.environ.get('PFX', 'bday_'); BELLS = os.environ.get('BELLS') == '1'
info = json.load(open(PFX + 'info.json')); tl = json.load(open(PFX + 'timeline.json'))
END = info['END']; N = int((END + 2) * SR); rng = np.random.default_rng(3)
lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
nf = lambda m: 440 * 2 ** ((m - 69) / 12)


def add(buf, x, t, g=1.0):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    j = min(len(buf), i + len(x))
    if j > i: buf[i:j] += x[:j - i] * g


def env(n, a=.005, d=4.0):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t * d)


def pluck(f, dur=1.2, bright=.5):
    n = int(dur * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * (.994 + .005 * bright)
    return lp(out, 5000) * .6


PL = {}
def pl(m, dur=1.0):
    k = (m, round(dur, 2))
    if k not in PL: PL[k] = pluck(nf(m), dur)
    return PL[k]


def marimba(f, dur=.5):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 22)) * np.minimum(1, t / .002)


def piano(f, dur=2.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * h * t + h) * np.exp(-t * (1.2 + h * .9)) for h, a in [(1, 1), (2, .5), (3, .25), (4, .12), (5, .06)])
    return x * np.minimum(1, t / .004) * .5


def saw(f, n, det=0):
    t = np.arange(n) / SR; return 2 * ((t * f * (1 + det)) % 1) - 1


def pad(ch, dur, cut=1500, att=.4):
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum(saw(nf(m), n, d) for m in ch for d in (-.004, .004)) / (2 * len(ch))
    return lp(x, cut) * np.minimum(1, t / att) * np.minimum(1, (dur - t) / .4)


def kick():
    n = int(.35 * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(45 + 110 * np.exp(-t * 30)) / SR
    return np.sin(ph) * np.exp(-t * 8)


def snare():
    n = int(.22 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t * 20) * .6 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .3


def hat(o=False):
    n = int((.18 if o else .05) * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 7500) * np.exp(-t * (18 if o else 80)) * .25


def shaker():
    n = int(.08 * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 5000) * np.sin(np.pi * t / .08) * .12


K, S_, H_, HO = kick(), snare(), hat(), hat(True)


def sleigh():
    n = int(.12 * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f in (5200, 6300, 7400, 8100)) * .25 + hp(rng.standard_normal(n), 6000) * .3
    return x * np.exp(-t * 30) * .3


# ---------- moods per shot ----------
MOOD = dict(hook='mystery', title='sting', plan='happy', invite='happy', chat='happy', prep='happy', montage='comedy2', sad='sad', knock='tension',
            reveal='warm', flash='warm', party='party', moral='warm2', next='comedy', outro='party')
if os.environ.get('MOOD'): MOOD = json.loads(os.environ['MOOD'])
shots = []
for l in tl['lines']:
    if not shots or shots[-1][0] != l['shot']:
        shots.append([l['shot'], l['start'] - min(l.get('pre', .3), 1.1)])
shots[0][1] = 0
segs = []
for i, (s, t0) in enumerate(shots):
    root = s.split('_')[0]; m = MOOD.get(root, 'comedy' if root.startswith('c') else 'happy')
    if segs and segs[-1][0] == m: continue
    segs.append([m, t0])
for i, s in enumerate(segs): s.append(segs[i + 1][1] if i + 1 < len(segs) else END + 1)

music = np.zeros(N); drums = np.zeros(N)


def style(m, t0, t1):
    out = np.zeros(N); dr = np.zeros(N)
    if m in ('happy', 'party', 'comedy', 'comedy2'):
        bpm = {'happy': 108, 'party': 124, 'comedy': 116, 'comedy2': 132}[m]; beat = 60 / bpm; bar = beat * 4
        prog = [(60, [60, 64, 67]), (57, [57, 60, 64]), (53, [53, 57, 60]), (55, [55, 59, 62])] if m != 'comedy' and m != 'comedy2' else \
               [(65, [65, 69, 72]), (62, [62, 65, 69]), (58, [58, 62, 65]), (60, [60, 64, 67])]
        mel = [0, 2, 4, 7, 4, 2, 0, -1]
        b = 0; t = t0
        while t < t1:
            root, ch = prog[b % 4]
            # bass
            for k, off in enumerate([0, 1.5, 2, 3] if m != 'party' else [0, 1, 2, 2.5, 3]):
                n = int(beat * .9 * SR); f = nf(root - 24 + (7 if k == 2 else 0))
                x = np.sin(2 * np.pi * f * np.arange(n) / SR) + .3 * np.sign(np.sin(2 * np.pi * f * np.arange(n) / SR))
                add(out, lp(x, 600) * env(n, .005, 5), t + off * beat, .28)
            if m in ('happy', 'party'):  # strummed guitar (bossa-ish)
                for off in [0, 1.5, 2.5, 3] if m == 'happy' else [0, .5, 1, 1.5, 2, 2.5, 3, 3.5]:
                    for j, note in enumerate(ch + [ch[0] + 12]):
                        add(out, pl(note, 1.0), t + off * beat + j * .012, .16 if m == 'happy' else .12)
                if m == 'party':
                    for k in range(8):
                        add(out, marimba(nf(ch[k % 3] + 24), .3), t + k * beat / 2, .08)
            else:  # comedy: pizzicato marimba bounce
                for k in range(8):
                    if k % 2 == 0 or m == 'comedy2':
                        add(out, marimba(nf(ch[[0, 1, 2, 1][k % 4]] + 12), .35), t + k * beat / 2, .17)
                if b % 2 == 1:
                    for k in range(4):
                        add(out, marimba(nf(ch[0] + 24 + mel[(b * 4 + k) % 8]), .3), t + (2 + k * .5) * beat, .1)
            if BELLS and m in ('happy', 'party', 'comedy', 'comedy2'):
                for k in range(8):
                    add(out, sleigh(), t + k * beat / 2, .5 if k % 2 == 0 else .3)
            # drums
            add(dr, K, t, .7); add(dr, K, t + 2 * beat, .6)
            if m == 'party': add(dr, K, t + beat, .55); add(dr, K, t + 3 * beat, .55)
            add(dr, S_, t + beat, .45 if m != 'comedy' else .3); add(dr, S_, t + 3 * beat, .45 if m != 'comedy' else .3)
            for k in range(8): add(dr, H_ if k % 2 == 0 else shaker(), t + k * beat / 2, .7)
            if m == 'party': add(dr, HO, t + 3.5 * beat, .5)
            t += bar; b += 1
    elif m in ('sad', 'warm', 'warm2', 'mystery'):
        bpm = {'sad': 66, 'warm': 72, 'warm2': 76, 'mystery': 70}[m]; beat = 60 / bpm; bar = beat * 4
        prog = {'sad': [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55]), (55, [55, 59, 62])],
                'mystery': [(57, [57, 60, 64]), (57, [57, 60, 65]), (55, [55, 58, 62]), (52, [52, 56, 59])],
                'warm': [(60, [60, 64, 67]), (55, [55, 59, 62]), (57, [57, 60, 64]), (53, [53, 57, 60])],
                'warm2': [(53, [53, 57, 60]), (55, [55, 59, 62]), (60, [60, 64, 67]), (57, [57, 60, 64])]}[m]
        b = 0; t = t0
        while t < t1:
            root, ch = prog[b % 4]
            add(out, piano(nf(root - 12), bar * 1.1), t, .35)
            arp = ch + [ch[0] + 12, ch[1] + 12, ch[0] + 12]
            for k in range(6 if m != 'mystery' else 4):
                add(out, piano(nf(arp[k % len(arp)]), 1.6), t + k * bar / 6 * (1 if m != 'mystery' else 1.5), .17)
            add(out, pad([x - 12 for x in ch] if m == 'sad' else ch, bar * 1.05, 900 if m in ('sad', 'mystery') else 1600, .8), t, .09 if m != 'warm2' else .12)
            if m == 'mystery':
                for k in range(4): add(out, marimba(1800, .05), t + k * beat, .05)  # clock tick
            t += bar; b += 1
    elif m == 'tension':
        n = int((t1 - t0) * SR); tt = np.arange(n) / SR
        x = lp(saw(55, n) + saw(55, n, .006), 300) * .2 * np.minimum(1, tt / 2)
        add(out, x, t0, 1)
        for k in np.arange(0, t1 - t0, .9):
            add(out, kick() * .7, t0 + k, .5); add(out, kick() * .5, t0 + k + .22, .4)
    elif m == 'sting':
        for j, note in enumerate([60, 64, 67, 72]):
            add(out, pl(note, 1.4), t0 + .2 + j * .09, .3)
        add(dr, K, t0 + .2, .9); add(dr, HO, t0 + .2, .8)
        # keep a light happy bed after the sting
        o2, d2 = style('happy', t0 + 1.0, t1)
        out += o2; dr += d2
    return out, dr


for m, t0, t1 in segs:
    o, d = style(m, t0, t1 + .8)
    w = np.zeros(N); a, b = int(t0 * SR), min(N, int((t1 + .8) * SR))
    w[a:b] = 1
    fi = int(.6 * SR); w[a:a + fi] = np.linspace(0, 1, fi)[:len(w[a:a + fi])]
    w[max(a, b - int(.8 * SR)):b] = np.linspace(1, 0, b - max(a, b - int(.8 * SR)))
    music += o * w; drums += d * w
music = music + drums * .55
music[: int(.5 * SR)] *= np.linspace(0, 1, int(.5 * SR))
fo = int(3 * SR); e = int(END * SR); music[e - fo:e] *= np.linspace(1, 0, fo); music[e:] = 0
music /= np.max(np.abs(music)) + 1e-9
sf.write(PFX + 'music.wav', (music * .8).astype(np.float32), SR)

# ---------- SFX ----------
fx = np.zeros(N)


def tone(f, d, a=.005, dec=6, shape='sin'):
    n = int(d * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) if shape == 'sin' else np.sign(np.sin(2 * np.pi * f * t))
    return x * env(n, a, dec)


def ring():
    out = np.zeros(int(1.2 * SR))
    for k in range(2):
        n = int(.5 * SR); t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * 1400 * t) + np.sin(2 * np.pi * 1700 * t)) * (np.sin(2 * np.pi * 20 * t) > 0) * .3 * np.minimum(1, (.5 - t) / .02)
        out[int(k * .6 * SR):int(k * .6 * SR) + n] += x
    return out


def whoosh(d=.5):
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    x = np.concatenate([bp(x[i:i + 2048], 300 + 3000 * (i / n), 600 + 5000 * (i / n)) for i in range(0, n, 2048)])[:n]
    return x * np.sin(np.pi * t / d) ** 2 * .5


def stamp():
    n = len(kick()); t = np.arange(n) / SR
    return (kick()[:n] * 1.2 + lp(rng.standard_normal(n), 2500) * np.exp(-t * 30) * .8) * .9


def boing():
    n = int(.45 * SR); t = np.arange(n) / SR; f = 200 + 400 * np.exp(-t * 6) * (1 + .3 * np.sin(2 * np.pi * 18 * t))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) * .5


def pop():
    n = int(.12 * SR); t = np.arange(n) / SR; f = 900 - 500 * t / .12
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30) * .6


def msg():
    return np.concatenate([tone(1320, .09, dec=25), tone(1760, .2, dec=18)]) * .35


def horn():
    n = int(.9 * SR); t = np.arange(n) / SR; f = 330 + 60 * np.minimum(1, t / .2)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .25 + rng.standard_normal(n) * .05
    return lp(x, 2500) * np.minimum(1, t / .03) * np.minimum(1, (.9 - t) / .1)


def knock():
    n = int(.25 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 110 * t) * np.exp(-t * 25) + lp(rng.standard_normal(n), 800) * np.exp(-t * 40) * .6) * 1.2


def door():
    n = int(1.6 * SR); t = np.arange(n) / SR; f = 90 + 60 * np.sin(2 * np.pi * .7 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (rng.random(n) > .6)
    return bp(x, 300, 2000) * np.sin(np.pi * t / 1.6) * .3


def cheer():
    n = int(2.5 * SR); t = np.arange(n) / SR; x = bp(rng.standard_normal(n), 400, 3000) * (1 + .5 * np.sin(2 * np.pi * 7 * t))
    for _ in range(12):
        add_ = tone(rng.uniform(500, 1200), .4, dec=4) * .2; s = int(rng.uniform(0, 2) * SR); x[s:s + len(add_)] += add_[:n - s]
    return x * np.minimum(1, t / .1) * np.minimum(1, (2.5 - t) / .8) * .35


def ding():
    return sum(tone(f, 1.5, dec=2.5) * a for f, a in [(1568, .5), (3136, .2), (2349, .25)])


def doorbell():
    return np.concatenate([sum(tone(f, .7, dec=3) * a for f, a in [(784, .5), (1568, .15)]), sum(tone(f, 1.2, dec=2.5) * a for f, a in [(622, .5), (1244, .15)])])


def launch():
    n = int(1.5 * SR); t = np.arange(n) / SR
    return lp(rng.standard_normal(n), 1500) * np.minimum(1, t / .3) * .5


def fall():
    n = int(1.0 * SR); t = np.arange(n) / SR; f = 1800 * np.exp(-t * 1.2)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * .25


def boom():
    n = int(1.4 * SR); t = np.arange(n) / SR
    return lp(rng.standard_normal(n), 400) * 1.5 * np.exp(-t * 3) + np.pad(kick(), (0, n - len(kick())))


def bell():
    return sum(tone(f, 3.0, dec=1.2) * a for f, a in [(392, .5), (784, .25), (1176, .12), (523, .1)])


def jingle():
    out = np.zeros(int(1.2 * SR))
    for k in range(8):
        x = sleigh() * 3; i = int(k * .13 * SR); out[i:i + len(x)] += x[:len(out) - i]
    return out


def vboom():
    n = int(1.3 * SR); t = np.arange(n) / SR; f = 62 * np.exp(-t * .9) + 30
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6) * 1.1 + lp(rng.standard_normal(n), 300) * np.exp(-t * 25) * .4)


def tick():
    n = int(.08 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 60) * .6


def buzzer():
    n = int(.9 * SR); t = np.arange(n) / SR
    return lp(np.sign(np.sin(2 * np.pi * 220 * t)) * .4 + np.sign(np.sin(2 * np.pi * 223 * t)) * .3, 3000) * np.minimum(1, (0.9 - t) / .05) * .6


def bounce():
    n = int(.18 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 95 * t) * np.exp(-t * 30) + lp(rng.standard_normal(n), 600) * np.exp(-t * 60) * .5) * 1.2


def swish():
    n = int(.5 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 2500, 8000) * np.sin(np.pi * t / .5) ** 2 * .5


def whistle():
    n = int(.7 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (2800 + 120 * np.sin(2 * np.pi * 35 * t)) * t) * np.minimum(1, t / .02) * np.minimum(1, (.7 - t) / .05) * .35


SFX = dict(ring=ring(), whoosh=whoosh(), stamp=stamp(), boing=boing(), pop=pop(), msg=msg(), horn=horn(), knock=knock(), door=door(), cheer=cheer(),
           ding=ding(), doorbell=doorbell(), launch=launch(), fall=fall(), boom=boom(), bell=bell(), jingle=jingle(), buzzer=buzzer(), bounce=bounce(), swish=swish(), whistle=whistle(), vboom=vboom(), tick=tick())
GAIN = dict(ring=.5, whoosh=.35, stamp=.9, boing=.45, pop=.5, msg=.45, horn=.55, knock=1.0, door=.6, cheer=.7, ding=.5, doorbell=.6, launch=.5, fall=.5, boom=.8, bell=.6, jingle=.6, buzzer=.55, bounce=.8, swish=.6, whistle=.5, vboom=.9, tick=.6)
for e in info['EVENTS']:
    add(fx, SFX[e['type']], e['t'], GAIN[e['type']] * e.get('v', 1))
fx /= max(1, np.max(np.abs(fx)))
sf.write(PFX + 'sfx.wav', fx.astype(np.float32), SR)
print('segments:', [(m, round(a, 1)) for m, a, _ in segs])
