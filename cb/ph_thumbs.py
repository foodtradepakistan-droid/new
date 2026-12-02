"""Philippines history: 3 A/B thumbnails (1280x720) + 3 covers (1080x1920)."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from thumbs import T, put, glow, rays, arrow
from balls import flag
SP='/tmp/claude-0/-home-user-new/eb643832-471e-5605-a6bb-f483e57acb83/scratchpad/'
def bg(path, W, H, dark=.8):
    im = Image.open(path).convert('RGB').resize((W, H), Image.LANCZOS); return ImageEnhance.Brightness(im).enhance(dark)
def pill(im, s, cx, cy, size, col, txt='white'):
    d = ImageDraw.Draw(im); w = len(s) * size * .66 + 60
    d.rounded_rectangle([cx - w / 2, cy - size * .75, cx + w / 2, cy + size * .75], radius=size, fill=col, outline='black', width=7); T(im, s, (cx, cy + 2), size, txt, 7)
def kampilan(im, x, y, L, ang):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ca, sa = math.cos(ang), math.sin(ang)
    P_ = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    d.polygon([P_(0, -L * .03), P_(L, -L * .05), P_(L * 1.1, L * .06), P_(0, L * .03)], fill=(225, 230, 236), outline='black', width=5)
    d.line([P_(L * .05, 0), P_(L * .95, -L * .01)], fill=(160, 168, 178), width=4)
    d.polygon([P_(-L * .02, -L * .09), P_(L * .02, -L * .09), P_(L * .02, L * .09), P_(-L * .02, L * .09)], fill=(217, 164, 65), outline='black', width=4)
    d.polygon([P_(-L * .3, -L * .03), P_(-L * .02, -L * .03), P_(-L * .02, L * .03), P_(-L * .3, L * .03)], fill=(70, 40, 20), outline='black', width=4)
    im.paste(lay, (0, 0), lay)
def flagimg(W_, flip=False):
    f = flag('phl', W_, W_ // 2).convert('RGB')
    return f.transpose(Image.FLIP_TOP_BOTTOM) if flip else f
def paste_flag(im, f, cx, cy, rot=0):
    f = f.convert('RGBA'); b = Image.new('RGBA', (f.width + 16, f.height + 16), 'white'); b.paste(f, (8, 8))
    if rot: b = b.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).rectangle([cx - b.width / 2 + 14, cy - b.height / 2 + 18, cx + b.width / 2 + 14, cy + b.height / 2 + 18], fill=170)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16))); im.paste(b, (int(cx - b.width / 2), int(cy - b.height / 2)), b)
OUT = []
# A: 3 EMPIRES
im = bg('stills/bgdusk1920x1080_3.jpg', 1280, 720, .7); glow(im, [380, 200, 900, 720], (255, 200, 80), 90, 160)
put(im, 'esp_smug_r', 190, 300, .42, outline=(255, 255, 255, 150)); put(im, 'usa_normal_l', 1090, 300, .42, outline=(255, 255, 255, 150)); put(im, 'jpn_angry_l', 1010, 520, .34)
put(im, 'phl_angry_c', 640, 440, .74, outline=(252, 209, 22, 230))
T(im, '3 EMPIRES', (640, 80), 120, '#FFC83D', 14); pill(im, '1 COUNTRY', 640, 668, 54, '#0038A8')
im.save('Thumb_PH_A_3Empires.jpg', quality=92); OUT.append(im)
# B: LAPULAPU vs MAGELLAN
im = bg('stills/bgmactan1920x1080_3.jpg', 1280, 720, .62); rays(im, 820, 420, (255, 220, 150), 16, 40)
put(im, 'esp_sad_r', 260, 470, .5, outline=(255, 255, 255, 120)); put(im, 'brg_angry_l', 860, 420, .82, outline=(255, 200, 80, 230)); kampilan(im, 640, 470, 330, -2.2)
T(im, 'HE STOPPED', (640, 72), 100, 'white', 12); T(im, 'MAGELLAN', (640, 175), 118, '#FFC83D', 14); pill(im, '1521', 240, 660, 50, '#E8392B')
im.save('Thumb_PH_B_Lapulapu.jpg', quality=92); OUT.append(im)
# C: FLAG FLIPS
im = bg('stills/bgflag1920x1080_3.jpg', 1280, 720, 1.0)
paste_flag(im, flagimg(430), 300, 330, 3); paste_flag(im, flagimg(430, True), 980, 330, -3)
T(im, 'PEACE', (300, 500), 62, '#8ab8ff', 9); T(im, 'WAR', (980, 500), 70, '#ff6a5a', 10); arrow(im, 560, 330, 700, 330, '#FFC83D', 20)
T(im, 'THIS FLAG FLIPS IN WAR?!', (640, 82), 76, '#FFC83D', 11); put(im, 'phl_smug_u', 640, 600, .3)
im.save('Thumb_PH_C_FlagFlip.jpg', quality=92); OUT.append(im)
# covers
W, H = 1080, 1920
im = bg('stills/bgdusk1080x1920_3.jpg', W, H, .7); glow(im, [140, 700, 940, 1500], (255, 200, 80), 120, 160)
put(im, 'esp_smug_r', 230, 620, .5, outline=(255, 255, 255, 150)); put(im, 'usa_normal_l', 850, 620, .5, outline=(255, 255, 255, 150)); put(im, 'jpn_angry_l', 820, 1380, .4)
put(im, 'phl_angry_c', 520, 1080, 1.0, outline=(252, 209, 22, 230)); T(im, '3 EMPIRES', (540, 250), 140, '#FFC83D', 16); pill(im, '1 COUNTRY', 540, 1700, 72, '#0038A8')
im.save('Cover_PH_A_3Empires_9x16.jpg', quality=92)
im = bg('stills/bgmactan1080x1920_3.jpg', W, H, .62); rays(im, 600, 1000, (255, 220, 150), 16, 40)
put(im, 'esp_sad_r', 260, 1420, .55, outline=(255, 255, 255, 120)); put(im, 'brg_angry_l', 640, 950, 1.1, outline=(255, 200, 80, 230)); kampilan(im, 330, 1000, 380, -2.0)
T(im, 'HE STOPPED', (540, 230), 110, 'white', 13); T(im, 'MAGELLAN', (540, 360), 140, '#FFC83D', 16); pill(im, 'MACTAN · 1521', 540, 1720, 64, '#E8392B')
im.save('Cover_PH_B_Lapulapu_9x16.jpg', quality=92)
im = bg('stills/bgflag1080x1920_3.jpg', W, H, 1.0)
paste_flag(im, flagimg(700), 540, 620, 2); paste_flag(im, flagimg(700, True), 540, 1240, -2)
T(im, 'PEACE', (540, 860), 70, '#8ab8ff', 9); T(im, 'WAR', (540, 1480), 80, '#ff6a5a', 10); arrow(im, 540, 900, 540, 1020, '#FFC83D', 20)
T(im, 'THIS FLAG', (540, 170), 120, '#FFC83D', 14); T(im, 'FLIPS IN WAR?!', (540, 300), 100, 'white', 13); put(im, 'phl_smug_u', 540, 1720, .36)
im.save('Cover_PH_C_FlagFlip_9x16.jpg', quality=92)
P = Image.new('RGB', (1280 + 3 * 203, 720))
for i, t in enumerate(OUT): P.paste(t.resize((640, 360)), ((i % 2) * 640, (i // 2) * 360))
for i, n in enumerate(['A_3Empires', 'B_Lapulapu', 'C_FlagFlip']): P.paste(Image.open(f'Cover_PH_{n}_9x16.jpg').resize((203, 360)), (1280 + i * 203, 0))
P.save(SP + 'ph_thumbs.jpg', quality=85)
