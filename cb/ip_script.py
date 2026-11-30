"""PAKISTAN vs INDIA: THE FULL STORY (1947-2026), countryball history episode. Neutral, both sides' claims shown."""

C = {
    "pak": dict(name="PAKISTAN", acc="cap", voice="bm_daniel", semi=3, sp=1.0),
    "ind": dict(name="INDIA", acc=None, voice="am_eric", semi=3, sp=1.02),
    "raj": dict(name="BRITISH RAJ", acc="tophat", voice="bm_lewis", semi=2, sp=0.95),
    "unb": dict(name="UNITED NATIONS", acc=None, voice="af_nova", semi=1, sp=1.0),
    "sov": dict(name="SOVIET UNION", acc="ushanka", voice="am_onyx", semi=2, sp=0.9),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.05),
    "bgd": dict(name="BANGLADESH", acc=None, voice="am_liam", semi=3, sp=1.02),
}
L = []
def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------------- COLD OPEN ----------------
add("c0_hook", "n", "Two countries. Born on the same night.", pre=0.5)
add("c0_hook", "n", "They share the same food, the same music, almost the same language, and the same obsession with cricket.")
add("c0_hook", "n", "And yet, they have fought four wars. Both have nuclear weapons. And their border is one of the most militarized places on Earth.")
add("c0_hook", "pak", "Brother. We need to talk.", pre=0.4, mood="angry")
add("c0_hook", "ind", "About what, brother?", mood="smug")
add("c0_hook", "pak", "Kashmir.", pre=0.2, mood="angry")
add("c0_hook", "ind", "Kashmir!", pre=0.1, mood="angry")
add("c0_title", "n", "How did two brothers become the world's most dangerous rivals? This is the full story.", pre=0.4)
# ---------------- 1. PARTITION ----------------
add("c1_card", "n", "Chapter one. The great divide.", pre=2.6)
add("c1_map", "n", "For almost two hundred years, Britain ruled the Indian subcontinent.", pre=0.5)
add("c1_map", "raj", "Lovely tea. Lovely spices. I'll take all of it.", mood="smug")
add("c1_map", "n", "But by nineteen forty-seven, after decades of struggle for independence, Britain was leaving.")
add("c1_map", "raj", "Right. I'm off. You lot sort out the borders.", mood="normal")
add("c1_map", "n", "The land was split in two: a Hindu-majority India, and a Muslim-majority Pakistan, in two pieces, one in the west and one in the east.")
add("c1_map", "n", "The new border, the Radcliffe Line, was drawn in just five weeks, by a British lawyer who had never been to India.")
add("c1_born", "n", "On August fourteenth, nineteen forty-seven, Pakistan was born. The very next day, India.", pre=0.5)
add("c1_born", "pak", "Pakistan Zindabad! I'm born!", mood="happy")
add("c1_born", "ind", "Hello world! Happy independence, brother!", mood="happy")
add("c1_migration", "n", "Then came one of the largest migrations in human history. Around fifteen million people crossed the new border, and in the violence that followed, hundreds of thousands, perhaps up to two million, were killed.", pre=0.5)
add("c1_migration", "n", "Families were split forever. And one question was left unanswered: Kashmir.")
# ---------------- 2. KASHMIR ----------------
add("c2_card", "n", "Chapter two. The first war.", pre=1.0)
add("c2_map", "n", "Kashmir had a Muslim majority, but a Hindu ruler, Maharaja Hari Singh, who wanted to stay independent.", pre=0.5)
add("c2_map", "n", "In October nineteen forty-seven, tribal fighters from Pakistan poured into Kashmir. The Maharaja turned to India, and signed the Instrument of Accession.")
add("c2_map", "n", "Indian troops were flown in, and the first war began.")
add("c2_debate", "pak", "Kashmir is Muslim-majority. It should be mine!", pre=0.5, mood="angry")
add("c2_debate", "ind", "The Maharaja signed with me. It's mine!", mood="angry")
add("c2_debate", "unb", "Both of you. Ceasefire. Now.", mood="angry")
add("c2_line", "n", "A UN ceasefire on January first, nineteen forty-nine, froze the front line. Kashmir was divided, and to this day, both countries claim all of it.", pre=0.5)
# ---------------- 3. 1965 ----------------
add("c3_card", "n", "Chapter three. Seventeen days.", pre=1.0)
add("c3_map", "n", "In nineteen sixty-five, Pakistan sent fighters across the ceasefire line, hoping to spark an uprising in Kashmir. It was called Operation Gibraltar.", pre=0.5)
add("c3_map", "n", "India answered by crossing the international border, heading for Lahore.")
add("c3_tanks", "n", "What followed were some of the biggest tank battles since World War Two.", pre=0.5)
add("c3_tanks", "ind", "Advance!", mood="angry")
add("c3_tanks", "pak", "Not one inch!", mood="angry")
add("c3_tanks", "n", "After seventeen days of fighting, the UN called a ceasefire. Both sides claimed victory, and Pakistan still marks September sixth as Defence Day.")
add("c3_tashkent", "sov", "Comrades. Come to Tashkent. Shake hands.", pre=0.5, mood="normal")
add("c3_tashkent", "n", "In January nineteen sixty-six, the Soviet Union brokered peace at Tashkent, and both armies went back to where they started.")
# ---------------- 4. 1971 ----------------
add("c4_card", "n", "Chapter four. A nation is born.", pre=1.0)
add("c4_map", "n", "Pakistan had a problem. Its two halves were separated by around sixteen hundred kilometres of India.", pre=0.5)
add("c4_map", "n", "Most of its people actually lived in the East, and many Bengalis felt ignored by the government in the West.")
add("c4_map", "n", "In nineteen seventy, a Bengali party won the national election, but was never allowed to take power.")
add("c4_war", "n", "In March nineteen seventy-one, the army launched a brutal crackdown in the East. A war of independence began, and around ten million refugees fled into India.", pre=0.5)
add("c4_dhaka", "n", "In December, India entered the war. In just thirteen days, it was over. Around ninety-three thousand Pakistani soldiers and officials surrendered in Dhaka, the largest surrender since World War Two.", pre=0.5)
add("c4_dhaka", "n", "And a new country was born: Bangladesh.")
add("c4_dhaka", "bgd", "Hello world! I'm Bangladesh!", mood="happy")
add("c4_simla", "pak", "I lost my eastern half...", pre=0.5, mood="sad")
add("c4_simla", "n", "In nineteen seventy-two, the Simla Agreement turned the Kashmir ceasefire line into the Line of Control, and both sides promised to settle disputes between themselves.")
# ---------------- 5. NUCLEAR ----------------
add("c5_card", "n", "Chapter five. The nuclear age.", pre=1.0)
add("c5_siachen", "n", "In nineteen eighty-four, the two armies began fighting on the Siachen Glacier, more than six thousand metres high: the highest battlefield on Earth, where the cold has killed more soldiers than bullets.", pre=0.5)
add("c5_siachen", "ind", "So... cold...", mood="sad")
add("c5_siachen", "pak", "Same, brother. Same.", mood="sad")
add("c5_nuke", "n", "India had tested a nuclear device back in nineteen seventy-four. Then, in May nineteen ninety-eight, it tested five more.", pre=0.5)
add("c5_nuke", "ind", "Boom. I'm a nuclear power.", mood="smug")
add("c5_nuke", "n", "Seventeen days later, Pakistan answered with its own tests in the Chagai Hills.")
add("c5_nuke", "pak", "Boom. So am I.", mood="smug")
add("c5_nuke", "n", "Today, India has around one hundred and eighty nuclear warheads, and Pakistan around one hundred and seventy.")
# ---------------- 6. KARGIL ----------------
add("c6_card", "n", "Chapter six. War on the mountaintops.", pre=1.0)
add("c6_lahore", "n", "In February nineteen ninety-nine, India's prime minister took a bus to Lahore, and the two leaders signed a peace declaration.", pre=0.5)
add("c6_lahore", "pak", "Welcome to Lahore, brother!", mood="happy")
add("c6_kargil", "n", "But just months later, Pakistani soldiers and militants quietly occupied mountain peaks across the Line of Control, near Kargil.", pre=0.5)
add("c6_fight", "n", "India launched a huge counter-attack, fighting up icy cliffs more than five thousand metres high.", pre=0.5)
add("c6_fight", "ind", "Every peak. We take them back.", mood="angry")
add("c6_fight", "usa", "Guys. Please. You both have nukes.", mood="sad")
add("c6_fight", "n", "Under heavy international pressure, Pakistan pulled back in July. Hundreds of soldiers died on both sides.")
# ---------------- 7. CRISES ----------------
add("c7_card", "n", "Chapter seven. Attacks and crises.", pre=1.0)
add("c7_attacks", "n", "Then came a string of deadly attacks. In two thousand one, militants attacked India's parliament, and nearly a million soldiers faced off along the border. In two thousand eight, gunmen from Pakistan attacked Mumbai, killing one hundred and sixty-six people.", pre=0.5)
add("c7_pulwama", "n", "In February twenty nineteen, a suicide bomber killed forty Indian paramilitary police in Pulwama, Kashmir.", pre=0.5)
add("c7_pulwama", "n", "Twelve days later, Indian jets struck Balakot, inside Pakistan. The next day, the two air forces clashed in the sky.")
add("c7_claims", "n", "India lost a MiG-21, and its pilot, Abhinandan, was captured. India said it shot down a Pakistani F-16. Pakistan denied it.", pre=0.5)
add("c7_tea", "n", "Two days later, Pakistan sent the pilot home, as a gesture of peace.", pre=0.5)
add("c7_tea", "pak", "Here's your pilot back. The tea was fantastic, right?", mood="happy")
add("c7_tea", "ind", "It really was.", mood="happy")
add("c7_tea", "n", "But later that year, India ended Kashmir's special status, and Pakistan cut trade and downgraded ties.")
# ---------------- 8. MAY 2025 ----------------
add("c8_card", "n", "Chapter eight. Four days in May.", pre=1.0)
add("c8_pahalgam", "n", "On April twenty-second, twenty twenty-five, gunmen killed twenty-six people, mostly tourists, in Pahalgam, Kashmir.", pre=0.5)
add("c8_pahalgam", "n", "India blamed Pakistan. Pakistan denied any role, and called for a neutral investigation.")
add("c8_pahalgam", "n", "India then suspended the Indus Waters Treaty, which had survived every war since nineteen sixty.")
add("c8_strikes", "n", "On May seventh, India launched Operation Sindoor, firing missiles at targets in Pakistan and Pakistan-administered Kashmir.", pre=0.5)
add("c8_strikes", "n", "Pakistan hit back with drones, missiles, and artillery, and on May tenth, launched Operation Bunyan-um-Marsoos.")
add("c8_strikes", "n", "For four days, two nuclear powers traded strikes, until a ceasefire on the evening of May tenth.")
add("c8_claims", "n", "And once again, both sides told very different stories. Pakistan said it shot down six Indian jets. India later admitted losing some aircraft, but not how many, and said it hit Pakistani air bases. Both sides declared victory.", pre=0.5)
# ---------------- 9. HEAD TO HEAD ----------------
add("c9_card", "n", "Chapter nine. Head to head.", pre=1.0)
add("c9_compare", "n", "So how do they compare today? India's population is over one point four billion. Pakistan's is about two hundred and fifty million.", pre=0.5)
add("c9_compare", "n", "India has about one point four five million active troops, and far more tanks and aircraft. Pakistan has around six hundred and fifty thousand troops.")
add("c9_compare", "n", "India's defence budget is more than eight times bigger, and the Global Firepower index ranks India fourth in the world, and Pakistan fourteenth.")
add("c9_compare", "n", "But one number changes everything. Both have around one hundred and seventy nuclear weapons or more. In a full war... nobody wins.")
# ---------------- 10. MORE THAN RIVALS ----------------
add("c10_card", "n", "Chapter ten. More than rivals.", pre=1.0)
add("c10_cricket", "n", "Yet these two countries share far more than wars. Their cricket matches are among the most-watched sporting events on the planet.", pre=0.5)
add("c10_cricket", "ind", "This time, I win!", mood="smug")
add("c10_cricket", "pak", "We'll see about that!", mood="smug")
add("c10_wagah", "n", "Every evening at the Wagah-Attari border, soldiers from both sides stage a fierce, high-kicking flag ceremony. For decades, it ended with a handshake.", pre=0.5)
add("c10_wagah", "n", "They share biryani, music, films, and languages so close that people understand each other without a translator. In twenty nineteen, the Kartarpur Corridor opened, letting Indian Sikh pilgrims visit a holy shrine in Pakistan without a visa.")
add("c10_today", "n", "Today, the ceasefire is holding. But the Indus Waters Treaty is still suspended, and the two governments barely talk.", pre=0.5)
add("c10_today", "n", "Even so, in July twenty twenty-six, more than a hundred well-known Indians and Pakistanis signed an appeal, asking both leaders to start talking again.")
add("c10_end", "n", "Two brothers, born on the same night in nineteen forty-seven. The question is... will they ever make peace?", pre=0.6)
add("c10_end", "pak", "Brother... cricket match on Sunday?", pre=0.5, mood="happy")
add("c10_end", "ind", "Only if you're ready to lose.", mood="smug")
add("c10_end", "pak", "Never!", mood="happy")
add("c10_cta", "n", "Drop your flag in the comments, but keep it friendly. And subscribe for more countryball history.", pre=0.6)

# ---------- map data ----------
IC, PC, BC, RC = "#e8873a", "#2f8a4c", "#2a9d6f", "#e8a0aa"
CAP = {"ind": [78.8, 22.5], "pak": [68.8, 28.6], "raj": [78.5, 23.5], "bgd": [90.3, 23.8], "unb": [75, 30]}
LOCZONE = [[73.2, 32.3], [75.3, 32.3], [75.3, 34.0], [77.8, 34.6], [77.9, 35.8], [76.0, 35.5], [74.5, 35.2], [73.2, 34.9]]
KASHMIR = [[72.5, 34.4], [73.2, 33.1], [74.6, 32.5], [75.6, 32.3], [76.8, 32.9], [78.4, 32.5], [79.5, 32.6], [80.3, 35.3], [78.0, 35.5], [77.8, 35.9], [76.0, 36.9], [74.6, 37.0], [73.0, 36.8], [71.8, 36.4], [72.5, 35.4]]
INDUS = [[81.3, 31.1], [79.2, 32.5], [77.6, 34.1], [75.6, 35.3], [74.5, 35.6], [73.0, 35.4], [72.7, 34.1], [71.5, 33.0], [71.0, 30.5], [69.6, 28.3], [68.9, 27.7], [68.4, 25.4], [67.5, 24.0]]
SPLIT = {"IND": IC, "PAK": PC, "BGD": PC}
MODERN = {"IND": IC, "PAK": PC, "BGD": BC}
RAJ = {"IND": RC, "PAK": RC, "BGD": RC}

SHOTS = {
    "c0_hook": dict(type="hook"),
    "c0_title": dict(type="title"),
    "c1_card": dict(type="chapter", n=1, name="THE GREAT DIVIDE", year="1947", film=True),
    "c1_map": dict(type="map", base=RAJ, label="1947", film=True, cam=[[0, 80, 24, 1.0]],
                   paints=[{"isos": ["IND"], "col": IC, "cue": "Hindu-majority"}, {"isos": ["PAK", "BGD"], "col": PC, "cue": "Muslim-majority"}],
                   labels=[[69.0, 31.5, "WEST PAKISTAN", "west"], [90.3, 26.2, "EAST PAKISTAN", "east"]],
                   radcliffe="Radcliffe", balls=[["raj", 0], ["ind", "Hindu-majority"], ["pak", "Muslim-majority"]], hideball={"raj": "Hindu-majority"}),
    "c1_born": dict(type="stage", bg="night", balls=[["pak", .3, .74], ["ind", .7, .74, "India"]], props=["fireworks", "dates"], film=True),
    "c1_migration": dict(type="map", base=SPLIT, label="1947", film=True, cam=[[0, 80, 26, 1.25]],
                         flows=[{"a": [72.5, 31.0], "b": [76.0, 30.5], "cue": "migrations"}, {"a": [76.0, 30.0], "b": [72.5, 30.8], "cue": "migrations"},
                                {"a": [88.8, 23.6], "b": [87.4, 23.3], "cue": "migrations"}, {"a": [87.4, 22.9], "b": [89.0, 23.0], "cue": "migrations"}],
                         chips=[["~15 MILLION DISPLACED", "fifteen"], ["UP TO 2 MILLION KILLED", "killed"]], kashmir="Kashmir", balls=[["ind", 0], ["pak", 0]]),
    "c2_card": dict(type="chapter", n=2, name="THE FIRST WAR: KASHMIR", year="1947–1949", film=True),
    "c2_map": dict(type="map", base=SPLIT, label="OCTOBER 1947", film=True, cam=[[0, 75.5, 33.5, 3.4]], kashmir=0,
                   arrows=[{"pts": [[71.6, 34.6], [72.9, 34.4], [74.3, 34.2]], "cue": "poured", "col": PC, "dur": 1.4}, {"pts": [[77.2, 29.5], [75.9, 32.0], [74.9, 33.8]], "cue": "flown", "col": IC, "dur": 1.4}],
                   pins=[[74.8, 34.08, "SRINAGAR", "Maharaja"]], stamps=[[75.6, 33.0, "ACCESSION · OCT 1947", "signed"]]),
    "c2_debate": dict(type="stage", bg="office", balls=[["pak", .2, .72], ["unb", .5, .72, "hide"], ["ind", .8, .72]], film=True),
    "c2_line": dict(type="map", base=SPLIT, label="1949", film=True, cam=[[0, 75.5, 34.0, 3.4]], kashmir=0, loc="froze",
                    labels=[[73.6, 35.6, "PAKISTAN-ADMINISTERED", "divided"], [77.0, 33.4, "INDIA-ADMINISTERED", "divided"]], stamps=[[75.5, 32.4, "CEASEFIRE · 1 JAN 1949", "ceasefire"]]),
    "c3_card": dict(type="chapter", n=3, name="SEVENTEEN DAYS", year="1965", film=True),
    "c3_map": dict(type="map", base=SPLIT, label="1965", film=True, cam=[[0, 74.5, 32.8, 2.8]], kashmir=0, loc=0,
                   arrows=[{"pts": [[73.4, 33.6], [74.3, 33.9], [74.9, 34.0]], "cue": "fighters", "col": PC, "dur": 1.2}, {"pts": [[75.6, 31.3], [74.9, 31.45], [74.45, 31.55]], "cue": "Lahore", "col": IC, "dur": 1.2}],
                   pins=[[74.35, 31.55, "LAHORE", "Lahore"]], stamps=[[74.0, 33.0, "OP. GIBRALTAR", "Gibraltar"]]),
    "c3_tanks": dict(type="stage", bg="war", balls=[["ind", .2, .74], ["pak", .8, .74]], props=["tanks"], film=True),
    "c3_tashkent": dict(type="stage", bg="office", balls=[["pak", .2, .72], ["sov", .5, .72], ["ind", .8, .72]], props=["handshake"], film=True),
    "c4_card": dict(type="chapter", n=4, name="A NATION IS BORN", year="1971", film=True),
    "c4_map": dict(type="map", base=SPLIT, label="1970", film=True, cam=[[0, 80, 25, 1.15]], dist="separated",
                   labels=[[69.0, 31.5, "WEST PAKISTAN", 0], [90.3, 26.2, "EAST PAKISTAN", 0]], pulses=[[90.4, 23.8, "East"]], balls=[["pak", 0]]),
    "c4_war": dict(type="stage", bg="war", balls=[["pak", .5, .74]], props=["refugees"], film=True, dim=.25),
    "c4_dhaka": dict(type="map", base=SPLIT, label="DECEMBER 1971", film=True, cam=[[0, 89.5, 23.8, 3.6]],
                     arrows=[{"pts": [[87.6, 22.6], [88.6, 23.2], [89.6, 23.6]], "cue": "entered", "col": IC, "dur": 1.2}, {"pts": [[89.9, 26.0], [90.1, 25.0], [90.3, 24.3]], "cue": "entered", "col": IC, "dur": 1.2}, {"pts": [[92.0, 24.6], [91.2, 24.2], [90.6, 23.9]], "cue": "entered", "col": IC, "dur": 1.2}],
                     pins=[[90.4, 23.8, "DHAKA", "Dhaka"]], stamps=[[90.4, 22.9, "SURRENDER · 16 DEC 1971", "surrendered"]],
                     paints=[{"isos": ["BGD"], "col": BC, "cue": "Bangladesh"}], balls=[["bgd", [90.3, 24.2], "Bangladesh"]]),
    "c4_simla": dict(type="stage", bg="office", balls=[["pak", .3, .72], ["ind", .7, .72, "Simla"]], film=True),
    "c5_card": dict(type="chapter", n=5, name="THE NUCLEAR AGE", year="1974–1998"),
    "c5_siachen": dict(type="stage", bg="mountain", balls=[["ind", .3, .74], ["pak", .7, .74]], props=["snowfall", "altitude"]),
    "c5_nuke": dict(type="stage", bg="desert", balls=[["ind", .25, .74], ["pak", .75, .74, "Seventeen"]], props=["tests"]),
    "c6_card": dict(type="chapter", n=6, name="WAR ON THE MOUNTAINTOPS", year="1999"),
    "c6_lahore": dict(type="stage", bg="city", balls=[["ind", .3, .74], ["pak", .72, .74]], props=["bus"]),
    "c6_kargil": dict(type="map", base=MODERN, label="MAY 1999", cam=[[0, 76.2, 34.4, 4.5]], kashmir=0, loc=0,
                      arrows=[{"pts": [[75.6, 35.3], [76.0, 34.9], [76.2, 34.65]], "cue": "occupied", "col": PC, "dur": 1.2}], pins=[[76.13, 34.55, "KARGIL", "Kargil"]], booms=[[76.1, 34.6, "occupied"]]),
    "c6_fight": dict(type="stage", bg="mountain", balls=[["ind", .3, .74], ["pak", .72, .74], ["usa", .5, .74, "Guys"]], props=["altitude2"]),
    "c7_card": dict(type="chapter", n=7, name="ATTACKS AND CRISES", year="2001–2019"),
    "c7_attacks": dict(type="stat", items=[["2001", "INDIAN PARLIAMENT ATTACKED", "#ffffff", "parliament"], ["~1 MILLION", "TROOPS ON THE BORDER", "#FFC83D", "million"], ["2008", "MUMBAI · 166 KILLED", "#E8392B", "Mumbai"]]),
    "c7_pulwama": dict(type="map", base=MODERN, label="FEBRUARY 2019", cam=[[0, 74.6, 33.8, 4.0]], kashmir=0, loc=0,
                       pins=[[74.92, 33.87, "PULWAMA", "Pulwama"], [73.35, 34.55, "BALAKOT", "Balakot"]], arrows=[{"pts": [[76.0, 32.6], [74.8, 33.6], [73.6, 34.45]], "cue": "struck", "col": IC, "dur": 1.2}],
                       jets="clashed"),
    "c7_claims": dict(type="claims", year="2019", ind=["Hit a militant camp at Balakot", "Shot down a Pakistani F-16"], pak=["Bombs hit an empty forest", "No F-16 lost · Indian jet shot down"], cues=["MiG", "F-16", "denied"]),
    "c7_tea": dict(type="stage", bg="city", balls=[["pak", .3, .74], ["ind", .7, .74]], props=["tea", "stamp370"]),
    "c8_card": dict(type="chapter", n=8, name="FOUR DAYS IN MAY", year="2025"),
    "c8_pahalgam": dict(type="map", base=MODERN, label="APRIL 2025", cam=[[0, 75.0, 33.8, 4.2], ["suspended", 73.5, 30.0, 1.6]], kashmir=0, loc=0,
                        pins=[[75.32, 34.01, "PAHALGAM", "Pahalgam"]], indus="suspended", stamps=[[71.4, 29.4, "INDUS WATERS TREATY: SUSPENDED", "suspended"]]),
    "c8_strikes": dict(type="map", base=MODERN, label="MAY 2025", cam=[[0, 74.0, 31.5, 1.9]], kashmir=0, loc=0,
                       arrows=[{"pts": [[76.8, 30.8], [74.0, 31.6], [72.3, 31.9]], "cue": "Sindoor", "col": IC, "dur": 1.0}, {"pts": [[75.8, 33.0], [74.4, 33.8], [73.5, 34.3]], "cue": "Sindoor", "col": IC, "dur": 1.0},
                               {"pts": [[71.5, 30.5], [74.2, 31.0], [76.4, 31.2]], "cue": "drones", "col": PC, "dur": 1.0}, {"pts": [[72.6, 33.0], [74.6, 33.0], [75.8, 32.6]], "cue": "Bunyan", "col": PC, "dur": 1.0}],
                       stamps=[[72.0, 33.2, "OP. SINDOOR · 7 MAY", "Sindoor"], [77.0, 30.2, "OP. BUNYAN-UM-MARSOOS · 10 MAY", "Bunyan"], [74.5, 28.4, "CEASEFIRE · 10 MAY", "ceasefire"]], booms=[[74.4, 31.6, "Sindoor"], [73.4, 33.6, "drones"], [75.6, 31.4, "Bunyan"]]),
    "c8_claims": dict(type="claims", year="2025", pak=["Shot down 6 Indian jets, incl. Rafales", "Hit back at Indian military sites", "Victory"], ind=["Destroyed militant camps", "Hit Pakistani air bases · lost some aircraft", "Victory"], cues=["Pakistan", "India#1", "Both#1"]),
    "c9_card": dict(type="chapter", n=9, name="HEAD TO HEAD", year="2026"),
    "c9_compare": dict(type="compare", rows=[["POPULATION", "1.46 B", "255 M", 1.0, .17, "population"], ["ACTIVE TROOPS", "1.45 M", "~650 K", 1.0, .45, "troops"], ["AIRCRAFT", "~2,200", "~1,400", 1.0, .64, "tanks"],
                                             ["TANKS", "~4,200", "~2,600", 1.0, .62, "tanks"], ["DEFENCE BUDGET", "$86 B", "$10 B", 1.0, .12, "budget"], ["GLOBAL FIREPOWER", "#4", "#14", 1.0, .3, "Firepower"], ["NUCLEAR WARHEADS", "~180", "~170", 1.0, .94, "nuclear"]]),
    "c10_card": dict(type="chapter", n=10, name="MORE THAN RIVALS", year="1947–2026"),
    "c10_cricket": dict(type="stage", bg="stadium", balls=[["ind", .3, .74], ["pak", .7, .74]], props=["cricket"]),
    "c10_wagah": dict(type="stage", bg="border", balls=[["ind", .3, .74], ["pak", .7, .74]], props=["wagah", "culture"]),
    "c10_today": dict(type="map", base=MODERN, label="2026", cam=[[0, 78, 26, 1.1]], kashmir=0, loc=0, indus=0, chips=[["CEASEFIRE HOLDING", "holding"], ["INDUS TREATY SUSPENDED", "suspended"], ["100+ SIGN APPEAL FOR TALKS", "appeal"]], balls=[["ind", 0], ["pak", 0]]),
    "c10_end": dict(type="stage", bg="sunset", balls=[["pak", .3, .74], ["ind", .7, .74]], props=["handshake2"]),
    "c10_cta": dict(type="cta"),
}
