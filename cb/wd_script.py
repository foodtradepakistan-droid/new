"""WHAT IF USA DIED? Every country reacts (countryballs comedy, grounded in real facts)."""

C = {
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.06),
    "can": dict(name="CANADA", acc=None, voice="am_liam", semi=3, sp=1.04),
    "mex": dict(name="MEXICO", acc="sombrero", voice="am_santa", semi=2, sp=1.04),
    "chn": dict(name="CHINA", acc=None, voice="am_adam", semi=1, sp=1.0),
    "rus": dict(name="RUSSIA", acc="ushanka", voice="bm_george", semi=-1, sp=0.96),
    "gbr": dict(name="UK", acc="tophat", voice="bm_lewis", semi=2, sp=0.97),
    "fra": dict(name="FRANCE", acc="beret", voice="bm_fable", semi=2, sp=1.0),
    "deu": dict(name="GERMANY", acc=None, voice="am_onyx", semi=0, sp=0.98),
    "jpn": dict(name="JAPAN", acc=None, voice="am_echo", semi=2, sp=1.0),
    "kor": dict(name="SOUTH KOREA", acc=None, voice="am_liam", semi=5, sp=1.06),
    "phl": dict(name="PHILIPPINES", acc=None, voice="am_eric", semi=2, sp=1.04),
    "ind": dict(name="INDIA", acc=None, voice="am_michael", semi=3, sp=1.04),
    "isr": dict(name="ISRAEL", acc=None, voice="am_michael", semi=1, sp=1.0),
    "aus": dict(name="AUSTRALIA", acc="bushhat", voice="bm_daniel", semi=2, sp=1.04),
    "cub": dict(name="CUBA", acc=None, voice="am_adam", semi=3, sp=1.02),
}
L = []
def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------------- HOOK ----------------
add("c0_hook", "usa", "Ugh... I don't feel so good.", pre=0.05, mood="sad", sp=1.05)
add("c0_hook", "usa", "Tell my stock market... I love it.", pre=0.2, mood="closed", sp=1.0)
add("c0_news", "n", "Breaking news. The United States of America... has died.", pre=0.6, sp=1.0)
add("c0_news", "n", "The biggest economy on Earth. The strongest military. The home of Hollywood, and the internet's biggest apps. Gone. So how would every other country react?", pre=0.3, sp=1.08)
add("c0_title", "n", "What if the USA died? Every country reacts.", pre=0.6, sp=1.05)

# ---------------- 1 CANADA ----------------
add("c1_r", "can", "No... not my neighbour!", pre=0.6, mood="sad")
add("c1_r", "n", "Canada would be hit first. About three quarters of everything Canada sells abroad goes to the United States.", pre=0.3)
add("c1_r", "can", "Who do I sell my maple syrup to now? Who do I say sorry to?", mood="sad")
add("c1_r", "n", "They also share the longest border between two countries in the world.")
# ---------------- 2 MEXICO ----------------
add("c2_r", "mex", "Ay, no! Amigo!", pre=0.6, mood="sad")
add("c2_r", "n", "Mexico is just as connected. The U.S. buys around eighty percent of Mexico's exports.", pre=0.3)
add("c2_r", "n", "And Mexicans working in the U.S. send home over sixty billion dollars a year.")
add("c2_r", "mex", "Who is going to buy all my avocados?", mood="sad")
# ---------------- 3 CHINA ----------------
add("c3_r", "chn", "Finally! I am number one!", pre=0.6, mood="smug")
add("c3_r", "n", "China would become the world's biggest economy overnight. But there's a problem.", pre=0.3)
add("c3_r", "n", "America is one of the biggest buyers of Chinese goods. Phones, toys, clothes, electronics.")
add("c3_r", "chn", "Wait... who is going to buy all my stuff?", mood="sad")
# ---------------- 4 RUSSIA ----------------
add("c4_r", "rus", "Ha! Party in Moscow!", pre=0.6, mood="happy")
add("c4_r", "n", "Russia and America were rivals for most of the last century, through the whole Cold War.", pre=0.3)
add("c4_r", "rus", "But... who will I make spy movies about now?", mood="sad")
# ---------------- 5 UK ----------------
add("c5_r", "gbr", "Oh dear. My favourite former colony.", pre=0.6, mood="sad")
add("c5_r", "n", "Britain and America call their friendship the special relationship. They have fought side by side in both world wars.", pre=0.3)
add("c5_r", "gbr", "He spelled colour wrong for two hundred years, but he was family.", mood="sad")
# ---------------- 6 FRANCE ----------------
add("c6_r", "fra", "Hon hon... very sad. Can I have my statue back?", pre=0.6, mood="smug")
add("c6_r", "n", "France helped America win its independence. And in eighteen eighty-six, it gave the U.S. the Statue of Liberty.", pre=0.3)
add("c6_r", "fra", "Technically, it is still a gift. So, I am taking it.", mood="smug")
# ---------------- 7 NATO / GERMANY ----------------
add("c7_r", "deu", "Wait. Who is paying for NATO now?", pre=0.6, mood="angry")
add("c7_r", "n", "Europe would feel it fast. The U.S. makes up around two thirds of all defence spending by NATO countries.", pre=0.3)
add("c7_r", "deu", "Everybody, check your budgets. Now.", mood="angry")
# ---------------- AD BREAK (Sparkwit) ----------------
add("c7ad_ad", "n", "Quick break! Think you know the world better than these countryballs? Then try Sparkwit, Trivia Quiz Game.", pre=0.8, sp=1.05)
add("c7ad_ad", "can", "Which country has the longest border with the U.S.? Easy. Me!", mood="smug")
add("c7ad_ad", "n", "Test your knowledge with trivia quizzes, and challenge yourself. Download Sparkwit on Google Play. The link is in the description.", sp=1.05)
# ---------------- 8 JAPAN + KOREA ----------------
add("c8_r", "jpn", "This is... very bad.", pre=0.6, mood="sad")
add("c8_r", "n", "Japan hosts over fifty thousand American troops. South Korea hosts around twenty-eight thousand. Both rely on America for protection.", pre=0.3)
add("c8_r", "kor", "Who will protect us from our neighbours?", mood="sad")
add("c8_r", "jpn", "I will need a much bigger army.", mood="angry")
# ---------------- 9 PHILIPPINES ----------------
add("c9_r", "phl", "Kuya! No!", pre=0.6, mood="sad")
add("c9_r", "n", "The Philippines has a defence treaty with America from nineteen fifty-one, and over four million Filipinos live in the U.S.", pre=0.3)
add("c9_r", "phl", "And who will make the NBA now?", mood="sad")
# ---------------- 10 INDIA ----------------
add("c10_r", "ind", "Oh no. My whole family works in Silicon Valley!", pre=0.6, mood="sad")
add("c10_r", "n", "Indians receive most of America's H-1B work visas for skilled workers. And many of America's biggest tech companies are run by Indian-born bosses.", pre=0.3)
add("c10_r", "ind", "Who will be CEO of everything now? Oh wait. Still us.", mood="smug")
# ---------------- 11 ISRAEL ----------------
add("c11_r", "isr", "This is a disaster.", pre=0.6, mood="sad")
add("c11_r", "n", "Since World War Two, Israel has received more U.S. foreign aid than any other country.", pre=0.3)
# ---------------- 12 AUSTRALIA ----------------
add("c12_r", "aus", "Mate. Who's gonna give me my nuclear submarines?", pre=0.6, mood="sad")
add("c12_r", "n", "In twenty twenty-one, Australia, the UK and the U.S. signed the AUKUS deal, to help Australia get nuclear-powered submarines.", pre=0.3)
add("c12_r", "aus", "Guess I'm paddling.", mood="sad")
# ---------------- 13 CUBA ----------------
add("c13_r", "cub", "Wait... does this mean the embargo is over?", pre=0.6, mood="happy")
add("c13_r", "n", "The U.S. has kept an economic embargo on Cuba since the early nineteen sixties.", pre=0.3)
add("c13_r", "cub", "Free classic car rides for everyone!", mood="happy")
# ---------------- ECONOMY ----------------
add("c14_econ", "n", "But the real shock would hit the whole world at once.", pre=0.8)
add("c14_econ", "n", "The U.S. dollar makes up more than half of all the foreign currency reserves held by central banks. And it's used in nearly nine out of ten currency trades.", pre=0.3)
add("c14_econ", "n", "And American companies make up the biggest share of the world's stock markets, by far.")
add("c14_econ", "n", "Without America, global markets would crash. Phones would stop getting updates. And streaming sites would go dark.")
add("c14_econ", "gbr", "My savings!", mood="angry")
add("c14_econ", "chn", "My exports!", mood="angry")
add("c14_econ", "fra", "My Netflix!", mood="angry")
# ---------------- TWIST ----------------
add("c15_twist", "n", "And then...", pre=0.9, sp=0.95)
add("c15_twist", "usa", "Yawn... what did I miss?", pre=0.5, mood="normal")
add("c15_twist", "can", "You were dead!", mood="angry")
add("c15_twist", "usa", "Dead? Nah. I just ate too much Thanksgiving turkey. Food coma.", mood="normal")
add("c15_twist", "rus", "We were never celebrating. Never.", mood="sad")
add("c15_twist", "fra", "And I was just... cleaning your statue.", mood="smug")
# ---------------- POLL ----------------
add("c16_poll", "n", "Which country would miss America the most? And which one would celebrate? Tell us in the comments, and subscribe for more.", pre=0.6)

REACT = {  # shot: (code, extra balls, flag bg, chips)
    "c1_r": ("can", [], [["~3/4 OF CANADA'S EXPORTS → USA", "three"], ["LONGEST BORDER BETWEEN 2 COUNTRIES", "border"]]),
    "c2_r": ("mex", [], [["USA BUYS ~80% OF MEXICO'S EXPORTS", "eighty"], ["$60 BILLION+ A YEAR SENT HOME", "sixty"]]),
    "c3_r": ("chn", [], [["CHINA → #1 ECONOMY?", "biggest"], ["USA: A TOP BUYER OF CHINESE GOODS", "buyers"]]),
    "c4_r": ("rus", [], [["COLD WAR RIVALS · 1947–1991", "rivals"]]),
    "c5_r": ("gbr", [], [["THE 'SPECIAL RELATIONSHIP'", "special"], ["ALLIES IN BOTH WORLD WARS", "both"]]),
    "c6_r": ("fra", [], [["FRANCE HELPED WIN U.S. INDEPENDENCE", "independence"], ["1886 · STATUE OF LIBERTY GIFT", "Statue"]]),
    "c7_r": ("deu", ["gbr", "fra"], [["USA ≈ 2/3 OF NATO DEFENCE SPENDING", "two"]]),
    "c8_r": ("jpn", ["kor"], [["50,000+ U.S. TROOPS IN JAPAN", "fifty"], ["~28,000 IN SOUTH KOREA", "South"]]),
    "c9_r": ("phl", [], [["1951 · MUTUAL DEFENSE TREATY", "defence"], ["4 MILLION+ FILIPINOS IN THE U.S.", "four"]]),
    "c10_r": ("ind", [], [["MOST H-1B VISAS GO TO INDIANS", "H-1B"], ["INDIAN-BORN TECH CEOs", "bosses"]]),
    "c11_r": ("isr", [], [["#1 RECIPIENT OF U.S. AID SINCE WWII", "more"]]),
    "c12_r": ("aus", ["gbr"], [["2021 · AUKUS", "AUKUS"], ["NUCLEAR-POWERED SUBMARINES", "nuclear-powered"]]),
    "c13_r": ("cub", [], [["U.S. EMBARGO SINCE 1962", "embargo"]]),
}
SHOTS = {
    "c0_hook": dict(type="hook"),
    "c0_news": dict(type="news"),
    "c0_title": dict(type="title"),
    "c7ad_ad": dict(type="ad"),
    "c14_econ": dict(type="econ"),
    "c15_twist": dict(type="twist"),
    "c16_poll": dict(type="poll"),
}
for k, (code, extra, chips) in REACT.items():
    SHOTS[k] = dict(type="react", code=code, extra=extra, chips=chips)
