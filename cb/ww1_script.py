"""COUNTRYBALLS: WORLD WAR I (full story). Lines carry a 'shot' id; SHOTS describe the visuals."""

C = {
    "auh": dict(name="AUSTRIA-HUNGARY", acc="crown", voice="bm_george", semi=2, sp=0.95),
    "ger": dict(name="GERMAN EMPIRE", acc="pickelhaube", voice="am_onyx", semi=1, sp=0.92),
    "gerw": dict(name="GERMANY", acc="stahlhelm", voice="am_onyx", semi=1, sp=0.95),
    "rue": dict(name="RUSSIAN EMPIRE", acc="crown", voice="am_eric", semi=1, sp=0.9),
    "sov": dict(name="SOVIET RUSSIA", acc="ushanka", voice="am_eric", semi=1, sp=0.95),
    "fra": dict(name="FRANCE", acc="beret", voice="am_adam", semi=3, sp=0.95),
    "fraw": dict(name="FRANCE", acc="adrian", voice="am_adam", semi=3, sp=0.95),
    "gbr": dict(name="BRITAIN", acc="tophat", voice="bm_lewis", semi=2, sp=0.95),
    "gbrw": dict(name="BRITAIN", acc="brodie", voice="bm_lewis", semi=2, sp=0.97),
    "srb": dict(name="SERBIA", acc=None, voice="am_liam", semi=3, sp=1.0),
    "bel": dict(name="BELGIUM", acc=None, voice="am_michael", semi=4, sp=1.05),
    "ita": dict(name="ITALY", acc="chef", voice="am_santa", semi=3, sp=1.05),
    "ott": dict(name="OTTOMAN EMPIRE", acc="fez", voice="am_michael", semi=2, sp=0.95),
    "aus": dict(name="AUSTRALIA", acc="bushhat", voice="bm_daniel", semi=2, sp=1.0),
    "mex": dict(name="MEXICO", acc="sombrero", voice="am_puck", semi=2, sp=1.0),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.05),
    "bgr": dict(name="BULGARIA", acc=None, voice="am_liam", semi=2, sp=1.0),
    "rou": dict(name="ROMANIA", acc=None, voice="am_liam", semi=2, sp=1.0),
}

L = []
def add(shot, spk, text, pre=0.25, **kw):
    L.append(dict(block=shot.split('_')[0], phase=shot, shot=shot, spk=spk, text=text, pre=pre, **kw))

# ---------------- COLD OPEN ----------------
add("c0_sarajevo", "n", "June twenty-eighth, nineteen fourteen. Sarajevo.", pre=0.6)
add("c0_sarajevo", "auh", "What a lovely day for a parade!", mood="happy")
add("c0_sarajevo", "n", "Then... two gunshots.", pre=0.4)
add("c0_sarajevo", "n", "The heir to the Austro-Hungarian throne, Archduke Franz Ferdinand, was assassinated by a young Bosnian Serb, Gavrilo Princip.", pre=1.2)
add("c0_stakes", "n", "Within six weeks, Europe was at war. Within four years, around twenty million people were dead, and four great empires were gone.", pre=0.5)
add("c0_title", "n", "This is the story of World War One.", pre=0.4)
# ---------------- 1. POWDER KEG ----------------
add("c1_card", "n", "Chapter one. The powder keg.", pre=2.6)
add("c1_map", "n", "In nineteen fourteen, Europe was split into two armed camps.", pre=0.5)
add("c1_map", "n", "The Triple Entente: France, Russia, and Britain.")
add("c1_map", "n", "And the Triple Alliance: Germany, Austria-Hungary, and Italy.")
add("c1_stage", "ger", "My army is the best in Europe!", pre=0.6, mood="smug")
add("c1_stage", "gbr", "And my navy rules the waves.", mood="smug")
add("c1_stage", "fra", "I am still angry about Alsace-Lorraine.", mood="angry")
add("c1_stage", "rue", "I protect my little Slavic brother, Serbia.")
add("c1_stage", "srb", "Thanks, big brother!", mood="happy")
add("c1_stage", "ita", "I'm in the Triple Alliance... technically.", mood="smug")
add("c1_stage", "n", "Empires, alliances, and an arms race. Europe was a powder keg, and Sarajevo was the spark.", pre=0.4)
# ---------------- 2. JULY CRISIS ----------------
add("c2_card", "n", "Chapter two. The July crisis.", pre=1.0)
add("c2_ultimatum", "n", "Austria-Hungary blamed Serbia, and sent a harsh ultimatum.", pre=0.5)
add("c2_ultimatum", "auh", "Serbia! Accept all my demands. You have forty-eight hours.", mood="angry")
add("c2_ultimatum", "srb", "I accept... most of them.", mood="sad")
add("c2_ultimatum", "auh", "Not good enough. War!", mood="angry")
add("c2_map", "n", "On July twenty-eighth, Austria-Hungary declared war on Serbia.", pre=0.6)
add("c2_map", "n", "Russia mobilized to defend Serbia. So Germany declared war on Russia... and then on France.")
add("c2_map", "n", "To reach France fast, Germany marched through neutral Belgium.")
add("c2_map", "n", "And Britain, sworn to protect Belgium, declared war on Germany.")
add("c2_belgium", "bel", "Excuse me. Why are you walking through me?", pre=0.6, mood="angry")
add("c2_belgium", "ger", "Just passing through. Very fast.", mood="smug")
add("c2_belgium", "gbr", "Leave Belgium alone!", mood="angry")
add("c2_belgium", "n", "In just one week, all of Europe's great powers were at war.", pre=0.3)
# ---------------- 3. HOME BY CHRISTMAS ----------------
add("c3_card", "n", "Chapter three. Home by Christmas.", pre=1.0)
add("c3_plan", "n", "Germany's plan was simple: knock out France in six weeks, then turn east to fight Russia.", pre=0.5)
add("c3_plan", "ger", "Home by Christmas!", mood="smug")
add("c3_plan", "n", "German armies swept through Belgium, and got within about thirty miles of Paris.")
add("c3_marne", "n", "But at the Battle of the Marne, the French and British stopped them. Some French soldiers were even rushed to the front in Paris taxis.", pre=0.5)
add("c3_marne", "fra", "Taxi! To the front, please. Vite!", mood="angry")
add("c3_front", "n", "Both sides dug in. Soon, a line of trenches stretched more than seven hundred kilometres, from the North Sea to Switzerland.", pre=0.5)
# ---------------- 4. TRENCHES ----------------
add("c4_card", "n", "Chapter four. Life in the trenches.", pre=1.0)
add("c4_trench", "n", "Life in the trenches meant mud, rats, and fear.", pre=0.5)
add("c4_trench", "n", "Between the two sides lay No Man's Land: barbed wire, shell craters, and machine guns.")
add("c4_trench", "gbrw", "Is it always this wet?", mood="sad")
add("c4_trench", "fraw", "Oui. Always.", mood="sad")
add("c4_trench", "n", "Artillery shells fell day and night. And in nineteen fifteen, at Ypres, poison gas was used on a massive scale for the first time.")
add("c4_truce", "n", "But on Christmas, nineteen fourteen, something amazing happened. Along parts of the front, soldiers stopped fighting, and met in No Man's Land.", pre=0.8)
add("c4_truce", "gerw", "Merry Christmas, Tommy!", mood="happy")
add("c4_truce", "gbrw", "Merry Christmas, Fritz! Fancy a game of football?", mood="happy")
add("c4_truce", "n", "For one day, enemies sang carols, swapped gifts, and even played football. Then, the war went on.", pre=0.4)
# ---------------- 5. A WORLD WAR ----------------
add("c5_card", "n", "Chapter five. A world at war.", pre=1.0)
add("c5_map", "n", "The war spread fast. In late nineteen fourteen, the Ottoman Empire joined Germany and Austria-Hungary, forming the Central Powers.", pre=0.5)
add("c5_map", "ott", "I join the Central Powers!", mood="smug")
add("c5_map", "n", "Japan joined the Allies, and fighting spread to Africa, Asia, and the Middle East.")
add("c5_gallipoli", "n", "In nineteen fifteen, the Allies tried to knock the Ottomans out at Gallipoli. Among them were the Anzacs: soldiers from Australia and New Zealand.", pre=0.5)
add("c5_gallipoli", "aus", "G'day, Gallipoli! How hard can it be?", mood="happy")
add("c5_gallipoli", "n", "Very hard. After eight months, the Allies pulled out. But the courage of the Anzacs is still remembered every year, on Anzac Day, April twenty-fifth.")
add("c5_gallipoli", "aus", "Lest we forget.", mood="sad")
add("c5_italy", "n", "Then came a surprise.", pre=0.5)
add("c5_italy", "ita", "Surprise! I'm with the Allies now.", mood="happy")
add("c5_italy", "ger", "Italy?!", mood="angry")
add("c5_italy", "auh", "Traitor!", mood="angry")
add("c5_join", "n", "Italy joined the Allies in May nineteen fifteen. Bulgaria joined the Central Powers that October.", pre=0.4)
# ---------------- 6. 1916 ----------------
add("c6_card", "n", "Chapter six. The bloodiest year.", pre=1.0)
add("c6_verdun", "n", "In nineteen sixteen, Germany attacked the French fortress city of Verdun, hoping to bleed France white.", pre=0.5)
add("c6_verdun", "fraw", "They shall not pass!", mood="angry")
add("c6_verdun", "n", "The battle raged for ten months. Hundreds of thousands fell on each side, and the front barely moved.")
add("c6_somme", "n", "To help the French, Britain attacked at the Somme. On the first day alone, Britain suffered almost sixty thousand casualties, the worst day in its army's history. By November, the Somme had cost over a million casualties.", pre=0.5)
add("c6_tank", "n", "At the Somme, Britain unveiled a brand new weapon.", pre=0.5)
add("c6_tank", "gbrw", "Introducing... the tank!", mood="smug")
add("c6_tank", "gerw", "What is that?!", mood="angry")
add("c6_jutland", "n", "At sea, the British and German fleets clashed at Jutland, the biggest naval battle of the war. Both sides claimed victory, but the German fleet rarely came out again.", pre=0.5)
# ---------------- 7. 1917 ----------------
add("c7_card", "n", "Chapter seven. Nineteen seventeen.", pre=1.0)
add("c7_uboat", "n", "German U-boats hunted ships around Britain. In nineteen fifteen, they sank the passenger liner Lusitania, killing nearly twelve hundred people, including one hundred and twenty-eight Americans.", pre=0.5)
add("c7_uboat", "n", "In nineteen seventeen, Germany declared unrestricted submarine warfare: any ship near Britain could be sunk, even American ones.")
add("c7_zimmermann", "n", "Then Germany sent a secret telegram to Mexico.", pre=0.5)
add("c7_zimmermann", "ger", "Psst, Mexico. Join me, and you can have Texas back.", mood="smug")
add("c7_zimmermann", "mex", "Hmm... no thanks.", mood="normal")
add("c7_zimmermann", "n", "British codebreakers intercepted the message, and shared it with America.")
add("c7_zimmermann", "usa", "I read your mail, Germany. That's it. I'm coming over there!", mood="angry")
add("c7_zimmermann", "n", "On April sixth, nineteen seventeen, the United States declared war on Germany.")
add("c7_revolution", "n", "But in Russia, everything was falling apart. Millions of casualties, food shortages, and strikes led to revolution.", pre=0.6)
add("c7_revolution", "rue", "My people are angry... I think I should step down.", mood="sad")
add("c7_revolution", "n", "The Tsar gave up his throne in March nineteen seventeen. By November, the communist Bolsheviks, led by Lenin, had seized power.")
add("c7_revolution", "sov", "Peace, land, and bread! I quit the war.", mood="angry")
add("c7_revolution", "n", "In March nineteen eighteen, Russia signed the Treaty of Brest-Litovsk, handed huge territories to Germany, and left the war.")
# ---------------- 8. 1918 ----------------
add("c8_card", "n", "Chapter eight. The final push.", pre=1.0)
add("c8_spring", "n", "With Russia gone, Germany moved its armies west for one last gamble: the Spring Offensive.", pre=0.5)
add("c8_spring", "ger", "One last push! Before the Americans arrive!", mood="angry")
add("c8_spring", "n", "It almost worked. German troops got close to Paris again. But they ran out of men and supplies.")
add("c8_hundred", "n", "Then the Allies struck back. Fresh American troops poured in, more than two million of them by the end of the war. In the Hundred Days Offensive, the Allies pushed the Germans back, again and again.", pre=0.5)
add("c8_collapse", "n", "One by one, the Central Powers collapsed. Bulgaria. Then the Ottoman Empire. Then Austria-Hungary.", pre=0.5)
add("c8_collapse", "n", "In Germany, sailors mutinied, revolution broke out, and the Kaiser fled into exile.")
add("c8_armistice", "n", "At last, on the eleventh hour, of the eleventh day, of the eleventh month of nineteen eighteen, the guns fell silent.", pre=0.8)
add("c8_armistice", "ger", "I... surrender.", mood="sad", pre=0.6)
add("c8_armistice", "fraw", "It's over. It's finally over.", mood="happy")
# ---------------- 9. AFTERMATH ----------------
add("c9_card", "n", "Chapter nine. The aftermath.", pre=1.2)
add("c9_cost", "n", "The cost was staggering. Around twenty million people died, soldiers and civilians, and over twenty million more were wounded.", pre=0.5)
add("c9_map", "n", "Four empires collapsed: the German, Austro-Hungarian, Russian, and Ottoman empires.", pre=0.5)
add("c9_map", "n", "And from their ruins, new countries were born: Poland, Czechoslovakia, Yugoslavia, Finland, and the Baltic states.")
add("c9_versailles", "n", "In nineteen nineteen, the Treaty of Versailles was signed, exactly five years after the shots in Sarajevo.", pre=0.5)
add("c9_versailles", "n", "Germany was forced to accept blame for the war, give up land, and pay huge reparations.")
add("c9_versailles", "ger", "I will remember this...", mood="angry")
add("c9_end", "n", "They called it the war to end all wars. But just twenty years later, the world would be at war again.", pre=0.8)
add("c9_cta", "n", "Should we make World War Two next? Tell us in the comments, and subscribe for more countryball history.", pre=0.8)

# ----- map entities (modern ISO -> 1914 entity) -----
ENT = {}
for e, isos in {
    "GER": ["DEU"], "AUH": ["AUT", "HUN", "CZE", "SVK", "SVN", "HRV", "BIH"],
    "RUE": ["RUS", "UKR", "BLR", "LTU", "LVA", "EST", "FIN", "MDA", "POL", "GEO", "ARM", "AZE"],
    "OTT": ["TUR", "SYR", "IRQ", "JOR", "ISR", "PSX", "LBN"], "SRB": ["SRB", "KOS", "MKD"], "MNE": ["MNE"],
    "GBR": ["GBR", "IRL", "IMN"], "FRA": ["FRA"], "ITA": ["ITA"], "BEL": ["BEL"], "BGR": ["BGR"], "ROU": ["ROU"],
    "GRC": ["GRC"], "PRT": ["PRT"], "FRC": ["DZA", "TUN", "MAR"], "GBC": ["EGY", "CYP", "CYN", "KWT"], "ITC": ["LBY"],
}.items():
    for i in isos: ENT[i] = e
# side joins: entity -> [(date, side)]  side: A=Allies, C=Central, X=out of war
JOIN = {"SRB": [("1914-07", "A")], "MNE": [("1914-08", "A")], "AUH": [("1914-07", "C")], "GER": [("1914-08", "C")],
        "RUE": [("1914-08", "A"), ("1918-03", "X")], "FRA": [("1914-08", "A")], "GBR": [("1914-08", "A")], "BEL": [("1914-08", "A")],
        "FRC": [("1914-08", "a")], "GBC": [("1914-08", "a")], "OTT": [("1914-11", "C")], "ITA": [("1915-05", "A")], "ITC": [("1915-05", "a")],
        "BGR": [("1915-10", "C")], "PRT": [("1916-03", "A")], "ROU": [("1916-08", "A")], "GRC": [("1917-06", "A")]}
CAP = {"ger": [13.4, 52.5], "gerw": [13.4, 52.5], "auh": [16.4, 48.2], "rue": [31.0, 56.0], "sov": [31.0, 56.0], "fra": [2.35, 48.85], "fraw": [2.35, 48.85],
       "gbr": [-1.5, 52.5], "gbrw": [-1.5, 52.5], "srb": [20.9, 44.0], "bel": [4.6, 50.6], "ita": [12.5, 42.5], "ott": [33.0, 39.0], "bgr": [25.0, 42.7],
       "rou": [25.0, 45.6], "usa": [-10.0, 47.0]}
WFRONT = [[2.75, 51.13], [2.88, 50.85], [2.9, 50.5], [2.78, 50.29], [2.65, 50.0], [2.9, 49.75], [3.0, 49.58], [3.32, 49.38], [4.03, 49.26], [4.8, 49.2], [5.38, 49.16], [5.54, 48.89], [6.4, 48.75], [7.0, 48.25], [7.2, 47.55]]
SPRING = [[2.75, 51.13], [2.6, 50.75], [2.55, 50.3], [2.4, 49.9], [2.5, 49.6], [3.0, 49.2], [3.4, 49.05], [4.03, 49.2], [4.8, 49.2], [5.38, 49.16], [5.54, 48.89], [6.4, 48.75], [7.0, 48.25], [7.2, 47.55]]
FINAL = [[3.5, 51.3], [3.9, 50.9], [4.2, 50.45], [4.6, 50.0], [5.0, 49.6], [5.5, 49.4], [5.9, 49.2], [6.4, 48.75], [7.0, 48.25], [7.2, 47.55]]
EFRONT = [[24.1, 56.95], [26.5, 55.9], [26.6, 54.5], [26.1, 52.1], [25.3, 50.75], [25.6, 49.55], [25.9, 48.3], [26.6, 47.2]]

SHOTS = {
    "c0_sarajevo": dict(type="sarajevo"),
    "c0_stakes": dict(type="stat", items=[["6 WEEKS", "TO WAR", "#ffffff", "six"], ["~20 MILLION", "DEAD", "#E8392B", "twenty"], ["4 EMPIRES", "GONE", "#FFC83D", "four#1"]]),
    "c0_title": dict(type="title"),
    "c1_card": dict(type="chapter", n=1, name="THE POWDER KEG", year="1914"),
    "c1_map": dict(type="map", mode="alliances", date="1914-06", cam=[[0, 15, 50, 1.0]],
                   paints=[{"ents": ["FRA", "RUE", "GBR"], "side": "E", "cue": "Entente"}, {"ents": ["GER", "AUH", "ITA"], "side": "T", "cue": "Alliance"}],
                   balls=[["fra", "France"], ["rue", "Russia"], ["gbr", "Britain"], ["ger", "Germany"], ["auh", "Austria-Hungary"], ["ita", "Italy"]]),
    "c1_stage": dict(type="stage", bg="war", balls=[["ger", .12, .7], ["auh", .3, .7], ["ita", .5, .7], ["fra", .7, .7], ["gbr", .88, .7], ["rue", .6, .7, "hide"], ["srb", .4, .7, "hide"]], spot=True),
    "c2_card": dict(type="chapter", n=2, name="THE JULY CRISIS", year="1914"),
    "c2_ultimatum": dict(type="stage", bg="office", balls=[["auh", .28, .7], ["srb", .72, .7]], props=["ultimatum"]),
    "c2_map": dict(type="map", mode="war", date="1914-06", cam=[[0, 17, 48, 1.15]],
                   dates=[["July", "1914-07"], ["Germany", "1914-08"], ["Britain", "1914-08"]],
                   paints=[{"ents": ["AUH"], "side": "C", "cue": "Austria-Hungary"}, {"ents": ["SRB", "MNE"], "side": "A", "cue": "Serbia"},
                           {"ents": ["RUE"], "side": "A", "cue": "mobilized"}, {"ents": ["GER"], "side": "C", "cue": "Germany"},
                           {"ents": ["FRA", "FRC"], "side": "A", "cue": "France"}, {"ents": ["BEL"], "side": "A", "cue": "Belgium"}, {"ents": ["GBR", "GBC"], "side": "A", "cue": "Britain#1"}],
                   stamps=[[20.9, 44.0, "JUL 28", "Serbia"], [37.6, 55.0, "AUG 1", "Russia#1"], [2.35, 47.5, "AUG 3", "France#1"], [-1.5, 52.5, "AUG 4", "Germany#2"]],
                   arrows=[{"pts": [[16.4, 47.5], [19.5, 45.2]], "cue": "declared", "col": "C"}, {"pts": [[10.0, 51.5], [6.5, 51.0], [4.6, 50.6]], "cue": "marched", "col": "C"}],
                   balls=[["auh", "Austria-Hungary"], ["srb", "Serbia"], ["rue", "Russia"], ["ger", "Germany"], ["fra", "France"], ["bel", "Belgium"], ["gbr", "Britain"]]),
    "c2_belgium": dict(type="stage", bg="war", balls=[["bel", .5, .72], ["ger", .2, .72], ["gbr", .82, .72, "Leave"]], props=["march"]),
    "c3_card": dict(type="chapter", n=3, name="HOME BY CHRISTMAS", year="1914"),
    "c3_plan": dict(type="map", mode="war", date="1914-08", cam=[[0, 8, 50, 1.4], ["swept", 4.0, 49.8, 2.7]],
                    arrows=[{"pts": [[9.0, 51.2], [6.0, 50.9], [3.6, 50.4], [2.6, 49.4]], "cue": "France", "col": "C", "dur": 2.0},
                            {"pts": [[8.0, 49.5], [5.8, 49.2], [3.6, 48.95]], "cue": "France", "col": "C", "dur": 2.0},
                            {"pts": [[12.0, 52.6], [18.0, 53.0], [23.0, 53.5]], "cue": "east", "col": "C", "dur": 1.2}],
                    pulses=[[2.35, 48.85, "Paris"]], balls=[["ger", 0], ["fra", 0], ["bel", 0]]),
    "c3_marne": dict(type="stage", bg="war", balls=[["fra", .3, .72]], props=["taxi"]),
    "c3_front": dict(type="map", mode="war", date="1914-10", cam=[[0, 4.6, 49.6, 3.4]], fronts=[{"pts": WFRONT, "cue": "line", "dur": 4.0, "label": "WESTERN FRONT"}],
                     labels=[[1.6, 51.6, "NORTH SEA", "North"], [7.6, 47.0, "SWITZERLAND", "Switzerland"]], booms=True),
    "c4_card": dict(type="chapter", n=4, name="LIFE IN THE TRENCHES", year="1914–1918"),
    "c4_trench": dict(type="trench", balls=["gbrw", "fraw"], gas="gas"),
    "c4_truce": dict(type="trench", xmas=True, balls=["gerw", "gbrw"]),
    "c5_card": dict(type="chapter", n=5, name="A WORLD AT WAR", year="1914–1915"),
    "c5_map": dict(type="map", mode="war", date="1914-10", cam=[[0, 24, 45, 0.85]], dates=[["Ottoman", "1914-11"]],
                   paints=[{"ents": ["OTT"], "side": "C", "cue": "Ottoman"}],
                   balls=[["ger", 0], ["auh", 0], ["ott", "Ottoman"], ["fra", 0], ["gbr", 0], ["rue", 0]],
                   pills=[["AFRICA", 8, 33, "Africa"], ["ASIA", 52, 50, "Asia"], ["MIDDLE EAST", 42, 33, "Middle"], ["+ JAPAN", 55, 62, "Japan"]]),
    "c5_gallipoli": dict(type="map", mode="war", date="1915-04", cam=[[0, 24, 40, 1.6], [3.0, 26.4, 40.25, 7.0]],
                         arrows=[{"pts": [[24.5, 39.0], [25.8, 39.9], [26.25, 40.15]], "cue": "Gallipoli", "col": "A", "dur": 1.2},
                                 {"pts": [[25.2, 40.7], [26.05, 40.35]], "cue": "Anzacs", "col": "A", "dur": 1.0}],
                         pulses=[[26.4, 40.3, "Gallipoli"]], labels=[[26.4, 40.75, "GALLIPOLI", "Gallipoli"]],
                         balls=[["aus", [25.4, 39.7], "Anzacs"], ["ott", [27.6, 40.6]]]),
    "c5_italy": dict(type="stage", bg="war", balls=[["ita", .5, .72], ["ger", .18, .72, "Italy?!"], ["auh", .82, .72, "Traitor"]]),
    "c5_join": dict(type="map", mode="war", date="1915-04", cam=[[0, 17, 46, 1.2]], dates=[["Italy", "1915-05"], ["Bulgaria", "1915-10"]],
                    paints=[{"ents": ["ITA", "ITC"], "side": "A", "cue": "Italy"}, {"ents": ["BGR"], "side": "C", "cue": "Bulgaria"}],
                    balls=[["ita", "Italy"], ["bgr", "Bulgaria"], ["auh", 0], ["ger", 0]],
                    fronts=[{"pts": [[13.6, 46.4], [13.55, 46.0], [13.6, 45.7]], "cue": "May", "dur": 1.0, "label": ""}]),
    "c6_card": dict(type="chapter", n=6, name="THE BLOODIEST YEAR", year="1916"),
    "c6_verdun": dict(type="map", mode="war", date="1916-02", cam=[[0, 4.6, 49.6, 3.4], [2.0, 5.38, 49.16, 7.0]], fronts=[{"pts": WFRONT, "cue": 0, "dur": 0.01, "label": "WESTERN FRONT"}],
                      pulses=[[5.38, 49.16, "Verdun"]], labels=[[5.38, 49.45, "VERDUN", "Verdun"]], booms=True, balls=[["fraw", [4.6, 48.9], "pass"], ["ger", [6.4, 49.6], 0]]),
    "c6_somme": dict(type="stat", items=[["JULY 1, 1916", "THE SOMME", "#ffffff", "first"], ["~57,000", "BRITISH CASUALTIES IN ONE DAY", "#E8392B", "sixty"], ["1,000,000+", "CASUALTIES BY NOVEMBER", "#FFC83D", "million"]]),
    "c6_tank": dict(type="stage", bg="mud", balls=[["gbrw", .2, .74], ["gerw", .82, .74, "What"]], props=["tank"]),
    "c6_jutland": dict(type="sea", ships=True, balls=[["gbr", .2], ["ger", .8]]),
    "c7_card": dict(type="chapter", n=7, name="1917: EVERYTHING CHANGES", year="1917"),
    "c7_uboat": dict(type="sea", uboat=True),
    "c7_zimmermann": dict(type="stage", bg="office", balls=[["ger", .2, .72], ["mex", .5, .72, "Mexico"], ["usa", .82, .72, "codebreakers"]], props=["telegram"]),
    "c7_revolution": dict(type="stage", bg="snow", balls=[["rue", .5, .72]], swap=["rue", "sov", "Bolsheviks"], props=["crowd"]),
    "c8_card": dict(type="chapter", n=8, name="THE FINAL PUSH", year="1918"),
    "c8_spring": dict(type="map", mode="war", date="1918-03", cam=[[0, 4.6, 49.6, 3.4]],
                      fronts=[{"pts": WFRONT, "cue": 0, "dur": 0.01, "label": "WESTERN FRONT", "to": SPRING, "tcue": "worked", "tdur": 2.0}],
                      arrows=[{"pts": [[20.0, 53.0], [12.0, 51.5], [7.0, 50.0]], "cue": "west", "col": "C", "dur": 1.5}], booms=True, balls=[["ger", [6.6, 50.6], 0]]),
    "c8_hundred": dict(type="map", mode="war", date="1918-08", cam=[[0, 4.6, 49.6, 3.4]],
                       fronts=[{"pts": SPRING, "cue": 0, "dur": 0.01, "label": "WESTERN FRONT", "to": FINAL, "tcue": "Hundred", "tdur": 5.0}],
                       arrows=[{"pts": [[2.0, 49.3], [3.6, 49.6], [5.0, 50.0]], "cue": "struck", "col": "A", "dur": 1.2}, {"pts": [[2.6, 50.4], [3.9, 50.6]], "cue": "Hundred", "col": "A", "dur": 1.2}],
                       balls=[["usa", [1.6, 48.3], "American"], ["gbrw", [1.4, 50.4], 0], ["fraw", [3.4, 48.4], 0]], booms=True),
    "c8_collapse": dict(type="map", mode="war", date="1918-08", cam=[[0, 20, 46, 1.0]],
                        paints=[{"ents": ["BGR"], "side": "S", "cue": "Bulgaria"}, {"ents": ["OTT"], "side": "S", "cue": "Ottoman"}, {"ents": ["AUH"], "side": "S", "cue": "Austria-Hungary"}, {"ents": ["GER"], "side": "S", "cue": "Kaiser"}],
                        stamps=[[25.0, 42.7, "SURRENDER", "Bulgaria"], [33.0, 39.0, "SURRENDER", "Ottoman"], [16.4, 48.2, "SURRENDER", "Austria-Hungary"], [11.0, 51.5, "REVOLUTION", "mutinied"]]),
    "c8_armistice": dict(type="armistice"),
    "c9_card": dict(type="chapter", n=9, name="THE AFTERMATH", year="1918–1919"),
    "c9_cost": dict(type="stat", items=[["~20 MILLION", "DEAD", "#E8392B", "twenty"], ["20 MILLION+", "WOUNDED", "#FFC83D", "twenty#1"]]),
    "c9_map": dict(type="map", mode="1919", date="1918-11", cam=[[0, 20, 50, 1.0]],
                   stamps=[[11.0, 51.5, "COLLAPSED", "German"], [17.5, 47.8, "COLLAPSED", "Austro-Hungarian"], [38.0, 56.5, "COLLAPSED", "Russian"], [33.0, 39.0, "COLLAPSED", "Ottoman#1"]],
                   births=[["POL", "Poland", "POLAND"], ["CZE+SVK", "Czechoslovakia", "CZECHOSLOVAKIA"], ["SRB+HRV+SVN+BIH+MNE+MKD+KOS", "Yugoslavia", "YUGOSLAVIA"], ["FIN", "Finland", "FINLAND"], ["EST+LVA+LTU", "Baltic", "BALTIC STATES"]]),
    "c9_versailles": dict(type="stage", bg="office", balls=[["fra", .5, .72], ["gbr", .78, .72], ["usa", .92, .72], ["ger", .18, .72, "blame"]], props=["treaty"]),
    "c9_end": dict(type="ending"),
    "c9_cta": dict(type="cta"),
}
