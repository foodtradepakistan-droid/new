"""COUNTRYBALL COURT - Ep.2: Turkey vs Greece - Who owns baklava?"""

C = {
    "che": dict(name="JUDGE SWITZERLAND", acc="wig", voice="bm_george", semi=0, sp=0.95),
    "tur": dict(name="TURKEY", acc="fez", voice="am_onyx", semi=1, sp=1.02),
    "grc": dict(name="GREECE", acc=None, voice="am_eric", semi=3, sp=1.04),
    "rom": dict(name="ANCIENT ROME", acc="laurel", voice="bm_lewis", semi=0, sp=0.95),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.08),
}
EP = dict(L="tur", R="grc", LN="TURKEY", RN="GREECE", LC="#e8392b", RC="#4a8fe0", WIT="rom", JUROR="usa",
          JURY=[["aus", .07], ["nzl", .15], ["phl", .82], ["jpn", .98]], JURYV=[["aus", .14], ["nzl", .3], ["phl", .7]],
          TITLE="EP. 2 · THE BAKLAVA CASE", DISH="baklava",
          NEXT=dict(a="per", b="chl", wa="Peru", wb="Chile", wd="pisco", icon="pisco"))
L = []
def add(shot, spk, text, pre=0.2, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------- COLD OPEN ----------
add("c0_hook", "tur", "Baklava is TURKISH!", pre=0.05, mood="angry", sp=1.1, slam=True)
add("c0_hook", "grc", "Excuse me?! It's GREEK!", pre=0.05, mood="angry", sp=1.12, slam=True)
add("c0_hook", "che", "ORDER! ORDER!", pre=0.05, mood="angry", gavel=True)
add("c0_hook", "n", "Two neighbours. One dessert. And a LOT of layers.", pre=0.2, sp=1.05, cam="pav")
add("c0_title", "n", "Welcome back to Countryball Court.", pre=0.3, sp=1.0)
# ---------- THE CASE ----------
add("c1_case", "che", "Case number two. Turkey versus Greece. The question: who owns baklava?", pre=0.9, gavel=True)
add("c1_case", "n", "Baklava is made of paper-thin layers of pastry, filled with chopped nuts, and soaked in sweet syrup or honey.", cam="pav", card="info")
# ---------- OPENING ----------
add("c2_open", "tur", "Your Honour, baklava was perfected in the Ottoman palace in Istanbul. Case closed.", pre=0.5, mood="smug")
add("c2_open", "grc", "Objection! My ancestors were mixing nuts and honey before your empire even existed!", mood="angry", objection=True)
add("c2_open", "che", "Then show me the evidence.", mood="normal", gavel=True)
# ---------- EXHIBIT A ----------
add("c3_exa", "n", "Exhibit A, from Turkey. The kitchen records of Topkapı Palace, home of the Ottoman sultans. A notebook from fourteen seventy-three mentions baklava being baked there.", pre=0.4, cam="pav", card="exA", score="tur")
add("c3_exa", "n", "And during Ramadan, the sultan sent trays of baklava to his elite soldiers, the Janissaries, in a parade called the Baklava Procession.", cam="pav", card="exA2")
add("c3_exa", "tur", "Royal dessert. Royal receipts.", mood="smug")
# ---------- EXHIBIT B ----------
add("c4_exb", "grc", "Not so fast.", pre=0.3, mood="smug")
add("c4_exb", "n", "Exhibit B, from Greece. Ancient Greek writers describe gastris: a sweet of chopped nuts and honey, pressed between thin layers of honey and sesame.", cam="pav", card="exB", score="grc", gasp=True)
add("c4_exb", "n", "And that paper-thin pastry? Greeks call it phyllo, which means leaf.")
add("c4_exb", "grc", "See? Even the pastry speaks Greek!", mood="happy")
add("c4_exb", "tur", "OBJECTION! We call it yufka, and historians say Turkic peoples of Central Asia were making layered dough for centuries!", mood="angry", objection=True, card="yufka", score="tur")
add("c4_exb", "che", "Both... sustained. This court is getting hungry.", gavel=True)
# ---------- EU ----------
add("c5_eu", "n", "Then, in twenty thirteen, the European Union gave Gaziantep baklava, from Turkey, special protected status, just like Champagne.", pre=0.4, cam="pav", card="eu", gasp=True)
add("c5_eu", "tur", "Even Europe agrees!", mood="happy")
add("c5_eu", "grc", "That's for ONE city's baklava!", mood="angry", slam=True)
# ---------- SURPRISE WITNESS ----------
add("c6_twist", "che", "The court calls a surprise witness.", pre=0.4, gavel=True)
add("c6_twist", "rom", "Salve! Layers of dough, cheese, and honey? That was our placenta cake. Two thousand years ago.", mood="smug")
add("c6_twist", "n", "It's true. Cato the Elder, a Roman writer, recorded a recipe for placenta: a layered cake of dough, cheese, and honey. Some historians think it travelled through the Byzantine Empire, and helped inspire baklava.", cam="pav", card="rome", gasp=True)
add("c6_twist", "n", "And a cookbook from Baghdad, written in the twelve hundreds, describes lauzinaj: thin pastry rolled around almonds and sugar.", cam="pav", card="baghdad")
add("c6_twist", "usa", "Guys... can I just eat it?", mood="happy")
add("c6_twist", "tur", "WHAT?!", pre=0.1, mood="angry", sp=1.1)
add("c6_twist", "grc", "WHAT?!", pre=0.05, mood="angry", sp=1.1)
# ---------- VERDICT ----------
add("c7_verdict", "che", "The evidence shows baklava, as we know it today, was perfected in the Ottoman palace kitchens of Istanbul. But its layers came from many hands: Greeks, Romans, Persians, Arabs, and Turks.", pre=0.6, cam="judge")
add("c7_verdict", "che", "And as a neutral country... I refuse to choose.", mood="smug")
add("c7_verdict", "tur", "Again?!", mood="angry")
add("c7_verdict", "grc", "Typical!", pre=0.05, mood="angry")
add("c7_verdict", "che", "However, the court will accept one tray of baklava... as evidence.", mood="happy", gavel=True)
add("c7_verdict", "n", "So who owns baklava? Turkey, or Greece? Drop your verdict in the comments.", cam="vote")
# ---------- NEXT ----------
add("c9_next", "n", "Next time on Countryball Court: Peru versus Chile. Who really owns pisco? Subscribe, so you don't miss the trial.", pre=0.5)

CARDS = {
    "info": dict(tag="THE DESSERT", title="BAKLAVA", lines=["Paper-thin pastry layers", "Chopped nuts inside", "Soaked in syrup or honey"]),
    "exA": dict(tag="EXHIBIT A · TURKEY", title="TOPKAPI, 1473", lines=["Ottoman palace kitchen", "notebook mentions", "baklava being baked"], col="#e8392b"),
    "exA2": dict(tag="EXHIBIT A · TURKEY", title="BAKLAVA PROCESSION", lines=["Ramadan tradition", "Sultan sends trays of", "baklava to Janissaries"], col="#e8392b"),
    "exB": dict(tag="EXHIBIT B · GREECE", title="GASTRIS", lines=["Ancient Greek sweet", "Nuts + honey between", "thin layers · \"phyllo\" = leaf"], col="#4a8fe0"),
    "yufka": dict(tag="OBJECTION · TURKEY", title="YUFKA", lines=["Turkish word for", "thin layered dough", "Central Asian roots"], col="#e8392b"),
    "eu": dict(tag="EVIDENCE · 2013", title="EU PROTECTED", lines=["\"Antep Baklavası\"", "from Gaziantep, Turkey", "EU protected status"], col="#e8392b"),
    "rome": dict(tag="SURPRISE EVIDENCE · ROME", title="PLACENTA CAKE", lines=["Cato the Elder's recipe", "Layers of dough,", "cheese and honey"], col="#9a3ad8"),
    "baghdad": dict(tag="SURPRISE EVIDENCE · 1200s", title="LAUZINAJ", lines=["Baghdad cookbook", "Thin pastry rolled with", "almonds and sugar"], col="#9a3ad8"),
}
