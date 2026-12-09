"""Love or Hate the Philippines: 3 A/B thumbnails (1280x720)."""
from PIL import Image, ImageDraw, ImageEnhance
from thumbs import T, put, glow
SP = '/tmp/claude-0/s/155030723905/scratchpad/'
def bg(p, d=1.0): return ImageEnhance.Brightness(Image.open(p).convert('RGB').resize((1280, 720), Image.LANCZOS)).enhance(d)
def pill(im, s, cx, cy, size, col, txt='white'):
    d = ImageDraw.Draw(im); w = len(s) * size * .64 + 60
    d.rounded_rectangle([cx - w / 2, cy - size * .75, cx + w / 2, cy + size * .75], radius=size, fill=col, outline='black', width=7); T(im, s, (cx, cy + 2), size, txt, 7)
OUT = []
# A: LOVE vs HATE split
im = Image.new('RGB', (1280, 720), '#ff6fae'); d = ImageDraw.Draw(im); d.polygon([(660, 0), (1280, 0), (1280, 720), (620, 720), (650, 360)], fill='#2a0a12')
d.line([(660, 0), (630, 180), (670, 360), (630, 540), (620, 720)], fill='white', width=10)
T(im, 'LOVE', (320, 140), 150, 'white', 16); T(im, 'HATE', (960, 140), 150, '#ff4a4a', 16)
put(im, 'kor_happy_r', 250, 500, .42, outline=(255, 140, 200, 230)); put(im, 'chn_angry_l', 1030, 500, .42, outline=(255, 80, 80, 230)); put(im, 'phl_sad_c', 640, 470, .5, outline=(255, 255, 255, 230))
pill(im, 'WHO LOVES THE PHILIPPINES?', 640, 668, 46, '#111111', '#FFC83D')
im.save('Thumb_LH_A_LoveHate.jpg', quality=92); OUT.append(im)
# B: Japan #2?! (surprise)
im = bg('stills/1920x1080_352.9.jpg', .9); glow(im, [380, 60, 900, 380], (255, 95, 162), 90, 110)
T(im, 'JAPAN #2?!', (640, 110), 120, '#ff5fa2', 14); T(im, 'FROM ENEMIES TO BESTIES', (640, 670), 60, 'white', 9)
im.save('Thumb_LH_B_Japan.jpg', quality=92); OUT.append(im)
# C: the tense one
im = bg('stills/1920x1080_71.9.jpg', .9); glow(im, [400, 40, 880, 330], (255, 60, 60), 90, 110)
T(im, 'LOVE METER', (640, 90), 96, '#FFC83D', 12); T(im, 'LOVE... OR HATE?', (640, 670), 70, '#ff5a4a', 10)
im.save('Thumb_LH_C_Meter.jpg', quality=92); OUT.append(im)
P = Image.new('RGB', (1920, 360))
for i, t in enumerate(OUT): P.paste(t.resize((640, 360)), (i * 640, 0))
P.save(SP + 'lh_thumbs.jpg', quality=85)
