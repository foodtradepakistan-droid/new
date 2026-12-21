"""COUNTRYBALLS: USA & Philippines visit FRANCE for the first time."""

C = {
    "fra": dict(name="FRANCE", acc="beret", voice="ff_siwis", semi=-1, sp=0.98),
    "usa": dict(name="USA", acc=None, voice="am_puck", semi=1, sp=1.06),
    "phl": dict(name="PHILIPPINES", acc=None, voice="af_heart", semi=1, sp=1.04),
    "ita": dict(name="ITALY", acc="chef", voice="im_nicola", semi=0, sp=1.08),
}

SAY = [("Bonjour", "Bon-zhoor"), ("bonjour", "bon-zhoor"), ("BONJOUR", "BON-ZHOOR"), ("po!", "poh!"), ("Merci", "Mair-see"), ("merci", "mair-see"),
       ("croissant", "kwa-sahn"), ("Croissant", "Kwa-sahn"), ("baguette", "bag-ett"), ("baguettes", "bag-etts"), ("Baguette", "Bag-ett"),
       ("l'addition", "lah-dee-see-ohn"), ("grève", "grev"), ("GRÈVE", "GREV"), ("Annulé", "Ah-noo-lay"), ("escargots", "es-car-go"),
       ("balut", "bah-loot"), ("Balut", "Bah-loot"), ("Mon Dieu", "Mohn Dyuh"), ("Sacré bleu", "Sa-cray bluh"), ("Oui", "Wee"), ("oui", "wee"),
       ("Non", "Nohn"), ("NON", "NOHN"), ("Ciao", "Chow"), ("adobo", "ah-doh-boh"), ("Lafayette", "Lah-fay-ett"), ("Au revoir", "Oh ruh-vwahr"),
       ("Bon appétit", "Bon ah-pay-tee"), ("pandesal", "pahn-deh-sahl"), ("s'il vous plaît", "seel voo pleh"), ("magnifique", "mahn-yee-feek"), ("Louvre", "Loov-ruh"), ("Eiffel", "Eye-fel"), ("Ay", "Eye"), ("videoke", "vee-dee-oh-kay"), ("ze ", "zuh "), ("Zis", "Ziss"), ("la bise", "lah beez"), ("Napoleon", "Nah-poh-lee-un"), ("Zat", "Zat")]

L = []


def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))


# ================= COLD OPEN =================
add("cold_out", "n", "Day one in France. And USA already got kicked out of a bakery.", pre=0.8, gag="kick")
add("cold_out", "fra", "NON! Out!", mood="angry")
add("cold_out", "usa", "I just asked for a croissant!", mood="angry")
add("cold_out", "n", "How did it come to this? Let's rewind.", pre=0.4, gag="rewind")

# ================= HOOK / TITLE =================
add("hook_plane", "n", "USA and the Philippines are going on their first trip to France. Seven days. One country. And eleven rules nobody told them about.", pre=1.2)
add("hook_plane", "usa", "France! Croissants, the Eiffel Tower, berets... how hard can it be?", mood="happy")
add("hook_plane", "phl", "I made a list! I googled everything!", mood="happy")
add("hook_plane", "n", "Spoiler: it was very hard.", pre=0.3)
add("title_card", "n", "Countryballs. Welcome to France.", pre=0.9)

# ================= RULE 1: BONJOUR =================
add("r1_bakery", "n", "Rule number one.", pre=1.2, rnd=1)
add("r1_bakery", "usa", "Hey! One croissant, please!", mood="happy", pre=0.8)
add("r1_bakery", "fra", "Hm.", mood="normal", pre=0.3)
add("r1_bakery", "usa", "Hello? Croissant? I have money!", mood="normal")
add("r1_bakery", "fra", "In France... first, you say BONJOUR. Then we talk.", mood="angry")
add("r1_bakery", "n", "In France, walking into a shop without saying bonjour is considered very rude.", pre=0.3)
add("r1_bakery", "phl", "Bonjour po!", mood="happy", pre=0.5, gag="po")
add("r1_bakery", "fra", "Oh! Bonjour! So polite! Here, a croissant. For free.", mood="happy")
add("r1_bakery", "usa", "WHAT?! Philippines gets a free croissant?!", mood="angry")
add("r1_bakery", "phl", "Filipinos say po to everyone. Even to bakers.", mood="smug")

# ================= RULE 2: LA BISE =================
add("rb_bise", "n", "Rule number two.", pre=1.2, rnd=2)
add("rb_bise", "fra", "Bonjour, my friends! Come here!", mood="happy", pre=0.8, gag="kiss")
add("rb_bise", "n", "In France, friends often greet each other with la bise. Little kisses on the cheeks.", pre=0.3)
add("rb_bise", "usa", "Whoa, whoa! One kiss? Two? How many?!", mood="angry")
add("rb_bise", "fra", "It depends on ze region. One, two, three... in some places, four!", mood="smug", gag="count")
add("rb_bise", "usa", "FOUR?! I'll just do a handshake.", mood="sad")
add("rb_bise", "phl", "In the Philippines, we do mano po. You take the elder's hand... and touch it to your forehead.", mood="happy", gag="mano")
add("rb_bise", "fra", "Oh! Zat is... very respectful. I am touched.", mood="happy")
add("rb_bise", "usa", "Can we just high-five? Please?", mood="sad")

# ================= RULE 2: BAGUETTE =================
add("r2_bread", "n", "Rule number three.", pre=1.2, rnd=3)
add("r2_bread", "fra", "Every day, you buy a fresh baguette. Every. Single. Day.", mood="normal", pre=0.8)
add("r2_bread", "usa", "Can't I just buy a big bag of sliced bread for the week?", mood="normal")
add("r2_bread", "fra", "Sliced. Bread. For. Ze. Week.", mood="angry", gag="shock")
add("r2_bread", "n", "France bakes around six billion baguettes a year. And in twenty twenty-two, the baguette was added to UNESCO's world heritage list.", pre=0.3, gag="unesco")
add("r2_bread", "phl", "Like our pandesal! We buy it warm every morning!", mood="happy")
add("r2_bread", "fra", "Finally... someone who understands.", mood="happy")

# ================= RULE 3: CHEESE =================
add("r3_cheese", "n", "Rule number four.", pre=1.2, rnd=4)
add("r3_cheese", "usa", "Cheese! I love cheese! I'll take the orange one. In slices. Wrapped in plastic.", mood="happy", pre=0.8)
add("r3_cheese", "fra", "Zis is not cheese. Zis is a crime.", mood="angry")
add("r3_cheese", "fra", "Quick question. How many kinds of cheese does France have?", mood="smug", quiz=dict(q="HOW MANY FRENCH CHEESES?", opts=["50", "400", "1,000+"], ans=2))
add("r3_cheese", "n", "More than one thousand. Some say over twelve hundred. A different cheese for every day... for over three years.", pre=0.2, reveal=True)
add("r3_cheese", "usa", "I need to lie down.", mood="sad")
add("r3_cheese", "phl", "We also have cheese! On our ice cream! And in our spaghetti!", mood="happy")
add("r3_cheese", "fra", "On... ice cream?", mood="normal")
add("r3_cheese", "phl", "Cheese ice cream. Very popular.", mood="happy")
add("r3_cheese", "fra", "Mon Dieu.", mood="sad")

# ================= RULE 4: LUNCH =================
add("r4_lunch", "n", "Rule number five.", pre=1.2, rnd=5)
add("r4_lunch", "usa", "Okay! Quick lunch, twenty minutes, then the Louvre!", mood="happy", pre=0.8)
add("r4_lunch", "fra", "Twenty minutes? Lunch is two hours. Starter. Main. Cheese. Dessert. Coffee. Conversation.", mood="smug", gag="clock")
add("r4_lunch", "n", "Two hours later... USA wanted to pay.", pre=0.4)
add("r4_lunch", "usa", "Excuse me! Waiter! The check, please!", mood="normal")
add("r4_lunch", "n", "In France, the waiter won't bring the bill until you ask for it. Rushing you would be rude.", pre=0.3)
add("r4_lunch", "usa", "I'm asking! I've been asking for forty minutes!", mood="angry")
add("r4_lunch", "phl", "Just say it in French: l'addition, s'il vous plaît!", mood="happy")
add("r4_lunch", "fra", "Ah, l'addition! Of course! Right away.", mood="happy", gag="bill")
add("r4_lunch", "usa", "...I hate how much I loved that lunch.", mood="sad")

# ================= RULE 5: STRIKE =================
add("r5_strike", "n", "Rule number six.", pre=1.2, rnd=6)
add("r5_strike", "usa", "Okay, train to the Eiffel Tower. Platform three...", mood="happy", pre=0.8)
add("r5_strike", "n", "Cancelled. Cancelled. Cancelled. Cancelled.", sp=1.0, gag="board")
add("r5_strike", "fra", "Ah, yes. Grève. Ze strike.", mood="smug")
add("r5_strike", "usa", "Who's on strike?!", mood="angry")
add("r5_strike", "fra", "Ze trains. Ze buses. Maybe ze bakery. I don't know, it's Tuesday.", mood="smug")
add("r5_strike", "n", "Strikes and protests are a big part of French life. The French are famous for standing up for their rights.", pre=0.3)
add("r5_strike", "phl", "Okay! We walk! Filipinos are used to traffic!", mood="happy")
add("r5_strike", "usa", "It's five kilometers!", mood="angry")
add("r5_strike", "phl", "That's nothing. In Manila, five kilometers takes three hours anyway.", mood="smug")

# ================= RULE 6: SNAILS vs BALUT =================
add("r6_snail", "n", "Rule number seven.", pre=1.2, rnd=7)
add("r6_snail", "fra", "Tonight, a French classic. Escargots! Snails, with garlic and butter.", mood="happy", pre=0.8)
add("r6_snail", "usa", "Snails?! You eat SNAILS?!", mood="angry")
add("r6_snail", "fra", "And frog legs. Very delicate.", mood="smug")
add("r6_snail", "phl", "Ooh! My turn. I brought something from home too. Balut!", mood="happy", gag="balut")
add("r6_snail", "fra", "An egg? How cute.", mood="happy")
add("r6_snail", "n", "Balut: a fertilized duck egg, boiled. A famous Filipino street food. And yes... there's a little duck inside.", pre=0.3)
add("r6_snail", "fra", "Wait. A little... duck?", mood="normal", pre=0.4)
add("r6_snail", "n", "France fainted.", pre=0.2, gag="faint")
add("r6_snail", "usa", "Philippines... you just defeated France. With an egg.", mood="happy")

# ================= RULE 8: NAPOLEON =================
add("rn_napo", "n", "Rule number eight.", pre=1.2, rnd=8)
add("rn_napo", "usa", "Hey, is that a statue of Napoleon? The tiny guy?", mood="happy", pre=0.8)
add("rn_napo", "fra", "TINY?! Careful, American.", mood="angry")
add("rn_napo", "phl", "Quiz time! Was Napoleon actually short?", mood="happy", quiz=dict(q="WAS NAPOLEON SHORT?", opts=["YES", "NO"], ans=1))
add("rn_napo", "n", "No! He was about five foot seven, around one hundred seventy centimeters. Average for his time. The short myth came partly from old British cartoons... and a mix-up between French and English inches.", pre=0.2, reveal=True, gag="height")
add("rn_napo", "fra", "Ze British. Always ze British.", mood="angry")
add("rn_napo", "usa", "So he was just... average.", mood="normal")
add("rn_napo", "fra", "He was average... at being EMPEROR.", mood="smug")

# ================= RULE 7: EIFFEL TOWER =================
add("r7_tower", "n", "Rule number nine.", pre=1.2, rnd=9)
add("r7_tower", "usa", "Finally! The Eiffel Tower! It's beautiful!", mood="happy", pre=0.8)
add("r7_tower", "fra", "Now, yes. But when it was built in eighteen eighty-nine, many Parisians hated it. It was supposed to be taken down after twenty years.", mood="normal")
add("r7_tower", "phl", "Okay, quiz! Does the Eiffel Tower get taller in the summer?", mood="happy", quiz=dict(q="DOES IT GROW IN SUMMER?", opts=["YES", "NO"], ans=0))
add("r7_tower", "n", "Yes! The iron expands in the heat. On hot days, the top can move about fifteen centimeters.", pre=0.2, reveal=True, gag="grow")
add("r7_tower", "usa", "The tower is on summer vacation too.", mood="happy")

# ================= RULE 8: LIBERTY =================
add("r8_liberty", "n", "Rule number ten.", pre=1.2, rnd=10)
add("r8_liberty", "usa", "Okay, France is cool. But my Statue of Liberty is cooler.", mood="smug", pre=0.8)
add("r8_liberty", "fra", "Your statue? Who do you think gave it to you?", mood="smug")
add("r8_liberty", "n", "The Statue of Liberty was a gift from France, shipped across the ocean in hundreds of pieces, and opened in eighteen eighty-six.", pre=0.3, gag="ship")
add("r8_liberty", "fra", "And who helped you win your independence? France.", mood="smug")
add("r8_liberty", "usa", "Huh.", mood="normal", pre=0.4)
add("r8_liberty", "usa", "Merci.", mood="sad")

# ================= RULE 9: MOST VISITED =================
add("r9_crowd", "n", "Rule number eleven. The last one.", pre=1.2, rnd=11)
add("r9_crowd", "phl", "Why are there so many tourists everywhere?", mood="normal", pre=0.8)
add("r9_crowd", "fra", "Because France is the most visited country in the world. Around one hundred million visitors a year.", mood="smug", gag="count")
add("r9_crowd", "usa", "One hundred million? That's almost every person in the Philippines... visiting at the same time!", mood="happy")
add("r9_crowd", "phl", "Not possible. We would all be at the mall.", mood="smug")

# ================= ENDING: FRANCE VISITS PH =================
add("end_bye", "n", "Day seven. Time to go home.", pre=1.4)
add("end_bye", "fra", "So, USA... did you learn ze rules?", mood="happy")
add("end_bye", "usa", "Bonjour first. Kisses on the cheek. Fresh bread daily. Two-hour lunch. Ask for the bill. Bring walking shoes. And never... eat the egg.", mood="happy")
add("end_bye", "phl", "France, come visit us next! The Philippines!", mood="happy")
add("end_ph", "n", "One month later. Manila.", pre=1.4)
add("end_ph", "fra", "Okay, Philippines... what are ze rules here?", mood="normal")
add("end_ph", "phl", "Rule one: eat. Rule two: eat again. Rule three: sing videoke until two A.M.", mood="happy")
add("end_ph", "fra", "Videoke? What is... oh. Oh no. Zis is... magnifique!", mood="happy", gag="sing")
add("end_ph", "n", "France sang for six hours straight.", pre=0.4)
add("end_ph", "fra", "Bonjour po! One more song!", mood="happy")
add("end_ita", "ita", "Ciao! Did I miss the trip to France?", mood="happy", pre=1.2)
add("end_ita", "usa", "Italy... you're France's neighbor. You could have walked.", mood="normal")
add("end_ita", "ita", "Exactly. Right on time... for Italy.", mood="happy")

# ================= OUTRO =================
add("outro_end", "n", "Which French rule would YOU break first? Tell us in the comments!", pre=1.2)
add("outro_end", "n", "And if you'd eat the balut... like and subscribe. Au revoir!")

PUNCH = {"Filipinos say po to everyone. Even to bakers.": "😂", "Sliced. Bread. For. Ze. Week.": "💀", "Zis is not cheese. Zis is a crime.": "💀",
         "Mon Dieu.": "😭", "...I hate how much I loved that lunch.": "😂", "Ze trains. Ze buses. Maybe ze bakery. I don't know, it's Tuesday.": "🪧😂",
         "That's nothing. In Manila, five kilometers takes three hours anyway.": "🚗💀", "France fainted.": "💀", "Philippines... you just defeated France. With an egg.": "🥚🏆",
         "The tower is on summer vacation too.": "😂", "Merci.": "🗽😭", "Not possible. We would all be at the mall.": "😂", "Exactly. Right on time... for Italy.": "🛵😂",
         "I need to lie down.": "🧀💀", "WHAT?! Philippines gets a free croissant?!": "🥐😤"}
for l in L:
    if l["text"] in PUNCH:
        l["punch"] = PUNCH[l["text"]]
PUNCH.update({"FOUR?! I'll just do a handshake.": "😳", "Can we just high-five? Please?": "🙏😂", "Ze British. Always ze British.": "🇬🇧😤",
              "He was average... at being EMPEROR.": "👑"})
for l in L:
    if l["text"] in PUNCH:
        l["punch"] = PUNCH[l["text"]]
