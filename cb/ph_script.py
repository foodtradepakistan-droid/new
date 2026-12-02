"""THE PHILIPPINES: full history in countryballs (Spain, USA, Japan, People Power, the flag, facts)."""

C = {
    "phl": dict(name="PHILIPPINES", acc=None, voice="am_eric", semi=2, sp=1.02),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.06),
    "esp": dict(name="SPAIN", acc="crown", voice="am_onyx", semi=1, sp=0.97),
    "brg": dict(name="LAPULAPU", acc="putong", voice="am_michael", semi=0, sp=0.98),
    "jpn": dict(name="JAPAN", acc=None, voice="am_echo", semi=2, sp=1.0),
}
L = []
def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------------- HOOK ----------------
add("c0_hook", "usa", "Philippines... why do you have Spanish names, speak English, AND love basketball?", pre=0.05, mood="smug", sp=1.12)
add("c0_hook", "phl", "Bro... that's three empires' worth of history.", pre=0.1, mood="smug", sp=1.08)
add("c0_tease", "n", "Seven thousand islands. A sailor who tried to conquer them, and was killed on a beach. Three hundred years of Spain. A war with America. And a revolution with no guns, that brought down a dictator.", pre=0.15, sp=1.1)
add("c0_title", "n", "This is the story of the Philippines.", pre=0.8, sp=1.05)
# ---------------- 1. BEFORE SPAIN ----------------
add("c1_card", "n", "Chapter one. The islands before empires.", pre=0.6)
add("c1_isles", "n", "The Philippines is made of more than seven thousand six hundred islands, grouped into three big regions: Luzon, the Visayas, and Mindanao.", pre=0.5)
add("c1_isles", "n", "Thousands of years ago, seafaring Austronesian peoples sailed here, and settled the islands.")
add("c1_life", "n", "They lived in communities called barangays, led by chiefs called datus. Some grew into powerful kingdoms, like Tondo, Cebu, and the Sultanates of Sulu and Maguindanao.", pre=0.5)
add("c1_life", "n", "They traded with China, Japan, and the rest of Southeast Asia, and wrote in their own script: baybayin.")
add("c1_life", "brg", "We had gold, trade, and writing. Long before any empire showed up.", mood="smug")
add("c1_life", "n", "In fact, the oldest known document from the islands, the Laguna Copperplate, dates back to the year nine hundred.")
# ---------------- 2. MAGELLAN ----------------
add("c2_card", "n", "Chapter two. Magellan meets Lapulapu.", pre=0.6)
add("c2_route", "n", "In fifteen twenty-one, the explorer Ferdinand Magellan, sailing for Spain, crossed the Pacific, and reached the islands.", pre=0.5)
add("c2_route", "esp", "New islands! They belong to Spain now.", mood="smug")
add("c2_route", "n", "He held the first Catholic mass in the islands, and convinced the ruler of Cebu to accept Christianity.")
add("c2_battle", "n", "But on the island of Mactan, one chief refused: Lapulapu.", pre=0.5)
add("c2_battle", "brg", "Bow to you? No.", mood="angry")
add("c2_battle", "n", "On April twenty-seventh, fifteen twenty-one, Magellan attacked Mactan. Lapulapu's warriors fought back, and Magellan was killed on the beach.")
add("c2_battle", "esp", "Well. That did not go as planned.", mood="sad")
add("c2_battle", "n", "Today, Lapulapu is remembered as the first Filipino hero to resist foreign rule.")
# ---------------- 3. SPAIN ----------------
add("c3_card", "n", "Chapter three. Three centuries of Spain.", pre=0.6)
add("c3_colony", "n", "Spain came back. In fifteen sixty-five, Miguel López de Legazpi arrived, and in fifteen seventy-one, he made Manila the capital.", pre=0.5)
add("c3_colony", "n", "The islands were named after the Spanish King Philip the Second: Las Islas Filipinas. The Philippines.")
add("c3_colony", "esp", "You're welcome for the name.", mood="smug")
add("c3_galleon", "n", "For two hundred and fifty years, giant Manila galleons crossed the Pacific to Acapulco, in Mexico, carrying Chinese silk and porcelain, and returning with silver.", pre=0.5)
add("c3_galleon", "n", "It was one of the first global trade routes in history.")
add("c3_faith", "n", "Spain ruled for three hundred and thirty-three years. It left behind churches, Spanish surnames, thousands of Spanish words, and the Catholic faith, which nearly eight in ten Filipinos follow today.", pre=0.5)
add("c3_faith", "n", "But it also brought forced labour, heavy taxes, and power held by Spanish friars. Over the centuries, there were many revolts.")
# ---------------- 4. REVOLUTION ----------------
add("c4_card", "n", "Chapter four. The revolution.", pre=0.6)
add("c4_rizal", "n", "In the late eighteen hundreds, a young doctor and writer named José Rizal wrote two novels exposing the abuses of Spanish rule.", pre=0.5)
add("c4_rizal", "n", "Spain arrested him, and on December thirtieth, eighteen ninety-six, he was executed in Manila. He became the national hero.")
add("c4_rizal", "n", "Meanwhile, Andrés Bonifacio had founded a secret society called the Katipunan, and in eighteen ninety-six, the revolution began.")
add("c4_kawit", "n", "On June twelfth, eighteen ninety-eight, General Emilio Aguinaldo declared independence in Kawit, Cavite, and the Philippine flag was officially raised.", pre=0.5)
add("c4_kawit", "phl", "Finally! We are free!", mood="happy")
add("c4_kawit", "n", "In eighteen ninety-nine, the First Philippine Republic was founded, one of the first constitutional republics in Asia.")
# ---------------- 5. AMERICA ----------------
add("c5_card", "n", "Chapter five. A new empire.", pre=0.6)
add("c5_sale", "n", "But there was a twist. Spain had just lost a war to the United States. And in the Treaty of Paris, it handed the Philippines to America for twenty million dollars.", pre=0.5)
add("c5_sale", "esp", "Twenty million. Sold!", mood="smug")
add("c5_sale", "phl", "Excuse me?! We just declared independence!", mood="angry")
add("c5_war", "n", "The result was the Philippine American War, from eighteen ninety-nine. Around twenty thousand Filipino soldiers were killed, and at least two hundred thousand civilians died, mostly from famine and disease.", pre=0.5)
add("c5_war", "n", "America won, and ruled for nearly fifty years.")
add("c5_us", "n", "America built public schools, and sent teachers known as the Thomasites. That's why English became one of the country's official languages.", pre=0.5)
add("c5_us", "usa", "And I taught you basketball!", mood="happy")
add("c5_us", "n", "In nineteen thirty-five, the Philippines became a Commonwealth, with a promise of independence in ten years. But then, war came.")
# ---------------- 6. WW2 ----------------
add("c6_card", "n", "Chapter six. World War Two.", pre=0.6)
add("c6_invade", "n", "In December nineteen forty-one, just hours after Pearl Harbor, Japan invaded the Philippines.", pre=0.5)
add("c6_invade", "n", "Filipino and American troops held out in Bataan for months. When they surrendered, tens of thousands of prisoners were forced on the brutal Bataan Death March.")
add("c6_invade", "n", "General Douglas MacArthur escaped to Australia, and promised: I shall return.")
add("c6_return", "n", "And in October nineteen forty-four, he did, landing on Leyte, alongside Filipino guerrillas who had fought the whole war.", pre=0.5)
add("c6_return", "n", "But the Battle of Manila in nineteen forty-five killed around one hundred thousand civilians. Manila became one of the most destroyed cities of the war.")
add("c6_free", "n", "Finally, on July fourth, nineteen forty-six, the Philippines became fully independent.", pre=0.5)
add("c6_free", "phl", "This time, for real!", mood="happy")
add("c6_free", "n", "Later, Independence Day was moved to June twelfth, to honour the revolution of eighteen ninety-eight.")
# ---------------- 7. PEOPLE POWER ----------------
add("c7_card", "n", "Chapter seven. People Power.", pre=0.6)
add("c7_marcos", "n", "In nineteen sixty-five, Ferdinand Marcos was elected president. In nineteen seventy-two, he declared martial law.", pre=0.5)
add("c7_marcos", "n", "For years, critics were jailed, the press was silenced, and billions of dollars went missing.")
add("c7_marcos", "n", "In nineteen eighty-three, opposition leader Ninoy Aquino returned from exile, and was shot dead at Manila's airport. The nation was furious.")
add("c7_edsa", "n", "In February nineteen eighty-six, after a disputed election, huge crowds, up to two million people, filled the EDSA highway in Manila.", pre=0.5)
add("c7_edsa", "n", "They faced tanks with flowers, rosaries, and prayers. After four days, Marcos fled the country, and the dictatorship fell, almost without bloodshed.")
add("c7_edsa", "phl", "No guns. Just people.", mood="happy")
add("c7_edsa", "n", "Corazon Aquino, Ninoy's widow, became the first female president of the Philippines. People Power inspired peaceful protests around the world.")
# ---------------- 8. THE FLAG ----------------
add("c8_card", "n", "Chapter eight. The flag explained.", pre=0.6)
add("c8_flag", "n", "The Philippine flag tells this whole story.", pre=0.5)
add("c8_flag", "n", "The white triangle stands for equality and brotherhood.")
add("c8_flag", "n", "The sun's eight rays are for the first eight provinces that rose up against Spain.")
add("c8_flag", "n", "The three stars are Luzon, the Visayas, and Mindanao.")
add("c8_flag", "n", "Blue stands for peace, truth, and justice. And red, for patriotism and valour.")
add("c8_war", "n", "And here's something almost no other flag does. In times of war, the Philippine flag is flown upside down, with the red on top.", pre=0.5)
add("c8_war", "usa", "Wait. You can flip your flag?!", mood="smug")
add("c8_war", "phl", "Peace mode, war mode. Pretty cool, right?", mood="smug")
# ---------------- 9. MODERN + FACTS ----------------
add("c9_card", "n", "Chapter nine. The Philippines today, and ten amazing facts.", pre=0.6)
add("c9_today", "n", "Today, the Philippines has more than one hundred and ten million people, and one of Asia's fastest growing economies.", pre=0.5)
add("c9_today", "n", "Around ten million Filipinos live and work abroad, as nurses, seafarers, engineers, and more. Every year, they send home over thirty billion dollars.")
add("c9_facts", "n", "It has more than seven thousand six hundred islands.", pre=0.5, fact=1)
add("c9_facts", "n", "The Christmas season starts in September, making it one of the longest in the world.", fact=2)
add("c9_facts", "n", "The jeepney, its famous colourful bus, began with leftover American army jeeps after World War Two.", fact=3)
add("c9_facts", "n", "It's home to the tarsier, one of the smallest primates on Earth.", fact=4)
add("c9_facts", "n", "The Chocolate Hills of Bohol are more than twelve hundred hills, that turn brown in the dry season.", fact=5)
add("c9_facts", "n", "Filipinos speak more than one hundred and seventy languages.", fact=6)
add("c9_facts", "n", "The yo-yo craze in America was started in the nineteen twenties by a Filipino immigrant, Pedro Flores.", fact=7)
add("c9_facts", "n", "Basketball is by far the most popular sport.", fact=8)
add("c9_facts", "n", "The Philippine eagle is one of the largest and rarest eagles in the world.", fact=9)
add("c9_facts", "n", "And the Mayon Volcano is famous for having one of the most perfect cone shapes on Earth.", fact=10)
# ---------------- OUTRO ----------------
add("c10_end", "n", "Lapulapu. Rizal. People Power. The Philippines has been conquered, sold, and invaded, and every time, it fought its way back to freedom.", pre=0.8)
add("c10_end", "phl", "Mabuhay! Long live the Philippines!", mood="happy")
add("c10_poll", "n", "So, which star are you from? Luzon, the Visayas, or Mindanao? Tell us in the comments. And subscribe for more countryball history.", pre=0.5)

# ---------- map / visuals ----------
CAP = {"phl": [122.0, 12.5], "esp": [-3.7, 40.4], "usa": [-98, 39], "jpn": [139.7, 35.7], "brg": [123.98, 10.3]}
ROUTE = [[-6.3, 36.8], [-20, 25], [-35, -5], [-45, -25], [-60, -45], [-69, -52.5], [-80, -45], [-100, -30], [-130, -10], [-160, 5], [-180, 12], [-215, 13.4], [-234.4, 10.1]]
GALLEON = [[120.97, 14.6], [125, 15], [140, 30], [180, 38], [220, 35], [245, 22], [260.1, 16.85]]
SHOTS = {
    "c0_hook": dict(type="hook"),
    "c0_tease": dict(type="tease", items=[["7,000+ ISLANDS", "Seven"], ["MAGELLAN · KILLED", "killed"], ["333 YEARS OF SPAIN", "Spain"], ["WAR WITH AMERICA", "America"], ["PEOPLE POWER", "revolution"]]),
    "c0_title": dict(type="title"),
    "c1_card": dict(type="chapter", n=1, name="THE ISLANDS BEFORE EMPIRES", year="BEFORE 1521"),
    "c1_isles": dict(type="map", label="7,641 ISLANDS", regions=True, cam=[[0, 122, 12, 3.2], ["Luzon", 121.5, 16, 5.0], ["Visayas", 123.5, 11, 5.2], ["Mindanao", 125, 7.6, 5.0], ["Thousands", 122, 8, 1.2]], camV=[[0, 122, 12, 2.0], ["Luzon", 121.5, 16, 3.3], ["Visayas", 123.5, 11, 3.4], ["Mindanao", 125, 7.6, 3.3], ["Thousands", 121, 8, 0.75]],
                     arrows=[{"pts": [[121, 23.5], [121.5, 19.5], [121.4, 17]], "cue": "Austronesian", "col": "#FFC83D", "dur": 1.3}, {"pts": [[113, 2], [117, 6], [119.5, 9]], "cue": "sailed", "col": "#FFC83D", "dur": 1.2}],
                     labels=[[121.2, 16.5, "LUZON", "Luzon"], [123.5, 10.8, "VISAYAS", "Visayas"], [125.2, 7.5, "MINDANAO", "Mindanao"]]),
    "c1_life": dict(type="stage", bg="village", balls=[["brg", .5, .74]], props=["trade", "baybayin", "copper"]),
    "c2_card": dict(type="chapter", n=2, name="MAGELLAN MEETS LAPULAPU", year="1521"),
    "c2_route": dict(type="map", label="1519–1521", route="explorer", cam=[[0, -10, 38, 1.6], ["Pacific", -120, -5, 0.33], ["reached", -235.5, 11, 3.0]], camV=[[0, -10, 38, 1.0], ["Pacific", -120, -5, 0.2], ["reached", -236, 11, 2.0]],
                     pins=[[-236.1, 10.3, "CEBU", "Cebu"], [-235.0, 9.93, "LIMASAWA · 1st MASS", "mass"]], balls=[["esp", [-232.5, 13.2], "New"]], chips=[["MAGELLAN'S FLEET · 5 SHIPS", "Magellan"]]),
    "c2_battle": dict(type="battle"),
    "c3_card": dict(type="chapter", n=3, name="THREE CENTURIES OF SPAIN", year="1565–1898"),
    "c3_colony": dict(type="stage", bg="intramuros", balls=[["esp", .3, .74], ["phl", .74, .74, "Philip"]], props=["date1571", "filipinas"]),
    "c3_galleon": dict(type="map", label="1565–1815", galleon="galleons", cam=[[0, 121, 14.5, 3.0], ["Pacific", 190, 20, 0.3], ["silver", 250, 18, 1.4], ["first", 190, 22, 0.28]], camV=[[0, 121, 14.5, 2.0], ["Pacific", 190, 20, 0.17], ["silver", 252, 18, 0.9], ["first", 190, 22, 0.16]],
                       pins=[[120.97, 14.6, "MANILA", "Manila"], [260.1, 16.85, "ACAPULCO", "Acapulco"]], chips=[["SILK & PORCELAIN → · ← SILVER", "silk"], ["ONE OF THE FIRST GLOBAL TRADE ROUTES", "first"]]),
    "c3_faith": dict(type="stage", bg="church", balls=[["phl", .5, .74]], props=["years333", "legacy"]),
    "c4_card": dict(type="chapter", n=4, name="THE REVOLUTION", year="1896–1899"),
    "c4_rizal": dict(type="rizal"),
    "c4_kawit": dict(type="stage", bg="kawit", balls=[["phl", .5, .74]], props=["flagraise", "date1898", "republic"]),
    "c5_card": dict(type="chapter", n=5, name="A NEW EMPIRE", year="1898–1946"),
    "c5_sale": dict(type="stage", bg="paris", balls=[["esp", .2, .74], ["usa", .5, .74, "America"], ["phl", .8, .74, "Excuse"]], props=["price"]),
    "c5_war": dict(type="stage", bg="jungle", balls=[["phl", .3, .74], ["usa", .72, .74]], props=["warstats"], film=True),
    "c5_us": dict(type="stage", bg="school", balls=[["usa", .28, .74], ["phl", .72, .74]], props=["english", "commonwealth", "hoop"]),
    "c6_card": dict(type="chapter", n=6, name="WORLD WAR TWO", year="1941–1946", film=True),
    "c6_invade": dict(type="map", label="DECEMBER 1941", film=True, cam=[[0, 135, 25, 1.0], ["invaded", 121, 15, 3.3], ["Bataan", 120.5, 14.6, 8.5], ["MacArthur", 135, 0, 0.7]], camV=[[0, 132, 22, 0.65], ["invaded", 121, 15, 2.2], ["Bataan", 120.5, 14.6, 5.5], ["MacArthur", 133, 0, 0.45]],
                      arrows=[{"pts": [[139, 34], [132, 27], [124, 20], [120.9, 16.5]], "cue": "invaded", "col": "#e8392b", "dur": 1.5}, {"pts": [[120.6, 14.6], [128, 5], [138, -10], [146, -20]], "cue": "escaped", "col": "#3a78d8", "dur": 1.8}],
                      pins=[[120.5, 14.6, "BATAAN", "Bataan"]], chips=[["BATAAN DEATH MARCH · APRIL 1942", "Death"]], balls=[["jpn", [130, 25], "invaded"], ["usa", [121.5, 14.0], "Filipino"]]),
    "c6_return": dict(type="stage", bg="ruins", balls=[["usa", .3, .74], ["phl", .7, .74]], props=["leyte", "manila45"], film=True),
    "c6_free": dict(type="stage", bg="celebrate", balls=[["phl", .5, .74]], props=["date1946", "june12"]),
    "c7_card": dict(type="chapter", n=7, name="PEOPLE POWER", year="1965–1986"),
    "c7_marcos": dict(type="stage", bg="martial", balls=[["phl", .5, .74]], props=["martial", "ninoy"], film=True),
    "c7_edsa": dict(type="edsa"),
    "c8_card": dict(type="chapter", n=8, name="THE FLAG EXPLAINED", year="SUN · STARS · COLOURS"),
    "c8_flag": dict(type="flagbuild", cues=["triangle", "eight", "three", "Blue"]),
    "c8_war": dict(type="flagflip"),
    "c9_card": dict(type="chapter", n=9, name="THE PHILIPPINES TODAY", year="+ 10 AMAZING FACTS"),
    "c9_today": dict(type="stage", bg="skyline", balls=[["phl", .5, .74]], props=["pop", "ofw"]),
    "c9_facts": dict(type="facts"),
    "c10_end": dict(type="stage", bg="sunset", balls=[["phl", .5, .74]], props=["flagwave", "heroes"]),
    "c10_poll": dict(type="poll"),
}
FACTS = {1: ["🏝️", "7,641", "ISLANDS"], 2: ["🎄", "CHRISTMAS", "STARTS IN SEPTEMBER"], 3: ["🚙", "JEEPNEYS", "BORN FROM US ARMY JEEPS"], 4: ["🐒", "THE TARSIER", "ONE OF THE TINIEST PRIMATES"], 5: ["🍫", "1,200+", "CHOCOLATE HILLS"],
         6: ["🗣️", "170+", "LANGUAGES"], 7: ["🪀", "THE YO-YO", "CRAZE: PEDRO FLORES, 1920s"], 8: ["🏀", "BASKETBALL", "THE #1 SPORT"], 9: ["🦅", "PHILIPPINE EAGLE", "ONE OF THE BIGGEST EAGLES"], 10: ["🌋", "MAYON", "THE 'PERFECT CONE' VOLCANO"]}
