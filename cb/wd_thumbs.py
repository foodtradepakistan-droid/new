"""What if USA died: 3 A/B thumbnails (1280x720)."""
from PIL import Image, ImageDraw, ImageEnhance
from thumbs import T, put, glow
SP = '/tmp/claude-0/s/155030723905/scratchpad/'
def bg(p, d=1.0): return ImageEnhance.Brightness(Image.open(p).convert('RGB').resize((1280, 720), Image.LANCZOS)).enhance(d)
OUT = []
im = bg('stills/1920x1080_22.57.jpg', .95)
put(im, 'can_sad_l', 1110, 600, .36, outline=(255, 255, 255, 220)); put(im, 'mex_sad_r', 170, 600, .36, outline=(255, 255, 255, 220))
im.save('Thumb_WD_A_Title.jpg', quality=92); OUT.append(im)
im = bg('stills/1920x1080_59.15.jpg', .8); glow(im, [300, 30, 980, 330], (255, 70, 50), 90, 120)
T(im, 'FINALLY #1?!', (640, 110), 120, '#FFC83D', 14); T(im, 'IF USA DIED…', (640, 670), 70, 'white', 10)
im.save('Thumb_WD_B_China.jpg', quality=92); OUT.append(im)
im = bg('stills/1920x1080_115.63.jpg', .8); glow(im, [300, 30, 980, 330], (95, 168, 146), 90, 120)
T(im, 'MY STATUE BACK!', (640, 110), 110, 'white', 14); T(im, 'WHAT IF USA DIED?', (640, 670), 70, '#ff5a4a', 10)
im.save('Thumb_WD_C_France.jpg', quality=92); OUT.append(im)
P = Image.new('RGB', (1920, 360))
for i, t in enumerate(OUT): P.paste(t.resize((640, 360)), (i * 640, 0))
P.save(SP + 'wd_thumbs.jpg', quality=85)
