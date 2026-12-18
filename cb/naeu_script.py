"""NORTH AMERICA vs EUROPE: countryball battle (9:16). Same 32-line structure as battle_script (engine indexes lines)."""
C = {
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.06),
    "can": dict(name="CANADA", acc=None, voice="am_eric", semi=3, sp=1.05),
    "mex": dict(name="MEXICO", acc="sombrero", voice="am_onyx", semi=2, sp=1.05),
    "jam": dict(name="JAMAICA", acc=None, voice="am_echo", semi=2, sp=1.08),
    "gbr": dict(name="UNITED KINGDOM", acc="tophat", voice="bm_lewis", semi=2, sp=0.97),
    "fra": dict(name="FRANCE", acc="beret", voice="am_adam", semi=3, sp=1.0),
    "deu": dict(name="GERMANY", acc=None, voice="bm_george", semi=2, sp=0.98),
    "ita": dict(name="ITALY", acc="chef", voice="am_santa", semi=3, sp=1.08),
    "chn": dict(name="CHINA", acc=None, voice="am_liam", semi=3, sp=1.05),
    "nga": dict(name="NIGERIA", acc=None, voice="am_michael", semi=1, sp=1.05),
}
L = []
def add(shot, spk, text, pre=0.2, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

add("s0_hook", "usa", "Europe! You're history!", pre=1.25, mood="angry", sp=1.1)
add("s0_hook", "gbr", "Precisely. We wrote it.", pre=0.15, mood="smug")
add("s0_tease", "n", "Eight countryballs. Four rounds. Only one continent wins.", pre=0.25, sp=1.12)
add("s0_title", "n", "North America... versus... Europe!", pre=0.3, sp=1.05)
# R1 speed: Jamaica vs Germany (Autobahn)
add("r1_card", "n", "Round one! Speed!", pre=1.1, sp=1.1)
add("r1_talk", "jam", "I'm the fastest man on Earth!", pre=0.3, mood="smug")
add("r1_talk", "deu", "And I have the Autobahn.", pre=0.15, mood="smug")
add("r1_res", "n", "Photo finish... Germany, by a bumper!", pre=2.9, sp=1.1)
add("r1_res", "jam", "No way...", pre=0.1, mood="sad")
# R2 power: Italy pizza vs Mexico sombrero
add("r2_card", "n", "Round two! Power!", pre=0.9, sp=1.1)
add("r2_talk", "ita", "Mamma mia! Taste my giant pizza!", pre=0.3, mood="angry")
add("r2_talk", "mex", "Sorry, amigo. My sombrero is bigger.", pre=0.15, mood="smug")
add("r2_res", "n", "Blocked by the sombrero! One all!", pre=3.0, sp=1.1)
add("r2_res", "ita", "My beautiful pizza...", pre=0.1, mood="sad")
# R3 firepower: France baguette vs Canada hockey
add("r3_card", "n", "Round three! Firepower!", pre=0.9, sp=1.1)
add("r3_talk", "fra", "Baguette missile! Fire!", pre=0.3, mood="angry")
add("r3_talk", "can", "Sorry, eh. But I play hockey.", pre=0.15, mood="smug")
add("r3_res", "n", "Slapshot! North America leads!", pre=2.9, sp=1.1)
add("r3_res", "fra", "Sacré bleu!", pre=0.1, mood="angry")
# R4 captains: USA eagles vs UK Big Ben
add("r4_card", "n", "Round four! The captains!", pre=0.9, sp=1.1)
add("r4_talk", "usa", "Freedom eagles! Attack!", pre=0.3, mood="angry", sp=1.1)
add("r4_talk", "gbr", "Have you met... Big Ben?", pre=0.15, mood="smug")
add("r4_res", "n", "Big Ben flattens the eagles! Two all!", pre=3.0, sp=1.1)
add("r4_res", "usa", "Okay. Now it's serious.", pre=0.1, mood="angry")
# FINAL
add("f0_card", "n", "Final round! Everything they've got!", pre=0.9, sp=1.12)
add("f1_charge", "usa", "North America! Together!", pre=0.3, mood="angry", sp=1.1)
add("f1_charge", "gbr", "Europe! Unite!", pre=0.15, mood="angry", sp=1.05)
add("f2_clash", "n", "Eagle versus Bull! Who breaks first?!", pre=1.3, sp=1.12)
add("f3_after", "n", "It's... a draw? Again?!", pre=3.4, sp=1.05)
add("f3_after", "chn", "Winners fight Asia.", pre=0.25, mood="smug")
add("f3_after", "nga", "And Africa.", pre=0.15, mood="smug")
add("f4_cta", "n", "So who really wins? Comment North America, or Europe. And follow for the world tournament!", pre=0.35, sp=1.1)
