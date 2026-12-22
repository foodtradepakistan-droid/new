"""Original score (star leitmotif) + sound design for The Christmas Star That Vanished."""
import json, os, subprocess
import numpy as np, soundfile as sf
os.environ['PFX'] = 'star_'
_src = open('bday_audio.py').read()
exec(_src.split('# ---------- moods per shot')[0])
info = json.load(open('star_info.json')); tl = json.load(open('star_timeline.json')); END = info['END']; N = int((END + 2) * SR)
SHOT = {s: (a, b) for s, a, b in info['SHOTS']}; mus = np.zeros((2, N))


def put(x, t, g=1.0, pan=0.0):
    add(mus[0], x, t, g * np.sqrt(.5 * (1 - pan)) * 1.414); add(mus[1], x, t, g * np.sqrt(.5 * (1 + pan)) * 1.414)


_c = {}
def memo(name, fn, *a):
    k = (name,) + a
    if k not in _c: _c[k] = fn(*a)
    return _c[k]


def strings(m, d, cut=1500, att=.5, rel=.7):
    n = int((d + rel) * SR); t = np.arange(n) / SR; f = nf(m); vib = 1 + .0025 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 1.2)
    x = sum(2 * ((np.cumsum(f * vib * (1 + dt)) / SR + ph) % 1) - 1 for dt, ph in ((-.0045, .1), (-.001, .47), (.0021, .73), (.0052, .3))) / 4
    return lp(x, cut) * np.minimum(1, t / att) * np.clip((d + rel - t) / rel, 0, 1)


def choir(m, d):
    n = int((d + 1) * SR); t = np.arange(n) / SR; f = nf(m) * (1 + .004 * np.sin(2 * np.pi * 4.8 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(ph * h) / h ** 1.1 for h in range(1, 9)); x = bp(x, 480, 900) + .55 * bp(x, 1000, 1400) + .25 * lp(x, 400); return x * np.minimum(1, t / .9) * np.clip((d + 1 - t) / 1, 0, 1) * .5


def bell_(m, d=2.6): n = int(d * SR); t = np.arange(n) / SR; f = nf(m); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in ((1, 1, 1.9), (2.0, .4, 2.8), (3.01, .24, 4.2), (5.4, .1, 7))) * np.minimum(1, t / .002) * .5
def band(m, d=.9): return pl(m, d)  # banduria-like pluck
def tremolo(m, d):  # rondalla tremolo
    n = int(d * SR) + int(.4 * SR); out = np.zeros(n); k = 0.0
    while k < d: x = pl(m, .4); i = int(k * SR); j = min(n, i + len(x)); out[i:j] += x[:j - i] * (.55 + .45 * np.sin(np.pi * min(1, k / d + .15))); k += .085
    return out
def timp(m=38): n = int(1.3 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(nf(m) * (1 + .25 * np.exp(-t * 30))) / SR) * np.exp(-t * 3.2) + lp(rng.standard_normal(n), 500) * np.exp(-t * 22) * .35
def cym(d=2.5, rev=False): n = int(d * SR); t = np.arange(n) / SR; x = hp(rng.standard_normal(n), 4500); return x * (np.exp((t - d) * 2.6) if rev else np.exp(-t * 2.0)) * .3
def sleigh(): n = int(.13 * SR); t = np.arange(n) / SR; return (sum(np.sin(2 * np.pi * f * t + f) for f in (5200, 6300, 7400, 8300)) * .2 + hp(rng.standard_normal(n), 6500) * .3) * np.exp(-t * 28) * .3
K_, S__, H__ = kick(), snare(), shaker()
# leitmotif: (scale note midi, beats). Key C. "Follow the star"
THEME = [(67, 1), (72, 1.5), (74, .5), (76, 2), (74, 1), (72, 1), (69, 1), (67, 3), (65, 1), (69, 1.5), (72, .5), (71, 2), (67, 1), (74, 1), (72, 4)]
CH = [[48, 60, 64, 67], [45, 57, 60, 64], [41, 57, 60, 65], [43, 55, 59, 62], [41, 57, 60, 65], [48, 60, 64, 67], [43, 55, 59, 62], [48, 60, 64, 67]]


def theme(t0, bpm, inst, g=.3, key=0, upto=99, pan=0):
    b = 60 / bpm; t = t0
    for i, (m, d) in enumerate(THEME[:upto]): put(inst(m + key, d * b), t, g, pan); t += d * b
    return t


def bed(t0, t1, bpm, chords, kind, g=1.0, key=0, start=0):
    beat = 60 / bpm; bar = 4 * beat; t = t0; i = start
    while t < t1 - .4:
        c = [x + key for x in chords[i % len(chords)]]; L = min(bar, t1 - t + .3)
        if kind in ('warm', 'sad', 'hope'):
            put(memo('st', strings, c[0] - 0, round(bar, 2), 700), t, .15 * g)
            for j, m in enumerate(c[1:]): put(memo('st', strings, m, round(bar, 2), 1100 if kind == 'sad' else 1700), t, .062 * g, (-.5, 0, .5)[j])
            pat = [0, 1, 2, 3, 2, 1] if kind != 'hope' else [0, 2, 1, 3, 2, 3, 1, 2]
            for k, p in enumerate(pat): put(memo('pn', piano, nf((c + [c[1] + 12])[p + 1 if p < 3 else 1] + (12 if p == 3 else 0)), 2.2), t + k * bar / len(pat), .15 * g, .2 * (-1) ** k)
            put(memo('pn', piano, nf(c[0]), 3.0), t, .25 * g)
        elif kind in ('fun', 'sneak', 'fest'):
            for off in (0, 1.5, 2, 3) if kind != 'sneak' else (0, 2): n = int(beat * .85 * SR); tt = np.arange(n) / SR; f = nf(c[0] - (0 if kind == 'sneak' else 0) + (7 if off == 2 else 0)); put(lp(np.sin(2 * np.pi * f * tt) + .35 * np.sign(np.sin(2 * np.pi * f * tt)), 650) * env(n, .005, 5), t + off * beat, .34 * g)
            if kind != 'sneak':
                for off in (.5, 1, 1.5, 2.5, 3, 3.5):
                    for j, m in enumerate(c[1:]): put(band(m + 12, .7), t + off * beat + j * .011, .11 * g, -.35 + .35 * j)
                for k in range(8): put(H__, t + k * beat / 2, .55 * g, .3); (put(sleigh(), t + k * beat / 2, .55 * g, -.3) if k % 2 == 0 else 0)
                put(K_, t, .4 * g); put(K_, t + 2 * beat, .34 * g); put(S__, t + beat, .2 * g); put(S__, t + 3 * beat, .2 * g)
                if kind == 'fest':
                    for k in range(8): put(memo('mb', marimba, nf(c[1 + (k * 2) % 3] + 24), .35), t + k * beat / 2, .1 * g, .4 * (-1) ** k)
            else:
                for k, p in enumerate((1, None, 2, 3, None, 2, 1, None)): p and put(memo('mb', marimba, nf(c[p] + 12), .35), t + k * beat / 2, .2 * g, .25 * (-1) ** k)
                for k in range(4): put(H__, t + (k + .5) * beat, .5 * g)
        elif kind == 'chase':
            for k in range(8): n = int(beat / 2 * .9 * SR); put(lp(saw(nf(c[0]), n) + saw(nf(c[0]), n, .005), 900) * env(n, .004, 7), t + k * beat / 2, .17 * g)
            for j, m in enumerate(c[1:]): put(memo('st', strings, m + 12, round(bar, 2), 2400, .12), t, .06 * g, (-.5, 0, .5)[j]); [put(band(m + 12, .4), t + (k + j * .25) * beat, .08 * g, .3) for k in range(4)]
            put(timp(36), t, .5 * g); put(timp(36), t + 2.5 * beat, .3 * g); [put(S__, t + k * beat, .24 * g) for k in (1, 3)]; [put(sleigh(), t + k * beat / 2, .5 * g, .3) for k in range(8)]
        elif kind == 'epic':
            put(memo('st', strings, c[0], round(bar, 2), 900, .1), t, .24 * g); put(memo('st', strings, c[0] - 12, round(bar, 2), 500, .1), t, .22 * g)
            for j, m in enumerate(c[1:]): put(memo('st', strings, m, round(bar, 2), 2600, .15), t, .085 * g, (-.6, 0, .6)[j]); put(memo('st', strings, m + 12, round(bar, 2), 3600, .15), t, .055 * g, (.6, 0, -.6)[j]); put(memo('ch', choir, m + 12, round(bar, 2)), t, .15 * g, (.4, 0, -.4)[j])
            put(timp(c[0] - 12), t, .75 * g); put(timp(c[0] - 12), t + 3 * beat, .45 * g); put(timp(c[0] - 12), t + 3.5 * beat, .5 * g); put(cym(2.2), t, .35 * g)
            for k in range(8): put(memo('bl', bell_, c[1 + k % 3] + 24, 1.4), t + k * beat / 2, .06 * g, .5 * (-1) ** k); put(sleigh(), t + k * beat / 2, .55 * g)
        t += bar; i += 1
    return i


def cue(a, b, fn, fi=.5, fo=1.0):
    """render a cue on its own bus so it can fade without touching others"""
    global mus; keep = mus; mus = np.zeros((2, N)); fn(a, b); w = np.zeros(N); i, j = int(max(0, a) * SR), min(N, int((b + fo) * SR)); w[i:j] = 1; q = int(fi * SR); w[i:i + q] = np.linspace(0, 1, q); r = int(fo * 1.6 * SR); w[max(i, j - r):j] *= np.linspace(1, 0, j - max(i, j - r)); keep += mus * w; mus = keep


A = lambda s: SHOT[s][0]; Z = lambda s: SHOT[s][1]; ln = lambda s, i: [l for l in tl['lines'] if l['shot'] == s][i]; gag = lambda s, g: next(l for l in tl['lines'] if l['shot'] == s and l.get('gag') == g)
MIN = [[45, 57, 60, 64], [41, 57, 60, 65], [48, 55, 60, 64], [43, 55, 59, 62]]; SN = [[45, 57, 60, 64], [45, 57, 60, 66], [41, 57, 60, 65], [40, 56, 59, 64]]
TD = ln('cold_star', 2)['end'] + 1.25
cue(0, TD - 1.0, lambda a, b: (bed(a + .3, b, 84, CH, 'warm', .85), theme(a + .8, 84, lambda m, d: bell_(m + 12, 2.4), .3)), .2, .05)
def dark(a, b):
    put(strings(33, b - a, 260, .8), a, .26); put(strings(40, b - a, 300, 1.2), a, .13)
    for k in np.arange(a + 1.4, b, 1.1): put(timp(33), k, .3); put(timp(33), k + .26, .18)
cue(TD - 1.05, TD, lambda a, b: bed(a, b, 60, [[48, 60, 64, 67]], 'epic', .8), .02, .03); cue(TD + .3, A('title_card'), dark, .1, .3)
def ttl(a, b): bed(a + .25, a + 3.2, 80, [[48, 60, 64, 67]], 'epic', 1.0); theme(a + .3, 150, lambda m, d: bell_(m + 12, 2.0), .34, upto=5)
cue(A('title_card') - .1, Z('title_card') + .2, ttl, .05, .9)
cue(A('vil_plaza') + .4, A('vil_parol'), lambda a, b: bed(a, b, 104, SN, 'sneak')); cue(A('vil_parol'), A('vil_clue'), lambda a, b: (bed(a, b, 76, CH, 'warm', .9), theme(a + .4, 76, lambda m, d: piano(nf(m + 12), 2.4), .2)))
cue(A('vil_clue'), A('vil_carol'), lambda a, b: bed(a, b, 104, SN, 'sneak')); cue(ln('vil_carol', 1)['start'] - .1, A('fly_one'), lambda a, b: bed(a, b, 112, CH, 'fun', .85))
WW = [(67, 1), (72, 1), (72, .5), (74, .5), (72, .5), (71, .5), (69, 1), (69, 1), (69, 1), (74, 1), (74, .5), (76, .5), (74, .5), (72, .5), (71, 1), (67, 1)]
def carol(a, b):
    c0 = ln('vil_carol', 0); t = c0['start'] - .2; bt = (c0['end'] - c0['start'] + .4) / 13
    for m, d in WW: put(bell_(m + 12, 1.2), t, .22); put(band(m, .7), t, .2, .3); t += d * bt
    for k in range(13): put(sleigh(), c0['start'] - .2 + k * bt, .9)
cue(A('vil_carol'), ln('vil_carol', 1)['start'], carol, .1, .4)
cue(A('fly_one'), A('pam_wow'), lambda a, b: (bed(a, b, 132, CH, 'chase', .8), theme(a + .2, 132, lambda m, d: strings(m + 12, d, 3200, .06, .2), .16), theme(A('fly_isle') + .3, 132, lambda m, d: tremolo(m + 12, d), .16)), .1)
cue(A('pam_wow'), A('pam_talk'), lambda a, b: (bed(a, b, 120, CH, 'fest', .95), theme(a + .3, 120, tremolo, .2)), .2); cue(A('pam_talk'), A('ceb_beach'), lambda a, b: bed(a, b, 100, SN, 'sneak', .9))
cue(A('ceb_beach'), A('ceb_talk'), lambda a, b: bed(a, b, 100, CH, 'fun', .8)); cue(A('ceb_talk'), ln('ceb_ofw', 0)['start'] - .3, lambda a, b: bed(a, b, 66, MIN, 'sad', .8)); cue(ln('ceb_ofw', 0)['start'] - .3, A('sto_fly'), lambda a, b: (bed(a, b, 66, MIN, 'sad'), theme(a + .4, 60, lambda m, d: piano(nf(m), 3), .26, upto=12)))
cue(A('sto_fly'), A('dav_wow'), lambda a, b: bed(a, b, 140, MIN, 'chase', .9), .1); cue(A('dav_wow'), A('dav_radio'), lambda a, b: bed(a, b, 96, CH, 'fun', .75)); cue(A('dav_radio'), A('dav_truth'), dark, .4); cue(A('dav_truth'), A('rac_fly'), lambda a, b: (bed(a, b, 62, MIN, 'sad'), theme(ln('dav_truth', 1)['start'] + .2, 58, lambda m, d: bell_(m + 12, 3), .2, upto=8)))
cue(A('rac_fly'), A('hil_jun'), lambda a, b: bed(a, b, 138, MIN, 'chase', .95), .1, .8); cue(A('hil_jun') + .6, A('hil_plan'), lambda a, b: (bed(a, b, 60, MIN, 'sad', .85), theme(a + 1.2, 54, lambda m, d: piano(nf(m + 12), 3), .17)))
cue(A('hil_plan'), ln('hil_plan', 2)['start'] - .2, dark, .3, .6); cue(ln('hil_plan', 2)['start'], A('lit_vil'), lambda a, b: (bed(a, b, 84, [[41, 57, 60, 65], [43, 55, 59, 62]], 'hope', .9), [put(timp(31), k, .3 + .3 * (k - a) / (b - a)) for k in np.arange(a, b, .714)]), .4, .3)
cue(A('lit_vil'), A('lit_map'), lambda a, b: (bed(a, b, 92, CH, 'hope', 1.1), [put(timp(36), k, .25 + .45 * (k - a) / (b - a)) for k in np.arange(a, b, 60 / 92)], put(cym(3, True), b - 3, 1.0), theme(a + .2, 92, lambda m, d: strings(m, d, 2200, .1), .14)), .3, .2)
cue(A('lit_map') + .05, Z('lit_plane'), lambda a, b: (bed(a, b, 92, CH, 'epic', 1.05), theme(a, 92, lambda m, d: strings(m + 12, d, 4200, .06, .3), .3), theme(a, 92, lambda m, d: bell_(m + 24, 2), .16), theme(a, 92, lambda m, d: strings(m, d, 2600, .06, .3), .2)), .02, 1.4)
cue(A('hom_door') + .8, A('hom_hug') + .5, lambda a, b: (put(strings(60, b - a, 900, 1.5), a, .13), put(strings(67, b - a, 1200, 2.0), a, .1)), .6, .8); cue(A('hom_hug') + .3, ln('hom_bell', 0)['start'] - .3, lambda a, b: (bed(a, b, 66, CH, 'warm', 1.05), theme(a, 66, lambda m, d: strings(m + 12, d, 2400, .2, .4), .17), theme(a, 66, lambda m, d: piano(nf(m + 12), 3), .2)), .4, .4)
cue(ln('hom_bell', 0)['start'] - .1, A('noc_usa'), lambda a, b: (bed(a, b, 116, CH, 'fest', .9), theme(a + .1, 116, tremolo, .2)), .1, .8); cue(A('noc_usa'), A('noc_star'), lambda a, b: (bed(a, b, 70, CH, 'warm', .95), theme(a + .5, 70, lambda m, d: piano(nf(m + 12), 2.6), .18)))
TR = ln('noc_star', 1)['end'] + .25
cue(A('noc_star'), TR - .1, lambda a, b: (bed(a, b, 84, [[41, 57, 60, 65], [43, 55, 59, 62]], 'hope', .8), put(cym(2.2, True), b - 2.2, .8)), .3, .1); cue(TR, A('noc_ita'), lambda a, b: (bed(a, b, 92, CH, 'epic', .95), theme(a, 92, lambda m, d: strings(m + 12, d, 4200, .06, .3), .28), theme(a, 92, lambda m, d: bell_(m + 24, 2), .15)), .02, .9)
cue(A('noc_ita'), A('out_end') + .2, lambda a, b: bed(a, b, 112, CH, 'fun', .85)); cue(A('out_end'), END, lambda a, b: (bed(a, b - 2.5, 92, CH, 'epic', .62), theme(a + .1, 92, tremolo, .15), theme(a + 32 * 60 / 92 * .5, 92, lambda m, d: bell_(m + 12, 2), .1)), .4, .1)
# plate reverb
ir_n = int(1.9 * SR); irs = [lp(rng.standard_normal(ir_n), 5200) * np.exp(-np.arange(ir_n) / SR * 3.3) for _ in range(2)]
from scipy.signal import fftconvolve
for c in (0, 1): w = fftconvolve(mus[c], irs[c])[:N]; mus[c] = mus[c] + w / (np.max(np.abs(w)) + 1e-9) * np.max(np.abs(mus[c])) * .3
mus = np.tanh(mus / np.percentile(np.abs(mus), 99.9) * .85); fo = int(1.8 * SR); e = int(END * SR); mus[:, e - fo:e] *= np.linspace(1, 0, fo); mus[:, e:] = 0; sf.write('star_music.wav', (mus * .8).T.astype(np.float32), SR)
# ---------------- SFX ----------------
fx = np.zeros((2, N)); T_ = lambda d: np.arange(int(d * SR)) / SR; nz = lambda d: rng.standard_normal(int(d * SR)); sw = lambda f: np.sin(2 * np.pi * np.cumsum(f) / SR)
def pf(x, t, g=1, pan=0): add(fx[0], x, t, g * np.sqrt(.5 * (1 - pan)) * 1.414); add(fx[1], x, t, g * np.sqrt(.5 * (1 + pan)) * 1.414)
def loopn(d, lo, hi, rate, depth): t = T_(d); return bp(nz(d), lo, hi) * (1 - depth + depth * (.5 + .5 * np.sin(2 * np.pi * rate * t))) * np.minimum(1, t / .5) * np.clip((d - t) / .5, 0, 1)
def moo(): t = T_(1.1); f = 125 + 45 * np.sin(np.pi * t / 1.1); x = np.sign(sw(f)) * .4 + sw(f); return lp(bp(x, 150, 900), 1100) * np.sin(np.pi * t / 1.1) ** .6 * .7
def eng(d): t = T_(d); f = 52 + 22 * np.minimum(1, t / .8); return lp(np.sign(sw(f)) + .6 * nz(d), 420) * np.minimum(1, t / .15) * np.clip((d - t) / .5, 0, 1) * .5
def jetf(d): t = T_(d); u = t / d; return (lp(nz(d), 900) + .4 * bp(nz(d), 1500, 4000)) * np.exp(-((u - .5) / .2) ** 2) * .9
def fwk(): d = 1.7; t = T_(d); b = np.where(t > .28, np.exp(-(t - .28) * 5), 0); return lp(nz(d), 700) * b * 1.7 + hp(nz(d), 5000) * b * .3 * (rng.random(len(t)) > .75) + np.where(t < .28, sw(700 + 2600 * t) * .05, 0)
def church(): t = T_(3.4); return sum(a * np.sin(2 * np.pi * 262 * r * t) * np.exp(-t * k) for r, a, k in ((.5, .5, .9), (1, .7, 1.2), (1.19, .4, 1.6), (1.5, .3, 2), (2, .35, 2.4), (2.6, .15, 4))) * .5
def spark(): return sum(np.pad(bell_(84 + [0, 4, 7, 12, 16, 19][i], .9) * .5, (int(i * .055 * SR), int((5 - i) * .055 * SR))) for i in range(6))
def boing(): t = T_(.4); return sw(260 + 380 * np.exp(-t * 7) * (1 + .3 * np.sin(2 * np.pi * 17 * t))) * np.exp(-t * 6) * .5
def one(k, v):
    t = T_(.5)
    return {'whoosh': lambda: bp(nz(.55), 400, 3600) * np.sin(np.pi * T_(.55) / .55) ** 2 * .7, 'sparkle': spark, 'zap': lambda: (hp(nz(.5), 2500) * (np.sin(2 * np.pi * 31 * t) > .1) * np.exp(-t * 5) + np.sign(np.sin(2 * np.pi * 110 * t)) * np.exp(-t * 7) * .3) * .6, 'powerdown': lambda: lp(np.sign(sw(320 * np.exp(-T_(1.3) * 2.4) + 28)), 900) * np.exp(-T_(1.3) * 1.2) * .5, 'sting': lambda: spark() * 1.1, 'pop': lambda: sw(720 - 900 * T_(.13)) * np.exp(-T_(.13) * 24) * .7, 'clue': lambda: np.concatenate([bell_(76, .16), bell_(79, .16), bell_(84, 1.4)]) * .8, 'boing': boing, 'tick': lambda: np.sin(2 * np.pi * 1500 * T_(.07)) * np.exp(-T_(.07) * 55) * .6, 'ding': lambda: bell_(84, 1.5) + bell_(88, 1.5) * .7, 'moo': moo, 'jeep': lambda: eng(2.0), 'windloop': lambda: loopn(v, 250, 1100, .37, .5) * .5, 'thunder': lambda: lp(nz(2.2), 260) * np.exp(-T_(2.2) * 1.8) * 3.2, 'waveloop': lambda: loopn(v, 220, 1500, .15, .85) * .32, 'fire': lambda: hp(nz(v), 2200) * (rng.random(int(v * SR)) > .9985).astype(float).repeat(1) * 2.2 + loopn(v, 120, 500, 3, .3) * .1, 'crickets': lambda: np.sin(2 * np.pi * 4300 * T_(v)) * (np.sin(2 * np.pi * 27 * T_(v)) > 0) * (np.sin(2 * np.pi * .8 * T_(v)) > .2) * .035, 'radio': lambda: bp(nz(1.3), 900, 3200) * (.5 + .5 * np.sin(2 * np.pi * 7 * T_(1.3))) * .5, 'paper': lambda: hp(nz(.5), 2600) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 9 * t))) * np.exp(-t * 6) * .6, 'plane': lambda: jetf(7.0), 'lampon': lambda: bell_(72 + int(rng.integers(0, 4)) * 4, .8) * .5 + np.pad(tick_(), (0, int(.8 * SR) - len(tick_()))), 'surge': lambda: cym(3.0) * 1.2 + np.pad(timp(29), (0, int(3 * SR) - len(timp(29)))) * 1.2, 'crowd': lambda: bp(nz(2.8), 450, 2600) * (1 + .5 * np.sin(2 * np.pi * 6.5 * T_(2.8))) * np.minimum(1, T_(2.8) / .2) * np.clip((2.8 - T_(2.8)) / 1.4, 0, 1) * .4, 'church': church, 'boomlight': lambda: np.pad(timp(26) * 1.5, (0, int(2.5 * SR) - len(timp(26)))) + cym(2.5) * 1.3, 'firework': fwk, 'scooter': lambda: lp(np.sign(sw(105 + 40 * np.sin(np.pi * T_(1.5) / 1.5))), 1300) * np.sin(np.pi * T_(1.5) / 1.5) * .3, 'ring': lambda: (np.sin(2 * np.pi * 1250 * T_(.7)) + np.sin(2 * np.pi * 1480 * T_(.7))) * (np.sin(2 * np.pi * 18 * T_(.7)) > 0) * .3}[k]()
tick_ = lambda: np.sin(2 * np.pi * 2100 * T_(.05)) * np.exp(-T_(.05) * 70) * .5
LOOP = {'windloop', 'waveloop', 'fire', 'crickets'}
for i, e in enumerate(info['EVENTS']): k, v = e['type'], e['v']; pf(one(k, v), e['t'], 1 if k in LOOP else v, 0 if k in LOOP or k in ('church', 'surge', 'boomlight') else .5 * np.sin(i * 2.4))
fx = np.tanh(fx * .9); fx[:, int((END - 1.5) * SR):int(END * SR)] *= np.linspace(1, 0, int(END * SR) - int((END - 1.5) * SR)); fx[:, int(END * SR):] = 0; sf.write('star_sfx.wav', fx.T.astype(np.float32), SR)
def master():
    """voice-led mix; fixed gain to -14.5 LUFS so quiet scenes stay quiet"""
    import re
    fc = '[0]aresample=48000,highpass=f=70,acompressor=threshold=0.12:ratio=3:attack=5:release=90,equalizer=f=3200:t=q:w=1.1:g=2.5,volume=1.7,pan=stereo|c0=c0|c1=c0,asplit=2[v][sc];[1]aresample=48000,volume=0.62[m];[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=420[md];[2]aresample=48000,volume=0.55[f];[v][md][f]amix=inputs=3:normalize=0'
    inp = ['-i', 'star_voice.wav', '-i', 'star_music.wav', '-i', 'star_sfx.wav']
    e = subprocess.run(['ffmpeg', '-y', '-hide_banner', *inp, '-filter_complex', fc + ',ebur128[o]', '-map', '[o]', '-ar', '48000', '-c:a', 'pcm_f32le', 'star_pre.wav'], capture_output=True, text=True).stderr
    g = -14.5 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'star_pre.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.74:attack=4:release=60:level=false', '-t', str(END), 'star_mix_new.wav'], check=True); os.replace('star_mix_new.wav', 'star_mix.wav'); os.remove('star_pre.wav'); print('gain', round(g, 2))


master()
v, sr = sf.read('star_voice.wav'); m = mus.mean(0); print('music rms by shot (dB):', ' '.join(f"{s}:{20 * np.log10(np.sqrt(np.mean(m[int(a * SR):int(b * SR)] ** 2)) + 1e-6):.0f}" for s, a, b in info['SHOTS']))
