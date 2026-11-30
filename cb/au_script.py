"""AUSTRALIA: why the Union Jack is on its flag + history + facts (countryball episode)."""

C = {
    "aus": dict(name="AUSTRALIA", acc="bushhat", voice="bm_daniel", semi=2, sp=1.0),
    "gbr": dict(name="BRITAIN", acc="tophat", voice="bm_lewis", semi=2, sp=0.95),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.05),
    "abo": dict(name="FIRST AUSTRALIANS", acc=None, voice="am_echo", semi=1, sp=0.95),
    "nldo": dict(name="DUTCH REPUBLIC", acc=None, voice="am_adam", semi=3, sp=1.0),
    "nzl": dict(name="NEW ZEALAND", acc=None, voice="am_liam", semi=3, sp=1.02),
    "emu": dict(name="EMU", acc=None, voice="am_michael", semi=5, sp=1.05),
}
L = []
def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------------- HOOK ----------------
add("c0_hook", "aus", "G'day! Check out my beautiful flag.", pre=0.5, mood="happy")
add("c0_hook", "usa", "Nice. But Australia... why is Britain's flag on YOUR flag?", mood="smug")
add("c0_hook", "aus", "Ah. Long story, mate.", mood="sad")
add("c0_tease", "n", "It is a long story. Sixty thousand years of it. Convicts. A gold rush. A flag contest with thirty-two thousand entries. And a war the army lost... to birds.", pre=0.3)
add("c0_title", "n", "This is the story of Australia.", pre=1.3)
# ---------------- 1. FIRST AUSTRALIANS ----------------
add("c1_card", "n", "Chapter one. The first Australians.", pre=2.6)
add("c1_land", "n", "Long before any flag, Aboriginal and Torres Strait Islander peoples lived here, for more than sixty thousand years.", pre=0.5)
add("c1_land", "n", "That makes them one of the oldest continuous cultures on Earth, with hundreds of nations and more than two hundred and fifty languages.")
add("c1_land", "abo", "This land has stories older than the pyramids.", mood="normal")
add("c1_land", "n", "They passed down knowledge through stories, songs, and rock art, some of it tens of thousands of years old.")
# ---------------- 2. EXPLORERS ----------------
add("c2_card", "n", "Chapter two. Strangers from the sea.", pre=1.0)
add("c2_map", "n", "In sixteen oh six, a Dutch ship called the Duyfken made the first recorded European landing, on Cape York.", pre=0.5)
add("c2_map", "n", "Over the next decades, Dutch sailors mapped much of the west coast, but they didn't stay.")
add("c2_map", "nldo", "We'll call it... New Holland!", mood="happy")
add("c2_map", "n", "Then in seventeen seventy, British captain James Cook sailed up the east coast, and claimed it for Britain.")
add("c2_map", "gbr", "Splendid. I'll take it.", mood="smug")
add("c2_map", "n", "But the land was already home to hundreds of thousands of people, possibly far more.")
# ---------------- 3. FIRST FLEET ----------------
add("c3_card", "n", "Chapter three. The convict colony.", pre=1.0)
add("c3_route", "n", "Britain had a problem: its prisons were overflowing. So it decided to send convicts to the other side of the world.", pre=0.5)
add("c3_route", "gbr", "Send them to the furthest place we can find!", mood="smug")
add("c3_route", "n", "Eleven ships, the First Fleet, sailed for eight months, via Tenerife, Rio de Janeiro, and Cape Town.")
add("c3_arrive", "n", "On January twenty-sixth, seventeen eighty-eight, they arrived at Sydney Cove, and raised the British flag. That date became Australia Day, though many Aboriginal people mark it as a day of mourning.", pre=0.5)
add("c3_arrive", "n", "Over the next eighty years, about one hundred and sixty-two thousand convicts were shipped to Australia.")
add("c3_arrive", "n", "For Aboriginal people, colonization brought disease, conflict, and the loss of their land. Their population fell dramatically.")
# ---------------- 4. GOLD ----------------
add("c4_card", "n", "Chapter four. Gold!", pre=1.0)
add("c4_gold", "n", "In eighteen fifty-one, gold was discovered. People rushed in from all over the world, and in just ten years, the population nearly tripled.", pre=0.5)
add("c4_gold", "aus", "Gold! Gold everywhere, mate!", mood="happy")
add("c4_states", "n", "By then, Australia was six separate British colonies, each with its own government, stamps, and even its own railway track widths.", pre=0.5)
add("c4_states", "n", "But on January first, nineteen oh one, the six colonies united, and became one country: the Commonwealth of Australia.")
add("c4_states", "aus", "Six colonies, one nation. Let's go!", mood="happy")
# ---------------- 5. THE FLAG ----------------
add("c5_card", "n", "Chapter five. So why the Union Jack?", pre=1.0)
add("c5_contest", "n", "The new nation needed a flag, so in nineteen oh one, it held a public design competition. It received thirty-two thousand, eight hundred and twenty-three entries!", pre=0.5)
add("c5_contest", "n", "Five people sent in almost the same design, so they were named joint winners, and shared the two hundred pound prize.")
add("c5_build", "n", "Here's what the flag means.", pre=0.6)
add("c5_build", "n", "In the corner, the Union Jack. It's there because Australia began as British colonies, and in nineteen oh one, most Australians still saw themselves as part of the British Empire.")
add("c5_build", "n", "Below it, the big Commonwealth Star. Its seven points stand for the six states, plus the territories.")
add("c5_build", "n", "And on the right, the Southern Cross, a constellation you can only see clearly from the southern hemisphere.")
add("c5_today", "n", "And the British connection never fully disappeared. Australia is still a constitutional monarchy, and King Charles the Third is also King of Australia.", pre=0.5)
add("c5_today", "n", "In nineteen ninety-nine, Australians voted on becoming a republic. The answer was no, with about fifty-five percent voting against it.")
add("c5_today", "gbr", "So... I'm still on your flag, then?", mood="smug")
add("c5_today", "aus", "For now, mate. For now.", mood="smug")
add("c5_others", "n", "Australia isn't alone. New Zealand, Fiji, Tuvalu, and even the U.S. state of Hawaii still carry the Union Jack on their flags.", pre=0.5)
add("c5_others", "nzl", "And people still mix up my flag with yours!", mood="angry")
add("c5_others", "n", "Australia also has two more official flags: the Aboriginal flag, and the Torres Strait Islander flag, both recognized since nineteen ninety-five.")
# ---------------- 6. WARS ----------------
add("c6_card", "n", "Chapter six. Mates at war.", pre=1.0)
add("c6_anzac", "n", "In World War One, Australian and New Zealand troops, the Anzacs, landed at Gallipoli on April twenty-fifth, nineteen fifteen.", pre=0.5)
add("c6_anzac", "n", "From a population of under five million, more than sixty thousand Australians died in that war. Anzac Day is still one of the country's most important days.")
add("c6_darwin", "n", "In World War Two, the war came to Australia itself. In February nineteen forty-two, Japanese planes bombed Darwin, using the same fleet that had attacked Pearl Harbor.", pre=0.5)
add("c6_darwin", "aus", "Lest we forget.", mood="sad")
# ---------------- 7. EMU WAR ----------------
add("c7_card", "n", "Chapter seven. The Emu War.", pre=1.0)
add("c7_emu", "n", "Now, the strangest war in Australian history. In nineteen thirty-two, around twenty thousand emus invaded farms in Western Australia, eating the wheat crops.", pre=0.5)
add("c7_emu", "emu", "Wheat? Don't mind if I do.", mood="smug")
add("c7_emu", "n", "So the government sent in soldiers, armed with two machine guns.")
add("c7_emu", "aus", "Right, birds. Surrender now!", mood="angry")
add("c7_emu", "n", "But the emus scattered, dodged, and ran at up to fifty kilometres an hour. After about ten thousand rounds, the army pulled out.")
add("c7_emu", "emu", "Better luck next time, mate.", mood="happy")
add("c7_emu", "n", "Many people still joke that the emus won the war.")
# ---------------- 8. MODERN ----------------
add("c8_card", "n", "Chapter eight. Modern Australia.", pre=1.0)
add("c8_canberra", "n", "Sydney and Melbourne both wanted to be the capital. Neither would give in. So Australia built a brand new city in between: Canberra.", pre=0.5)
add("c8_canberra", "n", "After World War Two, millions of migrants arrived. Today, nearly one in three Australians was born overseas.")
add("c8_rights", "n", "In nineteen sixty-seven, more than ninety percent voted to count Aboriginal people in the national census. And in two thousand eight, the government formally apologized to the Stolen Generations.", pre=0.5)
add("c8_rights", "n", "In nineteen eighty-six, the Australia Act cut the last legal ties to the British parliament. Australia was fully independent, but kept the King, and the flag.")
# ---------------- 9. FACTS ----------------
add("c9_card", "n", "Chapter nine. Ten facts to blow your mind.", pre=1.0)
add("c9_facts", "n", "Australia is the sixth biggest country on Earth, and the only one that's also a continent.", pre=0.5, fact=1)
add("c9_facts", "n", "There are more kangaroos than people.", fact=2)
add("c9_facts", "n", "Around eighty-seven percent of its mammals live nowhere else on Earth.", fact=3)
add("c9_facts", "n", "The Great Barrier Reef is the world's largest coral reef system, over two thousand kilometres long.", fact=4)
add("c9_facts", "n", "It has more than ten thousand beaches.", fact=5)
add("c9_facts", "n", "It's the driest inhabited continent, yet most people live near the coast.", fact=6)
add("c9_facts", "n", "The Dingo Fence is over five thousand kilometres long, one of the longest fences in the world.", fact=7)
add("c9_facts", "n", "Voting is compulsory. Skip it, and you can be fined.", fact=8)
add("c9_facts", "n", "Australian scientists helped invent Wi-Fi technology, and the black box flight recorder.", fact=9)
add("c9_facts", "n", "And its economy is the fourteenth largest in the world, with one of the highest incomes per person.", fact=10)
# ---------------- OUTRO ----------------
add("c10_end", "n", "So why is the Union Jack on Australia's flag? Because of history: British colonies that became one nation, and kept a British King.", pre=0.8)
add("c10_end", "n", "Will it stay there forever? That's for Australians to decide.")
add("c10_end", "aus", "What do you reckon, mate?", mood="happy")
add("c10_poll", "n", "Keep the flag, or change it? Vote in the comments. And subscribe for more countryball history.", pre=0.5)

# ---------- map / visuals ----------
CAP = {"aus": [134.0, -25.5], "gbr": [-1.5, 52.5], "nldo": [141.6, -12.6], "abo": [133, -24]}
STATES = {"Western Australia": "WA", "Northern Territory": "NT", "South Australia": "SA", "Queensland": "QLD", "New South Wales": "NSW", "Victoria": "VIC", "Tasmania": "TAS", "Australian Capital Territory": "ACT", "Jervis Bay Territory": "JBT"}
ROUTE = [[-1.1, 50.8], [-10, 40], [-16.3, 28.4], [-25, 10], [-35, -5], [-43.2, -22.9], [-20, -32], [0, -36], [18.4, -33.9], [50, -40], [90, -42], [120, -42], [140, -40], [151.2, -33.85]]
SHOTS = {
    "c0_hook": dict(type="hook"),
    "c0_tease": dict(type="tease", items=[["60,000 YEARS", "sixty"], ["CONVICTS", "Convicts"], ["GOLD RUSH", "gold"], ["32,823 FLAG ENTRIES", "flag"], ["THE EMU WAR", "birds"]]),
    "c0_title": dict(type="title"),
    "c1_card": dict(type="chapter", n=1, name="THE FIRST AUSTRALIANS", year="60,000+ YEARS", film=False),
    "c1_land": dict(type="stage", bg="outback", balls=[["abo", .5, .74]], props=["rockart", "years"]),
    "c2_card": dict(type="chapter", n=2, name="STRANGERS FROM THE SEA", year="1606–1770"),
    "c2_map": dict(type="map", label="1606", world=False, cam=[[0, 134, -26, 0.85]], camV=[[0, 140, -24, 0.55]], dates=[["Cook", "1770"]],
                   arrows=[{"pts": [[128, -5], [136, -9], [141.4, -12.4]], "cue": "Duyfken", "col": "#f08a24", "dur": 1.4},
                           {"pts": [[152, -42], [151.6, -36], [151.2, -34.0], [153, -28], [146, -18], [142.6, -10.7]], "cue": "Cook", "col": "#c8102e", "dur": 3.0}],
                   pins=[[141.7, -12.3, "CAPE YORK · 1606", "Duyfken"], [151.2, -34.0, "BOTANY BAY · 1770", "Cook"]], labels=[[121, -26, "NEW HOLLAND", "Holland"]],
                   balls=[["nldo", [136, -13], "Dutch"], ["gbr", [154.5, -30], "claimed"]]),
    "c3_card": dict(type="chapter", n=3, name="THE CONVICT COLONY", year="1788"),
    "c3_route": dict(type="map", label="1787–1788", cam=[[0, -2, 52, 2.2], ["Eleven", 50, 8, 0.205]], camV=[[0, -2, 52, 1.4], ["Eleven", 60, 5, 0.125]], route="Eleven", stops=[[-16.3, 28.4, "TENERIFE", "Tenerife"], [-43.2, -22.9, "RIO", "Rio"], [18.4, -33.9, "CAPE TOWN", "Cape"]],
                     balls=[["gbr", 0]], chips=[["11 SHIPS · ~1,500 PEOPLE · 8 MONTHS", "Eleven"]]),
    "c3_arrive": dict(type="stage", bg="cove", balls=[["gbr", .3, .74], ["abo", .74, .74, "Aboriginal"]], props=["ships", "date1788", "convicts"]),
    "c4_card": dict(type="chapter", n=4, name="GOLD!", year="1851"),
    "c4_gold": dict(type="stage", bg="goldfield", balls=[["aus", .5, .74, "Gold"]], props=["gold"]),
    "c4_states": dict(type="map", label="1890s", cam=[[0, 134, -27, 0.85]], camV=[[0, 134, -28, 0.52]], states=True, unite="January", balls=[["aus", "united"]]),
    "c5_card": dict(type="chapter", n=5, name="SO WHY THE UNION JACK?", year="1901"),
    "c5_contest": dict(type="contest"),
    "c5_build": dict(type="flagbuild", cues=["Union", "Commonwealth", "Southern"]),
    "c5_today": dict(type="stage", bg="parliament", balls=[["gbr", .25, .74], ["aus", .75, .74]], props=["crown", "referendum"]),
    "c5_others": dict(type="flaggrid", cues=["New", "Fiji", "Tuvalu", "Hawaii"], extra=["Aboriginal", "Torres"]),
    "c6_card": dict(type="chapter", n=6, name="MATES AT WAR", year="1915–1945", film=True),
    "c6_anzac": dict(type="map", label="25 APRIL 1915", film=True, cam=[[0, 26.4, 40.2, 5.5]], arrows=[{"pts": [[24.8, 39.5], [25.9, 40.0], [26.3, 40.25]], "cue": "landed", "col": "#3a78d8", "dur": 1.3}],
                     pins=[[26.3, 40.25, "GALLIPOLI", "Gallipoli"]], chips=[["60,000+ AUSTRALIANS KILLED IN WWI", "sixty"]], balls=[["aus", [25.0, 39.4], "Anzacs"], ["nzl", [24.6, 40.4], "Anzacs"]]),
    "c6_darwin": dict(type="stage", bg="darwin", balls=[["aus", .5, .74]], props=["planes", "date1942"], film=True),
    "c7_card": dict(type="chapter", n=7, name="THE EMU WAR", year="1932", film=True),
    "c7_emu": dict(type="emu", film=True),
    "c8_card": dict(type="chapter", n=8, name="MODERN AUSTRALIA", year="1901–2026"),
    "c8_canberra": dict(type="map", label="CANBERRA", cam=[[0, 147.5, -35.0, 4.0]], states=True, pins=[[151.2, -33.87, "SYDNEY", "Sydney"], [144.96, -37.81, "MELBOURNE", "Melbourne"], [149.13, -35.28, "CANBERRA", "Canberra"]],
                        arrows=[{"pts": [[151.0, -34.0], [150.0, -34.7], [149.3, -35.2]], "cue": "between", "col": "#FFC83D", "dur": 1.0}, {"pts": [[145.2, -37.6], [147.4, -36.3], [148.9, -35.4]], "cue": "between", "col": "#FFC83D", "dur": 1.0}],
                        chips=[["~1 IN 3 BORN OVERSEAS", "nearly"]]),
    "c8_rights": dict(type="stage", bg="parliament", balls=[["aus", .5, .74]], props=["milestones"]),
    "c9_card": dict(type="chapter", n=9, name="10 MIND-BLOWING FACTS", year="AUSTRALIA"),
    "c9_facts": dict(type="facts"),
    "c10_end": dict(type="stage", bg="sunset", balls=[["aus", .5, .74]], props=["flagwave"]),
    "c10_poll": dict(type="poll"),
}
FACTS = {1: ["🌏", "6TH LARGEST", "COUNTRY & CONTINENT"], 2: ["🦘", "MORE KANGAROOS", "THAN PEOPLE"], 3: ["🐨", "~87%", "OF MAMMALS ONLY LIVE HERE"], 4: ["🪸", "2,300 KM", "GREAT BARRIER REEF"], 5: ["🏖️", "10,000+", "BEACHES"],
         6: ["🏜️", "DRIEST", "INHABITED CONTINENT"], 7: ["🐕", "5,600 KM", "DINGO FENCE"], 8: ["🗳️", "VOTING IS", "COMPULSORY"], 9: ["📶", "WI-FI TECH", "& THE BLACK BOX"], 10: ["💰", "#14 ECONOMY", "#12 PER PERSON"]}
