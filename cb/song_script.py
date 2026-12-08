"""Europe Capitals Song (countryballs) — original lyrics, melody and arrangement data.

Key G major, 116 BPM, 4/4.  Syllables inside a word are split with '~'.
Each lyric line gets a list of (note, beats); one note per syllable, '-' = rest.
"""
BPM = 116
BEAT = 60 / BPM
BAR = 4 * BEAT

# chord per bar (root names); used by the backing track and the harmony voice
VERSE_CH = ["G", "D", "Em", "C", "G", "D", "C", "D"]
CHORUS_CH = ["C", "D", "Bm", "Em", "C", "D", "G", "G"]
INTRO_CH = ["C", "D", "G", "G"]

# verse melody templates per bar: first N-1 syllables use these eighth notes, last one is held
VT = [
    (["B4", "B4", "A4", "G4", "A4", "B4", "D5"], "B4"),
    (["A4", "A4", "F#4", "A4", "B4", "A4", "F#4"], "A4"),
    (["G4", "G4", "E4", "G4", "B4", "A4", "G4"], "G4"),
    (["G4", "G4", "A4", "G4", "E4", "G4", "A4"], "G4"),
    (["D5", "D5", "B4", "D5", "E5", "D5", "B4"], "D5"),
    (["A4", "B4", "A4", "F#4", "A4", "B4", "A4"], "A4"),
    (["E5", "E5", "D5", "C5", "D5", "E5", "D5"], "C5"),
    (["D5", "C5", "B4", "A4", "B4", "A4", "B4"], "A4"),
]

# code, country, capital, lyric (syllables with ~), region
VERSES = [
    [("fra", "France", "Paris", "France has Pa~ris, shi~ning bright"),
     ("esp", "Spain", "Madrid", "Spain is Ma~drid, sun~ny day"),
     ("prt", "Portugal", "Lisbon", "Por~tu~gal, Lis~bon by the sea"),
     ("gbr", "United Kingdom", "London", "U~K, Lon~don, cup of tea"),
     ("irl", "Ireland", "Dublin", "Ire~land's Dub~lin, green and free"),
     ("bel", "Belgium", "Brussels", "Bel~gium, Brus~sels, waf~fles please"),
     ("nld", "Netherlands", "Amsterdam", "Ne~ther~lands, it's Am~ster~dam"),
     ("lux", "Luxembourg", "Luxembourg", "Lux~em~bourg is Lux~em~bourg!")],
    [("deu", "Germany", "Berlin", "Ger~ma~ny, Ber~lin, wun~der~bar"),
     ("che", "Switzerland", "Bern", "Swit~zer~land, it's Bern, tick tock"),
     ("aut", "Austria", "Vienna", "Aus~tri~a, Vi~en~na waltz"),
     ("ita", "Italy", "Rome", "I~ta~ly, it's Rome, bel~la"),
     ("pol", "Poland", "Warsaw", "Po~land, War~saw, strong and proud"),
     ("cze", "Czechia", "Prague", "Czech~i~a, it's Prague, so fine"),
     ("svk", "Slovakia", "Bratislava", "Slo~va~ki~a, Bra~ti~sla~va"),
     ("hun", "Hungary", "Budapest", "Hun~ga~ry, it's Bu~da~pest")],
    [("dnk", "Denmark", "Copenhagen", "Den~mark, Co~pen~ha~gen, hey"),
     ("nor", "Norway", "Oslo", "Nor~way, Os~lo, fjords a~way"),
     ("swe", "Sweden", "Stockholm", "Swe~den, Stock~holm, sing a~long"),
     ("fin", "Finland", "Helsinki", "Fin~land, Hel~sin~ki, sau~na"),
     ("isl", "Iceland", "Reykjavik", "Ice~land, it's Reyk~ja~vik"),
     ("est", "Estonia", "Tallinn", "Es~to~ni~a, Tal~linn"),
     ("lva", "Latvia", "Riga", "Lat~vi~a, that's Ri~ga"),
     ("ltu", "Lithuania", "Vilnius", "Lith~u~a~ni~a, Vil~ni~us")],
    [("grc", "Greece", "Athens", "Greece has A~thens, old and wise"),
     ("hrv", "Croatia", "Zagreb", "Cro~a~tia, Za~greb, check~ered pride"),
     ("srb", "Serbia", "Belgrade", "Ser~bi~a, it's Bel~grade"),
     ("rou", "Romania", "Bucharest", "Ro~ma~ni~a, Bu~cha~rest"),
     ("bgr", "Bulgaria", "Sofia", "Bul~ga~ri~a, So~fi~a"),
     ("ukr", "Ukraine", "Kyiv", "U~kraine is Kyiv, blue and gold"),
     ("svn", "Slovenia", "Ljubljana", "Slo~ve~ni~a, Ljub~lja~na"),
     ("alb", "Albania", "Tirana", "Al~ba~ni~a, Ti~ra~na")],
]

CHORUS = [
    ("Roll a~round, roll a~round Eu~rope",
     [("E5", 1), ("D5", .5), ("D5", 1), ("E5", .5), ("D5", .5), ("D5", .5), ("D5", 1.5), ("A4", 2.5)]),
    ("Ev~'ry ball has got a cap~i~tal home",
     [("D5", .5), ("D5", .5), ("F#5", 1), ("E5", .5), ("D5", .5), ("B4", .5), ("D5", .5), ("B4", .5), ("A4", .5), ("B4", 3)]),
    ("Sing it with me, ci~ty by ci~ty",
     [("E5", 1), ("D5", .5), ("C5", .5), ("E5", 1.5), ("D5", .5), ("D5", .5), ("A4", .5), ("B4", .5), ("A4", 2.5)]),
    ("Coun~try~balls, we know them all!",
     [("D5", .5), ("E5", .5), ("D5", 1.5), ("B4", .5), ("D5", .5), ("B4", .5), ("G4", 4)]),
]
CHORUS_END = ("Coun~try~balls, sing a~long with me!",
              [("D5", .5), ("E5", .5), ("D5", 1), ("B4", .5), ("D5", .5), ("E5", 1), ("B4", 1), ("G4", 3)])

# spelling fixes for the TTS (sung text -> what the voice should say)
SAY = {"Reykjavik": "Rake-ya-vick", "Kyiv": "Keev", "Ljubljana": "Loo-blyah-nah", "Czechia": "Check-ee-ah",
       "Bratislava": "Brah-tee-slah-vah", "Tallinn": "Tah-lin", "Vilnius": "Vil-nee-us", "Zagreb": "Zah-greb",
       "Tirana": "Tee-rah-nah", "Sofia": "Soh-fee-ah", "wunderbar": "voonder-bar", "Riga": "Ree-gah",
       "Bucharest": "Boo-ka-rest", "bella": "bella", "UK": "U.K.", "Ev'ry": "Every", "Helsinki": "Hell-sinki",
       "Belgrade": "Bel-grade", "Oslo": "Oz-low"}


def verse_line(lyric, bar):
    syl = sum(len(w.split("~")) for w in lyric.split())
    tpl, fin = VT[bar]
    assert 5 <= syl <= 8, (lyric, syl)
    notes = [(n, .5) for n in tpl[: syl - 1]]
    notes.append((fin, 4 - .5 * (syl - 1)))
    return notes


def song():
    """Return sections, lines (with absolute beat positions) and per-bar chords."""
    secs, lines, chords = [], [], []
    bar = 0

    def sec(name, nbars, ch, extra=None):
        nonlocal bar
        secs.append(dict(name=name, bar=bar, bars=nbars, **(extra or {})))
        chords.extend(ch)
        bar += nbars

    sec("intro", 4, INTRO_CH)
    order = ["v0", "c", "v1", "c", "v2", "v3", "c2", "outro"]
    for o in order:
        if o.startswith("v"):
            vi = int(o[1])
            for i, (code, name, cap, lyr) in enumerate(VERSES[vi]):
                lines.append(dict(kind="verse", verse=vi, idx=i, code=code, country=name, capital=cap,
                                  text=lyr, bar=bar + i, notes=verse_line(lyr, i)))
            sec("verse", 8, VERSE_CH, dict(verse=vi))
        elif o.startswith("c"):
            for i, (lyr, notes) in enumerate(CHORUS):
                if o == "c2" and i == 3:
                    lyr, notes = CHORUS_END
                assert abs(sum(d for _, d in notes) - 8) < 1e-6, lyr
                assert len(notes) == sum(len(w.split("~")) for w in lyr.split()), lyr
                lines.append(dict(kind="chorus", idx=i, text=lyr, bar=bar + 2 * i, notes=notes, final=o == "c2"))
            sec("chorus", 8, CHORUS_CH, dict(final=o == "c2"))
        else:
            sec("outro", 4, ["C", "D", "G", "G"])
    return secs, lines, chords


if __name__ == "__main__":
    s, l, c = song()
    print(len(c), "bars", len(c) * BAR, "s")
    for x in l:
        print(x["bar"], x["text"], x["notes"])
