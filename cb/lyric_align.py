"""Generic lyrics-to-audio aligner.

usage: python3 lyric_align.py LYRICS.txt SONG.mp3 BEATS.json OUT_PREFIX WORDS1.json [WORDS2.json ...]

LYRICS.txt: "[Section name]" headers, one sung line per row; "(...)" marks backing vocals / ad-libs.
WORDS*.json: faster-whisper word timings [{w,s,e}], best model first; later files only fill gaps.
Writes OUT_PREFIX_timeline.json and OUT_PREFIX.srt.
"""
import json, re, sys, difflib, subprocess

ALIAS = {"7000": "seventhousand"}


def norm(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower())
    return ALIAS.get(w, w)


def parse(path):
    secs, cur = [], None
    for raw in open(path, encoding="utf-8"):
        s = raw.strip()
        if not s:
            continue
        m = re.match(r"^\[(.+?)\]$", s)
        if m:
            name = m.group(1)
            key = re.split(r"[–\-:]", name)[0].strip().lower()
            key = {"pre-chorus": "pre", "pre chorus": "pre", "final chorus": "final"}.get(key, key.split()[0])
            cur = dict(name=name, key=key, lines=[])
            secs.append(cur)
        else:
            cur["lines"].append(s)
    return secs


def tokens_for_match(word):
    """a display word may hold several sung tokens (oh-oh-oh) -> split for matching"""
    parts = [norm(p) for p in re.split(r"[-…]", word)]
    return [p for p in parts if p]


def main():
    lyr_path, mp3, beats_path, out = sys.argv[1:5]
    word_files = sys.argv[5:]
    secs = parse(lyr_path)
    lines, toks = [], []  # toks: matching units -> (line_idx, word_idx)
    for si, s in enumerate(secs):
        for li, text in enumerate(s["lines"]):
            L = dict(sec=s["key"], sname=s["name"], si=si, li=li, text=text, words=[])
            inpar = False
            for wi, w in enumerate(text.split()):
                ad = inpar or w.startswith("(")
                if "(" in w: inpar = True
                if ")" in w: inpar = False
                L["words"].append(dict(w=w, adlib=ad))
                for tk in tokens_for_match(w):
                    toks.append(dict(n=tk, L=len(lines), W=wi))
            lines.append(L)
    a = [t["n"] for t in toks]
    for fn in word_files:
        hw = []
        for x in json.load(open(fn)):
            n = norm(x["w"])
            if n in ("7000", "seventhousand"):  # "7,000" -> seven / thousand
                m_ = (x["s"] + x["e"]) / 2
                hw += [dict(n="seven", s=x["s"], e=m_), dict(n="thousand", s=m_, e=x["e"])]
            elif n:
                hw.append(dict(n=n, s=x["s"], e=x["e"]))
        b = [x["n"] for x in hw]
        # weighted monotonic alignment (Needleman-Wunsch, free gaps, fuzzy matches)
        n_, m_ = len(a), len(b)
        sim = lambda p, q: 1.0 if p == q else difflib.SequenceMatcher(None, p, q).ratio()
        S = [[0.0] * (m_ + 1) for _ in range(n_ + 1)]
        B = [[0] * (m_ + 1) for _ in range(n_ + 1)]
        for i_ in range(1, n_ + 1):
            Si, Sp = S[i_], S[i_ - 1]
            for j_ in range(1, m_ + 1):
                best, bk = Sp[j_], 1
                if Si[j_ - 1] > best: best, bk = Si[j_ - 1], 2
                r = sim(a[i_ - 1], b[j_ - 1]) if abs(i_ / n_ - j_ / m_) < .25 else 0
                if r >= .6 and Sp[j_ - 1] + r > best: best, bk = Sp[j_ - 1] + r, 3
                Si[j_], B[i_][j_] = best, bk
        i_, j_, pairs = n_, m_, []
        while i_ > 0 and j_ > 0:
            k = B[i_][j_]
            if k == 3: pairs.append((i_ - 1, j_ - 1)); i_ -= 1; j_ -= 1
            elif k == 1: i_ -= 1
            else: j_ -= 1
        for i, j in pairs:
            if "s" not in toks[i]:
                toks[i].update(s=hw[j]["s"], e=hw[j]["e"], m=True)
        for k in range(len(toks)):
            if "s" not in toks[k]:
                continue
            pv = next((toks[q]["s"] for q in range(k - 1, -1, -1) if "s" in toks[q]), None)
            nx = next((toks[q]["s"] for q in range(k + 1, len(toks)) if "s" in toks[q]), None)
            if (pv is not None and toks[k]["s"] < pv - .05) or (nx is not None and toks[k]["s"] > nx + .05):
                for kk in ("s", "e", "m"):
                    toks[k].pop(kk, None)
    # interpolate gaps; long gaps (instrumental) -> pack words next to the anchor on the same line
    i = 0
    while i < len(toks):
        if "s" in toks[i]:
            i += 1; continue
        j = i
        while j < len(toks) and "s" not in toks[j]:
            j += 1
        n = j - i
        t0 = toks[i - 1]["e"] if i > 0 else None
        t1 = toks[j]["s"] if j < len(toks) else None
        if t0 is None: t0 = t1 - .35 * n
        if t1 is None: t1 = t0 + .45 * n
        if t1 - t0 > .5 * n + .4:
            same_prev = i > 0 and toks[i - 1]["L"] == toks[i]["L"]
            if same_prev:
                t1 = t0 + .42 * n
            else:
                t0 = t1 - .42 * n
        tot = sum(len(toks[k]["n"]) + 2 for k in range(i, j))
        t = t0
        for k in range(i, j):
            d = (t1 - t0) * (len(toks[k]["n"]) + 2) / tot
            toks[k].update(s=t, e=t + d, m=False); t += d
        i = j
    # back to display words
    for L in lines:
        for w in L["words"]:
            w["_t"] = []
    for tk in toks:
        lines[tk["L"]]["words"][tk["W"]]["_t"].append(tk)
    for L in lines:
        for w in L["words"]:
            ts = w.pop("_t")
            if ts:
                w["t"], w["e"], w["m"] = ts[0]["s"], ts[-1]["e"], all(x["m"] for x in ts)
        known = [w for w in L["words"] if "t" in w]
        for k, w in enumerate(L["words"]):
            if "t" not in w:
                nb = next((x for x in L["words"][k:] if "t" in x), known[-1])
                w["t"], w["e"], w["m"] = nb["t"], nb["t"], False
        prev = 0
        for w in L["words"]:
            w["t"] = max(w["t"], prev); w["e"] = max(w["e"], w["t"] + .08); prev = w["t"]
            w["d"] = round(min(6.0, w["e"] - w["t"]), 3); w["t"] = round(w["t"], 3); w.pop("e")
        L["start"] = L["words"][0]["t"]
        L["end"] = round(L["words"][-1]["t"] + L["words"][-1]["d"], 3)
    import os
    if os.path.exists(out + "_fix.json"):  # manual pins: {"line:word": [t, d]} (0-based)
        for key, (t_, d_) in json.load(open(out + "_fix.json")).items():
            li_, wi_ = map(int, key.split(":"))
            lines[li_]["words"][wi_].update(t=t_, d=d_, m=True)
            lines[li_]["end"] = round(max(w["t"] + w["d"] for w in lines[li_]["words"]), 3)
    out_secs = []
    for si, s in enumerate(secs):
        sl = [l for l in lines if l["si"] == si]
        out_secs.append(dict(name=s["key"], title=s["name"], start=sl[0]["start"], end=sl[-1]["end"]))
    for k, s in enumerate(out_secs):
        s["t0"] = 0 if k == 0 else round(min(s["start"] - .4, (out_secs[k - 1]["end"] + s["start"]) / 2), 3)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]))
    bt = json.load(open(beats_path))
    json.dump(dict(end=round(dur, 3), beats=bt["beats"], tempo=bt["tempo"], rms=bt["rms"], rms_dt=bt["rms_dt"], secs=out_secs, lines=lines),
              open(out + "_timeline.json", "w"), indent=1, ensure_ascii=False)

    def ts(x):
        ms = int(round(x * 1000)); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
    srt = []
    for n, L in enumerate(lines, 1):
        nxt = lines[n]["start"] if n < len(lines) else L["end"] + 2
        srt.append(f"{n}\n{ts(L['start'])} --> {ts(min(L['end'] + .7, nxt - .02))}\n{L['text']}\n")
    open(out + ".srt", "w", encoding="utf-8").write("\n".join(srt))
    nm = sum(1 for t in toks if t["m"])
    print(f"lines {len(lines)}  tokens {len(toks)}  heard {nm}  placed-between {len(toks)-nm}  end {dur:.1f}")
    for L in lines:
        miss = [w["w"] for w in L["words"] if not w["m"]]
        print(f"{L['start']:7.2f} {L['end']:7.2f} {L['sec']:6} {L['text']}" + (f"   ~{miss}" if miss else ""))


if __name__ == "__main__":
    main()
