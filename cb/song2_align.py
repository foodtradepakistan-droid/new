"""Roll Around Europe (user-supplied MP3): align the known lyrics to the audio word by word.

Input: Whisper word timings (song2_words.json) + the canonical lyrics below.
Output: song2_timeline.json (sections, lines, per-word times) and Roll_Around_Europe.srt
"""
import json, re, difflib

C = {  # code: (country, capital)
    "fra": ("France", "Paris"), "esp": ("Spain", "Madrid"), "prt": ("Portugal", "Lisbon"), "gbr": ("United Kingdom", "London"),
    "irl": ("Ireland", "Dublin"), "bel": ("Belgium", "Brussels"), "nld": ("Netherlands", "Amsterdam"), "lux": ("Luxembourg", "Luxembourg"),
    "deu": ("Germany", "Berlin"), "che": ("Switzerland", "Bern"), "aut": ("Austria", "Vienna"), "ita": ("Italy", "Rome"),
    "pol": ("Poland", "Warsaw"), "cze": ("Czechia", "Prague"), "svk": ("Slovakia", "Bratislava"), "hun": ("Hungary", "Budapest"),
    "dnk": ("Denmark", "Copenhagen"), "nor": ("Norway", "Oslo"), "swe": ("Sweden", "Stockholm"), "fin": ("Finland", "Helsinki"),
    "isl": ("Iceland", "Reykjavik"), "est": ("Estonia", "Tallinn"), "lva": ("Latvia", "Riga"), "ltu": ("Lithuania", "Vilnius"),
    "grc": ("Greece", "Athens"), "hrv": ("Croatia", "Zagreb"), "srb": ("Serbia", "Belgrade"), "rou": ("Romania", "Bucharest"),
    "bgr": ("Bulgaria", "Sofia"), "ukr": ("Ukraine", "Kyiv"), "svn": ("Slovenia", "Ljubljana"), "alb": ("Albania", "Tirana"),
}
CHORUS = ["Roll around, roll around Europe (oh-oh!)", "Every ball has got a capital home",
          "Sing it with me, city by city", "Countryballs, we know them all! (Hey!)"]
PRE = ["Pack your bags and spin the globe", "Every country, every road",
       "Clap your hands and sing it loud", "Make your little countryball proud!"]
# (section, region, [(line, code|None)])
SONG = [
    ("intro", None, [("(Hey! Hey!) Grab your map, it's time to go!", None), ("Thirty-two capitals, here we go!", None), ("(Oh-oh-oh, Europe!)", None)]),
    ("verse", "WESTERN EUROPE", [("France is Paris, shining bright", "fra"), ("Spain is Madrid, sunny day", "esp"), ("Portugal, Lisbon by the sea", "prt"),
                                 ("UK, London, cup of tea", "gbr"), ("Ireland's Dublin, green and free", "irl"), ("Belgium, Brussels, waffles please", "bel"),
                                 ("Netherlands, it's Amsterdam", "nld"), ("Luxembourg is... Luxembourg! (Huh?!)", "lux")]),
    ("pre", None, [(l, None) for l in PRE]),
    ("chorus", None, [(l, None) for l in CHORUS]),
    ("verse", "CENTRAL EUROPE", [("Germany, Berlin, wunderbar", "deu"), ("Switzerland, it's Bern, tick tock", "che"), ("Austria, Vienna waltz", "aut"),
                                 ("Italy, it's Rome, bella!", "ita"), ("Poland, Warsaw, strong and proud", "pol"), ("Czechia, it's Prague, so fine", "cze"),
                                 ("Slovakia, Bratislava", "svk"), ("Hungary, it's Budapest!", "hun")]),
    ("pre", None, [(l, None) for l in PRE]),
    ("chorus", None, [(l, None) for l in CHORUS]),
    ("verse", "NORTHERN EUROPE", [("Denmark, Copenhagen, hey!", "dnk"), ("Norway, Oslo, fjords away", "nor"), ("Sweden, Stockholm, sing along", "swe"),
                                  ("Finland, Helsinki, sauna song", "fin"), ("Iceland, it's Reykjavik", "isl"), ("Estonia, Tallinn, quick quick quick!", "est"),
                                  ("Latvia, that's Riga", "lva"), ("Lithuania, Vilnius!", "ltu")]),
    ("verse", "SOUTH & EAST EUROPE", [("Greece has Athens, old and wise", "grc"), ("Croatia, Zagreb, checkered pride", "hrv"), ("Serbia, it's Belgrade", "srb"),
                                      ("Romania, Bucharest", "rou"), ("Bulgaria, Sofia", "bgr"), ("Ukraine is Kyiv, blue and gold", "ukr"),
                                      ("Slovenia, Ljubljana", "svn"), ("Albania, Tirana!", "alb")]),
    ("bridge", None, [("Who's got Paris? (France!)", "fra"), ("Who's got Rome? (Italy!)", "ita"), ("Who's got Berlin? (Germany!)", "deu"),
                      ("Who's got Oslo? (Norway!)", "nor"), ("Who's got Athens? (Greece!)", "grc"), ("Who's got Warsaw? (Poland!)", "pol"),
                      ("Who's got Kyiv? (Ukraine!)", "ukr"), ("Now you know them, sing again!", None)]),
    ("chorus", None, [(l, None) for l in CHORUS[:3]] + [("Countryballs, we know them all!", None)]),
    ("chorus2", None, [("Roll around, roll around Europe (oh-oh!)", None), ("From the mountains all the way to the sea", None),
                       ("Sing it with me, city by city", None), ("Countryballs, sing along with me!", None)]),
    ("outro", None, [("Thirty-two capitals... (you know them all!)", None), ("Roll around, roll around... (Europe!)", None)]),
]
# how the singer pronounces / whisper spells things -> canonical token
NORM_ALIAS = {"32": "thirtytwo", "thirty": "thirtytwo", "kiev": "kyiv", "countryball": "countryballs"}


def norm(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower())
    return NORM_ALIAS.get(w, w)


def main():
    srcs = []
    for fn in ("song2_words.json", "song2_words_small.json"):  # medium first, small fills gaps
        hw_ = []
        for x in json.load(open(fn)):
            n = norm(x["w"])
            if n:
                hw_.append(dict(n=n, s=x["s"], e=x["e"]))
        srcs.append(hw_)
    lyr = []  # flat lyric tokens
    lines = []
    for si, (sec, region, ls) in enumerate(SONG):
        for li, (text, code) in enumerate(ls):
            L = dict(sec=sec, si=si, li=li, region=region, text=text, code=code, words=[])
            if code:
                L["country"], L["capital"] = C[code]
            for tok in text.split():
                n = norm(tok)
                if n == "thirtytwo" and tok.lower().startswith("thirty-two"):
                    pass
                wd = dict(w=tok, n=n)
                L["words"].append(wd)
                if n:
                    lyr.append(wd)
            lines.append(L)
    a = [w["n"] for w in lyr]
    for hw in srcs:
        res = [dict() for _ in lyr]
        b = [w["n"] for w in hw]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
                for k in range(i2 - i1):
                    ok = tag == "equal" or difflib.SequenceMatcher(None, a[i1 + k], b[j1 + k]).ratio() > .5
                    if ok:
                        res[i1 + k] = dict(s=hw[j1 + k]["s"], e=hw[j1 + k]["e"], m=True)
            elif tag == "replace":
                jj = j1
                for k in range(i1, i2):
                    best, bj = 0, None
                    for j in range(jj, j2):
                        r = difflib.SequenceMatcher(None, a[k], b[j]).ratio()
                        if r > best:
                            best, bj = r, j
                    if bj is not None and best >= .55:
                        res[k] = dict(s=hw[bj]["s"], e=hw[bj]["e"], m=True); jj = bj + 1
        for w, r in zip(lyr, res):
            if r and "s" not in w:
                # sanity: keep order with already placed neighbours
                w.update(r)
    # drop anchors that break time order (keep the majority-consistent ones)
    for k in range(1, len(lyr) - 1):
        if "s" in lyr[k]:
            pv = next((lyr[q]["s"] for q in range(k - 1, -1, -1) if "s" in lyr[q]), None)
            nx = next((lyr[q]["s"] for q in range(k + 1, len(lyr)) if "s" in lyr[q]), None)
            if (pv is not None and lyr[k]["s"] < pv - .05) or (nx is not None and lyr[k]["s"] > nx + .05):
                for kk in ("s", "e", "m"):
                    lyr[k].pop(kk, None)
    # interpolate the unmatched words between anchors (by character length)
    i = 0
    while i < len(lyr):
        if "s" in lyr[i]:
            i += 1; continue
        j = i
        while j < len(lyr) and "s" not in lyr[j]:
            j += 1
        t0 = lyr[i - 1]["e"] if i > 0 else max(0, lyr[j]["s"] - .4 * (j - i))
        t1 = lyr[j]["s"] if j < len(lyr) else t0 + .4 * (j - i)
        if t1 - t0 > .45 * (j - i) + .3:  # long gap (instrumental): keep words packed toward the anchor side
            if i > 0 and j < len(lyr) and lyr[i - 1]["e"] < lyr[j]["s"]:
                t0 = max(t0, t1 - .38 * (j - i))
        tot = sum(len(lyr[k]["n"]) + 2 for k in range(i, j))
        t = t0
        for k in range(i, j):
            d = (t1 - t0) * (len(lyr[k]["n"]) + 2) / tot
            lyr[k]["s"], lyr[k]["e"], lyr[k]["m"] = t, t + d, False
            t += d
        i = j
    # enforce monotonic, cap long words
    prev = 0
    for w in lyr:
        w["s"] = max(w["s"], prev)
        w["e"] = max(w["e"], w["s"] + .08)
        prev = w["s"]
    for L in lines:
        ws = [w for w in L["words"] if "s" in w]
        for w in L["words"]:  # tokens with no letters (e.g. "...") inherit
            if "s" not in w:
                w["s"] = w["e"] = ws[0]["s"]
        L["start"], L["end"] = round(L["words"][0]["s"], 3), round(L["words"][-1]["e"], 3)
        L["words"] = [dict(w=w["w"], t=round(w["s"], 3), d=round(min(1.2, w["e"] - w["s"]), 3), m=w.get("m", False)) for w in L["words"]]
    # section spans: from first line start (minus lead) to next section start
    secs = []
    for si, (sec, region, ls) in enumerate(SONG):
        sl = [l for l in lines if l["si"] == si]
        secs.append(dict(name=sec, region=region, start=sl[0]["start"], end=sl[-1]["end"]))
    for k in range(len(secs)):
        secs[k]["t0"] = 0 if k == 0 else round(min(secs[k]["start"] - .35, (secs[k - 1]["end"] + secs[k]["start"]) / 2), 3)
    beats = json.load(open("song2_beats.json"))
    import subprocess
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "Roll_Around_Europe.mp3"]))
    json.dump(dict(end=round(dur, 3), beats=beats["beats"], tempo=beats["tempo"], rms=beats["rms"], rms_dt=beats["rms_dt"],
                   secs=secs, lines=lines), open("song2_timeline.json", "w"), indent=1)
    # SRT
    def ts(x):
        ms = int(round(x * 1000)); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
    out = []
    for n, L in enumerate(lines, 1):
        nxt = lines[n].get("start") if n < len(lines) else L["end"] + 1.5
        end = min(L["end"] + .6, nxt - .02)
        out.append(f"{n}\n{ts(L['start'])} --> {ts(end)}\n{L['text']}\n")
    open("Roll_Around_Europe.srt", "w").write("\n".join(out))
    unm = sum(1 for w in lyr if not w.get("m"))
    print(f"lines {len(lines)}, words {len(lyr)}, anchored {len(lyr)-unm}, interpolated {unm}, end {dur:.1f}")
    for L in lines:
        flag = "" if all(w["m"] for w in L["words"] if re.sub(r'[^a-z]', '', w["w"].lower())) else "  ~"
        print(f"{L['start']:7.2f} {L['end']:7.2f} {L['sec']:7} {L['text']}{flag}")


if __name__ == "__main__":
    main()
