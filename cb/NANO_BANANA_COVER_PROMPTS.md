# Gemini Nano Banana 2: cover prompts for "ASIA vs AFRICA"

**Tip for accurate flags:** image models often get flag details wrong (Kenya's shield, South Africa's Y, Egypt's eagle, Pakistan's crescent). Attach these as reference images in the same message:
- `cb/Cover_AA_A_Versus_9x16.jpg` (matches the video's style and colours)
- the character sprites `cb/sprites/<code>_angry_c.png` for chn, ind, jpn, pak, nga, egy, zaf, ken (regenerate with `python3 cb/mk_battle_sprites.py` if the folder is empty)

Then say "use the attached images as reference for the characters and flags."

---

## Prompt 1: main cover (9:16)

```
Create a vertical 9:16 YouTube Shorts / TikTok cover image, 1080x1920, for an animated video called "ASIA vs AFRICA", in the countryball cartoon style.

STYLE: Countryballs: perfectly round spheres painted with each country's flag, a thick black outline, and only two plain white oval eyes with black outlines (no pupils, no mouth, no arms). Clean 2D vector cartoon look with soft cel shading, a glossy highlight at the top left, and a strong glow around each ball. High contrast, saturated colours, a sharp, finished thumbnail look.

LAYOUT: The frame is split diagonally from the middle left to the middle right by a glowing gold lightning seam.
- TOP HALF: a fiery red-orange background with faint flag textures. TEAM ASIA: a big angry China ball in front (red flag, five yellow stars), with India (saffron-white-green with a navy Ashoka chakra), Japan (white with a red circle, wearing a white headband with a red dot) and Pakistan (green with a white crescent and star, white stripe at the hoist) just behind it. All of them have angry slanted eyelids and look down-right toward their opponents.
- BOTTOM HALF: an emerald-green background. TEAM AFRICA: a big angry Nigeria ball in front (green-white-green vertical stripes), with Egypt (red-white-black horizontal stripes, gold eagle, wearing a gold-and-blue striped pharaoh nemes headdress), South Africa (its full Y-shaped flag) and Kenya (black-red-green with white stripes and a Maasai shield). All of them have angry eyelids and look up-left.
- CENTRE, on the seam: a gold starburst badge with a black outline and the white letters "VS", with an energy shockwave and sparks bursting from it.

TEXT (bold, heavy, all-caps sans-serif with a thick black outline, slightly tilted):
- Top: "ASIA" in white with a red glow, very large.
- Bottom: "AFRICA" in white with a green glow, very large.
- A small black pill near the very bottom: "WHO WINS? 🤔"
Spell the text exactly as written. Add no other words.

MOOD: An epic fighting-game "versus screen" with embers flying, dramatic rim lighting, and a dark stormy sky with a sunset glow behind.
Keep all text and faces inside the central safe area. Leave the bottom 12% and right 8% free of important details, because the app's buttons cover them.
```

---

## Prompt 2: alternative "Dragon vs Lion" cover (9:16)

```
Vertical 9:16 cover, 1080x1920, countryball cartoon style (round flag spheres, a thick black outline, white oval eyes only, no limbs).
Scene: a night arena with a dark purple stormy sky, a red glow on the left and a green glow on the right.
Lower middle: a big angry China countryball on the left fires a red-gold energy beam, and a big angry Nigeria countryball (green-white-green) on the right fires a green-gold energy beam. The beams collide in the centre in a blinding white-gold explosion with sparks and a shockwave ring.
Above the left beam is a red-orange Chinese dragon made of energy; above the right beam is a roaring golden lion made of energy. They face each other.
Top text, huge bold all-caps letters with a thick black outline: "DRAGON" (orange-red), a small gold "vs" under it, then "LION" (neon green).
A small black pill near the bottom reads "ASIA vs AFRICA".
Spell the text exactly; add no other text. Use cinematic lighting, flying embers, and high contrast. Keep everything important inside the centre safe area.
```

---

## Prompt 3: 16:9 YouTube thumbnail

```
16:9 YouTube thumbnail, 1280x720, countryball cartoon style (round flag balls, a thick black outline, white oval eyes, angry eyelids, no limbs, a glossy highlight, a strong team-coloured glow).
Split diagonally: the left side is a red-orange background with TEAM ASIA (a big China ball in front, with India, Japan in a white headband with a red dot, and Pakistan behind). The right side is a green background with TEAM AFRICA (a big Nigeria ball in front, with Egypt in a pharaoh headdress, South Africa and Kenya behind).
Centre: a gold "VS" starburst badge with sparks.
Text: "ASIA" at the top left and "AFRICA" at the top right, huge white bold all-caps letters with a black outline and a coloured glow. A small black pill at the bottom centre reads "WHO WINS? 🤔".
The faces should be big and readable at a small size, with very high contrast. Add no other text.
```

---

## Follow-up edit prompts (send after the first result)
- "Keep everything the same but make the flags on the balls accurate, using the attached reference images."
- "Make the text bigger and bolder, and add a thicker black outline."
- "Make the balls bigger and closer to the camera, and fill more of the frame."
- "Remove any extra text or letters that aren't 'ASIA', 'AFRICA', 'VS' or 'WHO WINS?'."
- "Give the image a 1080x1920 vertical aspect ratio."
