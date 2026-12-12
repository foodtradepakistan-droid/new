"""COUNTRYBALLS: Philippines invited the whole world to its birthday... only ONE country came."""

C = {
    "phl": dict(name="PHILIPPINES", acc=None, voice="af_heart", semi=1, sp=1.04),
    "tls": dict(name="TIMOR-LESTE", acc=None, voice="am_echo", semi=3, sp=1.0),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=1, sp=1.08),
    "chn": dict(name="CHINA", acc=None, voice="zm_yunjian", semi=0, sp=1.0),
    "jpn": dict(name="JAPAN", acc=None, voice="jm_kumo", semi=0, sp=1.0),
    "kor": dict(name="SOUTH KOREA", acc=None, voice="am_michael", semi=2, sp=1.1),
    "ind": dict(name="INDIA", acc=None, voice="hm_omega", semi=0, sp=1.05),
    "gbr": dict(name="UK", acc="tophat", voice="bm_george", semi=0, sp=1.0),
    "fra": dict(name="FRANCE", acc="beret", voice="ff_siwis", semi=-1, sp=0.98),
    "deu": dict(name="GERMANY", acc=None, voice="bm_daniel", semi=-2, sp=1.0),
    "ita": dict(name="ITALY", acc="chef", voice="im_nicola", semi=0, sp=1.08),
    "esp": dict(name="SPAIN", acc=None, voice="em_alex", semi=0, sp=0.98),
    "rus": dict(name="RUSSIA", acc="ushanka", voice="am_onyx", semi=-3, sp=0.95),
    "can": dict(name="CANADA", acc=None, voice="am_adam", semi=1, sp=1.05),
    "aus": dict(name="AUSTRALIA", acc="bushhat", voice="bm_lewis", semi=0, sp=1.02),
    "bra": dict(name="BRAZIL", acc=None, voice="pm_alex", semi=1, sp=1.08),
    "are": dict(name="UAE", acc=None, voice="am_eric", semi=-1, sp=1.0),
    "sgp": dict(name="SINGAPORE", acc=None, voice="bf_lily", semi=0, sp=1.08),
    "idn": dict(name="INDONESIA", acc=None, voice="am_liam", semi=1, sp=1.08),
    "mys": dict(name="MALAYSIA", acc=None, voice="em_alex", semi=2, sp=1.08),
    "vnm": dict(name="VIETNAM", acc=None, voice="zm_yunxi", semi=1, sp=1.05),
    "che": dict(name="SWITZERLAND", acc=None, voice="bm_fable", semi=-1, sp=0.95),
    "pol": dict(name="POLAND", acc=None, voice="am_puck", semi=4, sp=1.05),
    "nzl": dict(name="NEW ZEALAND", acc=None, voice="bm_lewis", semi=2, sp=1.0),
}

SAY = [("phở", "fuh"), ("Annyeong", "Ahn-nyong"), ("Do svidaniya", "Da svee-dah-nee-ya"), ("Ciao", "Chow"),
       ("rendang", "ren-dahng"), ("Rendang", "Ren-dahng"), ("halo-halo", "hah-loh hah-loh"), ("Lechon", "Leh-chon"), ("lechon", "leh-chon"),
       ("Pancit", "Pahn-seet"), ("lumpia", "loom-pee-ah"), ("videoke", "vee-dee-oh-kay"), ("c'est la vie", "say la vee"),
       ("Philippines-san", "Philippines sahn"), ("TIMOR-LESTE", "TEE-MOR LESS-TAY"), ("Timor-Leste", "Tee-mor Less-tay"), ("Timor", "Tee-mor"),
       ("kababayans", "kah-bah-bah-yans"), ("Hola", "Oh-la"), ("ze ", "zuh "), ("bring-a", "bring-ah"), ("Da.", "Dah."), ("Oui!", "Wee!"),
       ("1999", "nineteen ninety-nine"), ("2025", "twenty twenty-five"), ("Kuya", "Koo-yah")]

L = []


def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))


# ================= HOOK =================
add("hook_room", "n", "June twelfth. The Philippines' birthday.", pre=1.2)
add("hook_room", "n", "The Philippines invited every single country on Earth. One hundred and ninety-five invitations.")
add("hook_yes", "n", "Everyone said yes.")
add("hook_alone", "phl", "Hello?... Anyone?", mood="sad", pre=0.6)
add("hook_alone", "n", "But only ONE country showed up.", pre=0.5)
add("hook_door", "n", "Who was it? And why did everyone else bail? Stay till the end... because the answer might surprise you.", pre=0.4)
add("title_card", "n", "Countryballs. The Birthday Party.", pre=0.9)

# ================= PLAN =================
add("plan_cal", "phl", "It's almost my birthday! One hundred and twenty-eight years of independence!", mood="happy", pre=1.6)
add("plan_cal", "phl", "And this year, I'm inviting EVERYONE. The whole world!", mood="happy")
add("plan_cal", "n", "And when the Philippines throws a party... it does NOT go small.")
add("plan_list", "phl", "Lechon? Check! Pancit for long life? Check! Lumpia, halo-halo, and a cake the size of a volcano? Check!", mood="happy")
add("plan_list", "phl", "And of course... the videoke machine!", mood="happy", pre=0.4)
add("plan_list", "n", "Because a Filipino party without videoke... is just a meeting.")

# ================= INVITES =================
add("invite_fly", "phl", "Now, the invitations! One for every country!", mood="happy", pre=0.6)
add("invite_fly", "n", "One hundred and ninety-five invitations flew around the world. By plane, by boat... and by one very determined jeepney.")
add("chat_yes", "n", "And the replies came in fast.", pre=0.5)
add("chat_yes", "usa", "Count me in, buddy!", mood="happy", msg=1)
add("chat_yes", "fra", "Oui! I will bring ze cheese.", mood="happy", msg=2)
add("chat_yes", "jpn", "It would be an honor.", mood="happy", msg=3)
add("chat_yes", "ita", "I bring-a the pasta!", mood="happy", msg=4)
add("chat_yes", "rus", "Da. Russia will come.", mood="normal", msg=5)
add("chat_yes", "n", "Every. Single. Country. Said. Yes.", msg=6)
add("chat_yes", "phl", "One hundred and ninety-five yeses! This is going to be the BEST. BIRTHDAY. EVER!", mood="happy")
add("chat_yes", "n", "Spoiler... it was not.", pre=0.4)

# ================= PARTY DAY =================
add("prep_room", "n", "Party day. Six o'clock sharp.", pre=1.0)
add("prep_room", "phl", "Chairs, ready. Name cards, ready. Lechon... still hot. Okay! Any minute now.", mood="happy")
add("prep_wait", "n", "Six fifteen. Nobody.", pre=0.8)
add("prep_wait", "phl", "They're just on Filipino time. Totally normal. Ha... ha.", mood="normal")
add("prep_wait", "n", "Then... the phone rang.", pre=0.5)

# ================= THE EXCUSES =================
def call(code, lines, stamp=True):
    first = True
    for spk, text, *kw in lines:
        add(f"c{code}_call", spk, text, pre=1.4 if first else 0.3, caller=code, **(kw[0] if kw else {}))
        first = False
    if stamp:
        L[-1]["stamp"] = True


call("usa", [("usa", "Hey buddy! Bad news. I can't make it."),
             ("phl", "What? Why?", dict(mood="sad")),
             ("usa", "I've got a barbecue, a football game, and like... forty other countries' business to mind. Freedom's a full-time job!", dict(mood="happy")),
             ("phl", "Okay... one hundred and ninety-four left.", dict(mood="sad"))])
call("chn", [("chn", "Philippines, so sorry. I cannot come."),
             ("phl", "Let me guess... busy?", dict(mood="normal")),
             ("chn", "Very busy. I am making all your party decorations. Look at your balloons.", dict(mood="smug")),
             ("phl", "Made in China. Of course.", dict(mood="angry", gag="label")),
             ("chn", "Also your candles. And your plates. And the phone you are holding.", dict(mood="smug"))])
call("jpn", [("jpn", "Philippines-san. I am deeply, deeply sorry.", dict(mood="sad", gag="bow")),
             ("jpn", "My schedule is full until the year twenty thirty-four. Even my apologies are scheduled.", dict(mood="sad", gag="bow")),
             ("phl", "It's fine, Japan! You can stop bowing now.", dict(mood="normal")),
             ("jpn", "I am deeply sorry for bowing too much.", dict(mood="sad", gag="bow"))])
call("kor", [("kor", "Annyeong, Philippines! I can't come, it's my comeback stage tonight!", dict(mood="happy")),
             ("phl", "Your WHAT?", dict(mood="angry")),
             ("kor", "New album, new dance, new ten-step skincare routine! But I'll send you a signed photo!", dict(mood="happy")),
             ("phl", "Thanks... I guess.", dict(mood="sad"))])
call("ind", [("ind", "Philippines, my friend! I will definitely come... right after the match!", dict(mood="happy")),
             ("phl", "How long is the match?", dict(mood="normal")),
             ("ind", "Five days. It's a Test match.", dict(mood="happy")),
             ("phl", "FIVE DAYS?!", dict(mood="angry")),
             ("ind", "And if it rains, it's a draw. Very exciting!", dict(mood="happy"))])
call("gbr", [("gbr", "Terribly sorry, old chap. I'm afraid I can't attend."),
             ("phl", "Let me guess. Rain?", dict(mood="normal")),
             ("gbr", "Rain. And then I must have a cup of tea about the rain. And then a lovely queue.", dict(mood="smug")),
             ("phl", "It's raining here too! It's literally typhoon season!", dict(mood="angry")),
             ("gbr", "Splendid. Then you understand.", dict(mood="happy"))])
call("fra", [("fra", "Philippines... I cannot come. I am on strike.", dict(mood="angry")),
             ("phl", "On strike? From what?", dict(mood="normal")),
             ("fra", "From going to parties. Also from work. Also the trains are on strike... so, c'est la vie.", dict(mood="smug")),
             ("phl", "Who are you even protesting against?", dict(mood="angry")),
             ("fra", "Hon hon... everything.", dict(mood="smug"))])
call("deu", [("deu", "Philippines. I have reviewed your invitation.", dict(mood="normal")),
             ("deu", "It was not submitted in triplicate, it has no official stamp, and the party has no end time. Request... denied.", dict(mood="angry", gag="stamp")),
             ("phl", "It's a birthday, not a tax form!", dict(mood="angry")),
             ("deu", "Everything is a tax form.", dict(mood="normal"))])
call("ita", [("ita", "Ciao bella! Don't worry, I'm on my way!", dict(mood="happy")),
             ("phl", "Oh! Finally! Where are you?", dict(mood="happy")),
             ("ita", "I'm leaving soon. After lunch. Then a little nap. Then one espresso. But I'm on my way!", dict(mood="happy")),
             ("phl", "Okay... I'll save you a seat.", dict(mood="normal"))], stamp=False)
call("esp", [("esp", "Hola, Philippines! So sorry... I fell asleep.", dict(mood="closed")),
             ("phl", "It's only six thirty!", dict(mood="angry")),
             ("esp", "Exactly. Siesta time. In Spain, dinner starts at ten. Wake me up when the party really starts.", dict(mood="closed")),
             ("phl", "That's... very Spanish of you.", dict(mood="normal"))])
call("rus", [("rus", "Philippines. Russia cannot come.", dict(mood="normal")),
             ("phl", "Is it the distance?", dict(mood="sad")),
             ("rus", "No. It is thirty-two degrees in your country. For Russia, this is... how you say... the sun itself.", dict(mood="angry")),
             ("rus", "I melt at fifteen degrees. Do svidaniya.", dict(mood="sad"))])
call("can", [("can", "Oh, hey Philippines! Sorry, I'm so sorry, really sorry...", dict(mood="sad")),
             ("phl", "Canada, what happened?", dict(mood="normal")),
             ("can", "There's a moose in my driveway. He's been there since Tuesday, and I didn't want to be rude and ask him to move. Sorry!", dict(mood="sad")),
             ("phl", "You're apologizing to me AND to the moose?", dict(mood="angry")),
             ("can", "Sorry.", dict(mood="sad"))])
call("aus", [("aus", "G'day mate! Can't make it, sorry."),
             ("phl", "Don't tell me... something is trying to kill you?", dict(mood="normal")),
             ("aus", "Just a spider. Bit of a big one. He took my car keys... then my car... and now he lives in my house.", dict(mood="happy")),
             ("phl", "AND YOU'RE CALM?!", dict(mood="angry")),
             ("aus", "Yeah, nah. She'll be right, mate.", dict(mood="happy"))])
call("bra", [("bra", "Philippines! Happy birthday! But I can't go!", dict(mood="happy")),
             ("phl", "Brazil, not you too!", dict(mood="sad")),
             ("bra", "Carnival rehearsal! Two hundred dancers, fifty drums, and a costume with six thousand feathers! I can't even fit through the door!", dict(mood="happy")),
             ("phl", "Okay... that's actually a good reason.", dict(mood="normal"))])
call("are", [("are", "Philippines, my friend. I would love to come. But we have a problem.", dict(mood="normal")),
             ("phl", "What problem?", dict(mood="normal")),
             ("are", "If all your Filipinos fly home for your party... who runs my hospitals? My hotels? My airports? My whole country stops!", dict(mood="sad")),
             ("phl", "Fair. Tell my kababayans I said hi.", dict(mood="happy")),
             ("are", "They say hi back. All seven hundred thousand of them.", dict(mood="happy"))])
call("sgp", [("sgp", "Philippines. I checked my calendar.", dict(mood="normal")),
             ("sgp", "A meeting at six. A meeting about the meeting at six fifteen. And a fine for chewing gum at six thirty. Very efficient. Very sorry.", dict(mood="smug")),
             ("phl", "You put a FINE in your calendar?", dict(mood="angry")),
             ("sgp", "Of course. Planning ahead.", dict(mood="smug"))])
call("idn", [("idn", "Philippines, I'm coming! I'm bringing rendang!", dict(mood="happy")),
             ("mys", "Wait, wait. YOU are bringing rendang? Rendang is MINE.", dict(mood="angry")),
             ("idn", "Excuse me? Rendang is Indonesian!", dict(mood="angry")),
             ("mys", "Malaysian!", dict(mood="angry")),
             ("idn", "INDONESIAN!", dict(mood="angry")),
             ("phl", "Guys... can you both just come and share?", dict(mood="sad")),
             ("mys", "We settle this first. Then we come.", dict(mood="angry")),
             ("n", "They did not settle it. They are still arguing.")])
call("vnm", [("vnm", "Philippines! I am coming with phở! Five minutes away!", dict(mood="happy")),
             ("phl", "Really?!", dict(mood="happy")),
             ("vnm", "Yes! Just... a little traffic.", dict(mood="normal", gag="traffic")),
             ("vnm", "Okay, maybe three million motorbikes. See you next year!", dict(mood="sad", gag="traffic"))])
call("che", [("che", "Philippines. Regarding your party... Switzerland is neutral.", dict(mood="normal")),
             ("phl", "Neutral? About a BIRTHDAY?", dict(mood="angry")),
             ("che", "I neither accept... nor decline. But I will keep your gift safe in my bank. Forever.", dict(mood="smug"))])
call("pol", [("pol", "Poland tried so hard to come!", dict(mood="happy")),
             ("phl", "Really?! Where are you?", dict(mood="happy")),
             ("pol", "I built a rocket to fly to your party. But...", dict(mood="happy", gag="rocket")),
             ("pol", "Poland cannot into space.", dict(mood="sad", gag="crash")),
             ("phl", "Oh no. Not again.", dict(mood="sad"))])
call("nzl", [("nzl", "Hey Philippines. Did you send me an invitation?", dict(mood="normal")),
             ("phl", "Of course! I sent one to everyone!", dict(mood="normal")),
             ("nzl", "It never arrived. The mailman said he couldn't find me on the map.", dict(mood="sad", gag="map")),
             ("phl", "Oh no... not the map thing again.", dict(mood="sad")),
             ("nzl", "It's ALWAYS the map thing.", dict(mood="angry"))])

# ================= MONTAGE =================
add("montage_chat", "n", "And it kept going.", pre=1.2)
add("montage_chat", "n", "Sorry. Can't. Busy. Next time. Maybe. Rain check. Oops, forgot.", sp=1.0)
add("montage_chat", "n", "By nine o'clock... every single country had cancelled.", pre=0.5)

# ================= ALONE =================
add("sad_room", "n", "The lechon went cold. The ice in the halo-halo melted. And the birthday candles burned all the way down.", pre=1.8, sp=0.9)
add("sad_room", "phl", "It's okay. It's okay... I'll just sing for myself.", mood="sad", sp=0.95, pre=0.8)
add("sad_sing", "phl", "Happy birthday to me... happy birthday to me...", mood="sad", sp=0.8, pre=0.6)
add("sad_sing", "n", "The videoke machine gave a perfect score of one hundred... to an empty room.", pre=0.6, sp=0.92)
add("sad_sing", "phl", "Maybe... nobody really cares about me.", mood="sad", sp=0.9, pre=1.0)
add("sad_clock", "n", "Eleven fifty-eight PM. Two minutes left of the birthday.", pre=1.2, sp=0.92)

# ================= KNOCK =================
add("knock_door", "n", "Then... knock. Knock.", pre=1.4, sp=0.9)
add("knock_door", "phl", "...Who's there?", mood="sad", pre=1.0)
add("knock_door", "n", "Remember... every country said no. So who could it be?", pre=0.6)

# ================= REVEAL =================
add("reveal_tls", "tls", "Sorry I'm late, big brother! I'm... a little wet.", mood="happy", pre=2.2)
add("reveal_tls", "phl", "TIMOR-LESTE?!", mood="happy", pre=0.3)
add("reveal_tls", "n", "Timor-Leste. One of the youngest countries in the world... and one of the smallest.")
add("reveal_tls", "phl", "But... how did you even get here?", mood="normal")
add("reveal_tls", "tls", "The plane was too expensive. So I took a boat. Then a smaller boat. Then I swam the last part.", mood="happy")
add("reveal_tls", "phl", "You SWAM?!", mood="angry")
add("reveal_gift", "tls", "I brought you a gift. Coffee, from my mountains. It got a little wet too.", mood="happy")
add("reveal_gift", "phl", "Why would you come all this way? Everyone else had an excuse.", mood="sad")
add("reveal_gift", "tls", "Because when I was born... you came for me.", mood="normal", pre=0.6, sp=0.92)

# ================= FLASHBACK =================
add("flash_1999", "n", "In 1999, when Timor-Leste was fighting to be born, the Philippines sent peacekeepers to help keep its people safe.", pre=1.2, sp=0.95)
add("flash_1999", "n", "A Filipino general even led the United Nations peacekeeping force there.", sp=0.95)
add("flash_back", "tls", "You didn't have an excuse back then. So I don't have one now.", mood="normal", pre=0.8, sp=0.92)
add("flash_back", "phl", "Timor... come here.", mood="happy", pre=0.8, sp=0.9)
add("flash_back", "n", "And in 2025, Timor-Leste became the eleventh member of ASEAN... with the Philippines cheering it on.", pre=0.8)

# ================= PARTY =================
add("party_go", "tls", "So... is it still your birthday?", mood="happy", pre=1.0)
add("party_go", "phl", "Ninety seconds left! Quick! Candles! Videoke!", mood="happy")
add("party_go", "n", "And for the last two minutes of June twelfth... the smallest party in the world became the best one.")
add("party_sing", "phl", "Happy birthday to ME!", mood="happy", pre=0.6)
add("party_sing", "tls", "Happy birthday to YOU, big brother!", mood="happy")
add("party_sing", "phl", "Best. Birthday. Ever.", mood="happy", pre=0.5)

# ================= MORAL =================
add("moral_end", "n", "Everyone said yes. Only one showed up.", pre=1.4, sp=0.92)
add("moral_end", "n", "And that's the thing about real friends. They're not the ones who say yes first. They're the ones who actually come.", sp=0.92)

# ================= NEXT DAY =================
add("next_door", "n", "The next morning...", pre=1.6)
add("next_door", "usa", "Hey buddy! Party's today, right?", mood="happy", pre=0.8)
add("next_door", "fra", "We are here! Ze strike is over!", mood="happy")
add("next_door", "phl", "The party... was YESTERDAY.", mood="angry", pre=0.5)
add("next_ita", "ita", "CIAO! I told you I was on my way!", mood="happy", pre=1.0)
add("next_ita", "phl", "ITALY! It's the NEXT DAY!", mood="angry")
add("next_ita", "ita", "Exactly. Right on time... for Italy.", mood="happy")
add("next_ita", "tls", "So... do we get a second party?", mood="happy", pre=0.5)
add("next_ita", "phl", "Fine. But Timor-Leste gets the biggest slice.", mood="happy")

# ================= OUTRO =================
add("outro_end", "n", "Which country are you? The one with the excuse... or the one who shows up? Tell us in the comments.", pre=1.2)
add("outro_end", "n", "And if you'd swim across the sea for a friend... like and subscribe. Salamat!")
