"""Scripts for 3 original Shorts. Line: dict(block, phase, spk, text, pre=gap_before, **extra)."""

def mk():
    S = {}
    # ------------------------------------------------------------------ ENVELOPE REVEAL
    L = []
    a = lambda *x, **k: L.append(dict(block=x[0], phase=x[1], spk=x[2], text=x[3], **k))
    a("intro", "hook", "n", "The 2026 military rankings just dropped. Let's watch the countryballs open their results.", pre=0.3)
    seq = [
        ("ita", "#10", "happy", "Mamma mia! I made the top ten!", "confetti"),
        ("gbr", "#8", "angry", "Eighth?! I demand a recount. And a cup of tea.", "rage"),
        ("tur", "#9", "happy", "Ninth! My best ever! Drones for everyone!", "confetti"),
        ("jpn", "#7", "happy", "Seventh. Above Britain. So sorry, Britain.", "confetti"),
        ("ind", "#4", "angry", "Only four?! I have one point four million soldiers!", "rage"),
        ("chn", "#3", "angry", "Third? This is unacceptable.", "rage"),
        ("pak", "#14", "happy", "Fourteen for now. But I am coming back, inshallah!", "confetti"),
    ]
    for code, rank, mood, line, fx in seq:
        a(code, "open", code, line, pre=1.55, rank=rank, mood=mood, fx=fx)
    a("final", "two", "n", "Two envelopes left. Number one, and number two.", pre=0.7)
    a("final", "grab", "usa", "That one is mine.", pre=0.25)
    a("final", "grab", "rus", "Nyet. Is mine.", pre=0.15, mood="angry")
    a("final", "rip", "n", "So who got number one? Find out in the full video.", pre=1.4)
    S["envelope"] = L

    # ------------------------------------------------------------------ QUIZ
    L = []
    a = lambda *x, **k: L.append(dict(block=x[0], phase=x[1], spk=x[2], text=x[3], **k))
    a("intro", "hook", "n", "Guess the military rank. Four rounds. Keep score.", pre=0.3)
    rounds = [
        ("jpn", ["#3", "#7", "#12", "#20"], 1, "Very polite seventh place."),
        ("ind", ["#4", "#2", "#6", "#11"], 0, "Top four, baby!"),
        ("tur", ["#15", "#11", "#20", "#9"], 3, "Ninth! Best ever!"),
        ("pak", ["#8", "#21", "#14", "#5"], 2, "Fourteen. For now!"),
    ]
    names = {"jpn": "Japan", "ind": "India", "tur": "Türkiye", "pak": "Pakistan"}
    for i, (code, opts, ans, quip) in enumerate(rounds):
        b = f"r{i + 1}"
        a(b, "q", "n", f"Round {i + 1}. What rank is {names[code]}?", pre=0.9, code=code, opts=opts, ans=ans)
        a(b, "count", "n", "Three. Two. One.", pre=0.15, code=code, opts=opts, ans=ans)
        a(b, "ans", "n", f"Number {['seven', 'four', 'nine', 'fourteen'][i]}!", pre=0.2, code=code, opts=opts, ans=ans)
        a(b, "quip", code, quip, pre=0.1, code=code, opts=opts, ans=ans, mood="happy")
    a("outro", "score", "n", "How many did you get right? Comment your score.", pre=0.8)
    a("outro", "cta", "n", "And to see who's number one, watch the full top ten.", pre=0.2)
    S["quiz"] = L

    # ------------------------------------------------------------------ BATTLE
    L = []
    a = lambda *x, **k: L.append(dict(block=x[0], phase=x[1], spk=x[2], text=x[3], **k))
    a("intro", "hook", "n", "U S A versus China. Six rounds. One winner.", pre=0.3)
    a("intro", "taunt", "chn", "I have the biggest army in the world.", pre=0.15)
    a("intro", "taunt", "usa", "Cool. I have eleven aircraft carriers.", pre=0.1)
    a("intro", "fight", "n", "Fight!", pre=0.15)
    R = [
        ("TROOPS", "1.33 M", "2.0 M", "chn", "Round one: active troops. China has two million. Hit!"),
        ("AIRCRAFT", "13,000+", "~3,300", "usa", "Round two: aircraft. America has four times more!"),
        ("TANKS", "~4,600", "~6,800", "chn", "Round three: tanks. China rolls ahead!"),
        ("NAVAL FLEET", "~440", "~750", "chn", "Round four: naval fleet. China has the most ships in the world!"),
        ("CARRIERS", "11", "3", "usa", "Round five: aircraft carriers. Eleven versus three!"),
        ("BUDGET", "~$900 B", "~$250 B", "usa", "Round six: budget. Nearly one trillion dollars!"),
    ]
    for i, (cat, u, c, win, txt) in enumerate(R):
        a(f"r{i + 1}", "round", "n", txt, pre=0.5 if i else 0.35, cat=cat, u=u, c=c, win=win, n=i + 1)
    a("tie", "tie", "n", "Three, three. It's a tie! So the final round is the Global Firepower Power Index.", pre=0.5)
    a("ko", "ko", "n", "U S A, zero point zero seven. China, zero point zero nine. Lower wins. Knockout!", pre=0.3)
    a("ko", "react", "chn", "Next time.", pre=0.2, mood="sad")
    a("outro", "cta", "n", "But China isn't even number two. Who is? Watch the full top ten.", pre=0.6)
    S["battle"] = L

    # ================== ECONOMY SHORTS ==================
    L = []
    a = lambda *x, **k: L.append(dict(block=x[0], phase=x[1], spk=x[2], text=x[3], **k))
    a("intro", "hook", "n", "The 2026 economy rankings just dropped. Let's watch the countryballs open their results.", pre=0.3)
    for code, rank, mood, line, fx in [
        ("bra", "#10", "happy", "Top ten! Coffee for everyone!", "confetti"),
        ("ind", "#6", "angry", "Sixth?! I have one point four billion people!", "rage"),
        ("jpn", "#4", "sad", "Fourth. I was number two once...", "rain"),
        ("deu", "#3", "smug", "Third. Efficient. As planned.", "confetti"),
        ("aus", "#14", "happy", "Fourteenth? No worries, mate!", "confetti"),
        ("phl", "#37", "happy", "Thirty-seventh! But number one in karaoke!", "confetti")]:
        a(code, "open", code, line, pre=1.55, rank=rank, mood=mood, fx=fx)
    a("final", "two", "n", "Two envelopes left. Number one, and number two.", pre=0.7)
    a("final", "grab", "usa", "That one is mine.", pre=0.25)
    a("final", "grab", "chn", "No. Is mine.", pre=0.15, mood="angry")
    a("final", "rip", "n", "So who is the richest country on Earth? Find out in the full video.", pre=1.4)
    S["e_envelope"] = L

    L = []
    a = lambda *x, **k: L.append(dict(block=x[0], phase=x[1], spk=x[2], text=x[3], **k))
    a("intro", "hook", "n", "Guess the economy rank. Four rounds. Keep score.", pre=0.3)
    names = {"aus": "Australia", "phl": "the Philippines", "ind": "India", "deu": "Germany"}
    for i, (code, opts, ans, word, quip) in enumerate([
        ("aus", ["#8", "#14", "#22", "#30"], 1, "fourteen", "No worries, mate!"),
        ("phl", ["#37", "#19", "#52", "#25"], 0, "thirty-seven", "Salamat!"),
        ("ind", ["#3", "#9", "#6", "#12"], 2, "six", "Only for now!"),
        ("deu", ["#5", "#3", "#2", "#7"], 1, "three", "Efficient.")]):
        b = f"r{i + 1}"
        a(b, "q", "n", f"Round {i + 1}. What rank is {names[code]}?", pre=0.9, code=code, opts=opts, ans=ans)
        a(b, "count", "n", "Three. Two. One.", pre=0.15, code=code, opts=opts, ans=ans)
        a(b, "ans", "n", f"Number {word}!", pre=0.2, code=code, opts=opts, ans=ans)
        a(b, "quip", code, quip, pre=0.1, code=code, opts=opts, ans=ans, mood="happy")
    a("outro", "score", "n", "How many did you get right? Comment your score.", pre=0.8)
    a("outro", "cta", "n", "And to see who's number one, watch the full top ten.", pre=0.2)
    S["e_quiz"] = L

    L = []
    a = lambda *x, **k: L.append(dict(block=x[0], phase=x[1], spk=x[2], text=x[3], **k))
    a("intro", "hook", "n", "U S A versus China. The economy battle. Six rounds. One winner.", pre=0.3)
    a("intro", "taunt", "chn", "I make everything you own.", pre=0.15)
    a("intro", "taunt", "usa", "Cool. I own everything you make.", pre=0.1)
    a("intro", "fight", "n", "Fight!", pre=0.15)
    for i, (cat, u, c, win, txt) in enumerate([
        ("POPULATION", "340 M", "1.4 B", "chn", "Round one: people. China has four times more!"),
        ("GDP PER PERSON", "$95K", "$15K", "usa", "Round two: money per person. Ninety-five thousand versus fifteen thousand!"),
        ("GROWTH 2026", "2.3%", "4.5%", "chn", "Round three: growth. China grows twice as fast!"),
        ("MANUFACTURING", "~16%", "~30%", "chn", "Round four: manufacturing. China makes almost a third of the world's goods!"),
        ("RESERVE CURRENCY", "~57%", "~2%", "usa", "Round five: the world's money. Most global reserves are held in U S dollars!"),
        ("TOP 10 COMPANIES", "MOST", "NONE", "usa", "Round six: the world's most valuable companies. Most of them are American!")]):
        a(f"r{i + 1}", "round", "n", txt, pre=0.5 if i else 0.35, cat=cat, u=u, c=c, win=win, n=i + 1)
    a("tie", "tie", "n", "Three, three. It's a tie! So the final round is total GDP.", pre=0.5)
    a("ko", "ko", "n", "U S A, thirty-two point six trillion. China, twenty-one point five. Bigger wins. Knockout!", pre=0.3)
    a("ko", "react", "chn", "Next time.", pre=0.2, mood="sad")
    a("outro", "cta", "n", "But who's number three? Watch the full top ten.", pre=0.6)
    S["e_battle"] = L
    return S

SHORTS = mk()
