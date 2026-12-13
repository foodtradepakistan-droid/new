"""COUNTRYBALLS: Philippines celebrates Christmas for 4 MONTHS... USA can't keep up."""

C = {
    "phl": dict(name="PHILIPPINES", acc=None, voice="af_heart", semi=1, sp=1.04),
    "usa": dict(name="USA", acc=None, voice="am_puck", semi=1, sp=1.06),
    "tit": dict(name="TITA", acc=None, voice="af_sarah", semi=-1, sp=1.1),
    "kid": dict(name="CAROLERS", acc=None, voice="af_sky", semi=5, sp=1.1),
    "ita": dict(name="ITALY", acc="chef", voice="im_nicola", semi=0, sp=1.08),
}

SAY = [("Ciao", "Chow"), ("parol", "pah-rohl"), ("Parol", "Pah-rohl"), ("parols", "pah-rohls"), ("Simbang Gabi", "Sim-bahng Gah-bee"),
       ("bibingka", "bee-bing-kah"), ("puto bumbong", "poo-toh boom-bong"), ("Noche Buena", "No-cheh Bweh-nah"), ("queso de bola", "keh-so deh bo-lah"),
       ("ninong", "nee-nong"), ("Ninong", "Nee-nong"), ("inaanak", "ee-nah-ah-nak"), ("Mano po", "Mah-no poh"), ("mano po", "mah-no poh"),
       ("ang babait ninyo", "ahng bah-bah-eet neen-yo"), ("Pasko", "Pahs-ko"), ("Maligayang", "Mah-lee-gah-yahng"), ("Tita", "Tee-tah"), ("tita", "tee-tah"),
       ("titas", "tee-tahs"), ("EDSA", "Ed-sah"), ("Pampanga", "Pahm-pahng-ah"), ("torotot", "toh-roh-toht"), ("Ber months", "Burr months"),
       ("SeptemBER", "Septem-BURR"), ("OctoBER", "Octo-BURR"), ("NovemBER", "Novem-BURR"), ("DecemBER", "Decem-BURR"), ("Salamat", "Sah-lah-maht"),
       ("anak", "ah-nak"), ("Ay", "Eye"), ("lechon", "leh-chon"), ("jeepney", "jeep-nee")]

L = []


def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))


# ================= HOOK =================
add("hook_dead", "usa", "It's... day one hundred and fifteen... of Christmas. Please... make it stop.", mood="sad", pre=1.0, sp=0.95)
add("hook_dead", "phl", "Stop?! We still have thirteen days left! Merry Christmas!", mood="happy")
add("hook_dead", "n", "USA thought Christmas was one day. Maybe one month.")
add("hook_dead", "n", "Then USA visited the Philippines... home of the longest Christmas in the world. One hundred and twenty-eight days.")
add("hook_dead", "n", "Can USA survive it? Let's go back... to the very beginning.", pre=0.4)
add("title_card", "n", "Countryballs. The Longest Christmas.", pre=0.9)

# ================= SEPTEMBER =================
add("sept_arrive", "usa", "Ahh, the Philippines! Sun, beaches, mangoes. Perfect vacation!", mood="happy", pre=1.6)
add("sept_arrive", "n", "September first. Thirty-four degrees. And then... USA heard it.", pre=0.3)
add("sept_arrive", "usa", "Wait. Is that... a Christmas song? It's SEPTEMBER!", mood="angry", gag="song")
add("sept_arrive", "phl", "Merry Christmas, USA! Help me hang the lanterns!", mood="happy")
add("sept_arrive", "usa", "Christmas?! I'm wearing flip-flops! There's no snow! It's ninety-three degrees!", mood="angry")
add("sept_ber", "phl", "Silly! It's the Ber months! SeptemBER, OctoBER, NovemBER, DecemBER!", mood="happy", pre=0.6)
add("sept_ber", "phl", "If the month ends in B-E-R... it's Christmas!", mood="happy")
add("sept_ber", "usa", "That is not how calendars work.", mood="normal")
add("sept_ber", "n", "In the Philippines, that is exactly how calendars work.")
add("sept_count", "n", "And on TV, a countdown appeared.", pre=1.0)
add("sept_count", "phl", "Look! Only one hundred and fifteen days until Christmas! We're running out of time!", mood="happy")
add("sept_count", "usa", "One hundred and fifteen days is not running out of time! That's a whole school semester!", mood="angry")
add("sept_count", "phl", "That's why we start NOW. Christmas is too short to only celebrate it in December!", mood="happy")
add("sept_count", "n", "USA's Christmas energy: one hundred percent. For now.")

# ================= OCTOBER =================
add("oct_parol", "n", "October. Every street started to glow.", pre=1.4)
add("oct_parol", "usa", "Whoa... what are all these stars?", mood="happy")
add("oct_parol", "phl", "Parols! Christmas lanterns. The star that led the way to Bethlehem. Every home has one!", mood="happy")
add("oct_parol", "n", "In San Fernando, Pampanga, the Christmas Capital of the Philippines, some lanterns are as big as a house... with thousands of dancing lights.")
add("oct_make", "phl", "Here, USA! Make your own!", mood="happy", pre=0.5)
add("oct_make", "usa", "Okay, okay... five points... bamboo... glue... and done!", mood="happy")
add("oct_make", "phl", "USA... that's a triangle. With a sock on it.", mood="normal", gag="bad")
add("oct_make", "usa", "It's... modern art.", mood="sad")
add("oct_hallo", "n", "October thirty-first. USA got ready for Halloween.", pre=1.2)
add("oct_hallo", "usa", "Trick or treat! I'm a vampire! Rawr!", mood="happy")
add("oct_hallo", "phl", "Cute! But why are you dressed for Halloween in the middle of Christmas?", mood="normal")
add("oct_hallo", "usa", "Why are YOU dressed as Santa in the middle of Halloween?!", mood="angry")
add("oct_hallo", "phl", "Because it's Christmas, USA. It's been Christmas for two months.", mood="happy")
add("oct_hallo", "n", "USA's Christmas energy: eighty percent.")

# ================= NOVEMBER =================
add("nov_traffic", "n", "November. The Christmas rush began.", pre=1.4)
add("nov_traffic", "usa", "Why aren't we moving? We've been in this jeepney for four hours!", mood="angry")
add("nov_traffic", "phl", "It's Christmas traffic! Everyone is going to the mall to buy gifts!", mood="happy")
add("nov_traffic", "usa", "It's NOVEMBER!", mood="angry")
add("nov_traffic", "phl", "Exactly! We're almost late!", mood="happy")
add("nov_bonus", "n", "Then came the thirteenth-month pay, an extra month of salary that Filipino workers get before Christmas.", pre=1.0)
add("nov_bonus", "phl", "Bonus day! Everyone to the mall!", mood="happy")
add("nov_bonus", "usa", "There are fifty thousand people in this mall! I can't see the floor!", mood="angry")
add("nov_bonus", "phl", "Stay close! If we lose each other, meet me at the giant Christmas tree!", mood="happy")
add("nov_bonus", "usa", "Which one?! There are twelve giant Christmas trees!", mood="angry")
add("nov_carol", "n", "Then, every night... a knock on the door.", pre=1.2)
add("nov_carol", "kid", "We wish you a merry Christmas, we wish you a merry Christmas!", mood="happy", sp=1.0)
add("nov_carol", "usa", "Aww! Carolers! Here you go, kids. One dollar!", mood="happy")
add("nov_carol", "kid", "Thank you, thank you, ang babait ninyo, thank you!", mood="happy", sp=1.0)
add("nov_carol", "usa", "That was adorable!", mood="happy")
add("nov_carol", "n", "The next night, they came back. And the next night. And the next.", pre=0.4)
add("nov_carol", "usa", "Kids... it's the fourteenth time today.", mood="sad")
add("nov_carol", "n", "USA's Christmas energy: sixty percent.")

# ================= DECEMBER 16: SIMBANG GABI =================
add("simbang_church", "n", "December sixteenth. Four o'clock in the morning.", pre=1.4)
add("simbang_church", "phl", "Wake up, USA! Simbang Gabi! Nine dawn masses, nine days in a row!", mood="happy")
add("simbang_church", "usa", "Four A.M.?! The sun isn't even awake!", mood="angry")
add("simbang_church", "phl", "If you complete all nine, your Christmas wish comes true!", mood="happy")
add("simbang_church", "usa", "Okay... my wish is... SLEEP.", mood="sad")
add("simbang_food", "n", "But after every mass... there was food.", pre=0.6)
add("simbang_food", "phl", "Bibingka! Warm rice cake with salted egg. And puto bumbong, purple rice with coconut and sugar!", mood="happy")
add("simbang_food", "usa", "Okay... I'm waking up at four A.M. for the rest of my life.", mood="happy")

# ================= DECEMBER: TITAS & GODCHILDREN =================
add("party_tita", "n", "Then came the family reunion. And with it... the titas.", pre=1.4)
add("party_tita", "tit", "Ay! USA! You got fat!", mood="happy")
add("party_tita", "usa", "Excuse me?!", mood="angry")
add("party_tita", "tit", "When are you getting married? Where is your girlfriend? How much is your salary?", mood="happy")
add("party_tita", "usa", "Philippines, help me!", mood="sad")
add("party_tita", "phl", "Just smile, USA. It means she loves you.", mood="happy")
add("party_gift", "n", "Next, the office Christmas party. With a gift exchange.", pre=1.0)
add("party_gift", "phl", "This week's theme is: something soft! Next week: something red! Then: something sweet!", mood="happy")
add("party_gift", "usa", "A different gift theme every week?! How many gifts do I need?!", mood="angry")
add("party_gift", "phl", "Just a few. Twenty, maybe thirty.", mood="happy")
add("party_gift", "usa", "I gave someone a red sock. And I got a fruit cake. Again. That's my fourth fruit cake.", mood="sad")
add("party_vk", "n", "And of course... the videoke came out.", pre=1.2)
add("party_vk", "phl", "USA! Your turn! Sing us a Christmas song!", mood="happy")
add("party_vk", "usa", "Okay, okay. Jingle bells, jingle bells, jingle all the way!", mood="happy", sp=1.0, gag="sing")
add("party_vk", "tit", "Ay! Score: sixty-two!", mood="happy", gag="score62")
add("party_vk", "usa", "Sixty-two?! I'm a superstar in America!", mood="angry")
add("party_vk", "tit", "Here, it's a hundred or nothing, anak.", mood="smug")
add("party_vk", "phl", "Watch and learn! JINGLE BELLS! JINGLE ALL THE WAAAY!", mood="happy", gag="sing2")
add("party_vk", "tit", "One hundred! Perfect!", mood="happy", gag="score100")
add("party_vk", "n", "USA's Christmas energy: forty percent.")
add("party_ninong", "n", "And then... USA learned the most dangerous Christmas tradition of all.", pre=1.0)
add("party_ninong", "phl", "USA, you're a ninong now! A godparent! Your godchildren are here to say hello!", mood="happy")
add("party_ninong", "kid", "Mano po, Ninong! Merry Christmas!", mood="happy")
add("party_ninong", "usa", "Aww, just one? That's sweet.", mood="happy")
add("party_ninong", "n", "It was not just one.", pre=0.3)
add("party_ninong", "usa", "Forty-seven?! Where did forty-seven godchildren come from?!", mood="angry")
add("party_ninong", "phl", "And every ninong gives a little gift. Usually money!", mood="happy")
add("party_ninong", "usa", "My wallet... is crying.", mood="sad")
add("party_hide", "n", "So on Christmas morning, USA learned the second tradition: hiding.", pre=1.0)
add("party_hide", "usa", "Shh! If they can't find me, they can't ask for gifts!", mood="sad")
add("party_hide", "kid", "Ninong! We know you're in the closet!", mood="happy")
add("party_hide", "usa", "There is no ninong in this closet! Only... a coat!", mood="angry")
add("party_hide", "n", "USA's Christmas energy: twenty percent.")

# ================= NOCHE BUENA =================
add("noche_table", "n", "December twenty-fourth. Midnight. Noche Buena.", pre=1.4)
add("noche_table", "phl", "Merry Christmas! Ham, queso de bola, lechon, fruit salad... and Filipino spaghetti!", mood="happy")
add("noche_table", "usa", "Why is the spaghetti... sweet? And why are there hot dogs in it?", mood="normal")
add("noche_table", "phl", "Banana ketchup! Just try it.", mood="happy")
add("noche_table", "usa", "Okay... here goes.", mood="normal", pre=0.5)
add("noche_table", "usa", "Oh my gosh. This is the greatest thing I have ever eaten. I want ten plates.", mood="happy", pre=0.5)

# ================= NEW YEAR =================
add("ny_fruits", "n", "And then... New Year's Eve.", pre=1.4)
add("ny_fruits", "phl", "Quick! Twelve round fruits on the table, for twelve months of good luck! And wear polka dots! Round things mean money!", mood="happy")
add("ny_fruits", "usa", "Okay! Grapes, oranges, melons... and I'm basically wearing my own flag. Stripes count?", mood="happy")
add("ny_fruits", "phl", "No.", mood="normal")
add("ny_jump", "n", "Ten. Nine. Eight...", pre=0.6, sp=1.0)
add("ny_jump", "phl", "When the clock strikes midnight... JUMP! So you grow taller!", mood="happy")
add("ny_jump", "usa", "Does that actually work?", mood="normal")
add("ny_jump", "phl", "Just JUMP!", mood="angry")
add("ny_jump", "n", "Happy New Year!", sp=1.1)
add("ny_jump", "usa", "I'm taller! I think! Also, why is everyone blowing horns and banging pots?", mood="happy")
add("ny_jump", "phl", "To scare away bad luck! Make noise! Here, take a torotot!", mood="happy")
add("ny_jump", "n", "USA's ears: zero percent.")

# ================= JANUARY =================
add("jan_over", "usa", "Okay. Christmas is done. New Year is done. I can finally go home.", mood="happy", pre=1.6)
add("jan_over", "phl", "Go home? Christmas isn't over! We still have the Three Kings on January sixth!", mood="happy")
add("jan_over", "usa", "Wh... what?", mood="sad", pre=0.4)
add("jan_over", "n", "USA fainted.", pre=0.2, gag="faint")
add("jan_end", "n", "One hundred and twenty-eight days. Parols, carols, nine dawn masses, forty-seven godchildren, and one very sweet spaghetti.", pre=1.4)
add("jan_end", "phl", "So, USA... did you survive?", mood="happy")
add("jan_end", "usa", "Barely. But... honestly? Best Christmas of my life.", mood="happy")
add("jan_end", "phl", "See you next September!", mood="happy")

# ================= BACK HOME =================
add("home_sept", "n", "Nine months later. Back in America. September first.", pre=1.6)
add("home_sept", "usa", "Okay... the parol is up. The tree is up. Banana ketchup... stocked.", mood="happy")
add("home_sept", "usa", "And now... the song.", mood="smug", gag="song")
add("home_sept", "n", "The Philippines changed USA forever.", pre=0.4)
add("home_ita", "ita", "Ciao! Merry Christmas everybody! Am I late?", mood="happy", pre=1.2)
add("home_ita", "usa", "Italy... it's February.", mood="normal")
add("home_ita", "ita", "Perfect. Right on time... for Italy.", mood="happy")

# ================= OUTRO =================
add("outro_end", "n", "Filipinos: what month do YOU put up your Christmas tree? And Americans... could you survive one hundred and twenty-eight days? Tell us in the comments!", pre=1.2)
add("outro_end", "n", "Like and subscribe... and Maligayang Pasko! Merry Christmas!")
