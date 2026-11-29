"""Full script for: TOP 10 STRONGEST MILITARIES 2026 (countryball style).
Rankings + PwrIndx: Global Firepower 2026. Unit counts rounded (GFP country data)."""

# country meta: code, display name, rank, pwrindx, accessory, voice, pitch semitones, speed
C = {
    "usa": dict(name="UNITED STATES", rank=1, pwr="0.0741", acc="shades", voice="am_puck", semi=3, sp=1.05),
    "rus": dict(name="RUSSIA", rank=2, pwr="0.0791", acc="ushanka", voice="am_onyx", semi=2, sp=0.88),
    "chn": dict(name="CHINA", rank=3, pwr="0.0919", acc=None, voice="am_liam", semi=3, sp=1.0),
    "ind": dict(name="INDIA", rank=4, pwr="0.1346", acc=None, voice="am_eric", semi=3, sp=1.02),
    "kor": dict(name="SOUTH KOREA", rank=5, pwr="0.1642", acc=None, voice="af_nova", semi=2, sp=1.05),
    "fra": dict(name="FRANCE", rank=6, pwr="0.1798", acc="beret", voice="am_adam", semi=3, sp=0.95),
    "jpn": dict(name="JAPAN", rank=7, pwr="0.1876", acc="headband", voice="af_sky", semi=2, sp=1.0),
    "gbr": dict(name="UNITED KINGDOM", rank=8, pwr="0.1881", acc="tophat", voice="bm_lewis", semi=2, sp=0.95),
    "tur": dict(name="TÜRKIYE", rank=9, pwr="0.1975", acc="fez", voice="am_michael", semi=3, sp=1.02),
    "ita": dict(name="ITALY", rank=10, pwr="0.2211", acc="chef", voice="am_santa", semi=3, sp=1.05),
    "pak": dict(name="PAKISTAN", rank=14, pwr="0.2626", acc="cap", voice="bm_daniel", semi=3, sp=1.0),
}

# stats shown on each country's card: (icon, label, value, bar fraction 0..1 relative to world max)
STATS = {
    "usa": [("troops", "ACTIVE TROOPS", "1.33 M", .65), ("jet", "AIRCRAFT", "13,000+", 1.0), ("tank", "TANKS", "~4,600", .68), ("carrier", "AIRCRAFT CARRIERS", "11", 1.0)],
    "rus": [("troops", "ACTIVE TROOPS", "1.32 M", .65), ("jet", "AIRCRAFT", "4,200+", .33), ("tank", "TANKS", "~5,700", .84), ("nuke", "NUCLEAR WARHEADS", "~5,500", 1.0)],
    "chn": [("troops", "ACTIVE TROOPS", "2.0 M", 1.0), ("jet", "AIRCRAFT", "~3,300", .26), ("tank", "TANKS", "~6,800", 1.0), ("ship", "NAVAL VESSELS", "~750", 1.0)],
    "ind": [("troops", "ACTIVE TROOPS", "1.45 M", .72), ("jet", "AIRCRAFT", "~2,200", .17), ("tank", "TANKS", "~4,200", .62), ("carrier", "AIRCRAFT CARRIERS", "2", .18)],
    "kor": [("troops", "ACTIVE TROOPS", "~500 K", .25), ("jet", "AIRCRAFT", "~1,600", .12), ("tank", "TANKS", "~2,200", .33), ("ship", "NAVAL VESSELS", "~150", .2)],
    "fra": [("troops", "ACTIVE TROOPS", "~200 K", .1), ("jet", "AIRCRAFT", "~975", .08), ("nuke", "NUCLEAR POWER", "YES", 1.0), ("carrier", "NUCLEAR CARRIER", "1", .1)],
    "jpn": [("troops", "ACTIVE TROOPS", "~247 K", .12), ("jet", "AIRCRAFT", "~1,450", .11), ("ship", "NAVAL VESSELS", "~155", .2), ("sub", "SUBMARINES", "~24", .35)],
    "gbr": [("troops", "ACTIVE TROOPS", "~185 K", .09), ("jet", "AIRCRAFT", "~630", .05), ("carrier", "AIRCRAFT CARRIERS", "2", .18), ("nuke", "NUCLEAR POWER", "YES", 1.0)],
    "tur": [("troops", "ACTIVE TROOPS", "~355 K", .18), ("jet", "AIRCRAFT", "~1,080", .08), ("tank", "TANKS", "~2,200", .33), ("drone", "DRONE POWER", "TOP TIER", .9)],
    "ita": [("troops", "ACTIVE TROOPS", "~165 K", .08), ("jet", "AIRCRAFT", "~730", .06), ("tank", "TANKS", "~200", .03), ("carrier", "AIRCRAFT CARRIERS", "2", .18)],
    "pak": [("troops", "ACTIVE TROOPS", "~650 K", .32), ("jet", "AIRCRAFT", "~1,400", .11), ("tank", "TANKS", "~2,600", .38), ("nuke", "NUCLEAR POWER", "YES", 1.0)],
}

# The script. Each line: (block, phase, speaker, text, extra)
#  block: hook/title/explain/<code>/top4/bonus/outro ; speaker: 'n' (narrator) or country code
#  phase guides the visuals: brawl, reveal, quip, stats, fact, banter, ...
L = []
def add(block, phase, spk, text, **kw):
    L.append(dict(block=block, phase=phase, spk=spk, text=text, **kw))

# ---------------- HOOK ----------------
add("hook", "brawl", "usa", "I am strongest military in the world!")
add("hook", "brawl", "rus", "Nyet. I have more tanks.")
add("hook", "brawl", "chn", "I have two million soldiers.")
add("hook", "brawl", "ind", "And I have... wait. Why I am only number four?")
add("hook", "stakes", "n", "One hundred and forty-five countries. More than sixty factors. One ranking.")
add("hook", "gap", "n", "And the gap between number one and number two? Just five thousandths of a point.")
add("hook", "tease", "n", "These are the ten strongest militaries on Earth in twenty twenty-six. And stay until the end, because there's a bonus country you won't want to miss.")
# ---------------- EXPLAIN ----------------
add("explain", "gauge", "n", "The ranking comes from the Global Firepower Index. Every country gets a Power Index score, and here's the twist: the lower the score, the stronger the military.")
add("explain", "factors", "n", "Troops, jets, tanks, ships, money, even oil and roads. It all counts. Let's begin.")

# ---------------- #10 ITALY ----------------
add("ita", "reveal", "n", "Number ten. Italy.")
add("ita", "quip", "ita", "Mamma mia! I made the top ten!")
add("ita", "stats", "n", "Italy scores a Power Index of zero point two two one. It has around one hundred and sixty-five thousand active troops, and something very few countries have: two aircraft carriers.")
add("ita", "fact", "n", "Its flagship, the Cavour, flies F-35 stealth jets right off the deck.", fact="CAVOUR CARRIER FLIES F-35B STEALTH JETS", icon="carrier")
add("ita", "why", "n", "Why only tenth? Italy's army is small next to the giants above it, but its navy and air force are among the best equipped in Europe.", pro="STRONG NAVY & AIR FORCE", con="SMALL ARMY")
add("ita", "banter", "tur", "Top ten, yes. But last place, Italy.", vs="tur")
add("ita", "banter", "ita", "Is fine. My pasta is still number one.", vs="tur", mood="happy")
# ---------------- #9 TURKIYE ----------------
add("tur", "reveal", "n", "Number nine. Türkiye, climbing to its highest rank ever.")
add("tur", "quip", "tur", "Ninth place! Best ever! Drones, so many drones!")
add("tur", "stats", "n", "With about three hundred and fifty-five thousand active troops, Türkiye has the second largest army in NATO, right after the United States.")
add("tur", "fact", "n", "And its homegrown drone industry has turned it into one of the world's top drone exporters.", fact="ONE OF THE WORLD'S TOP DRONE EXPORTERS", icon="drone")
add("tur", "why", "n", "What holds it back? A much smaller budget than the big powers. But with its own drones, warships and tanks, it's catching up fast.", pro="HUGE ARMY + DRONES", con="SMALLER BUDGET")
add("tur", "banter", "ita", "How you climb so fast?", vs="ita")
add("tur", "banter", "tur", "Bayraktar, my friend. Bayraktar.", vs="ita", mood="smug")
# ---------------- #8 UK ----------------
add("gbr", "reveal", "n", "Number eight. The United Kingdom, which actually dropped two places this year.")
add("gbr", "quip", "gbr", "Dropped? Preposterous. I shall have a cup of tea about this.", mood="sad")
add("gbr", "stats", "n", "But don't count Britain out. It runs two giant aircraft carriers, the Queen Elizabeth and the Prince of Wales, plus nuclear-armed submarines that patrol the oceans every single day.")
add("gbr", "fact", "n", "Britain has kept at least one nuclear-armed submarine at sea, nonstop, since nineteen sixty-nine.", fact="NUCLEAR SUB AT SEA NONSTOP SINCE 1969", icon="sub")
add("gbr", "why", "n", "So why the drop? The British Army is now the smallest it has been in over two hundred years, while other countries keep growing.", pro="GLOBAL NAVY & NUKES", con="SHRINKING ARMY")
add("gbr", "banter", "fra", "Hon hon. You are behind me now, Britain.", vs="fra", mood="smug")
add("gbr", "banter", "gbr", "Only for now, France. Only for now.", vs="fra", mood="angry")
# ---------------- #7 JAPAN ----------------
add("jpn", "reveal", "n", "Number seven. Japan, beating Britain by just half a thousandth of a point.")
add("jpn", "quip", "jpn", "So close. Very polite victory.", mood="happy")
add("jpn", "stats", "n", "Japan's Self-Defense Forces have about two hundred and fifty thousand personnel, one of the most advanced navies in Asia, and a fast-growing defense budget.")
add("jpn", "fact", "n", "Its Izumo-class warships are being converted into aircraft carriers for F-35 stealth fighters.", fact="IZUMO-CLASS SHIPS BECOMING F-35 CARRIERS", icon="carrier")
add("jpn", "why", "n", "Japan's constitution limits its forces to self-defense. But that is changing, with record budgets and new long-range missiles.", pro="HIGH-TECH NAVY", con="DEFENSE-ONLY RULES")
add("jpn", "banter", "kor", "Nice score, Japan.", vs="kor")
add("jpn", "banter", "jpn", "Arigato. But you are higher.", vs="kor", mood="sad")
# ---------------- #6 FRANCE ----------------
add("fra", "reveal", "n", "Number six. France, the strongest military in the European Union.")
add("fra", "quip", "fra", "Of course. I am only one in the E.U. with nuclear weapons.", mood="smug")
add("fra", "stats", "n", "France has its own nuclear deterrent, Rafale fighter jets, and troops deployed around the world.")
add("fra", "fact", "n", "Its carrier, the Charles de Gaulle, is the only nuclear-powered aircraft carrier outside the United States.", fact="ONLY NUCLEAR CARRIER OUTSIDE THE USA", icon="carrier")
add("fra", "why", "n", "What makes France special is independence. It builds its own jets, tanks, submarines, and nuclear weapons.", pro="BUILDS ITS OWN WEAPONS", con="SMALLER ARMY")
add("fra", "banter", "gbr", "Show-off.", vs="gbr", mood="angry")
add("fra", "banter", "fra", "Is not showing off. Is called... elegance.", vs="gbr", mood="smug")
# ---------------- #5 SOUTH KOREA ----------------
add("kor", "reveal", "n", "Number five. South Korea. A small country with an enormous army.")
add("kor", "quip", "kor", "I must always be ready. My neighbor is... complicated.")
add("kor", "stats", "n", "South Korea keeps around half a million active troops and more than two thousand tanks, and it builds most of its own weapons.")
add("kor", "fact", "n", "Its K2 tanks and K9 howitzers are now being bought by armies across the world.", fact="K2 TANKS & K9 HOWITZERS SOLD WORLDWIDE", icon="tank")
add("kor", "why", "n", "Why so strong? Military service is mandatory for men, so millions of trained reservists are ready at any moment.", pro="CONSCRIPTION & RESERVES", con="NO NUCLEAR WEAPONS")
add("kor", "banter", "jpn", "Very impressive.", vs="jpn")
add("kor", "banter", "kor", "Thank you. Also I have K-pop. Is soft power.", vs="jpn", mood="happy")
# ---------------- TOP 4 TEASE ----------------
add("top4", "tease", "n", "Now, the top four. These are the true giants, and from here on, the gaps get very, very small.")
# ---------------- #4 INDIA ----------------
add("ind", "reveal", "n", "Number four. India.")
add("ind", "quip", "ind", "Only four? I have one of the biggest armies on the planet!", mood="angry")
add("ind", "stats", "n", "And that's true. India has about one point four five million active troops, one of the largest air forces on Earth, and a full nuclear triad: by land, air and sea.")
add("ind", "fact", "n", "It operates two aircraft carriers, including the Vikrant, the first one ever built in India.", fact="INS VIKRANT: INDIA'S FIRST HOME-BUILT CARRIER", icon="carrier")
add("ind", "why", "n", "So what keeps India out of the top three? Much of its equipment is still imported or aging. But it is modernizing fast.", pro="HUGE MANPOWER", con="AGING, IMPORTED GEAR")
add("ind", "banter", "chn", "Close. But not enough.", vs="chn", mood="smug")
add("ind", "banter", "ind", "Just wait and see.", vs="chn", mood="angry")
# ---------------- #3 CHINA ----------------
add("chn", "reveal", "n", "Number three. China.")
add("chn", "quip", "chn", "Only third? But I have the most soldiers in the world!", mood="angry")
add("chn", "stats", "n", "China has the largest active army on Earth, more than two million troops, and the biggest navy in the world by number of ships.")
add("chn", "fact", "n", "It now has three aircraft carriers, and it is building warships faster than any other country.", fact="BUILDING WARSHIPS FASTER THAN ANYONE", icon="ship")
add("chn", "why", "n", "Its one big gap? Combat experience. China has not fought a major war since nineteen seventy-nine.", pro="LARGEST ARMY & NAVY", con="NO RECENT COMBAT")
add("chn", "banter", "rus", "Big army, comrade.", vs="rus")
add("chn", "banter", "chn", "And still growing.", vs="rus", mood="smug")
# ---------------- #2 RUSSIA ----------------
add("rus", "reveal", "n", "Number two. Russia.")
add("rus", "quip", "rus", "Is me. I have more tanks than you have hamburgers.", mood="smug")
add("rus", "stats", "n", "Russia has one of the largest tank fleets in the world, more than four thousand military aircraft, and the largest nuclear arsenal on the planet.")
add("rus", "fact", "n", "Even after years of war in Ukraine, it still holds on to second place.", fact="STILL #2 AFTER YEARS OF WAR", icon="nuke")
add("rus", "why", "n", "Its biggest strengths: massive reserves, huge land forces, and the most nuclear warheads on Earth. Its weakness: heavy losses from the war.", pro="NUKES & TANK ARMIES", con="HEAVY WAR LOSSES")
add("rus", "banter", "usa", "Bro, I have eleven aircraft carriers. Eleven!", vs="usa")
add("rus", "banter", "rus", "Hmm. Is good number. But winter is also good number.", vs="usa", mood="smug")
# ---------------- #1 USA ----------------
add("usa", "reveal", "n", "And number one... the United States of America.")
add("usa", "quip", "usa", "Freedom has a very big budget.")
add("usa", "stats", "n", "The U.S. spends nearly a trillion dollars a year on defense, more than any other country by far. It has over thirteen thousand military aircraft and bases on almost every continent.")
add("usa", "fact", "n", "And it has eleven nuclear-powered aircraft carriers. No other country has more than three.", fact="11 CARRIERS. NO ONE ELSE HAS MORE THAN 3", icon="carrier")
add("usa", "why", "n", "But what really makes it number one isn't size. It's reach. Carriers, satellites, and the power to send forces anywhere on Earth within days.", pro="GLOBAL REACH", con="VERY EXPENSIVE")
add("usa", "gap", "n", "But remember that gap? Russia is behind by only five thousandths of a point.")
add("usa", "banter", "rus", "Next year, Amerika.", vs="rus", mood="angry")
add("usa", "banter", "usa", "Sure, buddy.", vs="rus")
# ---------------- BONUS PAKISTAN ----------------
add("pak", "reveal", "n", "And now, our bonus country. Pakistan, at number fourteen.")
add("pak", "quip", "pak", "Fourteen for now. But I am coming back, inshallah!", mood="happy")
add("pak", "stats", "n", "Pakistan fields more than six hundred thousand active troops, one of the largest armies in the world, along with nuclear weapons and around two thousand six hundred tanks.")
add("pak", "fact", "n", "Its air force flies the JF-17 Thunder, a fighter jet it builds together with China.", fact="BUILDS JF-17 THUNDER JETS WITH CHINA", icon="jet")
add("pak", "why", "n", "Its strength is a battle-hardened army and nuclear deterrence. Its challenge: a small budget compared to its rivals.", pro="BATTLE-READY + NUKES", con="SMALL BUDGET")
# ---------------- OUTRO ----------------
add("outro", "podium", "n", "So that's the top ten strongest militaries of twenty twenty-six. Is your country on the list? Tell us in the comments.")
add("outro", "cta", "n", "And subscribe for more countryball battles.")
add("outro", "cta2", "usa", "Subscribe!", mood="happy")
add("outro", "cta2", "rus", "Subscribe, comrade!", mood="happy")

ORDER = ["ita", "tur", "gbr", "jpn", "fra", "kor", "ind", "chn", "rus", "usa"]
