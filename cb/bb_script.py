"""COUNTRYBALLS: Philippines vs USA - who is the bigger basketball lover? (judge: Canada)"""

C = {
    "phl": dict(name="PHILIPPINES", acc=None, voice="af_heart", semi=1, sp=1.04),
    "usa": dict(name="USA", acc=None, voice="am_puck", semi=1, sp=1.06),
    "can": dict(name="JUDGE CANADA", acc="wig", voice="am_adam", semi=-1, sp=1.0),
    "lol": dict(name="LOLA", acc=None, voice="bf_alice", semi=-3, sp=1.05),
    "kid": dict(name="BARANGAY", acc=None, voice="af_sky", semi=5, sp=1.1),
}

SAY = [("Massachusetts", "Massa-chew-setts"), ("PBA", "P B A"), ("NBA", "N B A"), ("FIBA", "Fee-bah"), ("Gilas", "Gee-lahs"),
       ("tsinelas", "chee-neh-lahs"), ("Tsinelas", "Chee-neh-lahs"), ("barangay", "bah-rahng-guy"), ("Lola", "Loh-lah"),
       ("ARAY KO", "AH-RYE KOH"), ("Ay", "Eye"), ("P.M.", "P M"), ("Pilipinas", "Pee-lee-pee-nahs")]

L = []


def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))


# ================= COLD OPEN (flash-forward) =================
add("cold_ring", "n", "USA drives in... goes up for the dunk...", pre=0.8, gag="dunk")
add("cold_ring", "n", "...and the whole ring falls off the electric post.", pre=0.3, gag="fall")
add("cold_ring", "usa", "WHAT?!", mood="angry")
add("cold_ring", "lol", "That ring is older than me!", mood="angry")
add("cold_ring", "n", "Wait. How did we even get here? Let's rewind.", pre=0.5, gag="rewind")

# ================= HOOK =================
add("hook_face", "n", "Two countries. One ball. And a question that started a war in the comments.", pre=1.2)
add("hook_face", "usa", "Basketball is AMERICAN! I invented it!", mood="angry")
add("hook_face", "phl", "And I LOVE it more than you!", mood="angry")
add("hook_face", "can", "Order! Order! We settle this the fair way. Seven rounds. One winner.", mood="normal")
add("hook_face", "n", "Seven rounds. History. Leagues. Courts. Gear. Fans. Trophies. And one final game... in a barangay court.", pre=0.3)
add("hook_face", "n", "Philippines versus USA. Who is the bigger basketball lover? Let's find out.", pre=0.4)
add("title_card", "n", "Countryballs. Basketball Battle.", pre=0.9)

# ================= ROUND 1: HISTORY =================
add("r1_intro", "can", "Round one: History. USA, you go first.", mood="normal", pre=1.4, rnd=1)
add("r1_intro", "can", "Each round is worth one point. Highest score wins. And no flopping.", mood="normal")
add("r1_intro", "usa", "I never flop!", mood="angry")
add("r1_intro", "phl", "You flop ALL the time.", mood="smug")
add("r1_story", "usa", "Eighteen ninety-one. Springfield, Massachusetts. A teacher nails two peach baskets to a gym wall... and basketball is born. In America!", mood="smug", pre=0.5)
add("r1_story", "usa", "Real peach baskets! After every basket, someone had to climb a ladder to get the ball out!", mood="happy")
add("r1_story", "phl", "Wait... nobody thought of cutting the bottom off?", mood="normal")
add("r1_story", "usa", "Not for years.", mood="sad")
add("r1_story", "phl", "Okay, but who brought it to the Philippines? You did! American teachers, in the early nineteen hundreds.", mood="happy")
add("r1_story", "phl", "And we NEVER gave it back.", mood="smug")
add("r1_judge", "usa", "That's... technically true.", mood="normal", pre=0.5)
add("r1_judge", "can", "Point to USA. Oh, and one small detail... the man who invented basketball? He was born in Canada. Just saying.", mood="smug", point="usa")
add("r1_judge", "usa", "CANADA!", mood="angry")
add("r1_judge", "can", "Sorry.", mood="normal")

# ================= ROUND 2: LEAGUES =================
add("r2_intro", "can", "Round two: Pro leagues.", mood="normal", pre=1.4, rnd=2)
add("r2_cards", "usa", "The NBA! The richest basketball league on the planet. Billion-dollar teams. Superstar players. Watched all over the world!", mood="happy", pre=0.5)
add("r2_cards", "phl", "The PBA! Founded in nineteen seventy-five. The first professional basketball league in all of Asia!", mood="happy")
add("r2_cards", "phl", "Our players are superstars too. They do shampoo commercials, cooking shows... some even become senators!", mood="smug")
add("r2_cards", "phl", "And our crowds? Drums, banners, air horns. Every PBA game feels like a fiesta.", mood="happy")
add("r2_cards", "usa", "We have a kiss cam.", mood="smug")
add("r2_cards", "phl", "We have a videoke cam.", mood="smug")
add("r2_cards", "usa", "Our players fly in private jets.", mood="smug")
add("r2_judge", "can", "Bigger league, bigger money. Point to USA.", mood="normal", pre=0.5, point="usa")
add("r2_judge", "phl", "Hmph. The round isn't over.", mood="angry")

# ================= ROUND 3: COURTS =================
add("r3_intro", "can", "Round three: Courts. Where do you play?", mood="normal", pre=1.4, rnd=3)
add("r3_usa", "usa", "Every school has a gym. Every park has a court. Shiny wooden floors, glass backboards, air conditioning.", mood="smug", pre=0.5)
add("r3_usa", "phl", "Cute. In the Philippines, a court is wherever there's a ring.", mood="happy")
add("r3_usa", "usa", "Our court lines are painted perfectly. Professionally.", mood="smug")
add("r3_usa", "phl", "Ours have a chicken.", mood="happy")
add("r3_usa", "n", "It's true. Sometimes... there's a chicken on the court.", pre=0.3, gag="chicken")
add("r3_mont", "n", "A hoop nailed to an electric post. A ring tied to a mango tree. A court right in the middle of the street...", pre=0.6, gag="post")
add("r3_mont", "phl", "CAR!", mood="angry", gag="car")
add("r3_mont", "n", "Everyone steps aside. The jeepney passes.", pre=0.2)
add("r3_mont", "phl", "Okay! Game on!", mood="happy")
add("r3_multi", "n", "And when there's no game, the court becomes everything else. A wedding venue. A fiesta stage. A place to dry the rice harvest.", pre=0.8)
add("r3_multi", "usa", "You dry RICE on your basketball court?!", mood="angry")
add("r3_multi", "phl", "Multi-purpose!", mood="happy")
add("r3_judge", "can", "Point to the Philippines.", mood="happy", pre=0.5, point="phl")

# ================= ROUND 4: GEAR =================
add("r4_intro", "can", "Round four: Gear.", mood="normal", pre=1.4, rnd=4)
add("r4_shoes", "usa", "Two-hundred-dollar sneakers. Limited edition. I waited outside the store for three days.", mood="smug", pre=0.5)
add("r4_shoes", "phl", "Tsinelas.", mood="happy", gag="slipper")
add("r4_shoes", "usa", "Flip-flops? You play basketball in FLIP-FLOPS?!", mood="angry")
add("r4_shoes", "phl", "And when one flies off, we just keep playing. Barefoot.", mood="smug")
add("r4_shoes", "n", "It's true. Many Filipino kids learned the game exactly like this.", pre=0.4)
add("r4_shoes", "n", "Price check. USA's sneakers: two hundred dollars. Philippines' tsinelas: about two dollars. Same love for the game.", pre=0.3, gag="price")
add("r4_shoes", "usa", "My jersey is official. Signed. Framed.", mood="smug")
add("r4_shoes", "phl", "My jersey is a white sando with my name written in marker.", mood="happy", gag="sando")
add("r4_shoes", "usa", "...Respect.", mood="normal")
add("r4_judge", "can", "That is commitment. Point to the Philippines.", mood="happy", pre=0.5, point="phl")

# ================= ROUND 5: FANS =================
add("r5_intro", "can", "Round five: The fans.", mood="normal", pre=1.4, rnd=5)
add("r5_usa", "usa", "March Madness! Sixty-eight college teams, millions of brackets, and nobody in the office gets any work done!", mood="happy", pre=0.5)
add("r5_usa", "phl", "That's college. In the Philippines, basketball is the most popular sport in the whole country. By far.", mood="smug")
add("r5_usa", "usa", "Fine. But we also have the Super Bowl!", mood="happy")
add("r5_usa", "phl", "That's football.", mood="normal")
add("r5_usa", "usa", "...I know.", mood="sad")
add("r5_arena", "phl", "Twenty twenty-three. The FIBA World Cup. The Philippine Arena.", mood="happy", pre=0.5)
add("r5_arena", "n", "Thirty-eight thousand, one hundred and fifteen fans came to watch one game. A new FIBA World Cup attendance record.", sp=0.98)
add("r5_tv", "phl", "And when Gilas Pilipinas plays, the whole country stops. Jeepney drivers stop. Offices stop. And Lola...", mood="happy", pre=0.6)
add("r5_tv", "lol", "PASS THE BALL! DEFENSE! Ay, ARAY KO! Who taught you to shoot like that?!", mood="angry", sp=1.1)
add("r5_tv", "usa", "Your grandma is scarier than my coach.", mood="sad")
add("r5_judge", "can", "Point... to the Philippines!", mood="happy", pre=0.5, point="phl")

# ================= ROUND 6: TROPHIES =================
add("r6_intro", "can", "Round six: Trophies.", mood="normal", pre=1.4, rnd=6)
add("r6_cups", "usa", "Seventeen Olympic gold medals for my men's team. Eight golds in a row for my women's team. And the Dream Team.", mood="smug", pre=0.5)
add("r6_cups", "phl", "In nineteen fifty-four, we won bronze at the World Championship. Still the best finish ever by an Asian team!", mood="happy")
add("r6_cups", "usa", "Seventeen. Golds.", mood="smug")
add("r6_cups", "can", "Seventeen is a lot.", mood="normal")
add("r6_cups", "phl", "Bronze is also shiny.", mood="sad")
add("r6_cups", "phl", "And we have heart!", mood="angry")
add("r6_cups", "usa", "Heart doesn't fit in a trophy case.", mood="smug")
add("r6_judge", "can", "Point to USA.", mood="normal", pre=0.5, point="usa")

# ================= FINAL: 1-ON-1 =================
add("fin_intro", "can", "Three to three! It all comes down to the final round. One-on-one. First basket wins.", mood="happy", pre=1.4, rnd=7)
add("fin_court", "n", "The court? A barangay court. Two P.M. Thirty-five degrees. And the whole neighborhood came to watch.", pre=0.8)
add("fin_court", "usa", "Easy. I'm taller.", mood="smug")
add("fin_court", "phl", "Height is just a number.", mood="smug")
add("fin_court", "n", "Tito is commentating from a plastic chair. Someone is selling fishballs on the sideline. And Lola... is watching very closely.", pre=0.4)
add("fin_court", "kid", "Fishball! Fishball! Ten pesos!", mood="happy")
add("fin_court", "usa", "Wait. Where's the referee?", mood="normal")
add("fin_court", "phl", "That's Mang Tony. He's also the barangay captain, the coach, and my uncle.", mood="happy")
add("fin_court", "usa", "That's a conflict of interest!", mood="angry")
add("fin_court", "phl", "That's family.", mood="smug")
add("fin_court", "usa", "You can't stop me, Philippines!", mood="smug")
add("fin_court", "phl", "Watch the tsinelas.", mood="smug")
add("fin_play", "n", "USA drives in... goes up for the dunk...", pre=0.6, gag="dunk")
add("fin_play", "n", "...and the whole ring falls off the electric post.", pre=0.3, gag="fall")
add("fin_play", "usa", "WHAT?!", mood="angry")
add("fin_play", "lol", "That ring is older than me!", mood="angry")
add("fin_play", "n", "Philippines grabs the ball. Crossover. One flip-flop flies off... a layup into the backup ring on the mango tree...", pre=0.5, gag="layup")
add("fin_play", "n", "It's GOOD!", sp=1.1, gag="score")
add("fin_play", "n", "The barangay explodes. Tito falls off his plastic chair. The fishball vendor throws fishballs in the air. And Lola... nods once. The highest honor in the Philippines.", pre=0.3)
add("fin_play", "kid", "PHILIPPINES! PHILIPPINES! PHILIPPINES!", mood="happy")
add("fin_play", "usa", "That doesn't count! The ring fell off!", mood="angry")
add("fin_play", "can", "Hmm...", mood="normal", pre=0.4)

# ================= VERDICT =================
add("ver_judge", "can", "My decision. USA... you are the king of basketball. You invented it, you made it a global superstar, and you have the trophies to prove it.", mood="normal", pre=1.2)
add("ver_judge", "usa", "Thank you.", mood="smug")
add("ver_judge", "phl", "Hmph.", mood="angry")
add("ver_judge", "can", "But the Philippines... loves basketball like nobody else on Earth. A ring on a tree. Flip-flops. Thirty-five degrees. Lola screaming at the TV.", mood="happy")
add("ver_judge", "can", "In the Philippines, basketball isn't just a sport. It's life.", mood="happy", sp=0.95)
add("ver_judge", "phl", "So... who wins?", mood="normal")
add("ver_judge", "can", "Both of you. USA wins the trophies. The Philippines wins the heart.", mood="happy", gag="crown")
add("ver_end", "usa", "Okay... that's fair. Rematch next summer?", mood="happy", pre=0.8)
add("ver_end", "phl", "Only if you play in flip-flops.", mood="smug")
add("ver_end", "lol", "DINNER! Everybody, go home!", mood="angry", pre=0.6, gag="dinner")
add("ver_end", "can", "By the way... has anyone here ever tried hockey?", mood="happy", pre=0.6)
add("ver_end", "usa", "NO!", mood="angry", pre=0.1)
add("ver_end", "phl", "NO!", mood="angry", pre=0.05)
add("ver_end", "n", "And just like every barangay game... it ended when Lola said so.", pre=0.4)

# ================= OUTRO =================
add("outro_end", "n", "So who's the bigger basketball lover? Philippines or USA? Tell us in the comments!", pre=1.2)
add("outro_end", "n", "And if you've ever played basketball in flip-flops... like and subscribe!")


# punchlines: quick zoom + boom + reaction
PUNCH = {"You flop ALL the time.": "😂", "Not for years.": "💀", "Sorry.": "🍁", "We have a videoke cam.": "🎤🔥", "Ours have a chicken.": "🐔",
         "Multi-purpose!": "😂", "...Respect.": "🫡", "...I know.": "💀", "Your grandma is scarier than my coach.": "😱", "Bronze is also shiny.": "🥉💀",
         "Heart doesn't fit in a trophy case.": "💀", "That's family.": "😂", "That ring is older than me!": "💀", "Height is just a number.": "😏",
         "Only if you play in flip-flops.": "🩴🔥", "NO!": "😂", "Tsinelas.": "🩴"}
for l in L:
    if l["text"] in PUNCH:
        l["punch"] = PUNCH[l["text"]]
