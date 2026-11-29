"""Trailer for Top 10 Richest Countries 2026."""
from econ_script import C, STATS, ORDER, BONUS, PERCAP
L = []
def add(block, phase, spk, text, **kw):
    L.append(dict(block=block, phase=phase, spk=spk, text=text, **kw))
add("hook", "brawl", "usa", "I am the richest country in the world!")
add("hook", "brawl", "chn", "Not for long. I make everything.")
add("hook", "brawl", "aus", "Oi! What about me, mate?")
add("hook", "brawl", "phl", "And me! Don't forget me!")
add("hook", "stakes", "n", "A hundred and twenty-eight trillion dollars: the whole world economy. Just ten countries. Two thirds of it all.")
add("hook", "gap", "n", "And one country alone makes up a quarter of it.")
add("hook", "tease", "n", "Who made the top ten? Where do Australia and the Philippines rank? And the richest country per person... you won't guess it.")
add("promo", "title", "n", "The top ten richest countries of twenty twenty-six.")
add("promo", "cta", "n", "Full video coming soon. Subscribe and hit the bell so you don't miss it.")
add("promo", "cta2", "phl", "Subscribe po!", mood="happy")
add("promo", "cta2", "aus", "See you there, mate!", mood="happy")
