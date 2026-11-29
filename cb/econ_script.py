"""TOP 10 RICHEST COUNTRIES 2026 (largest economies by nominal GDP), countryball style.
Data: IMF World Economic Outlook, October 2026 (GDP current prices, GDP per capita, real GDP growth, 2026)."""

C = {
    "usa": dict(name="UNITED STATES", rank=1, pwr="$32.6T", acc="shades", voice="am_puck", semi=3, sp=1.05),
    "chn": dict(name="CHINA", rank=2, pwr="$21.5T", acc=None, voice="am_liam", semi=3, sp=1.0),
    "deu": dict(name="GERMANY", rank=3, pwr="$5.47T", acc=None, voice="bm_george", semi=2, sp=0.95),
    "jpn": dict(name="JAPAN", rank=4, pwr="$4.34T", acc="headband", voice="af_sky", semi=2, sp=1.0),
    "gbr": dict(name="UNITED KINGDOM", rank=5, pwr="$4.27T", acc="tophat", voice="bm_lewis", semi=2, sp=0.95),
    "ind": dict(name="INDIA", rank=6, pwr="$4.06T", acc=None, voice="am_eric", semi=3, sp=1.02),
    "fra": dict(name="FRANCE", rank=7, pwr="$3.55T", acc="beret", voice="am_adam", semi=3, sp=0.95),
    "rus": dict(name="RUSSIA", rank=8, pwr="$2.86T", acc="ushanka", voice="am_onyx", semi=2, sp=0.88),
    "ita": dict(name="ITALY", rank=9, pwr="$2.70T", acc="chef", voice="am_santa", semi=3, sp=1.05),
    "bra": dict(name="BRAZIL", rank=10, pwr="$2.66T", acc=None, voice="am_michael", semi=3, sp=1.05),
    "aus": dict(name="AUSTRALIA", rank=14, pwr="$2.11T", acc="bushhat", voice="bm_daniel", semi=2, sp=1.0, bonus=True),
    "phl": dict(name="PHILIPPINES", rank=37, pwr="$502B", acc=None, voice="af_bella", semi=2, sp=1.02, bonus=True),
    "lie": dict(name="LIECHTENSTEIN", rank=0, pwr="$230K", acc="crown", voice="af_nicole", semi=4, sp=1.0),
}

# stat rows: (icon, label, value, bar fraction)
def rows(gdp, gdpf, pc, pcf, gr, grf, extra):
    return [("money", "GDP 2026", gdp, gdpf), ("person", "GDP PER PERSON", pc, pcf), ("growth", "GROWTH 2026", gr, grf), extra]
STATS = {
    "usa": rows("$32.6 T", 1.0, "$95,212", 1.0, "2.3%", .33, ("bank", "SHARE OF WORLD GDP", "25%", 1.0)),
    "chn": rows("$21.5 T", .66, "$15,371", .16, "4.5%", .64, ("factory", "WORLD MANUFACTURING", "~30%", 1.0)),
    "deu": rows("$5.47 T", .17, "$65,699", .69, "1.3%", .19, ("car", "TOP 3 EXPORTER", "YES", 1.0)),
    "jpn": rows("$4.34 T", .13, "$35,400", .37, "0.7%", .1, ("car", "CARS & TECH", "WORLD LEADER", .9)),
    "gbr": rows("$4.27 T", .13, "$61,108", .64, "1.3%", .19, ("bank", "FINANCE HUB", "LONDON", .9)),
    "ind": rows("$4.06 T", .12, "$2,750", .03, "7.0%", 1.0, ("person", "POPULATION", "1.4 B+", 1.0)),
    "fra": rows("$3.55 T", .11, "$51,448", .54, "0.4%", .06, ("plane", "TOURISTS / YEAR", "~100 M", 1.0)),
    "rus": rows("$2.86 T", .09, "$19,953", .21, "0.9%", .13, ("flame", "GAS RESERVES", "#1 WORLD", 1.0)),
    "ita": rows("$2.70 T", .08, "$45,886", .48, "0.8%", .11, ("factory", "EU MANUFACTURING", "#2", .8)),
    "bra": rows("$2.66 T", .08, "$12,397", .13, "2.2%", .31, ("coffee", "COFFEE PRODUCER", "#1 WORLD", 1.0)),
    "aus": rows("$2.11 T", .06, "$75,172", .79, "1.9%", .27, ("pickaxe", "IRON ORE EXPORTER", "#1 WORLD", 1.0)),
    "phl": rows("$502 B", .02, "$4,360", .05, "3.4%", .49, ("person", "MEDIAN AGE", "~25", .5)),
}

L = []
def add(block, phase, spk, text, **kw):
    L.append(dict(block=block, phase=phase, spk=spk, text=text, **kw))

# ---------------- HOOK ----------------
add("hook", "brawl", "usa", "I am the richest country in the world!")
add("hook", "brawl", "chn", "Not for long. I make everything.")
add("hook", "brawl", "deu", "Ja. But I make it better.")
add("hook", "brawl", "ind", "And I am growing the fastest!")
add("hook", "stakes", "n", "A hundred and twenty-eight trillion dollars: the whole world economy. Just ten countries. Two thirds of it all.")
add("hook", "gap", "n", "And one country alone makes up a quarter of it.")
add("hook", "tease", "n", "These are the ten richest countries on Earth in twenty twenty-six. Stay to the end to see where Australia and the Philippines rank, and the richest country per person. You won't guess it.")
# ---------------- EXPLAIN ----------------
add("explain", "gauge", "n", "We're ranking by GDP: the total value of everything a country produces in a year, using the latest data from the I M F.")
add("explain", "factors", "n", "Farms, factories, shops, tech, tourism. It all counts. Let's begin.")

def country(code, reveal, quip, stats, fact, factc, icon, why, pro, con, banter=None, qmood=None):
    add(code, "reveal", "n", reveal)
    add(code, "quip", code, quip, **({"mood": qmood} if qmood else {}))
    add(code, "stats", "n", stats)
    add(code, "fact", "n", fact, fact=factc, icon=icon)
    add(code, "why", "n", why, pro=pro, con=con)
    for spk, txt, mood in (banter or []):
        vs = banter[0][0] if banter[0][0] != code else banter[1][0]
        add(code, "banter", spk, txt, vs=vs, **({"mood": mood} if mood else {}))

country("bra", "Number ten. Brazil.", "Number ten! I bring the coffee to the party!",
        "Brazil's economy is worth two point six six trillion dollars, the biggest in Latin America.",
        "It has been the world's number one coffee producer for more than a hundred and fifty years.", "#1 COFFEE PRODUCER FOR 150+ YEARS", "coffee",
        "Brazil feeds the world with coffee, soybeans and beef. But it is also one of the most unequal economies on Earth.", "COFFEE, SOY & BEEF EXPORTS", "HIGH INEQUALITY",
        [("ita", "Coffee? I invented espresso.", "smug"), ("bra", "And I grow the beans, my friend.", "happy")], "happy")
country("ita", "Number nine. Italy.", "Mamma mia! Number nine! Pizza economy is strong!",
        "Italy produces two point seven trillion dollars a year, with fashion, food, and famous cars like Ferrari.",
        "It is the second-biggest manufacturer in Europe, behind only Germany.", "EUROPE'S #2 MANUFACTURER", "factory",
        "Its biggest problem is debt. Italy owes more than its entire economy is worth in a year.", "LUXURY & MANUFACTURING", "HUGE PUBLIC DEBT",
        [("fra", "Nice, Italy. But I am higher.", "smug"), ("ita", "Only because of the Eiffel Tower.", "angry")], "happy")
country("rus", "Number eight. Russia.", "Sanctions? What sanctions? I am still in top ten.",
        "Russia's economy is about two point nine trillion dollars, powered by oil, gas, metals and wheat.",
        "It has the largest natural gas reserves on the planet.", "WORLD'S LARGEST GAS RESERVES", "flame",
        "Energy keeps Russia rich, but sanctions are squeezing it, and growth has slowed to under one percent.", "OIL & GAS", "SANCTIONS",
        [("chn", "I buy your gas, comrade.", None), ("rus", "Good. Buy more.", "smug")], "smug")
country("fra", "Number seven. France.", "Seventh. Fine. More time for croissants.",
        "France's economy is worth three point five five trillion dollars, home to luxury giants like Louis Vuitton and Chanel.",
        "It is the most visited country on Earth, with around one hundred million tourists a year.", "MOST VISITED COUNTRY ON EARTH", "plane",
        "But its growth this year is tiny, under half a percent.", "TOURISM & LUXURY", "SLOW GROWTH",
        [("gbr", "Ha! Below me, France!", "smug"), ("fra", "Hon hon. Your weather is still terrible.", "smug")], "smug")
country("ind", "Number six. India.", "Only sixth? I have one point four billion people!",
        "India's economy is four point zero six trillion dollars, and it's the fastest growing in the top ten, at seven percent a year.",
        "It is now the most populous country in the world, with more than one point four billion people.", "MOST POPULOUS COUNTRY ON EARTH", "person",
        "Measured in U S dollars, exchange rates move the rankings. And split across so many people, income per person is still under three thousand dollars.", "FASTEST GROWTH (7%)", "LOW INCOME PER PERSON",
        [("gbr", "I'm fifth, old chap. Just above you.", "smug"), ("ind", "Enjoy it. Not for long.", "angry")], "angry")
country("gbr", "Number five. The United Kingdom.", "Fifth place. Splendid. Time for tea.",
        "Britain's economy is worth four point two seven trillion dollars, driven mostly by services like banking, law and media.",
        "London is one of the two biggest financial centres in the world, alongside New York.", "LONDON: TOP-2 FINANCE CENTRE", "bank",
        "Its weakness? Growth of just over one percent, and a high cost of living.", "FINANCE & SERVICES", "SLOW GROWTH",
        [("jpn", "I'm just above you, Britain.", None), ("gbr", "Only by a biscuit.", "angry")], "happy")
country("jpn", "Number four. Japan.", "Fourth. I was number two once... sigh.",
        "Japan's economy is four point three four trillion dollars, home of Toyota, Sony, and Nintendo.",
        "Japan was the world's second biggest economy for over forty years, until China passed it in twenty ten.", "#2 ECONOMY FOR 40+ YEARS", "growth",
        "Its biggest challenge: one of the oldest populations on Earth, and growth under one percent.", "TECH & CARS", "AGING POPULATION",
        [("deu", "I passed you in twenty twenty-three, Japan.", "smug"), ("jpn", "Very rude. But correct.", "sad")], "sad")
country("deu", "Number three. Germany.", "Third. Efficient. As planned.",
        "Germany is Europe's biggest economy, at five point four seven trillion dollars, famous for cars, machines and chemicals.",
        "It passed Japan in twenty twenty-three, and it's one of the world's top three exporters.", "TOP-3 EXPORTER ON EARTH", "car",
        "But expensive energy has hurt German factories, and growth is only about one percent.", "WORLD-CLASS EXPORTS", "EXPENSIVE ENERGY",
        [("chn", "You are far behind me, Germany.", "smug"), ("deu", "Ja. Four times smaller. I know.", "sad")], None)
add("top4", "tease", "n", "Now, the top two. Together with Germany and Japan, the top four alone make up half of the world economy.")
country("chn", "Number two. China.", "Second? I make everything you own!",
        "China's economy is twenty one point five trillion dollars. That's bigger than Germany, Japan, Britain and India combined.",
        "China makes about thirty percent of everything manufactured on Earth.", "~30% OF ALL WORLD MANUFACTURING", "factory",
        "Its weak spots: a property slump, and income per person still far below the West.", "FACTORY OF THE WORLD", "PROPERTY SLUMP",
        [("usa", "Nice try, China.", None), ("chn", "Wait ten years.", "smug")], "angry")
country("usa", "And number one... the United States of America.", "Money printer goes brrr.",
        "The U S economy is thirty two point six trillion dollars, and the average American produces about ninety-five thousand dollars a year.",
        "On its own, the United States makes up about a quarter of the entire world economy.", "25% OF THE WHOLE WORLD ECONOMY", "money",
        "Tech giants, Hollywood, and the world's main currency, the dollar. Its one weak spot: a huge national debt.", "TECH GIANTS & THE DOLLAR", "HUGE NATIONAL DEBT",
        [("chn", "Enjoy it while you can.", "angry"), ("usa", "I will. With a burger.", "happy")], None)
# ---------------- BONUS: AUSTRALIA ----------------
add("aus", "reveal", "n", "Now, our bonus countries. First, Australia, at number fourteen.")
add("aus", "quip", "aus", "G'day! Fourteenth? No worries, mate!", mood="happy")
add("aus", "stats", "n", "Australia's economy is worth two point one one trillion dollars, built on mining, farming, education and tourism.")
add("aus", "fact", "n", "It is the world's biggest exporter of iron ore, and it went almost thirty years without a recession, from nineteen ninety-one to twenty twenty.", fact="NEARLY 30 YEARS WITHOUT A RECESSION", icon="growth")
add("aus", "why", "n", "Its strength is high wages and huge natural resources. Its weakness: it depends heavily on selling to China.", pro="MINING & HIGH WAGES", con="RELIES ON EXPORTS TO CHINA")
# ---------------- BONUS: PHILIPPINES ----------------
add("phl", "reveal", "n", "And the Philippines, at number thirty-seven.")
add("phl", "quip", "phl", "Thirty-seventh! But number one in karaoke!", mood="happy")
add("phl", "stats", "n", "The Philippine economy is worth about five hundred billion dollars, and it's one of the youngest workforces in Asia.")
add("phl", "fact", "n", "Filipinos working abroad send home nearly forty billion dollars a year, one of the biggest totals in the world.", fact="~$40B A YEAR SENT HOME FROM ABROAD", icon="money")
add("phl", "why", "n", "Its strength is a young, English-speaking workforce, powering one of the world's biggest call centre industries. Its challenge: low income per person.", pro="YOUNG ENGLISH-SPEAKING WORKERS", con="LOW INCOME PER PERSON")
add("phl", "banter", "aus", "Good on ya, Philippines!", vs="aus", mood="happy")
add("phl", "banter", "phl", "Salamat, mate! Next stop, top thirty!", vs="aus", mood="happy")
# ---------------- TWIST: PER PERSON ----------------
add("twist", "flip", "n", "But here's the twist. Divide each economy by its people, and the ranking completely flips.")
add("twist", "reveal", "n", "The richest country per person is tiny Liechtenstein, at about two hundred and thirty thousand dollars for every person.")
add("twist", "lie", "lie", "Hello! I am very small, but very rich.", mood="happy")
add("twist", "aus", "n", "The U S is eighth. And Australia? Twelfth, richer per person than Germany or the U K.")
add("twist", "aus2", "aus", "Too easy, mate!", mood="happy")
# ---------------- OUTRO ----------------
add("outro", "podium", "n", "So those are the richest countries of twenty twenty-six. Where does your country rank? Tell us in the comments.")
add("outro", "cta", "n", "And subscribe for more countryball rankings.")
add("outro", "cta2", "usa", "Subscribe!", mood="happy")
add("outro", "cta2", "phl", "Subscribe po!", mood="happy")
add("outro", "cta2", "aus", "Subscribe, mate!", mood="happy")

ORDER = ["bra", "ita", "rus", "fra", "ind", "gbr", "jpn", "deu", "chn", "usa"]
BONUS = ["aus", "phl"]
PERCAP = [("lie", 230417), ("lux", 155733), ("irl", 127837), ("che", 124478), ("nor", 115188), ("sgp", 109117), ("isl", 107464), ("usa", 95212)]
