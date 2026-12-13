"""SOMEONE FLIPPED EVERY FLAG... and one country declared war. (countryballs comedy, real flag facts)"""

C = {
    "phl": dict(name="PHILIPPINES", acc=None, voice="am_eric", semi=2, sp=1.04),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.06),
    "chn": dict(name="CHINA", acc=None, voice="am_adam", semi=1, sp=1.0),
    "jpn": dict(name="JAPAN", acc=None, voice="am_echo", semi=2, sp=1.0),
    "che": dict(name="SWITZERLAND", acc=None, voice="bf_alice", semi=0, sp=1.0),
    "aut": dict(name="AUSTRIA", acc=None, voice="am_onyx", semi=2, sp=1.02),
    "can": dict(name="CANADA", acc=None, voice="am_liam", semi=3, sp=1.04),
    "fra": dict(name="FRANCE", acc="beret", voice="bm_fable", semi=2, sp=1.0),
    "ita": dict(name="ITALY", acc=None, voice="am_santa", semi=2, sp=1.06),
    "irl": dict(name="IRELAND", acc=None, voice="bm_george", semi=3, sp=1.06),
    "civ": dict(name="IVORY COAST", acc=None, voice="am_onyx", semi=-1, sp=1.02),
    "pol": dict(name="POLAND", acc=None, voice="am_michael", semi=2, sp=1.04),
    "idn": dict(name="INDONESIA", acc=None, voice="af_bella", semi=0, sp=1.04),
    "mco": dict(name="MONACO", acc="crown", voice="bf_isabella", semi=0, sp=0.98),
    "rus": dict(name="RUSSIA", acc="ushanka", voice="bm_george", semi=-1, sp=0.96),
    "srb": dict(name="SERBIA", acc=None, voice="am_michael", semi=-1, sp=1.04),
    "gbr": dict(name="UK", acc="tophat", voice="bm_lewis", semi=2, sp=0.97),
    "aus": dict(name="AUSTRALIA", acc="bushhat", voice="bm_daniel", semi=2, sp=1.04),
    "bra": dict(name="BRAZIL", acc=None, voice="am_puck", semi=-1, sp=1.04),
    "nzl": dict(name="NEW ZEALAND", acc=None, voice="am_echo", semi=5, sp=1.04),
}
L = []
def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ================= COLD OPEN (present day) =================
add("c0_hook", "phl", "Good morning, world! Time to raise my beautiful flag.", pre=0.3, mood="happy")
add("c0_hook", "phl", "Wait... why is the red stripe on top?", pre=1.6, mood="sad")
add("c0_hook", "phl", "Red on top means... war?!", pre=0.3, mood="angry", sp=1.1)
add("c0_news", "n", "Breaking news. The Philippines has just declared war.", pre=1.2)
add("c0_news", "n", "On who? Nobody knows. Not even the Philippines.", pre=0.3)
add("c0_news", "phl", "I didn't declare anything! I was asleep!", mood="angry")
add("c0_title", "n", "Someone flipped every flag in the world... and one country declared war.", pre=0.6, sp=1.0)
add("c0_tease", "n", "By lunchtime, Poland thought it was Indonesia. America was sending distress signals. And Russia found out it was secretly Serbia.", pre=1.0)
add("c0_tease", "rus", "Who am I?!", mood="angry")

# ================= THE NIGHT =================
add("c1_night", "n", "Let's rewind. Twelve hours earlier.", pre=0.9)
add("c1_night", "n", "It's three in the morning. The whole world is asleep. And a mysterious shadow is climbing every flagpole on the planet.", pre=0.6)
add("c1_night", "n", "Click. Flip. Next. Click. Flip. Next.", pre=0.4, sp=0.9)
add("c1_map", "n", "Almost two hundred flags. One night. Every single one, hanging upside down.", pre=0.6)
add("c1_map", "n", "For most countries, that's just embarrassing. But for a few, an upside down flag means something very, very serious.", pre=0.3)

# ================= MORNING: SAME FLAGS =================
add("c2_jpn", "n", "Morning comes. And the first countries to wake up don't notice a thing.", pre=0.8)
add("c2_jpn", "jpn", "My flag is a circle. Upside down, it is still a circle.", mood="smug")
add("c2_jpn", "che", "Square. Symmetrical. Neutral. Nothing to see here.", mood="smug")
add("c2_jpn", "aut", "Red, white, red. Flip it, and it's still red, white, red.", mood="happy")
add("c2_jpn", "n", "Lucky them. Japan, Switzerland and Austria all have flags that look exactly the same upside down.")

add("c2_can", "n", "Canada was not so lucky.", pre=0.7)
add("c2_can", "can", "My maple leaf is... falling. Sorry, everyone. Sorry, leaf.", mood="sad")
add("c2_can", "n", "An upside down maple leaf just looks like autumn came early.")

# ================= VERTICAL STRIPES -> IRELAND / IVORY COAST =================
add("c2_fra", "fra", "Ha! My stripes go sideways. You cannot flip France.", pre=0.7, mood="smug")
add("c2_fra", "ita", "Same for Italy! Green, white, red. Perfect.", mood="happy")
add("c2_fra", "irl", "Ireland's safe too! Green, white, orange, all day long.", mood="happy")
add("c2_fra", "n", "Flipping a flag upside down doesn't change vertical stripes. But the shadow had a backup plan.")
add("c2_fra", "n", "Ireland's flag got flipped sideways. And green, white, orange... became orange, white, green.")
add("c2_fra", "civ", "Hey! That's my flag!", mood="angry")
add("c2_fra", "irl", "Then who am I?!", mood="sad")
add("c2_fra", "n", "Mirror the flag of Ireland, and you get the flag of Ivory Coast. People mix them up even on a normal day.")

# ================= POLAND / INDONESIA / MONACO =================
add("c2_pol", "n", "Then things got really confusing. Poland's flag is white on top, red on the bottom.", pre=0.7)
add("c2_pol", "pol", "Upside down, I'm red on top... wait. Am I Indonesia now?", mood="sad")
add("c2_pol", "idn", "And I'm white on top. Am I Poland?!", mood="angry")
add("c2_pol", "mco", "Excuse me. I also look like Poland now. And before you ask, yes, Indonesia has my flag.", mood="smug")
add("c2_pol", "n", "It's true. Indonesia and Monaco have almost the same flag. Only the shape is different. Monaco adopted its flag in eighteen eighty-one. Indonesia's came in nineteen forty-five, and Monaco actually complained.")
add("c2_pol", "idn", "I have more than two hundred and seventy million people. You have a casino.", mood="smug")
add("c2_pol", "mco", "A very nice casino.", mood="smug")
add("c2_pol", "pol", "So now there are three of us, and nobody knows who is who.", mood="sad")

# ================= RUSSIA / SERBIA =================
add("c2_rus", "n", "Over in the east, Russia looked in the mirror.", pre=0.7)
add("c2_rus", "rus", "White, blue, red. Now it's red, blue, white. Why does this look familiar?", mood="normal")
add("c2_rus", "srb", "Brother! You look exactly like me!", mood="happy")
add("c2_rus", "n", "Flip Russia's flag, and you basically get the flag of Serbia, minus the coat of arms. And flip Serbia's... you get Russia.")
add("c2_rus", "rus", "Fine. But I am keeping my hat.", mood="smug")

# ================= CHINA =================
add("c2_chn", "n", "China's stars ended up in the bottom corner.", pre=0.7)
add("c2_chn", "chn", "My stars are falling! This is very bad for my image.", mood="angry")
add("c2_chn", "n", "The big star is supposed to sit in the top corner, right next to the flagpole. Upside down, the whole flag looks like it's sinking.")

# ================= BRAZIL =================
add("c2_bra", "n", "Brazil had a stranger problem. The stars on Brazil's flag show the real sky over Rio de Janeiro, on the morning of November fifteenth, eighteen eighty-nine.", pre=0.7)
add("c2_bra", "bra", "Now my sky is upside down! My stars are in the wrong place! And my motto is standing on its head!", mood="angry")
add("c2_bra", "n", "Ordem e Progresso. Order and progress. There was not much order that morning.")

# ================= UK =================
add("c2_gbr", "n", "The UK's flag is famous. But here's something most people don't know. The Union Jack has a right way up.", pre=0.7)
add("c2_gbr", "n", "The thick white diagonal should sit on top, on the side nearest the flagpole. Flip it, and it's upside down.")
add("c2_gbr", "fra", "It looks the same to me.", mood="smug")
add("c2_gbr", "gbr", "It does not look the same! This is a national emergency! Someone fetch my tea!", mood="angry")
add("c2_gbr", "n", "Flying it upside down has long been seen as a signal of distress. Most people can't even tell.")

# ================= USA =================
add("c2_usa", "n", "Which brings us to America.", pre=0.7)
add("c2_usa", "usa", "Yo, why is my flag doing a handstand?", mood="normal")
add("c2_usa", "n", "Under the U.S. Flag Code, the flag should never be flown with the stars at the bottom, except as a signal of dire distress.")
add("c2_usa", "usa", "Distress? Me? I'm totally fine.", mood="normal")
add("c2_usa", "n", "Within minutes, every ship nearby was sailing in to rescue America.")
add("c2_usa", "usa", "Okay. Maybe I'm a little stressed.", mood="sad")

# ================= AUSTRALIA (planting the clue) =================
add("c2_aus", "n", "And Australia? Australia woke up, looked at all the upside down flags, and smiled.", pre=0.7)
add("c2_aus", "aus", "Huh. Upside down? Looks normal to me, mate.", mood="smug")
add("c2_aus", "nzl", "Yeah. Looks normal to me too.", mood="smug")
add("c2_aus", "n", "Remember that. It's going to matter.")

# ================= THE WAR =================
add("c3_law", "n", "But one country had a much bigger problem than embarrassment.", pre=0.9)
add("c3_law", "n", "The Philippines has one of the only flags in the world that changes meaning when you flip it.")
add("c3_law", "n", "By law, the blue stripe goes on top in times of peace. And the red stripe goes on top... in times of war.")
add("c3_law", "phl", "So if my flag is upside down...", mood="sad")
add("c3_law", "n", "To the rest of the world, it looked like the Philippines had just declared war.")
add("c3_law", "n", "And this isn't only a joke. The flag has been hung upside down by mistake at real events before, and the people responsible had to apologise.")

add("c3_panic", "n", "Panic spread across the map.", pre=0.8)
add("c3_panic", "chn", "Is this about me? It's always about me.", mood="angry")
add("c3_panic", "jpn", "I just wanted a quiet morning.", mood="sad")
add("c3_panic", "pol", "Do not worry, Philippines! Indonesia will help you!", mood="happy")
add("c3_panic", "idn", "You are not Indonesia!", mood="angry")
add("c3_panic", "usa", "Hang on, Philippines! I'm coming! We have a defence treaty!", mood="happy")
add("c3_panic", "n", "That part is real. The U.S. and the Philippines signed a mutual defence treaty in nineteen fifty-one.")
add("c3_panic", "usa", "Also... I'm in distress. Can someone help me first?", mood="sad")

# ================= UN MEETING =================
add("c3_un", "n", "An emergency world meeting was called. But there was one small problem.", pre=0.8)
add("c3_un", "n", "Nobody could tell who anybody was anymore.")
add("c3_un", "che", "Order! Order! Will the delegate from Poland please sit down?", mood="angry")
add("c3_un", "idn", "I'm Indonesia!", mood="angry")
add("c3_un", "pol", "No, I'm Indonesia!", mood="angry")
add("c3_un", "civ", "And Ireland is sitting in my chair.", mood="angry")
add("c3_un", "irl", "I'm you now. Sit somewhere else.", mood="smug")
add("c3_un", "gbr", "My flag is upside down, and nobody cares!", mood="angry")
add("c3_un", "rus", "And I am Serbia now, apparently.", mood="sad")
add("c3_un", "srb", "Welcome, brother!", mood="happy")
add("c3_un", "phl", "Everyone, please! I did not declare war! Someone flipped my flag!", mood="angry")
add("c3_un", "che", "Then the real question is... who flipped the flags?", mood="normal")

# ================= INVESTIGATION =================
add("c4_sus", "n", "Switzerland, being neutral, was put in charge of the investigation.", pre=0.9)
add("c4_sus", "che", "Suspect number one. Russia.", mood="normal")
add("c4_sus", "rus", "I was sleeping. And my flag was flipped too. Look, I am Serbia.", mood="angry")
add("c4_sus", "che", "Suspect number two. France.", mood="normal")
add("c4_sus", "fra", "Non. My stripes go sideways. Flipping flags is beneath me.", mood="smug")
add("c4_sus", "che", "Suspect number three. China.", mood="normal")
add("c4_sus", "chn", "Why would I make my own stars fall to the bottom?", mood="angry")
add("c4_sus", "che", "Hmm. Every suspect has an alibi.", mood="sad")

add("c4_clue", "n", "Then Switzerland noticed a clue.", pre=0.8)
add("c4_clue", "che", "Every flag was flipped in exactly the same way. As if someone was looking at the world... from the bottom.", mood="normal")
add("c4_clue", "che", "From down under.", pre=0.5, mood="angry", sp=0.92)
add("c4_clue", "n", "Slowly, everyone turned to look at Australia.", pre=0.5)

add("c4_rev", "aus", "Alright, alright! It was me!", pre=0.6, mood="sad")
add("c4_rev", "aus", "From down here, your flags always looked upside down. I was just fixing them, mate!", mood="happy")
add("c4_rev", "nzl", "I held the ladder.", mood="smug")
add("c4_rev", "n", "Down under, there's even a famous map that puts south on top. An Australian named Stuart McArthur published it in nineteen seventy-nine.")
add("c4_rev", "aus", "See? We're not upside down. You are.", mood="smug")

# ================= FIX =================
add("c5_fix", "n", "And so, the world flipped every flag back.", pre=0.9)
add("c5_fix", "n", "Canada's leaf went back up. Ireland went back to green. Poland stopped being Indonesia. And America stopped asking for help.")
add("c5_fix", "usa", "I was never in distress.", mood="smug")
add("c5_fix", "n", "Finally, the Philippines raised its flag with the blue stripe on top. Peace was restored.")
add("c5_fix", "phl", "Peace! Now, who wants karaoke?", mood="happy")

add("c5_twist", "n", "Well... almost everyone was happy.", pre=0.9)
add("c5_twist", "aus", "Next project, mate. Let's flip the whole map.", mood="smug")
add("c5_twist", "gbr", "Australia, no!", pre=1.6, mood="angry")

# ================= OUTRO =================
add("c6_poll", "n", "Which flag do you think looks best upside down? Tell us in the comments, and subscribe for more countryballs.", pre=1.0)

SHOTS = {
    "c0_hook": dict(type="hook"), "c0_news": dict(type="news"), "c0_title": dict(type="title"), "c0_tease": dict(type="tease"),
    "c1_night": dict(type="night"), "c1_map": dict(type="mapflip"),
    "c2_jpn": dict(type="yard", cast=[["jpn", .3], ["che", .52], ["aut", .74]], chips=[["SAME UPSIDE DOWN ✓", "exactly"]], cmp=[]),
    "c2_can": dict(type="yard", cast=[["can", .5]], chips=[["🍁 AUTUMN CAME EARLY", "autumn"]], cmp=[["can", "can_f", "leaf"]]),
    "c2_fra": dict(type="yard", cast=[["fra", .2], ["ita", .42], ["irl", .64], ["civ", .86]], chips=[], cmp=[["irl", "civ", "Mirror"]]),
    "c2_pol": dict(type="yard", cast=[["pol", .3], ["idn", .52], ["mco", .74]], chips=[["MONACO 1881 · INDONESIA 1945", "eighteen"]], cmp=[["pol_f", "idn", "Upside"], ["mco", "idn", "Indonesia#2"]]),
    "c2_rus": dict(type="yard", cast=[["rus", .38], ["srb", .64]], chips=[], cmp=[["rus_f", "srb", "basically"]]),
    "c2_chn": dict(type="yard", cast=[["chn", .5]], chips=[["★ BIG STAR: TOP CORNER, BY THE POLE", "supposed"]], cmp=[["chn", "chn_f", "stars"]]),
    "c2_bra": dict(type="yard", cast=[["bra", .5]], chips=[["THE SKY OVER RIO · 15 NOV 1889", "Rio"], ["ORDEM E PROGRESSO = ORDER AND PROGRESS", "Order"]], cmp=[["bra", "bra_f", "Now"]]),
    "c2_gbr": dict(type="yard", cast=[["fra", .3], ["gbr", .62]], chips=[["UPSIDE DOWN = DISTRESS SIGNAL", "distress"]], cmp=[["gbr", "gbr_f", "thick"]]),
    "c2_usa": dict(type="yard", cast=[["usa", .5]], chips=[["U.S. FLAG CODE: UNION DOWN = DIRE DISTRESS", "Code"]], cmp=[]),
    "c2_aus": dict(type="yard", cast=[["aus", .4], ["nzl", .62]], chips=[], cmp=[]),
    "c3_law": dict(type="law"), "c3_panic": dict(type="panic"), "c3_un": dict(type="un"),
    "c4_sus": dict(type="sus"), "c4_clue": dict(type="clue"), "c4_rev": dict(type="rev"),
    "c5_fix": dict(type="fix"), "c5_twist": dict(type="twist"), "c6_poll": dict(type="poll"),
}
FLIPPABLE = ["phl", "usa", "chn", "bra", "can", "pol", "idn", "mco", "rus", "srb", "gbr", "aus", "nzl"]
