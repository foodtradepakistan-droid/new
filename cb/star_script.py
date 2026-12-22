"""THE CHRISTMAS STAR THAT VANISHED - a 3D countryballs film (Philippines, Christmas Eve)."""

C = {
    "phl": dict(name="PHILIPPINES", acc=None, voice="af_heart", semi=1, sp=1.03),
    "usa": dict(name="USA", acc=None, voice="am_puck", semi=1, sp=1.05),
    "lol": dict(name="LOLA", acc=None, voice="bf_alice", semi=-2, sp=1.0),
    "jun": dict(name="JUNJUN", acc=None, voice="af_sky", semi=4, sp=0.95),
    "car": dict(name="CAROLERS", acc=None, voice="af_nicole", semi=5, sp=1.05),
    "tit": dict(name="MANG TONYO", acc=None, voice="am_onyx", semi=1, sp=1.05),
    "ceb": dict(name="CEBU COOK", acc=None, voice="pm_alex", semi=0, sp=1.05),
    "ali": dict(name="KUYA ALI", acc=None, voice="am_michael", semi=-1, sp=1.0),
    "mam": dict(name="MAMA", acc=None, voice="af_bella", semi=0, sp=0.95),
    "ita": dict(name="ITALY", acc=None, voice="im_nicola", semi=0, sp=1.05),
}

SAY = [("Noche Buena", "No-cheh Bweh-nah"), ("parol", "pah-roll"), ("Junjun", "Joon-joon"), ("bibingka", "bee-bing-kah"), ("lechon", "leh-chon"),
       ("carabaos", "kah-rah-bows"), ("Carabaos", "Kah-rah-bows"), ("Pampanga", "Pahm-pahng-ah"), ("Cebu", "Seh-boo"), ("Davao", "Dah-vow"),
       ("Mount Apo", "Mount Ah-poh"), ("jeepney", "jeep-nee"), ("Bayad po", "Bah-yad poh"), ("Kain na", "Kah-in nah"), ("Lola", "Loh-lah"),
       ("Salaam", "Sah-lahm"), ("Eid", "Eed"), ("Buon Natale", "Bwon Nah-tah-leh"), ("Maligayang Pasko", "Mah-lee-gah-yahng Pahs-koh"),
       ("po.", "poh."), ("Mang Tonyo", "Mahng Tohn-yoh"), ("Tita", "Tee-tah"), ("durian", "doo-ree-an"), ("Durian", "Doo-ree-an"), ("Mindanao", "Min-dah-now")]

L = []


def add(shot, spk, text, pre=0.3, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))


# ================= COLD OPEN (6:00 PM) =================
add("cold_star", "n", "It's Christmas Eve in the Philippines. And the biggest star in the village is about to light up.", pre=1.0, cam="star")
add("cold_star", "jun", "Will it be very bright? Can you see it from the sky?", mood="happy")
add("cold_star", "phl", "From the moon, Junjun! Ready? Three... two... one!", mood="happy")
add("cold_gone", "usa", "Uh... is it supposed to do that?", mood="shock", pre=2.4, gag="dark")
add("cold_gone", "phl", "WHERE IS MY STAR?!", mood="angry", cam="face")
add("cold_gone", "n", "Somebody took the star. And there are only six hours left until midnight.", pre=0.4)
add("title_card", "n", "The Christmas Star That Vanished.", pre=1.2)

# ================= THE VILLAGE =================
add("vil_plaza", "lol", "No star, no Noche Buena!", mood="angry", pre=2.2)
add("vil_plaza", "usa", "What's Noche Buena?", mood="normal")
add("vil_plaza", "phl", "The midnight feast! Ham, lechon, sweet spaghetti, and everyone you love... around one table.", mood="happy")
add("vil_plaza", "usa", "Okay. This is now an emergency.", mood="shock", punch=1)
add("vil_parol", "n", "In the Philippines, the Christmas star is called a parol. It stands for the star that led the wise men to Bethlehem. Every home hangs one by the window... so that nobody gets lost on the way.", pre=0.6, cam="parol")
add("vil_clue", "usa", "Hey! Look at the ground! A clue!", mood="happy", pre=0.8)
add("vil_clue", "phl", "Tracks. Small ones. Whoever took the star... was little. And round.", mood="normal", clue=1, cam="track")
add("vil_clue", "usa", "Round? Philippines... we are ALL round.", mood="smug", punch=1)
add("vil_clue", "lol", "And one slice of my bibingka is missing too!", mood="angry")
add("vil_clue", "phl", "A thief with good taste.", mood="smug")
add("vil_quiz", "n", "So, who took the star? Make your guess now. The answer is coming... but not yet.", pre=0.6, quiz=dict(q="WHO TOOK THE STAR?", opts=["USA", "LOLA", "THE STAR MAKER", "SOMEONE ELSE"], ans=-1))
add("vil_carol", "car", "We wish you a merry Christmas! We wish you a merry Christmas!", mood="happy", pre=4.2)
add("vil_carol", "usa", "Kids, not now! We are chasing a criminal!", mood="angry")
add("vil_carol", "car", "Gift money first, po.", mood="smug")
add("vil_carol", "phl", "Never argue with carolers. Just pay.", mood="normal")
add("vil_carol", "usa", "HEY! That was my only twenty!", mood="shock", pre=0.6, punch=1)
add("vil_carol", "car", "Someone small passed by with a very big sack. He told us, sing loud tonight. Somebody up there is listening.", mood="normal", pre=0.5)
add("vil_carol", "phl", "Up there? Up... where?", mood="normal", pre=0.4)
add("vil_jeep", "phl", "I know where to start. The best star makers in the whole country live in Pampanga!", mood="happy", pre=0.9)
add("vil_jeep", "usa", "That's hours away! We only have six!", mood="sad")
add("vil_jeep", "lol", "Take my jeepney.", mood="smug", cam="jeep")
add("vil_jeep", "usa", "Why is it tied to two water buffaloes?", mood="normal")
add("vil_jeep", "phl", "Carabaos. In America, Santa has reindeer. Here, Lola has these.", mood="smug")
add("vil_jeep", "usa", "But carabaos can't FLY!", mood="shock")

# ================= FLYING =================
add("fly_one", "usa", "THEY CAN FLY! WHY CAN THEY FLY?!", mood="shock", pre=1.6, gag="scream")
add("fly_one", "phl", "It's Christmas! Bayad po!", mood="happy")
add("fly_one", "usa", "What?", mood="normal")
add("fly_one", "phl", "The fare. Please pass it to the driver.", mood="happy")
add("fly_one", "usa", "We are in the SKY! There IS no driver!", mood="shock", punch=1)
add("fly_isle", "usa", "Wow. How many islands are down there?", mood="happy", pre=0.6, cam="islands", quiz=dict(q="HOW MANY ISLANDS IN THE PHILIPPINES?", opts=["1,000", "7,641", "20,000"], ans=1))
add("fly_isle", "n", "Seven thousand, six hundred and forty-one islands. One flying jeepney. And zero seat belts.", pre=4.2, reveal=True, cam="islands")

# ================= PAMPANGA =================
add("pam_wow", "n", "San Fernando, Pampanga. The Christmas capital of the Philippines.", pre=1.4, place="SAN FERNANDO, PAMPANGA", cam="lantern")
add("pam_wow", "usa", "Whoa... that is not a lantern. That is a spaceship.", mood="shock")
add("pam_wow", "tit", "Good evening! You like my star? As tall as a house. Thousands of lights. And every single one can dance.", mood="happy", cam="lantern")
add("pam_wow", "tit", "My grandfather made stars from bamboo and paper, with one candle inside. Now, we have computers. But it is still the same star.", mood="happy", pre=0.5)
add("pam_talk", "phl", "Mang Tonyo. Where were you at six o'clock?", mood="angry", pre=0.8)
add("pam_talk", "tit", "Here! I have been here for three months! I have not slept since September!", mood="shock")
add("pam_talk", "usa", "Honestly? That's a really strong alibi.", mood="normal", punch=1)
add("pam_talk", "tit", "But this morning, a little one came to my workshop. He asked me something strange.", mood="normal", pre=0.6)
add("pam_talk", "tit", "He asked... how do you make a star bright enough to see from an airplane?", mood="normal")
add("pam_talk", "phl", "From an airplane?", mood="shock")
add("pam_talk", "tit", "I gave him an old battery. He said, thank you po. Very polite, for a thief.", mood="happy", clue=2)
add("pam_note", "tit", "And look. He dropped this paper.", mood="normal", pre=0.6, cam="note")
add("pam_note", "usa", "It's a list! One: see the giant lantern. Two: eat lechon in Cebu. Three: try the fruit in Davao.", mood="happy", cam="note")
add("pam_note", "phl", "It's his escape plan! He's going to Cebu!", mood="angry")
add("pam_note", "tit", "Take this little lantern with you. A star, for the road.", mood="happy")

# ================= CEBU =================
add("ceb_beach", "n", "Cebu. Half past eight. The whole island smells like dinner.", pre=1.6, place="CEBU, VISAYAS", cam="beach")
add("ceb_beach", "ceb", "Welcome, welcome! Eat first. Questions later.", mood="happy")
add("ceb_beach", "phl", "We're chasing a thief!", mood="angry")
add("ceb_beach", "ceb", "Nobody can chase a thief on an empty stomach.", mood="smug")
add("ceb_eat", "phl", "USA! We are supposed to be investigating!", mood="angry", pre=1.0)
add("ceb_eat", "usa", "I AM investigating. I'm questioning the lechon. So far... it's very crispy.", mood="happy", punch=1, cam="lechon")
add("ceb_talk", "ceb", "Wait. Let me see that paper. I know this handwriting.", mood="normal", pre=0.8)
add("ceb_talk", "ceb", "A nurse. She bought lechon here every single Christmas. Then she left... to work abroad.", mood="sad")
add("ceb_talk", "phl", "So the paper isn't his. It's his mother's.", mood="sad")
add("ceb_ofw", "n", "More than two million Filipinos work in other countries. Nurses. Sailors. Builders. Caregivers. At Christmas they send home money, and boxes full of gifts. Everything... except themselves.", pre=0.8, cam="sea", sp=0.92)
add("ceb_ofw", "usa", "So some families have Christmas... through a phone?", mood="sad", pre=0.7)
add("ceb_ofw", "phl", "Every year.", mood="sad", pre=0.5)
add("ceb_ofw", "ceb", "Take a whole lechon with you. No child should wait for Christmas hungry.", mood="happy", pre=0.6)
add("ceb_ofw", "usa", "This is the best investigation of my life.", mood="happy", punch=1)

# ================= STORM =================
add("sto_fly", "phl", "Next stop, Davao! Hold on, the weather is changing!", mood="shock", pre=1.4)
add("sto_fly", "usa", "WHY IS THE LECHON WEARING THE ONLY SEAT BELT?!", mood="shock", gag="thunder")
add("sto_fly", "phl", "Because the lechon is important!", mood="angry", punch=1)
add("sto_fly", "usa", "MORE IMPORTANT THAN ME?!", mood="shock")
add("sto_fly", "phl", "It's Christmas, USA. Don't make me choose.", mood="smug", punch=1)

# ================= DAVAO =================
add("dav_wow", "n", "Davao, in Mindanao. At the foot of Mount Apo, the highest mountain in the country.", pre=1.6, place="DAVAO, MINDANAO", cam="apo")
add("dav_wow", "ali", "Salaam, my friends! You look lost. And wet.", mood="happy")
add("dav_fruit", "usa", "Sorry, but... what is that SMELL?", mood="shock", pre=0.7)
add("dav_fruit", "ali", "Durian! The king of fruits. It smells like trouble, and it tastes like heaven.", mood="happy", cam="durian")
add("dav_fruit", "usa", "It tastes like vanilla custard... that made some very bad decisions.", mood="normal", punch=1)
add("dav_eid", "usa", "So, do you celebrate Christmas too?", mood="normal", pre=0.7)
add("dav_eid", "ali", "My family is Muslim. But a neighbor is a neighbor. At Christmas, I watch over her house. At Eid, she watches over mine.", mood="happy")
add("dav_eid", "ali", "And both times... we eat.", mood="smug", punch=1)
add("dav_radio", "ali", "But listen. The radio says there is a plane in the sky tonight, full of workers coming home. It's circling your island.", mood="normal", pre=0.8, cam="radio")
add("dav_radio", "phl", "Circling? Why?", mood="shock")
add("dav_radio", "ali", "Clouds. And the power is out. The pilot cannot see where to land. If they can't find the island by midnight... they have to turn back.", mood="sad")
add("dav_truth", "usa", "Philippines. Turn the paper over.", mood="sad", pre=1.0, cam="drawing")
add("dav_truth", "phl", "It says... Mama, follow the star. Love... Junjun.", mood="sad", pre=0.7, clue=3, cam="drawing", sp=0.88)
add("dav_truth", "usa", "The little kid. From the village.", mood="sad", pre=0.8)
add("dav_truth", "phl", "He wasn't stealing Christmas. He was trying to bring it home.", mood="sad", pre=0.5, sp=0.92)
add("dav_truth", "ali", "Then why are you still standing here? Take the fruit, and GO!", mood="angry", pre=0.7)

# ================= RACE HOME / THE HILL =================
add("rac_fly", "n", "Eleven twenty. Forty minutes to midnight. And somewhere above the clouds... the plane is running out of time.", pre=1.2, cam="race")
add("rac_fly", "usa", "There! On the hill above the village! I see a light!", mood="shock")
add("hil_jun", "phl", "Junjun?", mood="sad", pre=2.0)
add("hil_jun", "jun", "I'm sorry. I didn't want to steal it. I only wanted to borrow it.", mood="sad", pre=0.6)
add("hil_jun", "jun", "Mama always says, next year. Three Christmases, next year. But this time she said... tonight.", mood="sad", pre=0.6)
add("hil_jun", "jun", "So I brought her the biggest star. But the battery is dying. She can't see me.", mood="sad", pre=0.5, gag="dim")
add("hil_jun", "phl", "How long have you been up here all alone?", mood="sad", pre=0.7)
add("hil_jun", "jun", "Since six o'clock. I saved her a slice of bibingka.", mood="sad", pre=0.5, cam="bibingka", sp=0.88)
add("hil_cry", "usa", "I'm not crying. It's the durian.", mood="cry", pre=1.6, punch=1)
add("hil_plan", "jun", "Listen! It's her plane! Mama! MAMA!", mood="shock", pre=1.2, gag="plane")
add("hil_plan", "usa", "It's flying past. It can't see us!", mood="sad")
add("hil_plan", "phl", "One star is not enough.", mood="angry", pre=0.6)
add("hil_plan", "usa", "Then how many do we need?", mood="sad")
add("hil_plan", "phl", "All of them.", mood="angry", pre=0.9, cam="face", sp=0.85)

# ================= THE LIGHTS =================
add("lit_call", "phl", "LOLA! WAKE UP THE WHOLE VILLAGE! Every candle! Every lamp! Every star!", mood="shock", pre=0.9)
add("lit_vil", "lol", "You heard her! Hang them high!", mood="happy", pre=0.6)
add("lit_vil", "n", "One window lit up. Then the next. Then the whole street.", pre=0.8, gag="street", sp=0.92)
add("lit_pam", "tit", "Turn the big one to the sky! Tonight, we don't sleep either!", mood="happy", pre=1.2)
add("lit_ceb", "ceb", "Every fire on the beach! Make it bright!", mood="happy", pre=0.9)
add("lit_dav", "ali", "For my neighbor's boy. All the lights. All of them!", mood="happy", pre=0.9)
add("lit_map", "n", "From Luzon... to the Visayas... to Mindanao. Island after island after island. Until the whole country... was one star.", pre=1.4, cam="map", gag="map", sp=0.85)
add("lit_plane", "jun", "Mama! This way! Follow the star!", mood="happy", pre=3.4)
add("lit_plane", "usa", "It's turning! IT'S TURNING!", mood="happy", pre=1.2, gag="turn")

# ================= HOME =================
add("hom_door", "mam", "Junjun?", mood="sad", pre=3.2)
add("hom_door", "jun", "Mama?", mood="sad", pre=1.0)
add("hom_hug", "mam", "I was so high up. And everything was dark. And then I saw a star... and I knew. That's home.", mood="cry", pre=2.6, sp=0.88)
add("hom_hug", "jun", "Are you hungry? I saved you bibingka.", mood="cry", pre=0.9, sp=0.9)
add("hom_hug", "mam", "It's the best thing I have ever tasted.", mood="cry", pre=0.8, sp=0.9)
add("hom_bell", "lol", "Midnight! Enough crying! Kain na! Everybody, let's EAT!", mood="happy", pre=1.8, gag="bell")

# ================= NOCHE BUENA =================
add("noc_table", "n", "Noche Buena. Twelve o'clock. Everyone, around one table.", pre=1.4, cam="table")
add("noc_table", "mam", "Wait. A lantern from Pampanga. Lechon from Cebu. Fruit from Davao. That's... my list.", mood="shock", pre=0.6)
add("noc_table", "phl", "What was it for?", mood="normal")
add("noc_table", "mam", "Everything I promised Junjun we would do together, when I came home.", mood="happy", pre=0.5)
add("noc_table", "jun", "We did all of it in one night!", mood="happy")
add("noc_usa", "usa", "Hi, Mom. No, no, nothing's wrong. I just wanted to hear your voice. Merry Christmas.", mood="happy", pre=1.4, cam="phone")
add("noc_usa", "usa", "Now I get it. Why your Christmas is four months long.", mood="happy", pre=1.0)
add("noc_usa", "phl", "We're not waiting for presents. We're waiting for people.", mood="happy", pre=0.5, sp=0.92)
add("noc_star", "phl", "Come on, Junjun. Let's put the star back where it belongs.", mood="happy", pre=1.2)
add("noc_star", "jun", "Three... two... one!", mood="happy", pre=0.8)
add("noc_star", "n", "The star was never really missing. It was exactly where it was needed most.", pre=3.6, gag="relight", cam="relight", sp=0.88)
add("noc_ita", "ita", "Buon Natale! I'm sorry I'm late! Did I miss dinner?", mood="happy", pre=1.6)
add("noc_ita", "lol", "In this house? There is always one more plate.", mood="smug", pre=0.5, punch=1)

# ================= OUTRO =================
add("out_end", "n", "If someone you love can't come home this year, write their name in the comments. And send them this star.", pre=1.6, cam="out")
add("out_end", "phl", "Maligayang Pasko! Merry Christmas, from all seven thousand, six hundred and forty-one islands!", mood="happy", pre=0.6, cam="out")
