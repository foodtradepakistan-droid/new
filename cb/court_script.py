"""COUNTRYBALL COURT - Ep.1: Australia vs New Zealand - Who invented the Pavlova?"""

C = {
    "che": dict(name="JUDGE SWITZERLAND", acc="wig", voice="bm_george", semi=0, sp=0.95),
    "aus": dict(name="AUSTRALIA", acc="bushhat", voice="bm_daniel", semi=2, sp=1.02),
    "nzl": dict(name="NEW ZEALAND", acc=None, voice="am_liam", semi=3, sp=1.04),
    "aut": dict(name="AUSTRIA", acc=None, voice="am_adam", semi=1, sp=0.98),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.08),
}
L = []
def add(shot, spk, text, pre=0.2, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------- COLD OPEN ----------
add("c0_hook", "aus", "It's OUR dessert!", pre=0.05, mood="angry", sp=1.1, slam=True)
add("c0_hook", "nzl", "No way, mate, it's OURS!", pre=0.05, mood="angry", sp=1.12, slam=True)
add("c0_hook", "che", "ORDER! ORDER!", pre=0.05, mood="angry", gavel=True)
add("c0_hook", "n", "Two countries. One dessert. A fight that has lasted almost a hundred years.", pre=0.2, sp=1.05, cam="pav")
add("c0_title", "n", "Welcome to Countryball Court.", pre=0.3, sp=1.0)
# ---------- THE CASE ----------
add("c1_case", "che", "Case number one. Australia versus New Zealand. The question: who invented the pavlova?", pre=0.9, gavel=True)
add("c1_case", "n", "The pavlova is a meringue cake: crispy on the outside, soft like marshmallow inside, and topped with cream and fruit.", cam="pav", card="pavinfo")
add("c1_case", "n", "It's named after Anna Pavlova, a famous Russian ballerina, who toured both countries in nineteen twenty-six.", cam="pav", card="anna")
# ---------- OPENING STATEMENTS ----------
add("c2_open", "aus", "Your Honour, the pavlova is as Australian as kangaroos. Perth, nineteen thirty-five!", pre=0.5, mood="smug")
add("c2_open", "nzl", "Objection! We had it first, and everyone knows it!", mood="angry", objection=True)
add("c2_open", "che", "Overruled. Present your evidence.", mood="normal", gavel=True)
# ---------- EXHIBIT A ----------
add("c3_exa", "n", "Exhibit A, from Australia. In nineteen thirty-five, Bert Sachse, a chef at the Esplanade Hotel in Perth, made a meringue cake for afternoon tea.", pre=0.4, cam="pav", card="exA", score="aus")
add("c3_exa", "n", "According to the story, someone said it was as light as Pavlova. And the name stuck.", cam="pav", card="exA")
add("c3_exa", "aus", "Case closed, mate.", mood="smug")
# ---------- EXHIBIT B ----------
add("c4_exb", "nzl", "Not so fast.", pre=0.3, mood="smug")
add("c4_exb", "n", "Exhibit B, from New Zealand. A recipe for pavlova cake, printed in nineteen twenty-nine. That's six years before Perth.", cam="pav", card="exB", score="nzl", gasp=True)
add("c4_exb", "aus", "Six... years?", mood="sad")
# ---------- WITNESS ----------
add("c5_wit", "che", "The court will now hear from a witness: the words of the Perth chef himself.", pre=0.4, gavel=True)
add("c5_wit", "n", "In a nineteen seventy-three interview, Bert Sachse said his recipe was adapted from one in an Australian women's magazine, sent in by a reader from New Zealand.", cam="jury", card="wit", score="nzl", gasp=True)
add("c5_wit", "aus", "Mate...", mood="sad")
add("c5_wit", "nzl", "Sweet as, bro!", mood="happy")
# ---------- OBJECTION: JELLY ----------
add("c6_jelly", "nzl", "And the oldest dessert ever printed with the name pavlova comes from a New Zealand booklet in the nineteen twenties!", pre=0.4, mood="smug")
add("c6_jelly", "aus", "OBJECTION! That pavlova was a JELLY!", mood="angry", objection=True)
add("c6_jelly", "n", "It's true. That early Kiwi pavlova was a layered, multi-coloured jelly. Not a meringue at all.", cam="pav", card="jelly", score="aus")
add("c6_jelly", "che", "Sustained.", gavel=True)
# ---------- SURPRISE WITNESS ----------
add("c7_twist", "che", "The court calls a surprise witness.", pre=0.4, gavel=True)
add("c7_twist", "aut", "Servus! Meringue, cream, and fruit? We call it Spanische Windtorte. Since the seventeen hundreds.", mood="smug")
add("c7_twist", "n", "In twenty fifteen, two researchers found around one hundred and fifty pavlova-like meringue cakes in European and American recipes, all published before nineteen twenty-six.", cam="pav", card="study", gasp=True)
add("c7_twist", "usa", "Yeah! We had schaum torte in Wisconsin!", mood="happy")
add("c7_twist", "aus", "WHAT?!", pre=0.1, mood="angry", sp=1.1)
add("c7_twist", "nzl", "WHAT?!", pre=0.05, mood="angry", sp=1.1)
# ---------- VERDICT ----------
add("c8_verdict", "che", "The evidence shows the oldest known recipes called pavlova come from New Zealand. But the cake itself may be older than both of you.", pre=0.6, cam="judge")
add("c8_verdict", "che", "And as a neutral country... I refuse to choose.", mood="smug")
add("c8_verdict", "aus", "Typical.", mood="angry")
add("c8_verdict", "nzl", "Typical!", pre=0.05, mood="angry")
add("c8_verdict", "che", "The real jury is... you.", gavel=True)
add("c8_verdict", "n", "So who owns the pavlova? Australia, or New Zealand? Drop your verdict in the comments.", cam="vote")
# ---------- NEXT EPISODE ----------
add("c9_next", "n", "Next time on Countryball Court: Turkey versus Greece. Who really owns baklava? Subscribe, so you don't miss the trial.", pre=0.5)

CARDS = {
    "pavinfo": dict(tag="THE DESSERT", title="PAVLOVA", lines=["Crispy meringue shell", "Soft marshmallow centre", "Cream + fresh fruit"]),
    "anna": dict(tag="NAMED AFTER", title="ANNA PAVLOVA", lines=["Russian ballerina", "Toured AUS & NZ in 1926"]),
    "exA": dict(tag="EXHIBIT A · AUSTRALIA", title="PERTH, 1935", lines=["Chef Bert Sachse", "Esplanade Hotel", "\"As light as Pavlova\""], col="#e8a33a"),
    "exB": dict(tag="EXHIBIT B · NEW ZEALAND", title="NZ RECIPE, 1929", lines=["\"Pavlova cake\" printed", "in a NZ publication", "6 YEARS BEFORE PERTH"], col="#5aa9e6"),
    "wit": dict(tag="WITNESS STATEMENT", title="SACHSE, 1973", lines=["Adapted from a magazine", "recipe sent in by a", "reader from NEW ZEALAND"], col="#5aa9e6"),
    "jelly": dict(tag="OBJECTION · SUSTAINED", title="IT WAS A JELLY", lines=["Earliest NZ \"pavlova\"", "= layered coloured jelly", "not a meringue"], col="#e8a33a"),
    "study": dict(tag="SURPRISE EVIDENCE · 2015 STUDY", title="~150 OLDER RECIPES", lines=["Pavlova-like meringue cakes", "in Europe & America", "all before 1926"], col="#e8392b"),
}
