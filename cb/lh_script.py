"""Countries that LOVE or HATE the Philippines: a love-meter countdown (10 -> 1). Neutral, facts only."""

C = {
    "phl": dict(name="PHILIPPINES", acc=None, voice="am_eric", semi=2, sp=1.04),
    "chn": dict(name="CHINA", acc=None, voice="am_adam", semi=1, sp=1.0),
    "kwt": dict(name="KUWAIT", acc=None, voice="am_onyx", semi=0, sp=1.0),
    "hkg": dict(name="HONG KONG", acc=None, voice="bm_daniel", semi=3, sp=1.02),
    "can": dict(name="CANADA", acc=None, voice="am_liam", semi=3, sp=1.04),
    "vnm": dict(name="VIETNAM", acc=None, voice="am_echo", semi=3, sp=1.04),
    "esp": dict(name="SPAIN", acc="crown", voice="am_onyx", semi=1, sp=0.97),
    "isr": dict(name="ISRAEL", acc=None, voice="am_michael", semi=1, sp=1.0),
    "kor": dict(name="SOUTH KOREA", acc=None, voice="am_liam", semi=5, sp=1.06),
    "jpn": dict(name="JAPAN", acc=None, voice="am_echo", semi=2, sp=1.0),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.06),
}
L = []
def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------------- HOOK ----------------
add("c0_hook", "phl", "Wait... who actually likes me?", pre=0.05, mood="sad", sp=1.1)
add("c0_tease", "n", "One country sent seven thousand soldiers to fight beside the Philippines. Another blasts its boats with water cannons. And one almost went to war with it... over garbage.", pre=0.15, sp=1.1)
add("c0_title", "n", "These are the countries that love, or hate, the Philippines.", pre=0.6, sp=1.05)
add("c0_rules", "n", "We rank ten countries on the love meter, from tense, to best friends. Based on history, and on how relations look today.", pre=0.5)
add("c0_rules", "phl", "Okay. I'm ready. I think.", mood="sad")

# ---------------- 10 CHINA ----------------
add("c10_card", "n", "Number ten. China.", pre=0.7)
add("c10_st", "n", "This one is no secret. Both countries claim parts of the South China Sea, which the Philippines calls the West Philippine Sea.", pre=0.4)
add("c10_st", "n", "In twenty twelve, the two sides faced off at Scarborough Shoal. In twenty sixteen, an international tribunal in The Hague ruled in favour of the Philippines. China rejected the ruling.")
add("c10_st", "chn", "That ruling means nothing.", mood="smug")
add("c10_st", "phl", "It's international law!", mood="angry")
add("c10_st", "n", "Since then, Chinese ships have fired water cannons at Filipino boats again and again. In twenty twenty-four, one clash left a Filipino sailor without his thumb.")
add("c10_st", "n", "Surveys keep finding that China is the country Filipinos trust the least. And yet, China is still one of the Philippines' biggest trading partners.")
add("c10_st", "n", "Love meter: tense.", pre=0.4, verdict=True)

# ---------------- 9 KUWAIT ----------------
add("c9_card", "n", "Number nine. Kuwait.", pre=0.7)
add("c9_st", "n", "Many thousands of Filipinos work in Kuwait, mostly as domestic workers. But it has been a painful relationship.", pre=0.4)
add("c9_st", "n", "In twenty eighteen, the body of a Filipina worker, Joanna Demafelis, was found in a freezer. President Duterte banned workers from going to Kuwait.")
add("c9_st", "phl", "Protect our workers.", mood="angry")
add("c9_st", "n", "Then in twenty twenty-three, another worker, Jullebee Ranara, was killed. The row escalated, and Kuwait suspended new visas for Filipinos.")
add("c9_st", "kwt", "Let's talk again.", mood="normal")
add("c9_st", "n", "Talks have since helped things thaw. But trust is still fragile.")
add("c9_st", "n", "Love meter: rocky.", pre=0.4, verdict=True)

# ---------------- 8 HONG KONG ----------------
add("c8_card", "n", "Number eight. Hong Kong.", pre=0.7)
add("c8_st", "n", "In August twenty ten, a dismissed police officer hijacked a tour bus in Manila. Eight tourists from Hong Kong were killed.", pre=0.4)
add("c8_st", "n", "Hong Kong was furious about how the rescue was handled. It issued its strictest travel warning, and later added sanctions.")
add("c8_st", "hkg", "We want an apology.", mood="angry")
add("c8_st", "n", "In twenty fourteen, the Philippine side apologised, and the families received compensation. The sanctions were lifted.")
add("c8_st", "n", "Today, around two hundred thousand Filipinos work in Hong Kong. On Sundays, they fill the streets of Central.")
add("c8_st", "phl", "Sunday is our day!", mood="happy")
add("c8_st", "n", "Love meter: complicated.", pre=0.4, verdict=True)

# ---------------- 7 CANADA ----------------
add("c7_card", "n", "Number seven. Canada.", pre=0.7)
add("c7_st", "n", "Canada is home to almost a million people of Filipino heritage. Tagalog is one of its fastest growing languages.", pre=0.4)
add("c7_st", "can", "We love Filipinos, eh!", mood="happy")
add("c7_st", "n", "But in twenty thirteen, around a hundred shipping containers arrived in Manila from Canada. They were labelled as plastic for recycling. Inside was household trash.")
add("c7_st", "n", "The containers sat there for years. Then in twenty nineteen, President Duterte threatened to declare war on Canada, and ship the trash back himself.")
add("c7_st", "phl", "Take back your garbage!", mood="angry")
add("c7_st", "can", "Sorry! Sorry. On it.", mood="sad")
add("c7_st", "n", "That May, the containers were shipped back to Canada.")
add("c7_st", "n", "Love meter: complicated.", pre=0.4, verdict=True)

# ---------------- 6 VIETNAM ----------------
add("c6_card", "n", "Number six. Vietnam.", pre=0.7)
add("c6_st", "n", "Vietnam and the Philippines both claim islands in the Spratlys. Officially, they are rivals.", pre=0.4)
add("c6_st", "n", "But in twenty fourteen, something unusual happened. Filipino and Vietnamese sailors met on a disputed island, and played volleyball and football together.")
add("c6_st", "vnm", "Good game, neighbour!", mood="happy")
add("c6_st", "phl", "Rematch next year!", mood="smug")
add("c6_st", "n", "In twenty twenty-four, the two countries signed deals for their coast guards to work together.")
add("c6_st", "n", "Love meter: friendly rivals.", pre=0.4, verdict=True)

# ---------------- 5 SPAIN ----------------
add("c5_card", "n", "Number five. Spain.", pre=0.7)
add("c5_st", "n", "Spain ruled the Philippines for three hundred and thirty-three years. Even the name comes from a Spanish king, Philip the Second.", pre=0.4)
add("c5_st", "n", "The Philippines fought a revolution to break free, in eighteen ninety-six.")
add("c5_st", "esp", "Old history, amigo.", mood="smug")
add("c5_st", "n", "But today, the two are friends. Thousands of Spanish words live on in Filipino languages. And every June thirtieth, both countries celebrate Philippine Spanish Friendship Day.")
add("c5_st", "phl", "Salamat, and gracias.", mood="happy")
add("c5_st", "n", "Love meter: friends.", pre=0.4, verdict=True)

# ---------------- 4 ISRAEL ----------------
add("c4_card", "n", "Number four. Israel.", pre=0.7)
add("c4_st", "n", "In the late nineteen thirties, as Jews fled Nazi Europe, most doors were closed. President Manuel Quezon opened his.", pre=0.4)
add("c4_st", "n", "Around thirteen hundred Jewish refugees found safety in the Philippines.")
add("c4_st", "n", "Then in nineteen forty-seven, the Philippines was the only Asian country to vote for the United Nations plan that led to Israel's creation.")
add("c4_st", "isr", "We have never forgotten that.", mood="happy")
add("c4_st", "n", "Today, tens of thousands of Filipino caregivers work in Israel.")
add("c4_st", "n", "Love meter: friends.", pre=0.4, verdict=True)

# ---------------- 3 SOUTH KOREA ----------------
add("c3_card", "n", "Number three. South Korea.", pre=0.7)
add("c3_st", "n", "In nineteen forty-nine, the Philippines was one of the first countries to recognise South Korea.", pre=0.4)
add("c3_st", "n", "And when the Korean War broke out, it sent more than seven thousand soldiers to help defend it.")
add("c3_st", "kor", "Thank you, hyung. Really.", mood="happy")
add("c3_st", "n", "Today, South Korea is one of the biggest sources of tourists to the Philippines. And Filipinos love K-dramas, and K-pop.")
add("c3_st", "phl", "Saranghae!", mood="happy")
add("c3_st", "n", "Love meter: best friends.", pre=0.4, verdict=True)

# ---------------- 2 JAPAN ----------------
add("c2_card", "n", "Number two. Japan.", pre=0.7)
add("c2_st", "n", "This one is surprising. In World War Two, Japan occupied the Philippines, from nineteen forty-two to nineteen forty-five. An estimated one million Filipinos died during the war.", pre=0.4)
add("c2_st", "jpn", "We are sorry for that past.", mood="sad")
add("c2_st", "n", "But after the war, the two rebuilt their ties. For decades, Japan has been the Philippines' biggest source of development aid. It has built roads, bridges, and railways.")
add("c2_st", "n", "Japan also gave the Philippine Coast Guard new patrol ships. And in twenty twenty-four, they signed a defence pact, so their troops can train together.")
add("c2_st", "phl", "From enemies, to family.", mood="happy")
add("c2_st", "n", "Love meter: best friends.", pre=0.4, verdict=True)

# ---------------- 1 USA ----------------
add("c1_card", "n", "And number one. The United States.", pre=0.7)
add("c1_st", "n", "It did not start well. America took the Philippines from Spain in eighteen ninety-eight, and fought a brutal war against Filipinos who wanted independence.", pre=0.4)
add("c1_st", "n", "But they fought side by side in World War Two, and in nineteen fifty-one, they signed the Mutual Defense Treaty.")
add("c1_st", "usa", "Ironclad, buddy!", mood="normal")
add("c1_st", "n", "Today, over four million Filipino Americans live in the U.S. And in surveys, Filipinos are some of the most pro-American people on Earth.")
add("c1_st", "phl", "And we love basketball too.", mood="smug")
add("c1_st", "n", "Love meter: best friends.", pre=0.4, verdict=True)

# ---------------- OUTRO ----------------
add("c99_map", "n", "So here is the full love map of the Philippines. A few rivals, a few rough patches, and a lot of friends.", pre=0.8)
add("c99_map", "phl", "Not bad. Not bad at all.", mood="happy")
add("c99_poll", "n", "Did we rank them right? Which country should be number one? Tell us in the comments, and subscribe for more.", pre=0.5)

# ------------------------------------------------------------------ shots
# meter value 0 (tense) .. 1 (best friends); tier label + colour
T = {"TENSE": ("#e8392b", .07), "ROCKY": ("#f07a32", .24), "COMPLICATED": ("#f2c230", .42), "FRIENDLY RIVALS": ("#b7d84a", .58),
     "FRIENDS": ("#4cc76a", .74), "BEST FRIENDS": ("#ff5fa2", .93)}
RANK = [  # n, code, iso, tier, lon, lat, bg
    (10, "chn", "CHN", "TENSE", 116.4, 39.9, "sea"),
    (9, "kwt", "KWT", "ROCKY", 47.98, 29.37, "desert"),
    (8, "hkg", None, "COMPLICATED", 114.17, 22.3, "city"),
    (7, "can", "CAN", "COMPLICATED", -75.7, 45.4, "port"),
    (6, "vnm", "VNM", "FRIENDLY RIVALS", 105.85, 21.03, "island"),
    (5, "esp", "ESP", "FRIENDS", -3.7, 40.4, "plaza"),
    (4, "isr", "ISR", "FRIENDS", 34.8, 31.8, "door"),
    (3, "kor", "KOR", "BEST FRIENDS", 126.98, 37.57, "seoul"),
    (2, "jpn", "JPN", "BEST FRIENDS", 139.7, 35.7, "tokyo"),
    (1, "usa", "USA", "BEST FRIENDS", -98, 39, "usa"),
]
MANILA = [120.98, 14.6]
CHIPS = {
    10: [["SCARBOROUGH SHOAL STANDOFF · 2012", "Scarborough"], ["2016 · HAGUE TRIBUNAL RULES FOR THE PHILIPPINES", "tribunal"], ["CHINA REJECTS THE RULING", "rejected"],
         ["WATER CANNON ATTACKS", "water"], ["2024 · SAILOR LOSES A THUMB", "thumb"], ["LEAST TRUSTED COUNTRY IN PH SURVEYS", "trust"], ["YET: A TOP TRADING PARTNER", "trading"]],
    9: [["THOUSANDS OF FILIPINO WORKERS", "Filipinos"], ["2018 · JOANNA DEMAFELIS CASE", "Joanna"], ["DEPLOYMENT BAN", "banned"],
        ["2023 · JULLEBEE RANARA CASE", "Jullebee"], ["KUWAIT SUSPENDS NEW VISAS", "suspended"], ["TALKS · SLOW THAW", "thaw"]],
    8: [["AUGUST 2010 · MANILA BUS HOSTAGE CRISIS", "August"], ["8 HONG KONG TOURISTS KILLED", "Eight"], ["BLACK TRAVEL ALERT + SANCTIONS", "warning"],
        ["2014 · APOLOGY + COMPENSATION", "apologised"], ["~200,000 FILIPINO WORKERS", "two"]],
    7: [["~1 MILLION FILIPINO CANADIANS", "million"], ["TAGALOG: FAST-GROWING LANGUAGE", "Tagalog"], ["2013 · ~100 CONTAINERS OF TRASH", "hundred"],
        ["LABELLED 'PLASTIC FOR RECYCLING'", "labelled"], ["2019 · DUTERTE THREATENS 'WAR'", "war"], ["MAY 2019 · TRASH SHIPPED BACK", "May"]],
    6: [["RIVAL CLAIMS IN THE SPRATLYS", "Spratlys"], ["2014 · VOLLEYBALL ON A DISPUTED ISLAND", "volleyball"], ["2024 · COAST GUARD DEALS", "coast"]],
    5: [["333 YEARS OF SPANISH RULE", "three"], ["NAMED AFTER KING PHILIP II", "Philip"], ["1896 · PHILIPPINE REVOLUTION", "revolution"],
        ["THOUSANDS OF SPANISH LOANWORDS", "Spanish#1"], ["30 JUNE · FRIENDSHIP DAY", "June"]],
    4: [["QUEZON'S 'OPEN DOORS'", "Quezon"], ["~1,300 JEWISH REFUGEES SAVED", "thirteen"], ["1947 · ONLY ASIAN 'YES' VOTE AT THE UN", "only"], ["TENS OF THOUSANDS OF FILIPINO CAREGIVERS", "caregivers"]],
    3: [["1949 · EARLY RECOGNITION", "recognise"], ["7,000+ FILIPINO SOLDIERS · KOREAN WAR", "seven"], ["TOP SOURCE OF TOURISTS", "tourists"], ["K-DRAMAS + K-POP", "dramas"]],
    2: [["1942–1945 · JAPANESE OCCUPATION", "occupied"], ["TOP SOURCE OF DEVELOPMENT AID", "aid"], ["COAST GUARD PATROL SHIPS", "patrol"], ["2024 · DEFENCE PACT", "pact"]],
    1: [["1898 · U.S. TAKES THE PHILIPPINES", "took"], ["PHILIPPINE–AMERICAN WAR", "brutal"], ["WWII · SIDE BY SIDE", "side"],
        ["1951 · MUTUAL DEFENSE TREATY", "Mutual"], ["4 MILLION+ FILIPINO AMERICANS", "four"], ["AMONG THE MOST PRO-U.S. NATIONS", "pro"]],
}
CAP = {"phl": [121, 13]}
SHOTS = {
    "c0_hook": dict(type="hook"),
    "c0_tease": dict(type="tease", items=[["7,000+ SOLDIERS", "seven", "kor"], ["WATER CANNONS", "water", "chn"], ["WAR... OVER GARBAGE?", "garbage", "can"]]),
    "c0_title": dict(type="title"),
    "c0_rules": dict(type="rules"),
}
for n, code, iso, tier, lo, la, bg in RANK:
    SHOTS[f"c{n}_card"] = dict(type="card", n=n, code=code, iso=iso, tier=tier, lon=lo, lat=la)
    SHOTS[f"c{n}_st"] = dict(type="duo", n=n, code=code, tier=tier, bg=bg, chips=CHIPS[n])
SHOTS["c99_map"] = dict(type="lovemap")
SHOTS["c99_poll"] = dict(type="poll")
