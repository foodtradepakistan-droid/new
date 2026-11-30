"""Countryball Court Ep.1: 3 A/B thumbnails (1280x720) + 3 vertical covers (1080x1920)."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from thumbs import T, put, glow, rays, arrow
from balls import ball
LOOKS = {"l": (-.6, 0), "c": (0, 0), "r": (.6, 0), "u": (0, -.45)}
for mood in ("angry", "sad", "smug"):
    for lk in ("r", "l", "c"):
        ball("aus", 260, look=LOOKS[lk], mood=mood, acc="bushhat").save(f"sprites/ausH_{mood}_{lk}.png")
ball("aus", 260, look=LOOKS["u"], mood="sad", acc="bushhat").save("sprites/ausH_sad_u.png")

def bg(path, W, H, dark=.62):
    im = Image.open(path).convert('RGB').resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(dark)
    v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse([-W * .2, -H * .2, W * 1.2, H * 1.2], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(W * .12))
    return Image.composite(im, Image.new('RGB', (W, H), (8, 4, 2)), v)

def burst(im, cx, cy, rx, ry, col, n=24, rot=-.08):
    d = ImageDraw.Draw(im); pts = []
    for i in range(n):
        a = i * math.pi * 2 / n; r = 1 if i % 2 == 0 else .78
        x, y = math.cos(a) * rx * r, math.sin(a) * ry * r
        pts.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    d.polygon(pts, fill=col, outline='black', width=8)

def pill(im, s, cx, cy, size, col, txt='white'):
    d = ImageDraw.Draw(im); w = len(s) * size * .66 + 60
    d.rounded_rectangle([cx - w / 2, cy - size * .75, cx + w / 2, cy + size * .75], radius=size, fill=col, outline='black', width=7)
    T(im, s, (cx, cy + 2), size, txt, 7)

def pav(im, cx, cy, w):
    p = Image.open('sprites/pavlova_big.png'); h = int(p.height * w / p.width); p = p.resize((int(w), h), Image.LANCZOS)
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).ellipse([cx - w * .45, cy + h * .38, cx + w * .45, cy + h * .52], fill=170)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14))); im.paste(p, (int(cx - w / 2), int(cy - h / 2)), p)
BL, BP = 'stills/bg1920x1080_40.jpg', 'stills/bg1080x1920_40.jpg'
OUT = []
# ---------- A: WHO MADE IT FIRST? ----------
im = bg(BL, 1280, 720); glow(im, [440, 260, 840, 560], (255, 210, 140), 70, 150)
put(im, 'ausH_angry_r', 215, 470, .62, outline=(255, 190, 60, 200))
put(im, 'nzl_angry_l', 1065, 470, .62, outline=(90, 170, 255, 200))
put(im, 'che_angry_c', 640, 150, .36)
pav(im, 640, 375, 380)
T(im, 'WHO MADE IT', (640, 590), 104, '#FFC83D', 13); T(im, 'FIRST?', (640, 680), 88, 'white', 11)
arrow(im, 900, 220, 830, 300, '#FFC83D', 16)
im.save('Thumb_CC1_A_WhoFirst.jpg', quality=92); OUT.append(im)
# ---------- B: OBJECTION! ----------
im = bg(BL, 1280, 720, .5); rays(im, 640, 380, (255, 220, 150), 18, 45)
pav(im, 690, 470, 330)
put(im, 'ausH_angry_r', 300, 460, .8, outline=(255, 190, 60, 220))
put(im, 'nzl_angry_l', 1030, 500, .6, outline=(90, 170, 255, 200))
burst(im, 760, 200, 470, 150, '#E8A33A')
T(im, 'OBJECTION!', (760, 205), 120, 'white', 14, rot=4)
pill(im, 'AUS vs NZ', 820, 655, 54, '#E8392B')
im.save('Thumb_CC1_B_Objection.jpg', quality=92); OUT.append(im)
# ---------- C: PLOT TWIST ----------
im = bg(BL, 1280, 720, .55); glow(im, [430, 120, 850, 560], (255, 80, 60), 90, 140)
put(im, 'aut_smug_c', 640, 330, .62, outline=(255, 255, 255, 200))
pav(im, 640, 470, 300)
put(im, 'ausH_sad_r', 175, 520, .5); put(im, 'nzl_sad_l', 1105, 520, .5)
T(im, '?!', (330, 300), 120, '#FFC83D', 12, rot=10); T(im, '?!', (960, 300), 120, '#FFC83D', 12, rot=-10)
T(im, "IT'S NOT AUSTRALIA", (640, 600), 66, 'white', 9); T(im, 'OR NEW ZEALAND?!', (640, 676), 66, '#FFC83D', 9)
pill(im, 'PLOT TWIST', 640, 70, 50, '#E8392B')
im.save('Thumb_CC1_C_Twist.jpg', quality=92); OUT.append(im)
# ---------- covers 9:16 ----------
W, H = 1080, 1920
im = bg(BP, W, H); glow(im, [240, 1150, 840, 1550], (255, 210, 140), 90, 140)
put(im, 'che_angry_c', 540, 560, .5)
pav(im, 540, 1330, 480)
put(im, 'ausH_angry_r', 270, 980, .72, outline=(255, 190, 60, 200)); put(im, 'nzl_angry_l', 810, 980, .72, outline=(90, 170, 255, 200))
T(im, 'COUNTRYBALL COURT', (540, 230), 82, '#FFC83D', 10); T(im, 'WHO MADE IT', (540, 1600), 120, '#FFC83D', 14); T(im, 'FIRST?', (540, 1720), 110, 'white', 13)
im.save('Cover_CC1_A_WhoFirst_9x16.jpg', quality=92)
im = bg(BP, W, H, .5); rays(im, 540, 800, (255, 220, 150), 18, 45)
put(im, 'ausH_angry_r', 330, 1100, 1.0, outline=(255, 190, 60, 220)); put(im, 'nzl_angry_l', 860, 1230, .55, outline=(90, 170, 255, 200))
pav(im, 560, 1500, 380)
burst(im, 540, 560, 500, 190, '#E8A33A'); T(im, 'OBJECTION!', (540, 565), 130, 'white', 15, rot=4)
T(im, 'COUNTRYBALL COURT', (540, 230), 82, '#FFC83D', 10); pill(im, 'AUS vs NZ', 540, 1720, 70, '#E8392B')
im.save('Cover_CC1_B_Objection_9x16.jpg', quality=92)
im = bg(BP, W, H, .55); glow(im, [190, 500, 890, 1200], (255, 80, 60), 110, 140)
pav(im, 540, 1180, 420)
put(im, 'aut_smug_c', 540, 830, .85, outline=(255, 255, 255, 200)); put(im, 'ausH_sad_r', 230, 1330, .55); put(im, 'nzl_sad_l', 850, 1330, .55)
pill(im, 'PLOT TWIST', 540, 300, 64, '#E8392B'); T(im, "IT'S NOT AUSTRALIA", (540, 1600), 82, 'white', 11); T(im, 'OR NEW ZEALAND?!', (540, 1700), 82, '#FFC83D', 11)
im.save('Cover_CC1_C_Twist_9x16.jpg', quality=92)
# preview sheet
P = Image.new('RGB', (1280 * 3 // 2 + 3 * 270, 720 // 2 * 2 + 0))
for i, t in enumerate(OUT): P.paste(t.resize((640, 360)), ((i % 2) * 640, (i // 2) * 360))
for i, n in enumerate(['A_WhoFirst', 'B_Objection', 'C_Twist']): P.paste(Image.open(f'Cover_CC1_{n}_9x16.jpg').resize((270, 480)).crop((0, 0, 270, 720)), (1280 + i * 270 - 640 + 640, 0)) if False else P.paste(Image.open(f'Cover_CC1_{n}_9x16.jpg').resize((202, 360)), (1280 + (i % 3) * 202 if i < 2 else 640, 360 if i == 2 else 0) if i == 2 else (1280 + i * 202, 0))
P.save('/tmp/claude-0/-home-user-new/eb643832-471e-5605-a6bb-f483e57acb83/scratchpad/cc_thumbs.jpg', quality=85)
