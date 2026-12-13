"""Someone flipped every flag: 3 A/B thumbnails (1280x720)."""
from PIL import Image, ImageEnhance
from thumbs import T, put, glow
SP = '/tmp/claude-0/s/155030723905/scratchpad/'
def bg(p, d=1.0): return ImageEnhance.Brightness(Image.open(p).convert('RGB').resize((1280, 720), Image.LANCZOS)).enhance(d)
OUT = []
im = bg('stills/1920x1080_10.4.jpg', .95)
T(im, 'SOMEONE FLIPPED EVERY FLAG', (640, 660), 64, 'white', 9)
im.save('Thumb_FF_A_War.jpg', quality=92); OUT.append(im)
im = bg('stills/1920x1080_149.5.jpg', .9)
T(im, 'POLAND = INDONESIA?!', (640, 650), 86, '#FFC83D', 12)
im.save('Thumb_FF_B_Poland.jpg', quality=92); OUT.append(im)
im = bg('stills/1920x1080_509.6.jpg', .85); glow(im, [380, 200, 900, 560], (255, 200, 80), 120, 90)
T(im, 'WHO FLIPPED THE FLAGS?', (640, 90), 84, 'white', 12); T(im, 'SOUTH IS UP?!', (640, 660), 76, '#FFC83D', 11)
im.save('Thumb_FF_C_SouthUp.jpg', quality=92); OUT.append(im)
P = Image.new('RGB', (1920, 360))
for i, t in enumerate(OUT): P.paste(t.resize((640, 360)), (i * 640, 0))
P.save(SP + 'ff_thumbs.jpg', quality=85)
