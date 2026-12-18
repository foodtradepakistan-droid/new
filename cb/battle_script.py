"""ASIA vs AFRICA: countryball battle (9:16 short). Friendly rivalry, 4 rounds + final clash."""
C = {
    "chn": dict(name="CHINA", acc=None, voice="am_liam", semi=3, sp=1.02),
    "ind": dict(name="INDIA", acc=None, voice="am_eric", semi=3, sp=1.05),
    "jpn": dict(name="JAPAN", acc="headband", voice="af_sky", semi=2, sp=1.05),
    "pak": dict(name="PAKISTAN", acc="cap", voice="bm_daniel", semi=3, sp=1.05),
    "nga": dict(name="NIGERIA", acc=None, voice="am_michael", semi=1, sp=1.02),
    "egy": dict(name="EGYPT", acc="nemes", voice="bm_george", semi=1, sp=1.0),
    "zaf": dict(name="SOUTH AFRICA", acc=None, voice="am_adam", semi=2, sp=1.05),
    "ken": dict(name="KENYA", acc=None, voice="af_bella", semi=2, sp=1.08),
}
L = []
def add(shot, spk, text, pre=0.2, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---- HOOK (cold open clash, then trash talk)
add("s0_hook", "pak", "Africa! You really think you can beat Asia?", pre=1.25, mood="angry", sp=1.12)
add("s0_hook", "nga", "Think? We know.", pre=0.15, mood="smug", sp=1.05)
add("s0_tease", "n", "Eight countryballs. Four rounds. Only one continent wins.", pre=0.25, sp=1.12)
add("s0_title", "n", "Asia... versus... Africa!", pre=0.3, sp=1.05)
# ---- ROUND 1: SPEED
add("r1_card", "n", "Round one! Speed!", pre=1.1, sp=1.1)
add("r1_talk", "jpn", "Nobody is faster than my bullet train.", pre=0.3, mood="smug")
add("r1_talk", "ken", "Train? I run marathons for breakfast!", pre=0.15, mood="happy")
add("r1_res", "n", "Photo finish... Kenya, by a nose!", pre=2.9, sp=1.1)
add("r1_res", "jpn", "Impossible...", pre=0.1, mood="sad")
# ---- ROUND 2: POWER
add("r2_card", "n", "Round two! Power!", pre=0.9, sp=1.1)
add("r2_talk", "egy", "Behold! Five thousand years of pyramids!", pre=0.3, mood="angry")
add("r2_talk", "chn", "Behold. Thirteen thousand miles of wall.", pre=0.15, mood="smug")
add("r2_res", "n", "The Wall holds! Point, Asia!", pre=3.0, sp=1.1)
add("r2_res", "egy", "My beautiful pyramid...", pre=0.1, mood="sad")
# ---- ROUND 3: FIREPOWER
add("r3_card", "n", "Round three! Firepower!", pre=0.9, sp=1.1)
add("r3_talk", "ind", "Try facing my fast bowler!", pre=0.3, mood="angry")
add("r3_talk", "zaf", "Try hearing my vuvuzela!", pre=0.15, mood="smug")
add("r3_res", "n", "Sent straight back! Africa leads!", pre=2.9, sp=1.1)
add("r3_res", "ind", "That's not cricket!", pre=0.1, mood="angry")
# ---- ROUND 4: CAPTAINS
add("r4_card", "n", "Round four! The captains!", pre=0.9, sp=1.1)
add("r4_talk", "pak", "K2. The world's most savage mountain.", pre=0.3, mood="angry")
add("r4_talk", "nga", "Super Eagles! Attack!", pre=0.15, mood="angry", sp=1.1)
add("r4_res", "n", "The mountain flattens the eagles! Two all!", pre=3.0, sp=1.1)
add("r4_res", "nga", "Okay. Now it's serious.", pre=0.1, mood="angry")
# ---- FINAL
add("f0_card", "n", "Final round! Everything they've got!", pre=0.9, sp=1.12)
add("f1_charge", "chn", "Asia! Unite!", pre=0.3, mood="angry", sp=1.1)
add("f1_charge", "nga", "Africa! Together!", pre=0.15, mood="angry", sp=1.1)
add("f2_clash", "n", "Dragon versus Lion! Who breaks first?!", pre=1.3, sp=1.12)
add("f3_after", "n", "It's... a draw?!", pre=3.4, sp=1.05)
add("f3_after", "ken", "Rematch?", pre=0.25, mood="happy")
add("f3_after", "chn", "Same time tomorrow.", pre=0.15, mood="smug")
add("f4_cta", "n", "So who really wins? Comment Asia, or Africa. And follow for the rematch!", pre=0.35, sp=1.1)
