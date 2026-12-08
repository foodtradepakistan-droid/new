"""Female singing voice for the Europe Capitals song.

Kokoro (af_heart) speaks every word; WORLD vocoder re-times each syllable onto its
note (consonants land just before the beat, vowels are stretched) and replaces the
pitch with the melody plus scoops, glides and vibrato.
Outputs song_lead.wav, song_dbl.wav, song_harm.wav (44.1 kHz) + song_timeline.json.
"""
import json, os, re
import numpy as np, soundfile as sf, pyworld as pw
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
import song_script as S

SR, FP = 24000, 5.0
FS = FP / 1000
VOICE = os.environ.get("VOICE", "af_heart")
k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
rng = np.random.default_rng(3)
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
GMAJ = [7, 9, 11, 0, 2, 4, 6]  # pitch classes of G major


def midi(n):
    m = re.match(r"([A-G]#?)(\d)", n)
    return NOTE[m.group(1)] + 12 * (int(m.group(2)) + 1)


def third_above(m):
    """diatonic third above in G major"""
    pc = m % 12
    i = GMAJ.index(pc)
    j = i + 2
    up = (GMAJ[j % 7] - pc) % 12
    return m + up


CACHE = {}
SPOKEN = {"a": "uh", "the": "thuh", "it's": "its", "that's": "thats", "of": "of"}


def analyse(word):
    clean = re.sub(r"[^\w'-]", "", word.replace("~", ""))
    say = S.SAY.get(clean, SPOKEN.get(clean.lower(), clean))
    if say in CACHE:
        return CACHE[say]
    a, sr = k.create(say, voice=VOICE, speed=0.9, lang="en-us")
    i = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, i[0] - 120): i[-1] + 240].astype(np.float64)
    f0, t = pw.harvest(a, SR, f0_floor=110, f0_ceil=520, frame_period=FP)
    sp = pw.cheaptrick(a, f0, t, SR)
    ap = pw.d4c(a, f0, t, SR)
    # remove 1-frame voicing blips
    v = f0 > 0
    for j in range(1, len(v) - 1):
        if v[j] != v[j - 1] and v[j] != v[j + 1]:
            v[j] = v[j - 1]
    CACHE[say] = (v, np.log(sp + 1e-12), ap)
    return CACHE[say]


def split_syllables(v, n):
    """split frames into n (prefix_unvoiced, voiced) chunks + trailing unvoiced"""
    vi = np.where(v)[0]
    if len(vi) < n:  # fallback: equal split of everything
        edges = np.linspace(0, len(v), n + 1).astype(int)
        return [(np.arange(0), np.arange(edges[j], edges[j + 1])) for j in range(n)], np.arange(0)
    groups = np.array_split(vi, n)
    out, prev_end = [], 0
    for g in groups:
        a, b = g[0], g[-1] + 1
        out.append((np.arange(prev_end, a), np.arange(a, b)))
        prev_end = b
    return out, np.arange(prev_end, len(v))


def timemap(src, n_out):
    """source frame positions for n_out output frames: natural attack/release, stretched middle"""
    L = len(src)
    if L == 0:
        return np.zeros(n_out)
    if n_out <= L:
        return np.linspace(src[0], src[-1], n_out)
    a, r = int(L * .4), int(L * .2)
    a, r = min(a, n_out // 3), min(r, n_out // 4)
    mid = n_out - a - r
    pos = np.concatenate([src[0] + np.arange(a), np.linspace(src[0] + a, src[-1] - r, mid),
                          src[-1] - r + 1 + np.arange(r)])
    return np.clip(pos, src[0], src[-1])


def interp(arr, pos):
    i0 = np.floor(pos).astype(int)
    i1 = np.minimum(i0 + 1, len(arr) - 1)
    w = (pos - i0)[:, None]
    return arr[i0] * (1 - w) + arr[i1] * w


def render_word(word, notes, out, t_of, prev_m, shift=0.0, detune=0.0, harm=False):
    """notes: list of (start_s, dur_s, midi). Writes into dict buffers out['lead']."""
    v, lsp, ap = analyse(word)
    syl, tail = split_syllables(v, len(notes))
    frames_sp, frames_ap, frames_f0, t0 = [], [], [], None
    for j, ((pre, vo), (st, du, m)) in enumerate(zip(syl, notes)):
        last = j == len(notes) - 1
        rel = (len(tail) if last else 0)
        gap = 0.06 if last else 0.0
        n_v = int(round((du - gap) / FS)) - rel
        nxt_pre = len(syl[j + 1][0]) if not last else 0
        n_v -= nxt_pre
        pre_f = pre
        if j == 0:
            t0 = st - len(pre) * FS
        if n_v < 6:  # squeeze consonants if no room
            n_v = 6
        pos = timemap(vo, n_v)
        seg = [np.asarray(pre_f, float), pos]
        if last and rel:
            seg.append(np.asarray(tail, float))
        pos_all = np.concatenate(seg)
        frames_sp.append(interp(lsp, pos_all))
        frames_ap.append(interp(ap, pos_all))
        # pitch
        f = np.zeros(len(pos_all))
        nv0 = len(pre_f)
        tt = np.arange(n_v) * FS
        mm = np.full(n_v, m + 0.0)
        src_m = prev_m if prev_m is not None else m - 1.0
        gl = min(0.07, n_v * FS * .4)
        g = np.clip(tt / gl, 0, 1)
        g = g * g * (3 - 2 * g)
        mm = src_m + (m - src_m) * g
        vib_on = np.clip((tt - .28) / .35, 0, 1)
        mm += vib_on * 0.32 * np.sin(2 * np.pi * 5.6 * tt + rng.uniform(0, 6))
        mm += 0.05 * np.sin(2 * np.pi * 1.3 * tt + rng.uniform(0, 6))
        f[nv0:nv0 + n_v] = 440 * 2 ** ((mm + shift - 69) / 12) * (1 + detune)
        frames_f0.append(f)
        prev_m = m
    sp = np.exp(np.concatenate(frames_sp))
    apa = np.clip(np.concatenate(frames_ap), 0, 1)
    f0 = np.concatenate(frames_f0)
    # breathier / brighter tweaks
    if harm:
        apa = np.clip(apa + 0.08, 0, 1)
    y = pw.synthesize(np.ascontiguousarray(f0), np.ascontiguousarray(sp), np.ascontiguousarray(apa), SR, FP)
    n = len(y)
    env = np.ones(n)
    fade = min(240, n // 4)
    env[:fade] = np.linspace(0, 1, fade)
    env[-fade:] = np.linspace(1, 0, fade)
    y *= env
    i = int(t0 * SR)
    buf = out
    if i < 0:
        y = y[-i:]; i = 0
    buf[i:i + len(y)] += y[: len(buf) - i]
    return prev_m


def main():
    secs, lines, chords = S.song()
    end = len(chords) * S.BAR + 2
    N = int(end * SR)
    lead, dbl, harm = np.zeros(N), np.zeros(N), np.zeros(N)
    tl = []
    for L in lines:
        t = L["bar"] * S.BAR
        words = L["text"].split()
        notes = [(midi(n), d) for n, d in L["notes"]]
        ni, prev, sylls = 0, None, []
        for w in words:
            parts = w.split("~")
            ns = []
            for p in parts:
                m, d = notes[ni]
                ns.append((t, d * S.BEAT, m))
                sylls.append(dict(s=re.sub(r"[,!.]", "", p) if False else p, t=round(t, 3), d=round(d * S.BEAT, 3)))
                t += d * S.BEAT
                ni += 1
            render_word(w, ns, lead, None, prev)
            if L["kind"] == "chorus":
                render_word(w, [(a + .012, b, c) for a, b, c in ns], dbl, None, prev, detune=0.004)
                hn = [(a, b, third_above(c)) for a, b, c in ns]
                render_word(w, hn, harm, None, third_above(prev) if prev else None, harm=True)
            prev = ns[-1][2]
        tl.append(dict({k_: v_ for k_, v_ in L.items() if k_ != "notes"}, start=round(L["bar"] * S.BAR, 3),
                       end=round(t, 3), syl=sylls))
        print("sang:", L["text"])
    for name, b in [("lead", lead), ("dbl", dbl), ("harm", harm)]:
        y = resample_poly(b, 147, 80)
        y = y / (np.abs(lead).max() + 1e-9) * 0.8
        sf.write(f"song_{name}.wav", y.astype(np.float32), 44100)
    json.dump(dict(bpm=S.BPM, beat=S.BEAT, bar=S.BAR, end=end, secs=secs, chords=chords, lines=tl),
              open("song_timeline.json", "w"), indent=1)


if __name__ == "__main__":
    main()
