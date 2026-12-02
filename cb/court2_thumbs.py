"""Countryball Court Ep.1: 3 A/B thumbnails (1280x720) + 3 vertical covers (1080x1920)."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from thumbs import T, put, glow, rays, arrow
from balls import ball
LOOKS = {"l": (-.6, 0), "c": (0, 0), "r": (.6, 0), "u": (0, -.45)}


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
    p = Image.open('sprites/baklava_big.png'); h = int(p.height * w / p.width); p = p.resize((int(w), h), Image.LANCZOS)
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).ellipse([cx - w * .45, cy + h * .38, cx + w * .45, cy + h * .52], fill=170)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14))); im.paste(p, (int(cx - w / 2), int(cy - h / 2)), p)
BL, BP = 'stills/c2bg1920.jpg', 'stills/c2bg1080.jpg'
SP='/tmp/claude-0/-home-user-new/eb643832-471e-5605-a6bb-f483e57acb83/scratchpad/'
OUT=[]
# A: WHO OWNS BAKLAVA?
im = bg(BL, 1280, 720); glow(im, [420, 250, 860, 560], (255, 200, 120), 70, 150)
put(im, 'che_angry_c', 640, 150, .36); pav(im, 640, 390, 400)
put(im, 'tur_angry_r', 215, 470, .62, outline=(255, 90, 70, 210)); put(im, 'grc_angry_l', 1065, 470, .62, outline=(90, 160, 255, 210))
T(im, 'WHO OWNS', (640, 585), 104, '#FFC83D', 13); T(im, 'BAKLAVA?', (640, 678), 92, 'white', 11)
im.save('Thumb_CC2_A_WhoOwns.jpg', quality=92); OUT.append(im)
# B: OBJECTION
im = bg(BL, 1280, 720, .5); rays(im, 640, 380, (255, 220, 150), 18, 45); pav(im, 690, 480, 340)
put(im, 'tur_angry_r', 300, 460, .8, outline=(255, 90, 70, 220)); put(im, 'grc_angry_l', 1030, 500, .6, outline=(90, 160, 255, 210))
burst(im, 760, 200, 470, 150, '#e8392b'); T(im, 'OBJECTION!', (760, 205), 120, 'white', 14, rot=4); pill(im, 'TURKEY vs GREECE', 820, 655, 46, '#1a1a1a')
im.save('Thumb_CC2_B_Objection.jpg', quality=92); OUT.append(im)
# C: ROME TWIST
im = bg(BL, 1280, 720, .55); glow(im, [430, 120, 850, 560], (170, 70, 255), 90, 140)
put(im, 'rom_smug_c', 640, 300, .62, outline=(255, 255, 255, 200)); pav(im, 640, 480, 300)
put(im, 'tur_sad_r', 175, 520, .5); put(im, 'grc_sad_l', 1105, 520, .5)
T(im, '?!', (330, 300), 120, '#FFC83D', 12, rot=10); T(im, '?!', (960, 300), 120, '#FFC83D', 12, rot=-10)
T(im, "IT'S NOT TURKISH", (640, 600), 66, 'white', 9); T(im, 'OR GREEK?!', (640, 676), 70, '#FFC83D', 9); pill(im, 'PLOT TWIST', 640, 70, 50, '#9a3ad8')
im.save('Thumb_CC2_C_Twist.jpg', quality=92); OUT.append(im)
W, H = 1080, 1920
im = bg(BP, W, H); glow(im, [240, 1150, 840, 1550], (255, 200, 120), 90, 140); put(im, 'che_angry_c', 540, 560, .5); pav(im, 540, 1330, 520)
put(im, 'tur_angry_r', 270, 980, .72, outline=(255, 90, 70, 210)); put(im, 'grc_angry_l', 810, 980, .72, outline=(90, 160, 255, 210))
T(im, 'COUNTRYBALL COURT', (540, 230), 82, '#FFC83D', 10); T(im, 'WHO OWNS', (540, 1600), 120, '#FFC83D', 14); T(im, 'BAKLAVA?', (540, 1725), 110, 'white', 13)
im.save('Cover_CC2_A_WhoOwns_9x16.jpg', quality=92)
im = bg(BP, W, H, .5); rays(im, 540, 800, (255, 220, 150), 18, 45); pav(im, 560, 1500, 400)
put(im, 'tur_angry_r', 330, 1100, 1.0, outline=(255, 90, 70, 220)); put(im, 'grc_angry_l', 860, 1230, .55, outline=(90, 160, 255, 210))
burst(im, 540, 560, 500, 190, '#e8392b'); T(im, 'OBJECTION!', (540, 565), 130, 'white', 15, rot=4); T(im, 'COUNTRYBALL COURT', (540, 230), 82, '#FFC83D', 10); pill(im, 'TURKEY vs GREECE', 540, 1730, 58, '#1a1a1a')
im.save('Cover_CC2_B_Objection_9x16.jpg', quality=92)
im = bg(BP, W, H, .55); glow(im, [190, 500, 890, 1200], (170, 70, 255), 110, 140); put(im, 'rom_smug_c', 540, 800, .85, outline=(255, 255, 255, 200)); pav(im, 540, 1180, 440)
put(im, 'tur_sad_r', 230, 1330, .55); put(im, 'grc_sad_l', 850, 1330, .55)
pill(im, 'PLOT TWIST', 540, 300, 64, '#9a3ad8'); T(im, "IT'S NOT TURKISH", (540, 1600), 86, 'white', 11); T(im, 'OR GREEK?!', (540, 1710), 96, '#FFC83D', 12)
im.save('Cover_CC2_C_Twist_9x16.jpg', quality=92)
P = Image.new('RGB', (1280 + 3 * 203, 720))
for i, t in enumerate(OUT): P.paste(t.resize((640, 360)), ((i % 2) * 640, (i // 2) * 360))
for i, n in enumerate(['A_WhoOwns', 'B_Objection', 'C_Twist']): P.paste(Image.open(f'Cover_CC2_{n}_9x16.jpg').resize((203, 360)), (1280 + i * 203, 0))
P.save(SP + 'cc2_thumbs.jpg', quality=85)
