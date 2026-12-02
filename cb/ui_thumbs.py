"""USA vs Iran: 3 A/B thumbnails + 3 covers."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from thumbs import T, put, glow, rays
SP='/tmp/claude-0/-home-user-new/eb643832-471e-5605-a6bb-f483e57acb83/scratchpad/'
def bg(p, W, H, d=.9): return ImageEnhance.Brightness(Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)).enhance(d)
def pill(im, s, cx, cy, size, col, txt='white'):
    d = ImageDraw.Draw(im); w = len(s) * size * .64 + 60
    d.rounded_rectangle([cx - w / 2, cy - size * .75, cx + w / 2, cy + size * .75], radius=size, fill=col, outline='black', width=7); T(im, s, (cx, cy + 2), size, txt, 7)
def b2(im, cx, cy, s):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pts = [(60, 0), (-40, -90), (-52, -70), (-40, -46), (-56, -24), (-44, 0), (-56, 24), (-40, 46), (-52, 70), (-40, 90)]
    d.polygon([(cx + y * s, cy - x * s) for x, y in pts], fill=(74, 82, 98), outline=(170, 180, 196), width=4); im.paste(lay, (0, 0), lay)
def counter(im, s, cx, cy, size, col):
    d = ImageDraw.Draw(im); w = len(s) * size * .62 + 80
    d.rounded_rectangle([cx - w / 2, cy - size * .8, cx + w / 2, cy + size * .8], radius=24, fill=(10, 10, 14), outline=col, width=8); T(im, s, (cx, cy + 4), size, col, 0)
OUT = []
# A allies -> enemies
im = bg('stills/bghook1920x1080_3.jpg', 1280, 720, .85)
put(im, 'usa_normal_r', 330, 470, .66, outline=(120, 170, 255, 220)); put(im, 'irn_angry_l', 950, 470, .66, outline=(80, 220, 120, 220))
T(im, 'ALLIES', (330, 120), 104, '#7fb0ff', 13); T(im, 'ENEMIES', (950, 120), 104, '#ff5a4a', 13); T(im, '→', (640, 120), 110, 'white', 12)
pill(im, '1953 – 2026', 640, 660, 52, '#1a1a1a')
im.save('Thumb_UI_A_AlliesEnemies.jpg', quality=92); OUT.append(im)
# B 444 days
im = bg('stills/bgnight1920x1080_3.jpg', 1280, 720, 1.2); glow(im, [380, 160, 900, 520], (255, 80, 60), 90, 130)
counter(im, 'DAY 444', 640, 240, 150, '#ff5a4a'); put(im, 'usa_normal_u', 250, 500, .46); put(im, 'irn_angry_l', 1030, 500, .46)
T(im, 'HOW IT ALL STARTED', (640, 660), 64, '#FFC83D', 9)
im.save('Thumb_UI_B_444Days.jpg', quality=92); OUT.append(im)
# C bunker busters / 2026
im = bg('stills/bgnight1920x1080_3.jpg', 1280, 720, 1.1); rays(im, 640, 720, (255, 160, 90), 14, 40)
for i, (x, y) in enumerate([(260, 170), (520, 120), (780, 190)]): b2(im, x, y, .9)
put(im, 'usa_normal_r', 200, 560, .5, outline=(120, 170, 255, 220)); put(im, 'irn_angry_l', 1080, 560, .5, outline=(80, 220, 120, 220))
T(im, 'OPEN WAR', (640, 420), 120, '#ff5a4a', 14); T(im, '2026', (640, 540), 90, 'white', 11)
im.save('Thumb_UI_C_OpenWar.jpg', quality=92); OUT.append(im)
W, H = 1080, 1920
im = bg('stills/bghook1080x1920_3.jpg', W, H, .85); put(im, 'usa_normal_r', 290, 1180, .8, outline=(120, 170, 255, 220)); put(im, 'irn_angry_l', 790, 1180, .8, outline=(80, 220, 120, 220))
T(im, 'ALLIES', (540, 560), 140, '#7fb0ff', 16); T(im, '↓', (540, 700), 110, 'white', 12); T(im, 'ENEMIES', (540, 840), 140, '#ff5a4a', 16); pill(im, '1953 – 2026', 540, 1700, 70, '#1a1a1a')
im.save('Cover_UI_A_AlliesEnemies_9x16.jpg', quality=92)
im = bg('stills/bgnight1080x1920_3.jpg', W, H, 1.2); glow(im, [140, 400, 940, 1100], (255, 80, 60), 110, 130); counter(im, 'DAY 444', 540, 700, 170, '#ff5a4a')
put(im, 'usa_normal_u', 300, 1300, .6); put(im, 'irn_angry_l', 780, 1300, .6); T(im, 'HOW IT ALL', (540, 1640), 100, '#FFC83D', 12); T(im, 'STARTED', (540, 1760), 100, 'white', 12)
im.save('Cover_UI_B_444Days_9x16.jpg', quality=92)
im = bg('stills/bgnight1080x1920_3.jpg', W, H, 1.1); rays(im, 540, 1920, (255, 160, 90), 14, 40)
for x, y in [(240, 420), (540, 330), (840, 440)]: b2(im, x, y, 1.0)
put(im, 'usa_normal_r', 290, 1250, .7, outline=(120, 170, 255, 220)); put(im, 'irn_angry_l', 790, 1250, .7, outline=(80, 220, 120, 220)); T(im, 'OPEN WAR', (540, 820), 150, '#ff5a4a', 17); T(im, '2026', (540, 980), 110, 'white', 13)
im.save('Cover_UI_C_OpenWar_9x16.jpg', quality=92)
P = Image.new('RGB', (1280 + 3 * 203, 720))
for i, t in enumerate(OUT): P.paste(t.resize((640, 360)), ((i % 2) * 640, (i // 2) * 360))
for i, n in enumerate(['A_AlliesEnemies', 'B_444Days', 'C_OpenWar']): P.paste(Image.open(f'Cover_UI_{n}_9x16.jpg').resize((203, 360)), (1280 + i * 203, 0))
P.save(SP + 'ui_thumbs.jpg', quality=85)
