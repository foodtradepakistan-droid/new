"""SHORT: the flag that declares war (PH flag flipped red side up). 9:16, loops: last line runs into the first."""
C = {
    "phl": dict(name="PHILIPPINES", acc=None, voice="am_eric", semi=2, sp=1.08),
    "usa": dict(name="USA", acc="shades", voice="am_puck", semi=3, sp=1.12),
}
L = []
def add(shot, spk, text, pre=0.12, **kw):
    L.append(dict(block=shot, phase=shot, spk=spk, text=text, pre=pre, **kw))
add("hook", "n", "America once put the Philippines at war. By accident. With one flag.", pre=0.0, sp=1.12)
add("hook", "usa", "What? I just hung it up!", pre=0.08)
add("hook", "phl", "You hung it upside down!", pre=0.05, sp=1.12)
add("secret", "n", "Here's the secret. Blue on top? Peace. But flip it, so red is on top? The Philippines is at war.", pre=0.2, sp=1.1)
add("law", "n", "That's not a myth. It's actual Philippine law.", pre=0.2, sp=1.1)
add("hist", "n", "And it has history. In eighteen-ninety-nine, fighting America, the flag reportedly flew red side up. And again, in World War Two.", pre=0.2, sp=1.12)
add("ny", "n", "Then, twenty-ten. New York. Obama meets Southeast Asia's leaders. And the Philippine flag? Red. On top.", pre=0.25, sp=1.1)
add("ny", "phl", "Bro. Are we at war?", pre=0.3)
add("ny", "usa", "Honest mistake!", pre=0.12)
add("fb", "n", "It gets worse. In twenty-sixteen, Facebook wished Filipinos a happy Independence Day. With the war flag.", pre=0.2, sp=1.12)
add("fb", "phl", "Again?!", pre=0.1)
add("out", "phl", "Blue up, we chill. Red up, you run.", pre=0.25)
add("out", "n", "And that's how...", pre=0.2, sp=1.1)
