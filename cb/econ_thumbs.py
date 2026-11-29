from thumbs import grad, glow, rays, skyline, put, T, F
from PIL import Image, ImageDraw
import random
def money_rain(im, n=26, seed=4):
    random.seed(seed); d = ImageDraw.Draw(im)
    for i in range(n):
        x, y = random.randint(0, im.width), random.randint(0, im.height); r = random.randint(16, 30)
        if random.random() < .5:
            d.ellipse([x - r, y - r, x + r, y + r], fill='#e9b52f', outline='#8a6410', width=3); d.text((x, y), '$', font=F(r * 1.2), fill='#8a6410', anchor='mm')
        else:
            d.rounded_rectangle([x - 34, y - 17, x + 34, y + 17], radius=4, fill='#4f8a3c', outline='#1f3d17', width=3); d.text((x, y), '$', font=F(24), fill='#cfe8b8', anchor='mm')
W, H = 1280, 720
# A: classic: who's richest (USA/China/Germany + money)
im = grad(W, H, (10, 40, 20), (30, 110, 50)); glow(im, [W*.15, H*.3, W*.85, H*1.2], (255, 215, 90), 110); rays(im, W/2, H*.6, (255, 235, 160), 16, 45); money_rain(im); skyline(im, 60)
put(im, 'chn_angry_r', 250, 480, .58, outline=(255, 255, 255, 130)); put(im, 'deu_smug_l', 1030, 480, .58, outline=(255, 255, 255, 130)); put(im, 'usa_normal_c', 640, 445, .8, outline=(255, 210, 80, 230))
T(im, 'RICHEST', (W/2, 76), 124, '#FFC83D', 14); T(im, 'COUNTRIES 2026', (W/2, 180), 84, 'white', 11)
d = ImageDraw.Draw(im); d.rounded_rectangle([W/2-150, 598, W/2+150, 700], radius=50, fill='#E8392B', outline='black', width=7); T(im, '$32.6T', (W/2, 650), 70, 'white', 7)
im.save('Thumb_Econ_A_Richest.jpg', quality=93)
# B: audience: where are Australia & the Philippines?
L = grad(W, H, (1, 33, 105), (20, 60, 160)); R = grad(W, H, (120, 10, 25), (206, 17, 38))
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(W*.56, 0), (W, 0), (W, H), (W*.44, H)], fill=255); im = Image.composite(R, L, m)
d = ImageDraw.Draw(im); d.line([(W*.56, 0), (W*.44, H)], fill='white', width=14)
put(im, 'aus_happy_r', 310, 450, .62, outline=(255, 255, 255, 170)); put(im, 'phl_happy_l', 970, 450, .62, outline=(255, 255, 255, 170))
T(im, 'WHERE DO WE RANK?', (W/2, 80), 92, 'white', 12)
for x, s, c in [(310, '#14', '#FFC83D'), (970, '#37', '#FFC83D')]:
    d.rounded_rectangle([x-115, 600, x+115, 700], radius=30, fill=c, outline='black', width=7); T(im, s, (x, 650), 76, '#111', 0)
T(im, '2026', (W/2, 360), 80, '#FFC83D', 10, rot=8)
im.save('Thumb_Econ_B_Australia_Philippines.jpg', quality=93)
# C: twist: richest per person is NOT the USA
im = grad(W, H, (20, 8, 40), (60, 20, 90)); rays(im, W*.5, H*.55, (255, 200, 60), 22, 50); glow(im, [W*.28, H*.15, W*.72, H*.95], (255, 190, 60), 90, 170); money_rain(im, 18, 9)
put(im, 'lie_happy_c', 640, 430, .78, outline=(255, 215, 80, 240))
put(im, 'usa_normal_c', 175, 560, .36, shadow=False); put(im, 'chn_sad_c', 1105, 560, .36, shadow=False)
T(im, 'RICHEST PER PERSON?', (W/2, 72), 86, 'white', 12)
T(im, 'NOT USA!', (W*.17, 380), 66, '#E8392B', 9, rot=10); T(im, 'NOT CHINA!', (W*.84, 380), 60, '#E8392B', 9, rot=-10)
d = ImageDraw.Draw(im); d.rounded_rectangle([W/2-200, 610, W/2+200, 705], radius=40, fill='#FFC83D', outline='black', width=7); T(im, '$230,000', (W/2, 657), 66, '#111', 0)
im.save('Thumb_Econ_C_PerPerson_Twist.jpg', quality=93)
S = Image.new('RGB', (1280*3+40, 720), 'white')
for i, f in enumerate(['Thumb_Econ_A_Richest.jpg', 'Thumb_Econ_B_Australia_Philippines.jpg', 'Thumb_Econ_C_PerPerson_Twist.jpg']): S.paste(Image.open(f), (i*1300, 0))
S.resize((S.width//2, 360)).save('sheet_thumbs.jpg'); print('ok')
