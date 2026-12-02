"""USA vs IRAN: the full conflict history (1953 - 2026), neutral, facts only."""

C = {
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.05),
    "irn": dict(name="IRAN", acc=None, voice="am_onyx", semi=1, sp=1.0),
    "irp": dict(name="IRAN (SHAH ERA)", acc="crown", voice="am_onyx", semi=1, sp=1.0),
    "gbr": dict(name="BRITAIN", acc="tophat", voice="bm_lewis", semi=2, sp=0.95),
    "irq": dict(name="IRAQ", acc=None, voice="am_adam", semi=2, sp=1.0),
}
L = []
def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------------- HOOK ----------------
add("c0_hook", "usa", "Iran... we used to be friends.", pre=0.05, mood="sad", sp=1.08)
add("c0_hook", "irn", "Used to be.", pre=0.1, mood="angry", sp=1.05)
add("c0_tease", "n", "A secret coup. Four hundred and forty-four days of hostages. A passenger jet shot down by mistake. A general killed by a drone. And in twenty twenty-six, open war.", pre=0.15, sp=1.1)
add("c0_title", "n", "How did two allies become enemies? This is the real story.", pre=0.7, sp=1.05)
# ---------------- 1. OIL & COUP ----------------
add("c1_card", "n", "Chapter one. Oil, and a coup.", pre=0.6)
add("c1_oil", "n", "In the early nineteen fifties, Iran's oil was controlled by a British company, the Anglo-Iranian Oil Company. Most of the profits went to Britain.", pre=0.5)
add("c1_oil", "n", "So in nineteen fifty-one, Iran's popular Prime Minister, Mohammad Mosaddegh, chosen by its parliament, nationalized the oil industry.")
add("c1_oil", "irp", "Iran's oil belongs to Iran.", mood="angry")
add("c1_oil", "gbr", "That's... rather inconvenient.", mood="angry")
add("c1_coup", "n", "In August nineteen fifty-three, a coup backed by America's CIA and Britain's MI6 overthrew Mosaddegh.", pre=0.5)
add("c1_coup", "n", "Power went back to the Shah, Iran's king, who became one of America's closest allies. Decades later, the CIA officially admitted its role.")
add("c1_coup", "n", "Many Iranians never forgot.")
# ---------------- 2. THE SHAH ----------------
add("c2_card", "n", "Chapter two. Best friends.", pre=0.6)
add("c2_shah", "n", "For twenty-five years, the Shah and America were close partners. The U.S. sold Iran advanced weapons, and even helped start its nuclear program, through Atoms for Peace.", pre=0.5)
add("c2_shah", "usa", "Best ally in the Middle East!", mood="happy")
add("c2_shah", "n", "Tehran modernized fast. But the Shah ruled with an iron fist. His secret police, SAVAK, jailed and tortured critics, and anger grew.")
# ---------------- 3. REVOLUTION ----------------
add("c3_card", "n", "Chapter three. Revolution.", pre=0.6)
add("c3_rev", "n", "In nineteen seventy-eight, millions marched against the Shah. In January nineteen seventy-nine, he fled the country.", pre=0.5)
add("c3_rev", "n", "Two weeks later, the exiled cleric Ayatollah Ruhollah Khomeini returned, and Iran became an Islamic Republic.")
add("c3_rev", "irn", "No more kings. And no more America.", mood="angry")
add("c3_hostage", "n", "On November fourth, nineteen seventy-nine, students stormed the U.S. embassy in Tehran, and took dozens of Americans hostage.", pre=0.5)
add("c3_hostage", "n", "A U.S. rescue mission in April nineteen eighty failed in the desert, and eight American servicemen died.")
add("c3_hostage", "n", "Fifty-two of them were held for four hundred and forty-four days, and released minutes after Ronald Reagan became president.")
add("c3_hostage", "usa", "We haven't had an embassy there since.", mood="sad")
# ---------------- 4. 1980s ----------------
add("c4_card", "n", "Chapter four. The shadow war.", pre=0.6)
add("c4_war", "n", "In nineteen eighty, Iraq invaded Iran. The war lasted eight years, and killed hundreds of thousands of people. America leaned toward Iraq.", pre=0.5)
add("c4_war", "irq", "Saddam says hello.", mood="smug")
add("c4_war", "n", "In nineteen eighty-three, a truck bomb in Beirut killed two hundred and forty-one U.S. servicemen. The attack was blamed on Hezbollah, a group backed by Iran.")
add("c4_war", "n", "Yet secretly, U.S. officials sold weapons to Iran, hoping to free American hostages in Lebanon. It became a huge scandal: the Iran Contra affair.")
add("c4_sea", "n", "By nineteen eighty-eight, the two navies were clashing in the Persian Gulf.", pre=0.5)
add("c4_sea", "n", "Then, on July third, the U.S. warship Vincennes shot down Iran Air Flight six fifty-five, a passenger jet it mistook for a fighter. Two hundred and ninety people died.")
add("c4_sea", "irn", "We have never forgotten that day.", mood="sad")
# ---------------- 5. NUCLEAR ----------------
add("c5_card", "n", "Chapter five. The nuclear question.", pre=0.6)
add("c5_nuke", "n", "In two thousand two, President George W. Bush called Iran part of an axis of evil. That same year, a secret uranium enrichment site at Natanz was exposed.", pre=0.5)
add("c5_nuke", "usa", "You cannot have a nuclear weapon.", mood="angry")
add("c5_nuke", "irn", "Our program is peaceful.", mood="smug")
add("c5_nuke", "n", "Sanctions crushed Iran's economy. And around twenty ten, a computer worm called Stuxnet, widely reported to be American and Israeli, sabotaged Iran's centrifuges.")
add("c5_deal", "n", "Then, a surprise. In twenty fifteen, Iran and six world powers signed the Iran nuclear deal. Iran limited its program, and in return, sanctions were lifted.", pre=0.5)
add("c5_deal", "n", "But in twenty eighteen, President Donald Trump pulled the U.S. out of the deal, and brought back tough sanctions, called maximum pressure.")
add("c5_deal", "irn", "So much for the deal.", mood="angry")
# ---------------- 6. SOLEIMANI ----------------
add("c6_card", "n", "Chapter six. Drones and missiles.", pre=0.6)
add("c6_sol", "n", "Tensions exploded. In twenty nineteen, Iran shot down a U.S. surveillance drone over the Gulf.", pre=0.5)
add("c6_sol", "n", "Then, on January third, twenty twenty, a U.S. drone strike in Baghdad killed Qasem Soleimani, Iran's most powerful general.")
add("c6_sol", "n", "Iran fired missiles at U.S. bases in Iraq. No Americans were killed, but over a hundred suffered brain injuries.")
add("c6_sol", "n", "Hours later, Iran's air defences mistakenly shot down a Ukrainian passenger jet leaving Tehran. All one hundred and seventy-six people on board died.")
# ---------------- 7. 2025 ----------------
add("c7_card", "n", "Chapter seven. Bunker busters.", pre=0.6)
add("c7_2025", "n", "In twenty twenty-five, the two sides held talks in Oman. But in June, Israel launched a massive air campaign against Iran.", pre=0.5)
add("c7_2025", "n", "On June twenty-second, American B-2 bombers struck Iran's nuclear sites at Fordow, Natanz, and Isfahan, with giant bunker-busting bombs and cruise missiles.")
add("c7_2025", "n", "Iran fired missiles at a U.S. base in Qatar. Most were intercepted. Two days later, a ceasefire was announced.")
add("c7_2025", "usa", "This is over.", mood="smug")
add("c7_2025", "irn", "Nothing is over.", mood="angry")
# ---------------- 8. 2026 ----------------
add("c8_card", "n", "Chapter eight. Open war.", pre=0.6)
add("c8_war", "n", "In early twenty twenty-six, talks began again. Then, on February twenty-eighth, the United States and Israel launched major strikes on Iran.", pre=0.5)
add("c8_war", "n", "Iran's Supreme Leader, Ayatollah Ali Khamenei, who had ruled for over thirty-five years, was killed.")
add("c8_war", "n", "Iran fired missiles at Israel, and at U.S. bases across the Gulf. And it shut down most shipping through the Strait of Hormuz, the route for about a fifth of the world's oil.")
add("c8_talks", "n", "Oil prices soared. In April, Pakistan helped broker a ceasefire, and the two sides met face to face in Islamabad.", pre=0.5)
add("c8_talks", "n", "Talks failed, and the U.S. Navy blockaded Iran's ports. In June, both sides signed a memorandum, but the fight over Hormuz continued.")
add("c8_talks", "n", "As of late twenty twenty-six, the conflict is still not over.")
# ---------------- OUTRO ----------------
add("c9_end", "n", "From allies, to nearly fifty years as enemies. Each side tells this story differently, and both have their grievances.", pre=0.8)
add("c9_end", "usa", "Can we ever fix this?", mood="sad")
add("c9_end", "irn", "That depends on you.", mood="normal")
add("c9_poll", "n", "Could America and Iran ever be friends again? Yes, or no? Tell us in the comments, and subscribe for more real history.", pre=0.5)

CAP = {"usa": [-98, 39], "irn": [53.7, 32.4], "irp": [53.7, 32.4], "gbr": [-1.5, 52.5], "irq": [43.7, 33.2]}
SHOTS = {
    "c0_hook": dict(type="hook"),
    "c0_tease": dict(type="tease", items=[["1953 · SECRET COUP", "coup"], ["444 DAYS OF HOSTAGES", "hostages"], ["FLIGHT 655", "jet"], ["SOLEIMANI", "drone"], ["2026 · OPEN WAR", "open"]]),
    "c0_title": dict(type="title"),
    "c1_card": dict(type="chapter", n=1, name="OIL, AND A COUP", year="1951–1953"),
    "c1_oil": dict(type="stage", bg="oil", balls=[["gbr", .25, .74], ["irp", .75, .74, "Mosaddegh"]], props=["aioc", "nationalize"]),
    "c1_coup": dict(type="stage", bg="tehran50", balls=[["usa", .2, .74], ["gbr", .38, .74], ["irp", .76, .74]], props=["coup"], film=True),
    "c2_card": dict(type="chapter", n=2, name="BEST FRIENDS", year="1953–1978"),
    "c2_shah": dict(type="stage", bg="tehran70", balls=[["usa", .3, .74], ["irp", .7, .74]], props=["arms", "atoms", "savak"]),
    "c3_card": dict(type="chapter", n=3, name="REVOLUTION", year="1979"),
    "c3_rev": dict(type="stage", bg="protest", balls=[["irn", .5, .74, "Islamic"]], props=["fled", "khomeini"], swapfrom="irp"),
    "c3_hostage": dict(type="hostage"),
    "c4_card": dict(type="chapter", n=4, name="THE SHADOW WAR", year="1980–1988", film=True),
    "c4_war": dict(type="map", label="1980–1988", film=True, cam=[[0, 47, 32, 1.9], ["Beirut", 40, 33.5, 2.4], ["secretly", 47, 32, 1.6]], camV=[[0, 47, 32, 1.2], ["Beirut", 40, 33.5, 1.5], ["secretly", 47, 32, 1.0]],
                   arrows=[{"pts": [[45.5, 33.5], [47.5, 32.4], [49.5, 31.8]], "cue": "invaded", "col": "#e8392b", "dur": 1.3}],
                   pins=[[35.5, 33.89, "BEIRUT · 1983", "Beirut"]], chips=[["IRAN–IRAQ WAR · 8 YEARS", "eight"], ["241 U.S. SERVICEMEN KILLED", "two"], ["IRAN–CONTRA AFFAIR", "Contra"]],
                   balls=[["irq", [43.7, 33.2], "invaded"], ["irn", [53.7, 32.4], 0]]),
    "c4_sea": dict(type="gulf"),
    "c5_card": dict(type="chapter", n=5, name="THE NUCLEAR QUESTION", year="2002–2018"),
    "c5_nuke": dict(type="nuke"),
    "c5_deal": dict(type="stage", bg="vienna", balls=[["usa", .25, .74], ["irn", .75, .74]], props=["jcpoa", "exit"]),
    "c6_card": dict(type="chapter", n=6, name="DRONES AND MISSILES", year="2019–2020", film=True),
    "c6_sol": dict(type="map", label="2019–2020", film=True, cam=[[0, 52, 27, 1.6], ["Baghdad", 44.4, 33.3, 3.4], ["fired", 47, 33.5, 2.0], ["Ukrainian", 51.4, 35.7, 3.4]], camV=[[0, 52, 27, 1.0], ["Baghdad", 44.4, 33.3, 2.1], ["fired", 47, 33.5, 1.3], ["Ukrainian", 51.4, 35.7, 2.1]],
                   pins=[[44.4, 33.3, "BAGHDAD · 3 JAN 2020", "Baghdad"], [42.44, 33.8, "AL-ASAD BASE", "fired"], [51.15, 35.42, "TEHRAN · FLIGHT PS752", "Ukrainian"]],
                   arrows=[{"pts": [[49.5, 33.8], [46, 34.2], [42.6, 33.85]], "cue": "fired", "col": "#e8392b", "dur": 1.3}],
                   chips=[["U.S. DRONE SHOT DOWN · 2019", "drone"], ["100+ U.S. TROOPS: BRAIN INJURIES", "hundred"], ["176 PEOPLE KILLED · PS752", "seventy"]]),
    "c7_card": dict(type="chapter", n=7, name="BUNKER BUSTERS", year="2025"),
    "c7_2025": dict(type="strike2025"),
    "c8_card": dict(type="chapter", n=8, name="OPEN WAR", year="2026"),
    "c8_war": dict(type="map", label="FEBRUARY 2026", film=True, cam=[[0, 45, 31, 1.2], ["Supreme", 51.4, 35.2, 2.6], ["Hormuz", 56.4, 26.4, 3.2], ["fifth", 54, 27, 1.8]], camV=[[0, 47, 31, 0.8], ["Supreme", 51.4, 35.2, 1.6], ["Hormuz", 56.4, 26.4, 2.0], ["fifth", 54, 27, 1.1]],
                   pins=[[51.4, 35.7, "TEHRAN", "Supreme"], [56.4, 26.5, "STRAIT OF HORMUZ", "Hormuz"]], hormuz="shut",
                   arrows=[{"pts": [[36, 33], [44, 33.5], [50, 34.5]], "cue": "launched", "col": "#3a78d8", "dur": 1.3}, {"pts": [[53, 31], [44, 31.5], [36, 31.5]], "cue": "fired", "col": "#e8392b", "dur": 1.3}],
                   chips=[["28 FEB 2026 · U.S. + ISRAEL STRIKE IRAN", "February"], ["SUPREME LEADER KHAMENEI KILLED", "killed"], ["~1/5 OF WORLD OIL PASSES HORMUZ", "fifth"]]),
    "c8_talks": dict(type="stage", bg="talks", balls=[["usa", .25, .74], ["irn", .75, .74]], props=["oil", "islamabad", "blockade", "ongoing"]),
    "c9_end": dict(type="stage", bg="dusk", balls=[["usa", .25, .74], ["irn", .75, .74]], props=["timeline"]),
    "c9_poll": dict(type="poll"),
}
